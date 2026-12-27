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
| External reference | The item's key in an external POS, inventory or e-commerce system, where one owns stock |

Stock quantities, batches, serials, bins, bills of material and valuation belong to the [inventory](/modules/inventory/) and [manufacturing](/modules/manufacturing/) modules, or remain in an external system whose accounting effect arrives through the [external sub-ledger interface](/core/external-subledgers/).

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
| Employee | Minimal record for payroll accounting, claims and advances; full HR data stays in the [payroll and HR module](/modules/payroll-and-hr/) or the external payroll system |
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

## Detailed rules

### Party posting blocks

The posting engine must check the party on every new journal that names one, including manual journals and reversals. Journals derived by period close are exempt. [gap GL-A-007]

| State | Effect |
|---|---|
| Deactivated customer or supplier | Refused, naming the party. No role can override |
| Frozen customer or supplier | Refused unless the user holds the role the entity has named for frozen parties. With no role named, nobody can override |
| Inactive employee | A warning; posting continues |

Deactivation is tested before freezing. [gap GL-A-007]

### Supplier holds

A supplier may be put on hold with a scope and an optional release date. A user with the permission to manage holds sets it; the change is dated and audited. [gap GL-A-050]

| Scope | Refuses |
|---|---|
| Invoices | Purchase orders and purchase bills |
| Payments | Supplier payments, including journals that pay out of bank or cash |
| All | Both of the above, and also goods receipts, supplier quotations and requests for quotation |

A hold with no release date stays until removed. A hold with one stops applying on that date. Returns are exempt. A journal counts as a supplier payment when at least one line is a net credit to a bank or cash account; every supplier with a net debit line in it is then tested. The refusal names the supplier. [gap GL-A-050]

A hold that refuses payments must carry a reason. It applies on every outgoing payment path (proposals, payments, batches, bank release, paid-at-entry bills and journals) and never refuses money received from the supplier. [gap GD-A-003]

### Control accounts per party and party merge

- A control or advance account set on a party or party group must be an active leaf account of that entity, with the sub-type the party role requires. If the party already has ledger lines in the entity, the account's currency must equal theirs. A posting in any other currency is refused, naming the party, entity and currency. Both currency tests give way where the entity allows [several currencies per party](/core/dimensions-and-books/#one-currency-per-party). [gap GL-A-037]
- Merging two parties must be refused if, in any entity, both have ledger history and the currencies differ. The refusal names both parties and the entity. [gap GL-A-037]

### Account currency and account merge

- An account's currency must not change once it has any posted line. [gap GL-A-044]
- Two accounts may be merged only if all of these match: chart, type, currency, group or leaf, and, for leaf accounts, sub-type. The user needs write permission on both. Where the surviving account is restricted to one balance side, the combined balance must be zero or on that side. Merging an account into its own descendant is refused, except that when the merged account is a group above the survivor, the survivor first moves up to that group's parent. The merge is refused if the ledger has taken a posting within a configurable quiet period (default five minutes). Posted lines must not be rewritten: the source account is closed with a link to the survivor, balances and reports roll up to the survivor, and later entries, including reversals, post to the survivor. [gap GL-A-048]

### Payment terms and due dates

Each term row holds an invoice portion, a due-date basis and, optionally, a discount (percentage or amount) with its own deadline basis. The base date is the supplier's bill date where there is one, else the posting date.

| Basis | Date |
|---|---|
| Days after invoice date | Base date plus the days |
| Days after end of invoice month | Last day of the base date's month plus the days |
| Months after end of invoice month | Last day of the month that many months after the base date |

- A computed due date earlier than the base date must be raised to the base date. [gap GL-A-065]
- A discount deadline uses the same three bases. A row with no discount has no deadline. A deadline later than the instalment's due date is refused. Due dates must not repeat within one schedule. [gap GL-A-067]
- A terms template is refused if it has no rows, if its invoice portions do not total exactly 100 after the sum is rounded to two decimals, or if two rows have the same payment term, credit days, credit months and due-date basis, even with different portions; the refusal names the later row. [gap GD-A-027]
- Instalment amounts must add up exactly, in both document and functional currency, to the amount the terms cover: the amount payable less write-off and less advances applied on the document. A schedule that does not is refused, however small the difference. [gap GL-A-064] [gap GL-C-041]
- Each instalment is its portion of that amount, rounded to the currency's precision; the last takes the rounding residue. [gap GL-C-040]
- Each instalment date is computed on its own from the base date; offsets of successive rows are not added together. Where payment terms apply, the latest allowed due date for a hand-entered date is the latest of those instalment dates. A date before the base date is refused. A later date than the latest allowed is refused unless the user holds the credit controller role, who sees the number of days in excess. [gap GL-C-039]

### Where defaults come from

A missing value must be filled from the first source that has one, and the document records which source supplied it. Tax lines are not defaulted from master data; the [tax engine](/core/tax-engine/) determines them. [gap GD-C-010]

| Order | Payment terms and due date |
|---|---|
| 1 | Chosen on the document |
| 2 | Party |
| 3 | Party group |
| 4 | Entity |
| 5 | None: due on the posting date |

### Bank accounts and statement balances

- A ledger account may belong to only one of the entity's own bank accounts, counting deactivated ones. It must be a leaf account of sub-type bank in the same entity. [gap GL-A-098]
- The platform must keep one statement closing balance per own bank account and date; a second record is refused, and a re-import replaces the figure with the change audited. Balances are kept only for the entity's own bank accounts. A completed statement import records the closing balance, including zero, against the statement end date when both are present. [gap GL-A-097]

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
