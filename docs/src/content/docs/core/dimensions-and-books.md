---
title: "Dimensions and books"
description: "Analysis dimensions on every ledger line, and layers that let one ledger serve statutory, tax and management views."
sidebar:
  order: 6
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

## Dimensions

A dimension is a named list of values that can tag a ledger line. Dimensions answer "for what?" where the account answers "what?".

| Built-in dimension | Typical values | Notes |
|---|---|---|
| Branch | Stores, properties, plants, offices | Also an organisational unit; see [Organisation model](/core/organisation-model/) |
| Department or cost centre | Rooms, food and beverage, sales, administration | Hierarchical |
| Project or job | Client engagements, construction sites, product lines | Has start and end dates and budget |
| Party | Customers, suppliers, employees | Mandatory on party control accounts, except salary payable where the entity keeps it as a total [decision PAY-1]. A manual journal line on a party control account other than receivable or payable, such as an employee account, may omit it; it is then an unallocated item until assigned [decision CORE-10] |
| Tax registration | GSTINs, TANs | Mandatory on tax accounts |

Tenants add **custom dimensions**: brand, channel (walk-in, aggregator, online), vehicle, doctor, fund, grant, funding round. A custom dimension has a name, a value list or hierarchy, validity dates per value, and rules for when it is required.

### Rules for dimensions

| Rule type | Example |
|---|---|
| Required-by-account | Every expense account requires a department |
| Allowed combinations | Department "kitchen" is valid only for restaurant branches |
| Defaulting | Lines from user Priya default to department "sales"; lines for supplier X default to project Y |
| Derivation | Region is derived from branch; no entry needed |
| Split | One line may be split across values by percentage or amount (for example, rent 60% store, 40% warehouse) |
| Closing | Warn on later costs and show their margin impact [review S1-27] |

These are decision tables in the rules engine, so they are effective-dated and explainable like every other rule.

A dimension value on a line must be a leaf value available to the posting entity. For a group warn and offer a leaf or an unallocated share. Enforce entity access. A reversal repeats the original values and is not tested again. [gap GL-A-002] [review S1-27]

Required-by-account has two separate switches per dimension and entity: mandatory on profit and loss accounts, and mandatory on balance sheet accounts. [gap GL-A-052]

An account may also carry an allow list or a deny list of values for a dimension. A blank mandatory dimension is not refused: the line takes the entity's default value for it, or is left blank where there is none, and an exception is raised [decision SWEEP-R3-8]. A value outside the allow list, or in the deny list, is a check at level warn; the override is recorded and shown on the exception list [decision SWEEP-R3-8]. For a blank mandatory cost centre this means that the line takes the entity's default cost centre and an exception (an item on a list that someone must look at and clear) is raised [decision CORE-15]. If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15]. The outcomes are in [dimension checks](/core/ledger-kernel/#dimension-checks-k8) [decision SWEEP-R3-8]. [gap GL-A-008]

### Cost allocation

Shared costs are spread by **allocation rules**: source (accounts and dimensions), basis (fixed percentages, revenue, headcount, floor area, a statistical account), targets, and frequency. A run produces a journal in the management layer or the statutory layer as chosen, and can be reversed and rerun.

### Why dimensions instead of more accounts

A chart of accounts that encodes branch and department in the account code multiplies with every new store. With dimensions the chart stays small and stable, reports pivot freely, and a new branch needs no new accounts except those that are truly separate (its cash and bank).

## Layers: one ledger, several views

Businesses keep more than one version of the truth for legitimate reasons: company law and tax law compute depreciation differently; owners want management adjustments that auditors do not; groups need eliminations. Each journal therefore belongs to a **layer**.

| Layer | Holds | Example entries |
|---|---|---|
| Statutory | The books of account | All ordinary transactions |
| Tax | Differences required by income-tax law | Tax depreciation versus book depreciation, disallowances |
| Management | Owner or investor view adjustments | Notional rent, owner salary normalisation, accruals not yet booked statutorily |
| Elimination | Group-level removal of internal balances | Inter-company sales and payables |

A report chooses layers:

| Report | Layers |
|---|---|
| Statutory financial statements | Statutory |
| Bank reconciliation (ledger balance, in the bank account's currency) | Statutory only; never tax, management, elimination, provisional or scenario entries [gap GL-C-060] |
| Computation of taxable income | Statutory + Tax |
| Management accounts | Statutory + Management |
| Consolidated statements | Statutory of each entity + Elimination |

Layers avoid duplicate ledgers and keep every adjustment visible as its own journal with its own author and reason.

## Basis of accounting

The ledger is accrual. A **cash-basis view** is derived for entities that report or pay tax on cash basis: revenue and expense are recognised in the view when their open items are settled. No second set of entries is kept.

[review S1-29] Classify direct cash, advances, deemed receipts such as withholding, discounts, set-offs, write-offs and reversals separately by dated basis policy. Allocate partial receipts to original components once. Show a bridge from accrual to cash, with unmatched bank receipts separate. Applying a previously counted advance creates no fresh receipt.

## Currencies

| Amount on a line | Purpose |
|---|---|
| Transaction currency | What the document says |
| Functional currency | The entity's books |
| Group reporting currency | Computed at consolidation from functional amounts and translation rates |

Rates come from a rate table with types (bank, customs-notified, month-end, custom) and dates. Realised differences post when an open item settles; unrealised differences post at period end by a revaluation run. Whether that run's journal reverses on the first day of the next period is an entity setting: when on, a linked reversal journal is dated the first day of the next period; when off, the next run measures from the revalued amount. The setting is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and the change is dated and audited [decision CORE-7]. [gap GL-B-016]

A rate must be greater than zero. It is exactly 1 when the transaction currency is the functional currency; in any other case a zero or negative rate is refused. It stays refused because no amount can be worked out from it. [gap GL-C-030] [decision SWEEP-R3-7] A missing rate never stops a posting: see [finding an exchange rate](#finding-an-exchange-rate). The one wait is an unattended posting for a pair with no usable quote on or before the required date. [decision CORE-1] [review S1-130]

## Detailed rules

### Splits and allocation shares

A standing percentage split of a dimension value is effective-dated and uses these checks at warn by default. [gap GL-A-053] [review S1-28]

- Every share is above zero and the shares total exactly 100, with no tolerance. An amount split must total exactly the line amount.
- [review S1-28] Backdated changes preview a linked reallocation for prior postings. Existing lines retain their version.
- [review S1-28] Default to one level. Allow explicit ordered chains. Hold cyclic or unavailable shares as unallocated with an exception.
- Source and targets are enabled leaf values of the same entity.
- A posting uses the split with the latest effective date on or before its posting date; between equal dates, the one created last.
- A round-off line is not split: it goes wholly to the first target.

Both splits on a line and percentage allocation runs must use **cumulative rounding**. Take the targets in their listed order; for each, round (source amount × cumulative percentage ÷ 100) to currency precision and subtract the previous rounded cumulative figure, which starts at zero. Do this separately for debit and credit and for each currency on the line. The shares then add up to the source exactly. A reversal mirrors the original shares and does not split again. [gap GL-C-022]

[review S1-28] For incomplete shares offer the residual as unallocated. For excess show proportional normalisation or an explicit revised split. Preserve the source exactly across combined dimensions. Track consumed source shares by line and allocation purpose under lock. A grant expense cannot be claimed twice. Default to management allocation, debit targets and credit source in one layer. Pin the period, input cut and driver values. Exclude the run's outputs from its basis and retain zero-driver costs at source with an exception. Show quoted, committed, actual and estimated remaining job cost separately with drill-down to late bills and site cash.

### Finding an exchange rate

For a pair of different currencies on a date, the first source with a usable rate within age wins. Try a stale fallback only after exhausting current paths: [gap GD-A-030] [review S1-130]

| Order | Source | Rule |
|---|---|---|
| 1 | Rate table, same direction | Latest rate dated on or before the date. On the same date, a rate kept only for the required side (buying or selling) is preferred |
| 2 | Rate table, reverse direction | Same search with the side swapped; use 1 ÷ rate |
| 3 | Pegged currencies, if enabled | Both pegged: target N ÷ source N, times the rate between their base currencies on the date (1 if the base is the same). One pegged directly to the other: 1 ÷ N or N, as in [currency pegs](#currency-pegs). [gap GP-C-031] |

An external provider, if enabled, is not a step in this order. It only loads the rate table, and posting never calls it, so posting gives the same journal every time. [decision CORE-1] When it loads rates, a successful rate is cached for six hours by tenant, provider, table version, rate type, side, date and ordered pair, the request times out after a configurable 10 seconds, and peg ratios apply as in [currency pegs](#currency-pegs). [gap GP-C-033] [review S1-30]

- Purchases use the buying side and sales the selling side; a journal takes either.
- A table rate is within the age limit only if it is dated later than the transaction date less the entity's maximum age in days (configurable default 7; it may be unlimited). [gap GL-A-084] The maximum rate age is a check at level warn; an entity may raise or lower it. A rate past the limit is not taken as current: the rules below for a missing rate apply. Using it is recorded as an override (who, when, what the check said, the reason) and shown on the exception list. [decision CORE-1]
- Only an internal user or a system job may trigger a provider request. A rate that is not a finite number above zero is rejected.
- A missing rate never stops a posting. If nothing within the age limit answers, a person posting is asked for a rate for that pair and date, and the rate they give is accepted and stored. [decision CORE-1]
- An unattended posting (API, agent or batch) does not wait: it uses the latest earlier rate, found in the same order with the age limit set aside, marks the journal "rate provisional" and raises an exception (an item on a list that someone must look at and clear). [decision CORE-1]
- [review S1-30] If no usable positive rate exists on or before the required date, even if later quotes exist, an unattended posting has no earlier rate to use. The document is accepted and kept in the state "[awaiting rate](/core/documents/#lifecycle)", an exception is raised, and [review S1-130] it resumes automatically after rate entry under the document revalidation rules. [decision CORE-1]
- The system must never substitute zero or 1. [gap GD-B-019]
- A user may override the rate on a draft. The journal records the rate, where it came from (table entry, naming the provider where it loaded the entry, peg or manual) [decision CORE-1] and when it was obtained; an override also records the looked-up rate and who changed it. [gap GL-C-053]
- A group-currency translation run with no rate for a period is not refused. It uses the latest earlier rate, marks the result provisional and raises an exception. [decision CORE-1] Where an entity's currency has no current or earlier rate, the run completes for the other entities. That entity is left out and marked "awaiting rate", and an exception is raised. [decision CORE-1] [review S1-130]
- A foreign-currency document with a rate of exactly 1 is a check at level warn, unless the rate table or a peg gives 1 for that pair and date. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [gap GD-C-014] [decision SWEEP-R3-7]

The provider, pegs and maximum age are settings changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration); changes are dated and audited. [decision CORE-7]

### Currency pegs

- A peg states that N units of the pegged currency equal one unit of its base currency. [gap GP-C-031] From the pegged currency to its base the rate is 1 ÷ N, and from the base to the pegged currency it is N. Tests must cover both directions for every peg path. [gap GP-C-031]

[review S1-30] Resolve a single pegged leg through its base too, with N equal to one on the other leg. Warn on ambiguous or cyclic paths, retain them for repair and use the missing-rate path where no unique finite conversion exists.
- Each peg is an effective-dated record with a positive decimal N. A currency has at most one active peg on any date. [gap GP-C-032] Keep the path unresolved for a peg of a currency to itself, for a chain (a base that is itself pegged on those dates) and for a ratio that is zero, negative or not a number. [gap GP-C-032] The peg is read for the transaction date, and the journal keeps the rate used. [gap GP-C-032] [review S1-30]
- When loading a provider rate, ask for the pair with each pegged currency replaced by its base. [decision CORE-1] Then multiply by the target's N and divide by the source's N, taking N as 1 for a currency that is not pegged. [gap GP-C-033] The provider rate and the final rate must each be a finite number above zero. A peg path with no rate between the base currencies gives no answer, and the rules for a missing rate apply. [gap GP-C-033] [decision CORE-1]
- Pegs ship as dated reference data in a pack, which a holder of the same permission may edit [decision CORE-7]. [gap GP-C-034]

### Bank statement lines in foreign currency

[review S1-31] Warn on another currency and retain original and bank-book amounts. A journal created from a foreign line converts at the posting-date rate, which must be above zero, and rounds to currency precision before posting; retain a rounded-zero flow in reconciliation with a rounding exception. Where the other account is in a second foreign currency, its amount is the functional amount divided by its rate and rounded, keeping the positive source rate even when the rounded amount is zero. Any rounding difference is an explicit line. [gap GL-C-057]

### One currency per party

The first posted receivable or payable line of a party in an entity fixes the party's usual ledger currency. A later line or invoice in another currency is allowed. It is a check at level warn by default, naming the party and the usual currency. The entity setting "several currencies per party" sets the level of this check: warn (default), stop to keep each party to one currency, or off to take a second currency without a warning [decision SWEEP-R3-6]. A party may then be posted in more than one currency. Balances, open items, statements and revaluation are kept per party and currency, and never netted across currencies. [decision CORE-2] Reversals follow their original. The override is recorded (who, when, what the check said, the reason) and shown on the exception list [decision SWEEP-R3-6]. The setting is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) and is dated and audited [decision CORE-7]. [gap GL-A-004]

### Period-end revaluation

**What is revalued.** Default to outstanding foreign monetary assets and liabilities, including foreign items on functional controls. Classify refundable deposits separately from advances for goods or services. Exclude historical-cost nonmonetary assets and equity. Group by account, branch, party, open item and exposure currency [decision CORE-2], from statutory-layer lines up to and including the run date. For a nonzero foreign balance, the carrying rate is the functional balance ÷ the foreign balance, and the gain or loss is (foreign balance × rate on the run date, rounded) less (functional balance, rounded). Rows with no gain or loss are left out; with none left, no journal is made. [gap GL-A-080] [review S1-32]

- A rounding allowance from 0 up to but below 1 (default 0) flags small balances for review without erasing them. [review S1-32]
- [review S1-32] With foreign units outstanding and zero carrying value, measure from zero. With no units, reconcile the functional residue to settlement evidence before clearing a realised difference. Never discard units or divide by zero. Use debit-positive signs. A positive change debits the control and credits unrealised gain, a negative change reverses sides. Post zero change in foreign units. On settlement release the related outstanding revaluation once or realise against adjusted carrying value. Prevent a later automatic reversal from releasing it twice.
- Each line keeps its party. Apart from that realised clearance, it is offset against the unrealised exchange difference account. If that account, or the realised one, is not set or is not in the functional currency, the line posts to the unassigned postings account and an exception is raised; the run is not refused. [decision CORE-15] [decision SWEEP-R3-10]
- The posting engine must have a revaluation event for a gain as well as for a loss.

**Running it.** An entity may run revaluation by hand or on a daily or monthly schedule (schedule off by default). A scheduled run uses the day it runs. Its journals stay drafts for approval unless automatic posting is on (off by default). There is one live run per entity and date: a repeat returns the existing one, and a redo follows [revaluation runs](/workflows/journals-and-adjustments/#revaluation-runs). A failure is reported as a task and leaves no half-posted journal. These settings are changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and changes are dated and audited [decision CORE-7]. [gap GL-A-081]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| DIM-01 | Built-in and custom dimensions on every ledger line | P0 |
| DIM-02 | Required, allowed-combination, default, derivation and split rules as decision tables | P0 |
| DIM-03 | Allocation rules with reversible runs | P1 |
| DIM-04 | Layers for statutory, tax, management and elimination entries; reports select layers | P0 |
| DIM-05 | Derived cash-basis view | P1 |
| DIM-06 | Transaction, functional and group currency amounts; rate types; revaluation run | P1 |
