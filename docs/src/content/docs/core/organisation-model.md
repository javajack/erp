---
title: "Organisation model"
description: "Tenants, groups, legal entities, tax registrations and branches, and how they relate."
sidebar:
  order: 1
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

An Indian business has three structures that rarely line up: the **legal** structure (who owns the books), the **tax** structure (who files which return) and the **operating** structure (where work happens). Most accounting products force them into one "company" record with a few extra fields. This platform models each one separately and links them with dated relationships.

## The model

~~~mermaid
flowchart TD
  T[Tenant<br/>customer account] --> G[Group<br/>optional, for consolidation]
  G --> E1[Legal entity<br/>holds a PAN and a set of books]
  G --> E2[Legal entity]
  E1 --> R1[Tax registration<br/>GSTIN Karnataka]
  E1 --> R2[Tax registration<br/>GSTIN Maharashtra]
  E1 --> R3[Tax registration<br/>TAN]
  E1 --> B1[Branch<br/>Bengaluru store]
  E1 --> B2[Branch<br/>Mysuru store]
  E1 --> B3[Branch<br/>Pune warehouse]
  B1 -. covered by .-> R1
  B2 -. covered by .-> R1
  B3 -. covered by .-> R2
  B1 -. covered by .-> R3
  B2 -. covered by .-> R3
  B3 -. covered by .-> R3
~~~

| Level | What it is | Examples | Owns | Must its books balance? |
|---|---|---|---|---|
| Tenant | One customer account. The isolation, identity and billing boundary | A family business, a CA practice, a startup | Users, roles, agents, groups, subscriptions | Not applicable |
| Group | A set of legal entities reported together | A holding company and subsidiaries; a promoter's three firms | Ownership percentages, consolidation rules, shared masters | Before and after each balanced adjustment [review S1-94] |
| Legal entity | A person in law that keeps books | Private limited company, LLP, partnership firm, proprietor, HUF, trust | PAN, fiscal year, functional currency, chart of accounts, ledgers | Always |
| Tax registration | A number issued by an authority under which returns are filed or dues paid | GSTIN, TAN, PF establishment code, ESI code, professional tax number | Tax ledgers, return periods, filing status, credentials | Tax accounts are tracked per registration |
| Branch | A place or unit where business happens | Store, hotel property, factory, depot, clinic, office | Address, cash and bank accounts, staff, number series | Optional, per entity (see below) |

Departments, cost centres, projects, brands and regions are **not** levels in this tree. They are [dimensions](/core/dimensions-and-books/) that tag ledger lines, because they cut across branches and entities.

[review S1-94] Every entity belongs directly to one tenant. Group membership is optional and effective-dated. Use tenant and owner IDs on all foreign keys. Keep a versioned local time zone per establishment for business-day cutoffs and UTC for evidence. A reporting hierarchy never grants access by itself. Resolve DAG or alternate paths into distinct entity and branch IDs before summing.

## Tax registrations are first-class

A registration is a typed record, not a column on the company. New laws bring new registration types; a typed list absorbs them without changing the entity table.

| Registration type | Issued per | Carries | Used by |
|---|---|---|---|
| GSTIN | Legal entity per state (sometimes more than one per state) | State code, registration kind (regular, composition, SEZ, ISD, casual), return frequency, e-invoice and e-way bill applicability | GST pack |
| TAN | Legal entity, optionally per branch or division | Deductor category | TDS and TCS pack |
| PF establishment code | Legal entity, with sub-codes | Wage ceiling option, exempted trust flag | Payroll pack |
| ESI code | Legal entity, with sub-codes per location | | Payroll pack |
| Professional tax (employer and employee) | Legal entity by workplace and assessing authority | State, frequency `03-248` `03-278` | Payroll pack |
| Labour welfare fund | Legal entity per state | State, frequency | Payroll pack |
| Shops and establishment | Branch link as configured | Renewal date where applicable (Kolkata example `12-024`) | Compliance calendar |
| Udyam | Legal entity | Class (micro, small, medium) | Supplier party's dated status for the buyer's payables, benefits on the seller side [review S1-95] |
| IEC | Legal entity record | Exemption status | Import and export documents where required (`12-001`) |
| Sector licences (FSSAI, drug licence, trade licence) | Configurable premises links (food licensing example `12-034`) | Number, expiry if any | Optional printing and reminders (`08-106` for food licensing) |

Each registration has its own lifecycle (applied, active, suspended, cancelled), its own **effective dates**, and its own vault entry for portal credentials or API tokens.

## Branch coverage

A branch is **covered by** registrations through dated links:

- [review S1-95] Distinguish no registration, pending and registered. A branch is covered by at most one GSTIN of each kind at any time. The kinds are the regular registration for its supplies, an input service distributor registration and a tax deductor registration, so one office may hold a regular and a distributor registration together. Two branches in the same state normally share one GSTIN; a qualifying place of business may register separately in that state (`05-066`, `05-119`). A second GSTIN of the same kind for the same branch and dates stays refused, because each tax line needs one registration to be worked out [decision SWEEP-CMP-30].
- A branch may be covered by separate links by deductor, establishment and employer or employee purpose and any number of licences. [review S1-95]
- Links carry `valid_from` and `valid_to`. When a company takes a new GSTIN for a new state on 1 July, branches there switch on that date and earlier documents keep the old treatment.

The posting engine reads the coverage link on the **document date** to decide which registration a tax line belongs to. By default no user picks a GSTIN on a voucher. Where the real document carries another of the entity's registrations, the user may choose it: a check at level warn that the entity may raise. [decision SWEEP-CMP-31] Every override of a check is recorded and shown on the exception list.

[review S1-95] Use inclusive coverage dates. Test overlapping defaults and gaps under a scoped version lock. Warn on ambiguity, offer the eligible choices and route unresolved tax postings through holding with original evidence. Pin the registration version, branch, tax point and selection reason. Never infer portal status from an application. Keep only credential references in the model.

## Balancing levels

Every journal balances for its legal entity. Whether it must also balance for each branch is a per-entity setting.

| Setting `branch_balancing` | Meaning | Suits | Effect on posting |
|---|---|---|---|
| `none` | Branch is a tag on lines. Branch P&L is available; a branch balance sheet is not | Small firms, dependent branches, service companies | No extra lines |
| `full` | Each branch keeps self-balancing books | Independent branches, hotel properties, factories, franchise outlets run as profit centres with their own bank and cash | Engine adds inter-branch due-to and due-from lines only for residual branch imbalances [review S1-96] |

The setting is effective-dated, so a firm can start with `none` and move to `full` from a new fiscal year.

[review S1-96] At activation capture a cut and show opening debit less credit per branch, including an unallocated branch for missing tags. Offset prior differences by reciprocal opening dues in a transition journal under the prior policy, preserving entity totals. Recheck on late postings affecting that cut. Show unreconciled openings until cleared.

## Networks: links across tenants

Some relationships cross the tenant boundary. They are modelled as **network links** with explicit, revocable data-sharing terms.

| Link | Between | What is shared | Why it matters |
|---|---|---|---|
| Practice access | A CA or bookkeeping practice tenant and its client tenants | Role-scoped access to the client's books, a task list, document requests | One accountant serves many clients; they need one login and a cross-client worklist |
| Franchise | Franchisor tenant and franchisee tenants | Agreed sales figures, royalty base, selected reports | Royalty and marketing-fund invoices are computed from the franchisee's posted sales |
| Trading partner | Any two tenants that trade | The invoice itself | A posted sales invoice in one tenant arrives as a draft purchase bill in the other, already matched |
| Auditor | Tenant and an audit firm | Read-only books for a period, sampling requests, confirmations | Year-end audit without exports |

## Alternate hierarchies

Reports need groupings that differ from the legal tree: by region, brand, ownership model (company-owned or franchised), or manager. A **hierarchy** is a named, dated tree over entities and branches. Any report can be run over any hierarchy.

## Lifecycle events

| Event | What the system must do |
|---|---|
| Open a branch | Create the branch, link coverage, create number series and cash account from the template, set access scopes |
| New state registration | Add GSTIN, re-link branches from a date, create tax accounts for the registration, start return periods |
| Close a branch | A new document dated after the close date is a check at level ask for a reason, which the entity may raise; reversals, settlements and corrections always post. Transfer or settle balances, keep history readable [decision SWEEP-CMP-32] |
| Branch becomes its own company | Use the agreed transfer schedule to prepare opening balances. Link transferred open shares to their origin [review S1-97] |
| Change of constitution (proprietorship to company, firm to LLP) | If the PAN changes, create a new legal entity (`12-002`); slump-sale or succession entries; open receivables and payables carried with lineage; old entity retained. A new posting in it is a check at level ask for a reason; corrections always post [decision SWEEP-CMP-32] |
| Company-owned outlet sold to a franchisee, or bought back | Create a new receiving branch and exchange consented transfer evidence through a network link; assets and stock transferred by documents on both sides [review S1-97] |
| Entity joins or leaves a group | Ownership percentage dated; consolidation includes it only for the period held |

[review S1-97] Snapshot source scope, cut, unresolved allocations and agreed consideration. Pair authorised local transfer entries to the successor's opening records by transfer ID. Reconcile stock, bank, assets, liabilities, tax status and outstanding shares separately. Keep unaccepted transfers in transit and expose one collection owner per transferred share. Route late returns to the historical issuer. Do not copy credentials or grants.

## Worked shapes

| Business | Tenant | Entities | Registrations | Branches | Notes |
|---|---|---|---|---|---|
| One shop, one owner | 1 | 1 proprietorship | 1 GSTIN (or none) | 1 | Everything defaulted from the template |
| Trader selling from three states | 1 | 1 company | 3 GSTINs, 1 TAN | 3 depots | Stock transfers between states are taxable documents |
| Hotel group | 1 | Owning company per property plus an operating company | GSTIN per state per entity | One per property, `full` balancing | Management fee between entities; department reporting through dimensions |
| Pharmacy chain with franchisees | 1 plus one per franchisee | Chain company; each franchisee its own entity | Each its own | Company stores as branches | Franchise network link carries royalty base |
| Startup with holding structure | 1 | Indian operating company, foreign parent, sometimes an LLP | GSTIN, TAN | Often 1 | Group consolidation, multi-currency, inter-company loans |
| CA practice | 1 practice tenant | Its own firm | Its own | | Practice-access links to every client tenant |

## Detailed rules

### Fiscal years

The finance administrator creates and changes fiscal years and the settings below; each change is dated and audited.

- Each legal entity has its own fiscal years. Both end dates belong to the year. Years of one entity must not overlap, closed or disabled years included. This stays because a date in two years would be counted in both [decision SWEEP-CMP-33]. Each year is expected to start the day after the previous one ends; a gap is a check at level warn [decision SWEEP-CMP-34]. The entity may raise the checks on this page. [gap GL-C-014]
- A date therefore belongs to at most one year. A posting whose date is in no year of the entity is kept as a draft awaiting the year, with an exception naming the date and entity, and posts by itself when the year exists [decision SWEEP-CMP-35]. A date in a closed or disabled year is never refused: an actor with the right to post there posts on the date, and for anyone else it posts in the first open period, linked to the intended date, with a note [decision SWEEP-CMP-8]. [gap GL-C-014]
- A year belongs to exactly one entity. There is no shared year beside an entity's own that could make a date ambiguous. [gap GL-C-016]
- A regular year ends one year after its start, less one day. A regular year of another length is a check at level warn that suggests marking it short [decision SWEEP-CMP-34]. A year marked as short (a first year or a change of year end) skips only this length test. An end before the start is always refused, because it is not valid input [decision SWEEP-CMP-36]. [gap GL-A-029]
- A daily job creates the next year when the latest year, if not short, ends within the lead time (configurable default 30 days) or has already ended. It starts the next day and runs one year less a day. It repeats until the lead time is covered and never creates a duplicate. [gap GL-A-029]
- A failure to create a year raises a task and is never skipped silently. The year after a short year is created by a person, and the job raises a task when it is due. [gap GL-A-029]

[review S1-98] Serialize date-range changes by entity calendar revision and check overlap in the transaction. Preserve prior calendar assignments for posted lines. Wake waiting documents by stable source ID, rechecking approvals, locks and rates. Duplicate job delivery returns the existing result.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| ORG-01 | Model tenant, group, legal entity, tax registration and branch as separate records with dated links | P0 |
| ORG-02 | Support any number of registrations of any type per entity; adding a new registration type needs no schema change | P0 |
| ORG-03 | Resolve the registration for a tax line from branch coverage on the document date by default; a user may choose another registration with a warning [decision SWEEP-CMP-31] | P0 |
| ORG-04 | Per-entity, effective-dated `branch_balancing` with automatic inter-branch lines | P0 |
| ORG-05 | Named alternate hierarchies usable by every report and by access scopes | P1 |
| ORG-06 | Practice-access network link with cross-client worklist | P0 |
| ORG-07 | Trading-partner link that turns a posted invoice into the counterparty's draft bill | P1 |
| ORG-08 | Franchise link with royalty-base sharing | P1 |
| ORG-09 | Guided cut-over for branch-to-company, change of constitution, and branch transfer between tenants | P1 |
| ORG-10 | Every organisational change is dated, audited and reversible until documents depend on it. After that it is changed by a new dated change, because posted history is corrected by a new entry [decision SWEEP-CMP-37] | P0 |
