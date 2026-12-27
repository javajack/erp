---
title: "Documents and their lifecycle"
description: "One lifecycle for every voucher, invoice and bill: states, approvals, freeze levels, amendments and lineage."
sidebar:
  order: 5
---

Users and agents work with **documents**: invoices, bills, receipts, payments, journals, claims. A document is the editable, reviewable object; the journal is its permanent effect. Every document type shares one lifecycle so that approvals, audit, numbering and agent behaviour are built once.

## Lifecycle

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Proposed: created by an agent or import
  Proposed --> Draft: accepted for editing
  Proposed --> Rejected
  Draft --> Submitted: asks for approval
  Submitted --> Draft: sent back
  Submitted --> Approved
  Draft --> Posted: no approval needed
  state "Awaiting rate" as AwaitingRate
  Draft --> AwaitingRate: unattended, pair never had a rate
  Approved --> AwaitingRate: unattended, pair never had a rate
  AwaitingRate --> Posted: rate entered
  Approved --> Posted: number allocated, journal written
  Posted --> Cancelled: reversal journal, if still allowed (reason if registered or reported)
  Posted --> Amended: replaced by a new version
  Posted --> Adjusted: credit or debit note raised against it
  Cancelled --> [*]
  Rejected --> [*]
~~~

| State | Has a legal number? | Has a journal? | Who can change it |
|---|---|---|---|
| Draft | No | No | Author and editors |
| Proposed | No | No | Nobody edits in place; a reviewer accepts, edits a copy or rejects |
| Submitted | No | Optional provisional journal | Approvers only |
| Approved | No | Optional provisional journal | Nobody; it posts on the scheduled date or immediately |
| Posted | Yes | Yes | Nobody. Only cancel, amend or adjust |
| Cancelled | Yes, kept | Reversed | Nobody |

An unattended posting (API, agent or batch) for a currency pair that has never had a rate is accepted and kept in the state **awaiting rate**. It has no journal yet. An exception (an item on a list that someone must look at and clear) is raised, and the document posts by itself as soon as a rate is entered. Zero or 1 is never assumed. [decision CORE-1]

Where an entity chooses the per-shift summary at the counter, the shift summary is the posting document and its bills are its lines. Each bill is kept, and its journal is the summary's journal, written at shift close. One journal per posting document still holds. [decision POS-1]

A document's journals must be reversed only by cancelling, amending or correcting that document. A request to reverse a single ledger line, or a journal apart from its source document, is refused. [gap GL-C-010]

A large journal may be [posted or cancelled in the background](/workflows/journals-and-adjustments/#posting-in-the-background). It then shows **posting pending** or **cancellation pending** and is not treated as posted or cancelled until the journal is written; settlement, reversal, cancellation and other dependent actions are refused until then. [gap GD-A-008]

**Proposed** exists for work that did not come from a person typing: an agent's bill capture, a bank-feed match, an import, a recurring template. It carries the evidence, a confidence value and the reason, and waits for policy to auto-accept it or for a person to review it. See [Agent model](/ai/agent-model/).

## Statutory sub-states

Country packs add sub-states to specific document types without changing the lifecycle.

| Document | Sub-state family | Values |
|---|---|---|
| Sales invoice, credit note, debit note | E-invoice | not applicable, pending, generated, failed, cancelled |
| Any goods movement document | E-way bill | not required, pending, generated, extended, cancelled, expired |
| Sales documents | Return reporting | unreported, reported in period, amended in period |
| Purchase bill | Supplier compliance | not in supplier return, matched, mismatched, accepted, rejected, pending |
| Payment to supplier | Withholding | computed, deposited, reported in quarter, certificate issued |

## Freeze levels

What may be done to a posted document depends on how far it has travelled.

| Level | Reached when | Edit in place | Cancel | Correct by |
|---|---|---|---|---|
| 0 Open | Posted, period open, nothing reported | No | Yes | Cancel and re-create, or amend |
| 1 Registered | A statutory identifier is issued (for example an invoice reference number) and its cancellation window has passed | No | Yes, in the books, at level ask for a reason [decision SWEEP-R3-1] | Credit or debit note, or cancel in the books [decision SWEEP-R3-1] |
| 2 Reported | Included in a filed return | No | Yes, in the books, at level ask for a reason [decision SWEEP-R3-1] | Credit or debit note in a later period; amendment tables of the return; or cancel in the books [decision SWEEP-R3-1] |
| 3 Period-locked | Accounting period closed | No | Yes. A locked date never refuses it: an actor with the right to post there posts on that date, anyone else in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | Adjustment in the current period, cancel, or reopen with approval [decision SWEEP-R1-2] |
| 4 Audited | Year signed off | No | Yes. A locked date never refuses it: an actor with the right to post there posts on that date, anyone else in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | Prior-period item in the current year, or cancel [decision SWEEP-R1-2] |

Cancelling a registered or reported document in the books is allowed. It is a check at level ask for a reason by default. Before the user goes on, the system shows the consequence: the books will differ from what was reported. The difference is listed for the next return or an amended one. The outside registration itself (for example the invoice reference number) changes only if the government system accepts the change. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. Where the period is also locked or the year signed off, the rules of levels 3 and 4 still apply. [decision SWEEP-R3-1]

The platform computes the level and offers the corrections for it, showing the consequence of each. An agent asking to "fix invoice 42" receives the options for that invoice's level. [decision SWEEP-R3-1]

## Amendment and lineage

Documents link to what they came from and what was made from them:

~~~mermaid
flowchart LR
  Q[Quotation] --> O[Sales order] --> I[Invoice v1]
  I --> I2[Invoice v2<br/>amended]
  I2 --> CN[Credit note]
  I2 --> R1[Receipt 1]
  I2 --> R2[Receipt 2]
  A[Advance receipt] --> I2
~~~

- Versions of one document share an identity. Earlier versions stay readable with their journals and reversals.
- An amendment that keeps the party keeps its payments allocated up to the new amount. Any excess becomes an unallocated advance (money held for the party and not yet set against a document). [decision CORE-3] Exchange difference journals are reversed only for payments that are released; for payments that stay allocated they stay. [decision CORE-3]
- Each document line keeps a stable identifier across versions. Versions are compared by that identifier, never by row position. [gap GD-C-026]
- Links are typed: created-from, amends, adjusts, settles, reverses, mirrors (the counterparty's copy), evidence (attached source such as a scanned bill or bank line).
- Any figure in any report can be followed down to documents and across their links.

## Numbering

| Rule | Detail |
|---|---|
| Series scope | Per entity, registration, branch, document type and fiscal year, as configured |
| Pattern | Prefix, branch code, year, running number, suffix; pack validates legal limits such as maximum length and allowed characters |
| Allocation | At posting, never at draft, so drafts and rejected documents leave no gaps |
| Gaps | Legal documents (tax invoices and the like) keep the series the pack requires: no gaps, and cancelled numbers are retained and reported. Orders and other internal documents use an ordinary series that may have gaps; an entity may choose gapless [decision TRD-6] |
| Manual numbers | Allowed for purchase bills (the supplier's number) and for migrated history |
| Offline or external issue | A block of numbers can be reserved for a POS or offline device and reconciled on sync |

## Approvals

Approval is a rule, not a hard-coded flow:

~~~yaml
table: approval.purchase_bill
inputs: [entity, branch, amount, expense_category, party_is_new, created_by_agent]
rows:
  - when: { amount: "<= 10000", created_by_agent: false }   # small bills by staff
    then: { approvers: [] }
  - when: { amount: "<= 10000", created_by_agent: true }
    then: { approvers: [branch_accountant] }
  - when: { amount: "<= 200000" }
    then: { approvers: [branch_manager] }
  - when: { party_is_new: true }
    then: { approvers: [finance_head], reason: "new supplier" }
  - otherwise: { approvers: [branch_manager, finance_head] }
~~~

Features: sequential and parallel steps, delegation during leave, escalation after a time limit, approve from chat or mobile, and a maker-checker rule that the approver cannot be the maker, whether the maker is a person or an agent.

Approval tables must also be able to test **discount against list price**, per line and per document, for sales and purchases: [gap GD-A-011]

| Measure | Calculation |
|---|---|
| Line discount % | The larger of the stated discount % and 100 × (1 − rate ÷ list rate), rounded to the precision of the discount field; the second figure only where the list rate is not zero |
| Document discount % | 100 − 100 × (sum of quantity × rate, less any document-level discount) ÷ (sum of quantity × list rate, using the rate where a line has no list rate); zero if the divisor is zero |

A threshold applies when the measured value is equal to or above it, and the highest such threshold selects the approvers. Rows naming a user take precedence over rows naming a role, and those over general rows; a row for the entity takes precedence over one for all entities; a row for the particular customer, item or item group takes precedence over a blank one. Line-level item and item-group rows are tested at every level of this order, so a more specific header rule does not switch them off.

## Attachments and evidence

Every document can hold files, emails, images and extracted data. Evidence is immutable once the document is posted. Extraction results (fields read from a bill image, with positions and confidence) are stored beside the file so a reviewer sees what was read from where.

## Recurring and scheduled documents

Templates create drafts or proposals on a schedule: rent invoices, subscriptions, monthly accruals, standing journals, loan instalments. Each run is an ordinary document with a link to its template. A generated document posts without review only where the policy of its agreement or template allows it, and then passes every normal validation. [gap GP-B-007]

## Detailed rules

### Settlement status of invoices

Every posted invoice and bill must have one derived **settlement status**, kept apart from the document state and never entered by a person. It is the first line that applies: [gap GD-A-001]

| Order | Status | Applies when |
|---|---|---|
| 1 | Internal transfer | The counterparty is an internal party representing the billing entity itself |
| 2 | Unassigned | The receivable or payable line landed on the unassigned postings account (where a line goes when its account cannot be resolved) and has not been reassigned. The document has no open item, and is never shown as "Paid" [decision CORE-15] |
| 3 | Overdue | Outstanding is above zero and past due (below) |
| 4 | Partly paid | Outstanding is above zero and below the invoice total |
| 5 | Unpaid | Outstanding is above zero |
| 6 | Credit note issued (sales) or debit note issued (purchases) | The document is not itself a return and a posted return is linked to it |
| 7 | Return | The document is a return |
| 8 | Paid | Outstanding is zero or below |

- Outstanding is rounded to currency precision before the tests. The invoice total is the rounded total, or the grand total where total rounding is off, in the currency of the party balance.
- A document is past due when any [instalment](/core/open-items/#instalments-and-overdue) due before today still has a balance, even if its final due date is later; without a payment schedule it has one instalment, on its due date. A point-of-sale sale is also past due when its due date is before today.
- A sales invoice that is unpaid, partly paid or overdue and has been discounted with a lender whose discounting is disbursed (not yet settled) must also show "and discounted".
- The status must be recomputed on posting, on every settlement and un-allocation, when a note against the document is posted or cancelled, when its discounting changes, when an unassigned line is reassigned [decision CORE-15], and by a daily job for documents that have become overdue. It is a view over posted data and changes no journal. [gap GL-B-012]

### Cancelling a posted document

Cancelling must undo everything that depends on the document, in one transaction. All refusals are checked first; if any later step fails, nothing changes and the message names the record to deal with first. In order: [gap GD-A-004]

1. Release every settlement against the document (a true cancellation; a [coding correction](#correcting-the-coding-of-a-posted-document) releases none, and an amendment that keeps the party releases only what exceeds the new amount [decision CORE-3]): each counterpart item gets its balance or unallocated amount back, advance totals on orders are recalculated, and each release is recorded. Releasing follows the period rule for un-allocation in [Open items](/core/open-items/#settlement). [gap GL-A-075]
2. Reverse every journal the system generated because of the document: credit or debit note journals, exchange difference journals and the netting journal between a party's customer and supplier balances. Notes and journals entered by people are not touched. The same cascade applies when a document is amended, except that exchange difference journals are reversed only for payments that are released; for payments that stay allocated they stay [decision CORE-3]. [gap GL-A-076]
3. Remove the document from every bank statement line matched to it. The line recomputes its unallocated amount and status and loses its clearance date. A line split across several documents keeps the others. The user must be allowed to change each affected line, otherwise the cancellation is refused. [gap GL-A-094]
4. Post the reversal of the document's own journals.

Releasing settlements on cancel is an entity setting, on by default, with a separate setting for advances held against sales and purchase orders. Only a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change them; changes are dated and audited [decision CORE-7]. With the setting off, a settled document cannot be cancelled until a user un-allocates it.

| Document | Further effects | Refused when |
|---|---|---|
| Sales invoice or credit note | Gift-voucher and loyalty entries are reversed (a return restores the original's earnings); coupon use is released; withholding entries are cancelled; time-sheet and inter-company links are removed. Where points it earned have been redeemed, cancellation is allowed with a reason (level: ask for a reason); the customer's points balance may go negative and then shows on the exception list [decision POS-8] | It is included in a posted day-close or consolidated sale (cancel that first); it is not a return and a linked order is closed or on hold |
| Purchase bill or supplier note | Withholding entries are cancelled; asset records created from it are undone; the inter-company link is removed; stock is reversed by the system that owns it: the [inventory module](/modules/inventory/), or an external system through its [feed](/core/external-subledgers/) | It is not a return and a linked order is closed or on hold |
| Receipt or payment | Settlements, exchange journals and bank matches as above | A release in step 1 cannot be completed |
| Journal | Settlements, exchange journals and bank matches as above; amounts that had been moved from an order advance return to the order; balances of the related payment requests are restored | A release in step 1 cannot be completed |

Two further refusals apply: [gap GD-C-021]

- With automatic release on, a payment that holds a negative allocation against the document and also references other documents blocks the cancellation. The user cancels and amends that payment first. For a linked return, the test is made against the original invoice.
- A credit note against a sale with deferred revenue cannot be cancelled while any recognition, including a draft recognition journal, is booked against the original lines it returns. That recognition must be cancelled or deleted first. [gap GL-A-017]

### Correcting the coding of a posted document

A wrong account or dimension on a posted document (cost centre and project included) must be corrected by reverse-and-repost through the document, never by editing. The user must give a reason, which is stored with the reversal and the new journal. [gap GL-A-018]

- It is allowed while the posting period is open. The document keeps its number and figures. Where the period is closed or locked, it is not refused: an actor with the right to post there corrects on the date; for anyone else the reversal and the repost are dated in the first open period, linked to the original date, with a note. [decision SWEEP-R1-2]
- The document's payments stay allocated: its settlements move to the new journal in the same transaction. This holds whether or not releasing on cancel is switched on. A true cancellation still releases them. [decision CORE-3]
- The system must compare what returns report before and after. If any figure or detail in a filed return would differ, this is a check at level ask for a reason by default, not a refusal. The system shows that the books will differ from what was reported, offers the correction for the document's freeze level and lets the user go on. The difference is listed for the next return or an amended one. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The outside registration changes only if the government system accepts the change. [gap GD-B-006] [decision SWEEP-R3-1]
- It is refused if any line of the document carries a deferred revenue or deferred expense schedule, unless the schedule's recognition journals are reversed with it ([reverse-and-repost](/core/posting-engine/#reverse-and-repost)); otherwise use a reclassification journal.
- The document types that may be reposted this way are an entity setting (default: sales invoice, purchase bill, journal, receipt, payment), changed only by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), with the change dated and audited [decision CORE-7].

### Returns, credit and debit notes

A return that names its original must satisfy all of these, or posting is refused with the failed test. The rates test is the exception: it is a check at level warn by default [decision F2]. [gap GL-C-034]

| Test | Rule |
|---|---|
| Original | Posted, not cancelled, same entity and same type of trade (sale or purchase) |
| Party and control account | Same as the original |
| Currency and exchange rate | Exactly those of the original |
| Posting date and time | Not earlier than the original's; identical is accepted; a missing time counts as midnight |
| Quantities | Not positive; zero is accepted |
| Rates | Not negative. A negative rate raises a check at level warn by default, set for each side (sales or purchases); the entity may raise it up to stop or turn it off. An override is recorded and shown on the exception list [decision F2] |

A return without a reference to an original must carry an explicit reason.

### Validation

- A line with zero quantity raises a check at level warn by default, except on returns and debit notes and on unit-price lines of orders and quotations; the entity may raise it up to stop or turn it off. An override is recorded and shown on the exception list [decision F2]. A negative quantity is refused on a document that is not a return or debit note. [gap GL-C-037]
- Every validation must run again on every change to a record, including changes allowed after posting. For example, editing the fee or currency of an accepted bank statement line repeats the fee and currency checks. [gap GL-C-056]

### Due date limit

- A due date earlier than the posting date (sales) or the supplier's bill date (purchases; posting date if none) is a check at level warn. The same day raises no warning. [decision SWEEP-R3-2]
- Where payment terms give a latest due date, counted in calendar days, a due date on that day passes. A later one is a check at level warn, and the warning shows the excess days. The entity may raise or lower the level of either check. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The setting is dated and audited. [decision SWEEP-R3-2]
- Returns, point-of-sale sales and documents that are set to ignore default terms skip the terms limit. [gap GL-C-043]

### Recurring agreements

The settings in this section and the next three are changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and each change is dated and audited. [decision CORE-7]

A recurring agreement is the record behind billing that the platform itself raises. It must hold the party, the direction (sale or purchase), priced lines with quantities, the billing cycle (days, weeks, months or years, and a count), the billing timing, start date, optional end date and trial, payment terms, tax treatment, discounts, dimensions and posting policy. [gap GP-A-008] Billing timing is the start of the period, a set number of days before the start, or the end of the period (default). An additional discount is a percentage, an amount or both, on the net total or on the grand total (default). [gap GP-A-008]

A change to an agreement must create a new version with an effective date. Documents already raised are not altered. [gap GP-A-008] Billing done by an outside subscription billing system arrives as a feed, and no agreement here may bill it again. [gap GP-A-008]

Saving an agreement must be refused when any of these holds:

| Refused when |
|---|
| A line states a billing cycle other than the agreement's (the same unit and count) [gap GP-A-009] |
| The cycle count is below one [gap GP-A-009] |
| The end date is on or before the last day of the first full cycle counted from the start date, even with calendar alignment [gap GP-A-009] |
| A trial has only one of its two dates, ends before it starts, or starts after the agreement starts [gap GP-A-009] |
| Calendar alignment is chosen without an end date, or with a cycle that is not in months [gap GP-A-009] |
| A line currency differs from the agreement currency, which is the party's billing currency or else the functional currency [gap GP-A-009] |

Each priced line uses one of the methods below. The price version used must be recorded on the document line. A line with no price is never billed at zero. It does not stop the run: the run goes on for the other lines and agreements, that invoice is kept as a draft, and an exception asks for the price. [gap GP-C-007] [decision SWEEP-R3-3]

| Price method | Price of a full period |
|---|---|
| Fixed price | The agreed price per unit for one full period, times quantity [gap GP-C-007] |
| Price list | The price-list price in force on the document date for the item, unit, currency and party (a party's own price before a general one), times quantity [gap GP-C-007] |
| Monthly rate | The agreed rate per month, times the months in the cycle (12 for each year), times quantity. It is refused for day and week cycles [gap GP-C-007] |

Proration applies to the first and final part periods, in advance and in arrears. Line amount = full-period price × days of service billed ÷ days in the full period, both counted inclusively. The full period is the whole cycle that the part period belongs to: for a final part, the cycle as it would run without the end date; for a calendar-aligned first part, the cycle of whole months ending on the same day. The factor lies between zero and one, never depends on the day the run is made, and the line is rounded once, to the currency's precision. [gap GP-C-008] Proration is an entity setting, on by default; with it off, a part period is billed at the full price. [gap GP-C-008]

### Billing periods

Billing periods must be computed from a fixed anchor date and the period number, with both bounds inclusive, so that they never overlap or leave a gap. The anchor is the start date, or the day after the trial where the trial ends later than the start date. [gap GP-A-010]

| Item | Rule |
|---|---|
| Start of period n (counting from 0) | The anchor plus n times the cycle, always counted from the anchor [gap GP-A-010] |
| Month and year cycles | Where the month lacks the anchor's day, the period starts on that month's last day; later periods return to the anchor day [gap GP-A-010] |
| End of a period | The day before the next start: for days, start plus count less one; for weeks, start plus seven times count less one [gap GP-A-010] |
| Calendar alignment (off by default) | The first period ends on the last day of the month reached by adding count less one months to the anchor. Period 1 starts the next day and later periods every count months after that, in place of the start rule above [gap GP-A-010] |
| End date | No period runs past it; the last one is cut there [gap GP-A-010] |

Each agreement must keep a schedule of its periods. A period falls due on its trigger date: the period start, the start less the set number of days, or the period end, according to the billing timing. [gap GP-A-011] A run must bill every unbilled period that has fallen due and is not recorded as skipped, oldest first, however long ago, and report each period it cannot bill with the reason. [gap GP-A-011]

There must be at most one document per agreement and period, cancelled and rejected ones aside, enforced by a unique constraint and an idempotency key made of both. A draft or proposal counts as billed. [gap GP-A-012] A cancelled or rejected document frees the period only on an explicit request to bill it again; the key then also carries the number of earlier such requests, so the new document posts its own journal. [gap GP-A-012]

A generated document carries the service from and to dates of its period and takes these dates: [gap GP-A-013]

| Billing timing | Posting date |
|---|---|
| Start of period | Period start [gap GP-A-013] |
| Days before the period | Period start less the set number of days [gap GP-A-013] |
| End of period | Last day of the service billed [gap GP-A-013] |

The due date is the posting date plus the agreement's days until due, or follows the payment terms where that is blank or zero. Exchange and tax rates are those for the document date. [gap GP-A-013]

A generated line for an item marked for deferred revenue (sales) or deferred expense (purchases) must carry that flag and the service period billed, so that the schedule is created without retyping. [gap GP-A-014]

### Billing runs

- Each billing run must be a record listing every agreement considered and its outcome: billed, not due, skipped, or failed with the reason. Each agreement [commits or rolls back on its own](/core/posting-engine/#runs-that-post-many-journals); any error, of whatever kind, is isolated to its agreement and raises a task. [gap GP-A-020] A missing price is not such a failure: the invoice is kept as a draft, which counts as billed for its period, and the run records the missing price against it. [decision SWEEP-R3-3]
- Activating an agreement that starts today or earlier must first preview the periods already due. Only those the user confirms are raised, each as a proposal; the others are recorded as skipped with the reason. An import or migration bills nothing on activation and records the periods already due as skipped. A skipped period is billed only on an explicit request. [gap GP-A-015]
- A trial, its end day included, creates no document by default. Where a zero-value document is required, it is an explicit choice on the agreement, with its tax treatment taken from the [tax engine](/core/tax-engine/). [gap GP-A-019]
- A run requested by hand applies the same due tests as a scheduled one. Billing a period before its trigger date is a separate early-billing action, with its own posting date no later than today and the price of the period, not of the days elapsed. [gap GP-C-009]
- Each agreement must state what happens while an earlier document of it is overdue: **continue** billing (default, with a warning on the agreement), **pause** until nothing is overdue, or **stop** until a user resumes it [decision GP-A-016]. A period not billed for this reason, paused or stopped, is recorded as skipped with the reason, and is billed later only on an explicit request. [gap GP-A-016] A pause or stop that would delay an invoice beyond the date by which the rule pack in force requires it, for example for [continuous services](/workflows/sales-scenarios/#s26-recurring-and-continuous-services), is a check at level warn. The check shows the statutory consequence, and the user may go on. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [gap GP-A-016] [decision SWEEP-R4-5]

### Agreement status, cancellation and restart

An agreement must have a derived status, never typed. It is the first that applies: [gap GP-A-017]

| Order | Status | Applies when |
|---|---|---|
| 1 | Cancelled | It has been cancelled and the cancellation's effective date has been reached (stays until restarted) [gap GP-A-017] |
| 2 | Trial | Today is on or before the trial end date [gap GP-A-017] |
| 3 | Completed | Today is after the end date and nothing is open [gap GP-A-017] |
| 4 | Cancelled | A posted document is open and today is later than its due date plus the grace days, and the action after grace is cancel [gap GP-A-017] |
| 5 | Paused | Billing is paused or stopped as above [gap GP-A-017] |
| 6 | Unpaid | A posted document is open and today is later than its due date plus the grace days [gap GP-A-017] |
| 7 | In grace | A posted document is open and past due, up to and including the last grace day [gap GP-A-017] |
| 8 | Active | Otherwise [gap GP-A-017] |

Grace days (default 1) and the action after grace (mark unpaid, the default, or cancel) are entity settings. A cancellation by this route follows the cancellation rules below. [gap GP-A-017]

The status must be recomputed from open balances after every settlement, un-allocation, note, write-off, cancellation or reversal of the agreement's documents, by any route, and by a daily job for date changes. A document settled by a credit note or write-off is not open. A failed recomputation raises a task. [gap GP-C-010]

Cancellation must state its effective date, immediate or at the end of the current period. A second cancellation is refused. [gap GP-A-018] It must bill exactly the unbilled service up to the effective date, prorated as above and whatever the status (trial days excepted, and periods recorded as skipped unless the user asks for them), and propose a credit for unused advance billing for a person to accept. [gap GP-A-018] A restart is allowed only for a cancelled agreement. It opens a new period with a new anchor, on or after the day following the cancellation's effective date, and keeps all earlier history. [gap GP-A-018]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| DOC-01 | One lifecycle for all document types, including the Proposed state | P0 |
| DOC-02 | Pack-defined statutory sub-states | P0 |
| DOC-03 | Freeze levels computed per document, with the corrections for the level offered. A registered or reported document may also be cancelled in the books at level ask for a reason, with the consequence shown [decision SWEEP-R3-1] | P0 |
| DOC-04 | Versioned amendments and typed links; drill-down across links | P0 |
| DOC-05 | Configurable number series allocated at posting, with reserved blocks for offline issue. Legal documents keep the series the pack requires; orders and other internal documents use an ordinary series that may have gaps, and an entity may choose gapless [decision TRD-6] | P0 |
| DOC-06 | Approval as decision tables with delegation, escalation and maker-checker | P0 |
| DOC-07 | Immutable evidence with stored extraction results | P0 |
| DOC-08 | Recurring templates producing drafts or proposals | P1 |
