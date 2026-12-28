---
title: "Master data"
description: "Parties, accounts, billing catalogue, banks and the sharing of masters across entities."
sidebar:
  order: 8
---

[core] Shared identities and fields. [module: trade] Commercial pricing and schemes extend the item and party. [module: inventory] Stock dimensions extend the item.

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

[review S1-88] Give records tenant-scoped immutable IDs, revisions, valid dates, recorded time and source. Scope search, duplicate hints, download and field visibility by entity and role. Share identity independently of bank or employee data. Each bank destination version records provenance, verification and independent approval where required. Recheck at payout. A change invalidates pending payment approval. Format checks never establish bank or portal confirmation.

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

[review S1-89] Version registrations, addresses, enterprise class, residency, relationships and certificates with evidence dates. Preserve unknown values. Snapshot selected facts at posting. On retrospective change list affected bills, acceptance and dispute dates, payment deadlines and tax deltas for review.

Verification is built in: PAN and GSTIN formats and pack-supported checksums, optional lookup against the official verification services, duplicate detection on PAN, GSTIN, bank account and name similarity, and a history of every change with who made it. [review S1-88]

Every entity has a **walk-in customer**, a system party. It is used when a receivable has no named customer. Such a line raises an exception (an item on a list that someone must look at and clear) asking for the customer. [decision SWEEP-R1-14]

[review S1-88] Keep walk-in balances separate by document and payer evidence. Exclude unrelated walk-ins from automatic settlement, threshold aggregation and consolidated reminders.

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
| Never block history | Deactivating a master takes it out of the default pick lists for new documents and leaves old documents intact. A deactivated party can still be chosen and used: see [party posting blocks](#party-posting-blocks) [decision CORE-4] |
| Merge with lineage | Duplicate parties can be merged; retain original IDs with dated redirects and allow unlinking by a new revision [review S1-91] |

## Detailed rules

### Party posting blocks

The posting engine must check the party on every new journal that names one, including manual journals and reversals. Journals derived by period close are exempt. [gap GL-A-007]

| State | Effect |
|---|---|
| Deactivated customer or supplier | Reversals, settlements, refunds and corrections of existing documents are always allowed. A new document is a check at level ask for a reason by default, naming the party; the entity may raise or lower it. An override is recorded (who, when, what the check said, the reason) and shown on the exception list [decision CORE-4] |
| Frozen customer or supplier | Ask for approval by default on new documents, given by a holder of the role or permission named here. At entity stop allow an override when the user holds the role the entity has named for frozen parties, or the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration). A holder of that permission can always override, with or without a named role, so a party is never locked for everyone. The override is recorded (who, when, what the check said, the reason) and shown on the exception list [decision SWEEP-R4-13] [review S1-90] |
| Inactive employee | A warning; posting continues |

Deactivation is tested before freezing. [gap GL-A-007] For a party that is both, reversals, settlements, refunds and corrections of existing documents are still allowed. A new document passes the deactivation check and then meets the freeze rule. [decision CORE-4]

### Supplier holds

A supplier may be put on hold with a scope and an optional release date. A user with the permission to manage holds sets it; the change is dated and audited. [gap GL-A-050]

| Scope | Checks at warn by default [review S1-90] |
|---|---|
| Invoices | Purchase orders and purchase bills |
| Payments | Supplier payments, including journals that pay out of bank or cash |
| All | Both of the above, and also goods receipts, supplier quotations and requests for quotation |

A hold with no release date stays until removed. A hold with one stops applying on that date. Returns are exempt. A journal counts as a supplier payment when at least one line is a net credit to a bank or cash account; every supplier with a net debit line in it is then tested. The check names the supplier. [gap GL-A-050] [review S1-90]

[review S1-90] Ask for a reason on a payment hold. Recheck at release against current status. It applies on every outgoing payment path (proposals, payments, batches, bank release, paid-at-entry bills and journals) and never refuses money received from the supplier. [gap GD-A-003]

### Control accounts per party and party merge

- A control or advance account set on a party or party group must be an active leaf account of that entity, with the sub-type the party role requires. If the party already has ledger lines in the entity, the account's currency must equal theirs. A posting in any other currency is a check at level warn by default, naming the party, entity and currency. The setting [several currencies per party](/core/dimensions-and-books/#one-currency-per-party) uses the [six levels](/product/flexibility-principle/). Only an entity choice of stop prevents the posting. Otherwise a party may be posted in more than one currency; balances, open items, statements and revaluation are kept per party and currency. [decision CORE-2] [decision SWEEP-R3-6] [gap GL-A-037]
- When both parties have ledger history in different currencies, apply the entity’s multiple-currency check. Name both parties and the entity. Only an entity that selected stop prevents the merge. Preserve both original histories and currency balances. [decision CORE-2] [decision SWEEP-R3-6] [gap GL-A-037]

[review S1-91] Apply the same locking to party links. Preview affected balances, duplicate bills, tax thresholds and certificate usage. Separate incompatible detail, including distinct currency portfolios. Never merge payment approvals.

### Account currency and account merge

- An account's currency stays on its historical leaf. Offer a successor for a currency change. [gap GL-A-044] [review S1-91]
- [review S1-91] Compare chart, type, currency, leaf status, subtype and control purpose. Warn on mismatches, cycles and unexpected combined side. Offer reporting groups or a linked transfer for incompatible records. Require rights on both. Use version checks and ordered locks on both IDs and affected dependencies, even on a busy ledger. Recheck redirects at posting. Retain originals for reversals and signed views. Route future activity to the survivor. [gap GL-A-048]

### Payment terms and due dates

Each term row holds an invoice portion, a due-date basis and, optionally, a discount (percentage or amount) with its own deadline basis. The base date is the supplier's bill date where there is one, else the posting date.

| Basis | Date |
|---|---|
| Days after invoice date | Base date plus the days |
| Days after end of invoice month | Last day of the base date's month plus the days |
| Months after end of invoice month | Last day of the month that many months after the base date |

- A computed due date earlier than the base date warns and offers the base date. [gap GL-A-065] [review S1-92]
- A discount deadline uses the same three bases. A row with no discount has no deadline. A deadline later than the instalment's due date warns. A due date that repeats within one schedule, as duplicate rows produce, is a warning. [gap GL-A-067] [decision SWEEP-R4-6] [review S1-92]
- A terms template with no rows means the amount is due on the document date. A template that has rows warns if its invoice portions do not total exactly 100 after the sum is rounded to two decimals. Two rows with the same payment term, credit days, credit months and due-date basis are a warning, even with different portions; the warning names the later row, and going on is recorded and shown on the exception list. [gap GD-A-027] [decision SWEEP-R4-6] [review S1-92]
- Instalment amounts must add up exactly, in both document and functional currency, to the amount the terms cover: the amount payable less write-off and less advances applied on the document. Offer proportional shares or an explicit residual instalment. Without a usable basis default to one due amount with an exception. Keep advances and write-offs as separate matched slices of gross when reconstructing the schedule. [gap GL-A-064] [gap GL-C-041] [review S1-92]
- Each instalment is its portion of that amount, rounded to the currency's precision; the last takes the rounding residue. [gap GL-C-040]
- Each instalment date is computed on its own from the base date; offsets of successive rows are not added together. Where payment terms apply, the latest allowed due date for a hand-entered date is the latest of those instalment dates. A hand-entered date before the base date, or later than the latest allowed date, is a check at level warn for anyone. For a later date the warning shows the number of days in excess. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level. The credit controller permission is used only where the entity raises the check to ask for approval. With a template that has no rows, the latest allowed date is the document date. [gap GL-C-039] [decision SWEEP-R4-6] [decision SWEEP-R3-2]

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
- The platform must keep one statement closing balance per own bank account and date; retain observations by statement ID and version. Flag conflicting closings, select one evidenced value with an audit record and reopen reconciliation. Keep unknown distinct from zero. Balances are kept only for the entity's own bank accounts. A completed statement import records the closing balance, including zero, against the statement end date when both are present. [gap GL-A-097] [review S1-93]

## Resources and assignments

[core] MAS-01 and MAS-02 extend shared identities under [MOD-CTR-R-015](/modules/module-contract/). Fleets, plant hire and site contractors reuse one resource ID. Version owner shares, holder, operator, location, start and end, credentials, proof, issuer, validity and renewal task. Count distinct owned resources at each interval boundary independently of custody or utilisation. Warn on gaps, overlaps and expiry. Ask for a reason on disputed custody.

[core] POST `resource-assignments` / `draft.prepare_assignment` takes IDs, interval and prior version and returns a proposal, overlaps and affected reviews. An authorised master reviewer activates a revision. Link late changes to [TAX-05](/core/tax-engine/#evidence-by-tax-share). No automatic depreciation or transfer.

[pack] Supply vehicle or equipment labels, credential lists and reminder lead times.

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
