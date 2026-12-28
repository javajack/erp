---
title: "Documents and their lifecycle"
description: "One lifecycle for every voucher, invoice and bill: states, approvals, freeze levels, amendments and lineage."
sidebar:
  order: 5
---

[core] Shared lifecycle and evidence. [module: point of sale] Sealed batches use this lifecycle.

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
  Draft --> AwaitingRate: unattended, no eligible rate
  Approved --> AwaitingRate: unattended, no eligible rate
  AwaitingRate --> Posted: rate and authority checked
  Approved --> Posted: number allocated, journal written
  Posted --> Cancelled: reversal journal, subject to checks (reason if registered or reported)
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
| Posted | Issued or provisional [review S1-72] | Linked posting result | Nobody. Only cancel, amend or adjust |
| Cancelled | Keep any issued number [review S1-75] | Reversed | Nobody |

An unattended posting (API, agent or batch) without an eligible rate on or before the required date is accepted and kept in the state **awaiting rate**. It has no journal yet. An exception (an item on a list that someone must look at and clear) is raised, and the document posts by itself when a rate resolves and revalidation succeeds. Zero or 1 is never assumed. [decision CORE-1] [review S1-72]

[core] In [summary mode](/modules/point-of-sale/#per-bill-or-per-shift-summary) the shift groups sealed balanced batches. Each batch is a posting document. A late bill enters a linked supplement with its own batch identity. Preserve each bill and link it to exactly one batch journal at commit. One initial result covers all linked effects. Mark bills pending summary until included. A zero-value or nonfinancial document may have no journal. [decision POS-1] [review S1-72]

A document's journals must be reversed only by cancelling, amending or correcting that document. A request to reverse a single ledger line, or a journal apart from its source document, is refused. [gap GL-C-010]

A large journal may be [posted or cancelled in the background](/workflows/journals-and-adjustments/#posting-in-the-background). It then shows **posting pending** or **cancellation pending** and is not treated as posted or cancelled until the journal is written; queue dependent intents with expected versions, then revalidate. [gap GD-A-008] [review S1-72]

**Proposed** exists for work that did not come from a person typing: an agent's bill capture, a bank-feed match, an import, a recurring template. It carries the evidence, a confidence value and the reason, and waits for policy to auto-accept it or for a person to review it. See [Agent model](/ai/agent-model/).

[core] Each change of state has one event, named in the [event catalogue](/ai/operation-catalogue/#events). A posted document that is cancelled emits `document.reversed`, because its history stays and a reversal is added. A document withdrawn before posting has no journal, is kept as Cancelled and emits `document.cancelled`. The operations are `document.accept`, `document.reject`, `document.submit`, `document.approve`, `document.post`, `document.cancel` and `document.amend`. Accepting a proposal and approving a document are done by a person, on a first-party screen, and have no MCP tool.

[review S1-72] Use the [command contract](/core/posting-engine/#command-contract). Each revision has an immutable ID, parent, stable document ID and state event history. Compare the expected head and state atomically on every transition. Awaiting rate retains draft evidence and approval reference. Resume once, returning material changes for renewed approval. Rejected proposals stay readable. Amended versions point to their replacement. Adjusted is a derived flag for linked notes, allowing several. Cancellation cannot race another active revision.

## Statutory sub-states

Country packs add sub-states to specific document types without changing the lifecycle.

| Document | Sub-state family | Values |
|---|---|---|
| Sales invoice, credit note, debit note | E-invoice | not applicable, pending, generated, failed, cancelled |
| Any goods movement document | E-way bill | not required, pending, generated, extended, cancelled, expired |
| Sales documents | Return reporting | unreported, reported in period, amended in period |
| Purchase bill | Supplier compliance | not in supplier return, matched, mismatched, accepted, rejected, pending |
| Payment to supplier | Withholding | computed, deposited, reported in quarter, certificate issued |

[review S1-73] Store attempts by authority, registration, document revision, payload digest and unique request ID. Keep submitted, outcome unknown, accepted and rejected evidence with timestamps. On timeout query status before retry. Deduplicate callbacks and never let an older reply overwrite a newer confirmed state. Show discrepancies between current books and the last accepted version. Cancellation in the books sends no implicit cancellation request.

## Freeze levels

What may be done to a posted document depends on how far it has travelled.

| Level | Reached when | Edit in place | Cancel | Correct by |
|---|---|---|---|---|
| 0 Open | Posted, period open, nothing reported | No | Yes | Cancel and re-create, or amend |
| 1 Registered | A statutory identifier is issued (for example an invoice reference number) including while its cancellation window is open [review S1-73] | No | Yes, in the books, at level ask for a reason [decision SWEEP-R3-1] | Credit or debit note, or cancel in the books [decision SWEEP-R3-1]. While the window is open the user may also ask the government system to cancel the identifier. That is a separate request, and only its real answer changes the registration |
| 2 Reported | Included in a filed return | No | Yes, in the books, at level ask for a reason [decision SWEEP-R3-1] | Credit or debit note in a later period; amendment tables of the return; or cancel in the books [decision SWEEP-R3-1] |
| 3 Period-locked | Accounting period closed | No | Yes. A locked date never refuses it: an actor with the right to post there posts on that date, anyone else in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | Adjustment in the current period, cancel, or reopen with approval [decision SWEEP-R1-2] |
| 4 Audited | Year signed off | No | Yes. A locked date never refuses it: an actor with the right to post there posts on that date, anyone else in the first open period, linked to the original date, with a note [decision SWEEP-R1-2] | [core] Offer current-period correction, applicable comparative restatement, authorised audit adjustment or linked cancellation. Warn on signed periods and preserve the signed cut under [period close](/workflows/period-close/) [decision SWEEP-R1-2] |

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
- An amendment that keeps the party transfers compatible allocations up to the revised amount under [settlement](/core/open-items/#settlement). On party change release all to the original party. Any excess becomes an unallocated advance (money held for the party and not yet set against a document). [decision CORE-3] Exchange difference journals are reversed only for payments that are released; for payments that stay allocated they stay. [decision CORE-3] [review S1-74]
- Each document line keeps a stable identifier across versions. Versions are compared by that identifier, never by row position. [gap GD-C-026]
- Links are typed: created-from, amends, adjusts, settles, reverses, mirrors (the counterparty's copy), evidence (attached source such as a scanned bill or bank line).
- Any figure in any report can be followed down to documents and across their links.

[review S1-74] Commit reversal, replacement and allocation transfers atomically. A linked note posts just the delta. Retain the original signed rendition and evidence. Track return quantities, taxable base and prior relief by source line across notes. Warn on excess and separate unexplained amounts for review.

## Numbering

| Rule | Detail |
|---|---|
| Series scope | Per entity, registration, branch, document type and fiscal year, as configured |
| Pattern | Prefix, branch code, year, running number, suffix; pack validates legal limits such as maximum length and allowed characters |
| Allocation | [core] Ordinary drafts consume no legal number. Allocate at posting or issue from the reserved block. Warn on gaps, retain void and unused ranges and link provisional issue to final assignment. Never recycle issued identities (SWEEP-CMP-10) |
| Gaps | Legal documents (tax invoices and the like) default to sequential numbering. Report gaps with an exception and retain cancelled numbers. [review S1-75] Orders and other internal documents use an ordinary series that may have gaps; an entity may choose gapless [decision TRD-6] |
| Manual numbers | Allowed for purchase bills (the supplier's number) and for migrated history |
| Offline or external issue | A block of numbers can be reserved for a POS or offline device and reconciled on sync |

[review S1-75] Allocate under a scoped counter lock in the posting transaction. Enforce uniqueness of both series ordinal and final normalised issuer number across overlapping series within the pack's scope. Preserve raw supplier references separately. Without a series or on collision, post with a distinct provisional reference and an exception. Append issuance later without rewriting history. Reserve disjoint offline ranges by device and epoch. Persist each slot as reserved, issued or void with reason. Reconcile skipped and lost numbers and never recycle them. Display provisional status and filing consequences on prints and exports.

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
  - otherwise: { approvers: [branch_manager, finance_head] }
additional_checks:
  - when: { party_is_new: true }
    then: { approvers: [finance_head], reason: "new supplier" }
~~~

Features: sequential and parallel steps, delegation during leave, escalation after a time limit, approve from chat or mobile, and a maker-checker rule that the approver cannot be the maker, whether the maker is a person or an agent.

[review S1-76] In the example take the first matching amount row, then add independent new-party reviewers. Deduplicate principals. Compare maker and beneficiary against the entire delegation chain. A discount with no measurable baseline is unknown, with a warning, even if its display value is zero. Bind approval to the exact version, payee bank details, totals, evidence and expiry.

Approval tables must also be able to test **discount against list price**, per line and per document, for sales and purchases: [gap GD-A-011]

| Measure | Calculation |
|---|---|
| Line discount % | The larger of the stated discount % and 100 × (1 − rate ÷ list rate), rounded to the precision of the discount field; the second figure only where the list rate is not zero |
| Document discount % | 100 − 100 × (sum of quantity × rate, less any document-level discount) ÷ (sum of quantity × list rate, using the rate where a line has no list rate); zero if the divisor is zero |

A threshold applies when the measured value is equal to or above it, and the highest such threshold selects the approvers. Rows naming a user take precedence over rows naming a role, and those over general rows; a row for the entity takes precedence over one for all entities; a row for the particular customer, item or item group takes precedence over a blank one. Line-level item and item-group rows are tested at every level of this order, so a more specific header rule does not switch them off.

## Attachments and evidence

Every document can hold files, emails, images and extracted data. Evidence is immutable once the document is posted. Extraction results (fields read from a bill image, with positions and confidence) are stored beside the file so a reviewer sees what was read from where.

[review S1-77] [core] Use [purchase bill capture](#purchase-bill-capture) for supplier evidence. Mobile cashiers and site staff can also attach an offline receipt ID and see its sync outcome.

Build a permission-filtered evidence pack by site, period, job or remittance. Include delivery proof, wage and challan references, shipment and bank certificate matches, missing evidence and a dated manifest. Recheck access on download. External delivery requires separate authority.

[review S1-78] [core] [Principal and supplier claims](#principal-and-supplier-claims) use the same evidence and approval history.

## Recurring and scheduled documents

Templates create drafts or proposals on a schedule: rent invoices, subscriptions, monthly accruals, standing journals, loan instalments. Each run is an ordinary document with a link to its template. A generated document posts without review only where the policy of its agreement or template allows it, and then passes every normal validation. [gap GP-B-007]

## Detailed rules

### Settlement status of invoices

Every posted invoice and bill must have one derived **settlement status**, kept apart from the document state and never entered by a person. It is the first line that applies: [gap GD-A-001]

| Order | Status | Applies when |
|---|---|---|
| 1 | Internal transfer | The counterparty is an internal party representing the billing entity itself |
| 2 | Unassigned | The receivable or payable line landed on the unassigned postings account (where a line goes when its account cannot be resolved) and has not been reassigned. The document has no open item, and is never shown as "Paid" [decision CORE-15] |
| 3 | Overdue | A non-return invoice has positive outstanding and past due (below) [review S1-135] |
| 4 | Partly paid | A non-return invoice has positive outstanding and below the invoice total [review S1-135] |
| 5 | Unpaid | A non-return invoice has positive outstanding [review S1-135] |
| 6 | Credit note issued (sales) or debit note issued (purchases) | The document is not itself a return and a posted return is linked to it |
| 7 | Return | The document is a return |
| 8 | Paid | Outstanding is zero or below |

- Outstanding is rounded to currency precision before the tests. The invoice total is the rounded total, or the grand total where total rounding is off, in the currency of the party balance.

[review S1-135] Compute at the selected business date and recorded cut, defaulting to today in the entity time zone. For returns and excess credits show unused amount, direction and refund status separately. Never chase available credits as unpaid invoices. Show paid by cash, deductions, notes and write-offs separately.
- A document is past due when any [instalment](/core/open-items/#instalments-and-overdue) due before today still has a balance, even if its final due date is later; without a payment schedule it has one instalment, on its due date. A point-of-sale sale is also past due when its due date is before today.
- A sales invoice that is unpaid, partly paid or overdue and has been discounted with a lender whose discounting is disbursed (not yet settled) must also show "and discounted".
- The status must be recomputed on posting, on every settlement and un-allocation, when a note against the document is posted or cancelled, when its discounting changes, when an unassigned line is reassigned [decision CORE-15], and by a daily job for documents that have become overdue. It is a view over posted data and changes no journal. [gap GL-B-012]

### Cancelling a posted document

Cancelling must undo everything that depends on the document, in one transaction. All permissions and effect identities are checked first; if any later step fails, nothing changes and the message names the record to deal with first. In order: [gap GD-A-004] [review S1-79]

1. Release every settlement against the document (a true cancellation; a [coding correction](#correcting-the-coding-of-a-posted-document) releases none, and an amendment that keeps the party releases only what exceeds the new amount [decision CORE-3]): each counterpart item gets its balance or unallocated amount back, advance totals on orders are recalculated, and each release is recorded. Releasing follows the period rule for un-allocation in [Open items](/core/open-items/#settlement). [gap GL-A-075]
2. [review S1-79] Reverse once, by effect ID, every outstanding dependent journal the system generated because of the document: credit or debit note journals, exchange difference journals and the netting journal between a party's customer and supplier balances. Notes and journals entered by people are not touched. The same cascade applies when a document is amended, except that exchange difference journals are reversed only for payments that are released; for payments that stay allocated they stay [decision CORE-3]. [gap GL-A-076]
3. Remove the document from every bank statement line matched to it. The line recomputes its unallocated amount and status and derives remaining clearance from appended unmatch events. A line split across several documents keeps the others. The user must be allowed to change each affected line, otherwise the cancellation is refused. [gap GL-A-094] [review S1-79]
4. Post the reversal of the document's own journals.

Releasing settlements on cancel is an entity setting, on by default, with a separate setting for advances held against sales and purchase orders. Only a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change them; changes are dated and audited [decision CORE-7]. With automatic release off show an explicit release plan for confirmation with the cancellation. [review S1-79]

| Document | Further effects | Check and resolve when [review S1-79] |
|---|---|---|
| Sales invoice or credit note | Gift-voucher and loyalty entries are reversed (a return restores the original's earnings); coupon use is released; withholding entries are cancelled; time-sheet and inter-company links are marked superseded by appended events. Where points it earned have been redeemed, cancellation is allowed at level warn, with an optional reason [decision OPUS-12]; the customer's points balance may go negative and then shows on the exception list [decision POS-8] [review S1-79] | It is included in a posted day-close or consolidated sale (post a linked adjustment against its summary share); it is not a return and a linked order is closed or on hold |
| Purchase bill or supplier note | Withholding entries are cancelled; asset records created from it are undone; the inter-company link records cancellation pending counterpart review; stock is reversed by the system that owns it: the [inventory module](/modules/inventory/), or an external system through its [feed](/core/external-subledgers/) [review S1-79] | It is not a return and a linked order is closed or on hold |
| Receipt or payment | Settlements, exchange journals and bank matches as above | A release in step 1 cannot be completed |
| Journal | Settlements, exchange journals and bank matches as above; amounts that had been moved from an order advance return to the order; balances of the related payment requests are restored | A release in step 1 cannot be completed |

[review S1-79] Warn on closed orders and these dependencies. Preserve human-entered notes as independent documents. For outside stock or counterpart systems append an outbox request and show pending reconciliation until confirmed. [gap GD-C-021]

- With automatic release on, a payment that holds a negative allocation against the document and also references other documents requires a split plan. Reverse the affected allocation and preserve unrelated shares. For a linked return, the test is made against the original invoice. [review S1-79]
- [review S1-79] Recalculate the affected recognition schedule on cancelling a credit note. Supersede drafts and post linked adjustments for already recognised shares. [gap GL-A-017]

### Correcting the coding of a posted document

A wrong account or dimension on a posted document (cost centre and project included) must be corrected by reverse-and-repost through the document, never by editing. Ask for a reason by default and store the response [review S1-79] with the reversal and the new journal. [gap GL-A-018]

- It is allowed while the posting period is open. The document keeps its number and figures. Where the period is closed or locked, it is not refused: an actor with the right to post there corrects on the date; for anyone else the reversal and the repost are dated in the first open period, linked to the original date, with a note. [decision SWEEP-R1-2]
- The document's payments stay allocated: its settlements move to the new journal in the same transaction. This holds whether or not releasing on cancel is switched on. A true cancellation still releases them. [decision CORE-3]
- The system must compare what returns report before and after. If any figure or detail in a filed return would differ, this is a check at level ask for a reason by default, not a refusal. The system shows that the books will differ from what was reported, offers the correction for the document's freeze level and lets the user go on. The difference is listed for the next return or an amended one. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The outside registration changes only if the government system accepts the change. [gap GD-B-006] [decision SWEEP-R3-1]
- [review S1-79] Follow the [schedule transfer or reversal plan](/core/posting-engine/#reverse-and-repost) for deferred lines. Offer a reclassification journal too.
- The document types that may be reposted this way are an entity setting (default: sales invoice, purchase bill, journal, receipt, payment), changed only by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), with the change dated and audited [decision CORE-7].

### Returns, credit and debit notes

[review S1-80] Use warn by default for each discrepancy below. Offer an independent note if direct application is unsuitable. Preserve scope, require computable positive exchange rates and never apply the same credit twice [decision F2]. [gap GL-C-034]

| Test | Rule |
|---|---|
| Original | Posted, not cancelled, same entity and same type of trade (sale or purchase) |
| Party and control account | Same as the original |
| Currency and exchange rate | Exactly those of the original |
| Posting date and time | Not earlier than the original's; identical is accepted; a missing time counts as midnight |
| Quantities | Not positive; zero is accepted |
| Unit prices [review S1-80] | Not negative. A negative rate raises a check at level warn by default, set for each side (sales or purchases); the entity may raise it up to stop or turn it off. An override is recorded and shown on the exception list [decision F2] |

A return without a reference to an original defaults to ask for a reason. [review S1-80]

### Validation

- A line with zero quantity raises a check at level warn by default, except on returns and debit notes and on unit-price lines of orders and quotations; the entity may raise it up to stop or turn it off. An override is recorded and shown on the exception list [decision F2]. A negative quantity warns on a document that is not a return or debit note. [gap GL-C-037] [review S1-80]
- Every validation must run again on every change to a record, including changes allowed after posting. For example, editing the fee or currency of an accepted bank statement line repeats the fee and currency checks. [gap GL-C-056]

### Due date limit

- A due date earlier than the posting date (sales) or the supplier's bill date (purchases; posting date if none) is a check at level warn. The same day raises no warning. [decision SWEEP-R3-2]
- Where payment terms give a latest due date, counted in calendar days, a due date on that day passes. A later one is a check at level warn, and the warning shows the excess days. The entity may raise or lower the level of either check. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. The setting is dated and audited. [decision SWEEP-R3-2]
- Returns, point-of-sale sales and documents that are set to ignore default terms skip the terms limit. [gap GL-C-043]

### Recurring agreements

The settings in this section and the next three are changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and each change is dated and audited. [decision CORE-7]

A recurring agreement is the record behind billing that the platform itself raises. It must hold the party, the direction (sale or purchase), priced lines with quantities, the billing cycle (days, weeks, months or years, and a count), the billing timing, start date, optional end date and trial, payment terms, tax treatment, discounts, dimensions and posting policy. [gap GP-A-008] Billing timing is the start of the period, a set number of days before the start, or the end of the period (default). An additional discount is a percentage, an amount or both, on the net total or on the grand total (default). [gap GP-A-008]

A change to an agreement must create a new version with an effective date. Documents already raised are not altered. [gap GP-A-008] Billing done by an outside subscription billing system arrives as a feed, and no agreement here may bill it again. [gap GP-A-008]

[review S1-81] Save with warnings. Offer separate schedules for different cycles or currencies. Keep incomplete terms in draft and bill computable periods including one full or short cycle.

| Check when [review S1-81] |
|---|
| A line states a billing cycle other than the agreement's (the same unit and count) [gap GP-A-009] |
| The cycle count is below one [gap GP-A-009] |
| The end date is before the last day of the first full cycle counted from the start date, even with calendar alignment [gap GP-A-009] [review S1-81] |
| A trial has only one of its two dates, ends before it starts, or starts after the agreement starts [gap GP-A-009] |
| Calendar alignment is chosen without an end date, or with a cycle that is not in months [gap GP-A-009] |
| A line currency differs from the agreement currency, which is the party's billing currency or else the functional currency [gap GP-A-009] |

Each priced line uses one of the methods below. The price version used must be recorded on the document line. A line with no price is never billed at zero. It does not stop the run: the run goes on for the other lines and agreements, that invoice is kept as a draft, and an exception asks for the price. [gap GP-C-007] [decision SWEEP-R3-3]

| Price method | Price of a full period |
|---|---|
| Fixed price | The agreed price per unit for one full period, times quantity [gap GP-C-007] |
| Price list | The price-list price in force on the document date for the item, unit, currency and party (a party's own price before a general one), times quantity [gap GP-C-007] |
| Monthly rate | The agreed rate per month, times the months in the cycle (12 for each year), times quantity. For day or week cycles offer actual service days divided by calendar days per month [gap GP-C-007] [review S1-81] |

Proration applies to the first and final part periods, in advance and in arrears. Line amount = full-period price × days of service billed ÷ days in the full period, both counted inclusively. The full period is the whole cycle that the part period belongs to: for a final part, the cycle as it would run without the end date; for a calendar-aligned first part, the cycle of whole months ending on the same day. The factor lies between zero and one, never depends on the day the run is made, and the line is rounded once, to the currency's precision. [gap GP-C-008] Proration is an entity setting, on by default; with it off, a part period is billed at the full price. [gap GP-C-008]

### Billing periods

Billing periods must be computed from a fixed anchor date and the period number, with both bounds inclusive, so that they never overlap or leave a gap. The anchor is the start date, or the day after the trial where the trial ends on or after the start date. [gap GP-A-010] [review S1-81]

| Item | Rule |
|---|---|
| Start of period n (counting from 0) | The anchor plus n times the cycle, always counted from the anchor [gap GP-A-010] |
| Month and year cycles | Where the month lacks the anchor's day, the period starts on that month's last day; later periods return to the anchor day [gap GP-A-010] |
| End of a period | The day before the next start: for days, start plus count less one; for weeks, start plus seven times count less one [gap GP-A-010] |
| Calendar alignment (off by default) | The first period ends on the last day of the month reached by adding count less one months to the anchor. Period 1 starts the next day and later periods every count months after that, in place of the start rule above [gap GP-A-010] |
| End date | No period runs past it; the last one is cut there [gap GP-A-010] |

Each agreement must keep a schedule of its periods. A period falls due on its trigger date: the period start, the start less the set number of days, or the period end, according to the billing timing. [gap GP-A-011] A run must bill every unbilled period that has fallen due and is not recorded as skipped, oldest first, however long ago, and report each period it cannot bill with the reason. [gap GP-A-011]

There must be at most one document per agreement and period, cancelled and rejected ones aside, enforced by a unique constraint and an idempotency key made of both. A draft or proposal counts as billed. [gap GP-A-012] A cancelled or rejected document frees the period only on an explicit request to bill it again; the key then also carries the number of earlier such requests, so the new document posts its own journal. [gap GP-A-012]

[review S1-81] Reserve agreement, line and covered service interval under lock across all versions and restarts. A changed anchor cannot rebill overlapping service. Carry unbilled differences by linked adjustment. A reserved draft counts for scheduling only, with no implied revenue.

A generated document carries the service from and to dates of its period and takes these dates: [gap GP-A-013]

| Billing timing | Posting date |
|---|---|
| Start of period | Period start [gap GP-A-013] |
| Days before the period | Period start less the set number of days [gap GP-A-013] |
| End of period | Last day of the service billed [gap GP-A-013] |

The due date is the posting date plus the agreement's days until due, or follows the payment terms where that is blank or zero. Resolve book exchange rates on the document date and tax by the applicable tax point. [gap GP-A-013] [review S1-81]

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
| 2 | Trial | Today falls between the trial start and the trial end date [gap GP-A-017] [review S1-81] |
| 3 | Completed | Today is after the end date and nothing is open [gap GP-A-017] |
| 4 | Cancelled | A posted document is open and today is later than its due date plus the grace days, and the action after grace is cancel [gap GP-A-017] |
| 5 | Paused | Billing is paused or stopped as above [gap GP-A-017] |
| 6 | Unpaid | A posted document is open and today is later than its due date plus the grace days [gap GP-A-017] |
| 7 | In grace | A posted document is open and past due, up to and including the last grace day [gap GP-A-017] |
| 8 | Active | Otherwise [gap GP-A-017] |

Grace days (default 1) and the action after grace (mark unpaid, the default, or cancel) are entity settings. A cancellation by this route follows the cancellation rules below. [gap GP-A-017]

The status must be recomputed from open balances after every settlement, un-allocation, note, write-off, cancellation or reversal of the agreement's documents, by any route, and by a daily job for date changes. A document settled by a credit note or write-off is not open. A failed recomputation raises a task. [gap GP-C-010]

Cancellation must state its effective date, immediate or at the end of the current period. A second cancellation is refused. [gap GP-A-018] It must bill exactly the unbilled service up to the effective date, prorated as above and whatever the status (trial days excepted, and periods recorded as skipped unless the user asks for them), and propose a credit for unused advance billing for a person to accept. [gap GP-A-018] A restart is allowed only for a cancelled agreement. It opens a new period with a new anchor, on or after the day following the cancellation's effective date, and keeps all earlier history. [gap GP-A-018]

## Purchase bill capture

[core] DOC-01, DOC-04 and DOC-07 implement [PUR-01 to PUR-05](/workflows/purchases-and-payables/) for pharmacies, distributors, restaurants, factories and contractors. Start with [J032, J034, J035 and J045](/core/posting-rule-catalogue/). The bill inbox works without orders or stock.

1. [core] Intake stores entity, supplier and registration candidates, source namespace, original document ID, revision, device epoch and sequence, channel, file digest and protected attachment. Parse invoice JSON, spreadsheets, CSV, PDF or photo. Store each field's value, page or row, region, confidence, parser and approved supplier mapping version. Extracted text has no authority. One file may contain several originals.
2. [core] Move received → extracted → proposed → reviewed draft → normal submission and posting. Keep unreadable sources for manual entry. Rejected proposals keep evidence. Bind aliases to one origin across mailbox, camera, import and sync. Revisions of a posted bill create linked correction proposals. A repeated observation only adds evidence.
3. [core] In the differences grid show header identity, dates, currency and totals beside each item's supplier code, barcode, name, unit factor, quantity, free units, batch, expiry, MRP, scheme, price, discounts, tax and net. Try reviewed aliases before barcode and then name with pack size and price. Show the image alongside each low-confidence cell. Let the reviewer correct one row, paste a column and save an alias by consent. Reconcile extension, tax, rounding and header totals even on a 100-line bill.
4. [core] Warn on missing fields, low confidence, stale conversions, arithmetic or registration differences. Ask for a reason on a distinct lookalike under PUR-03. Resolve conflicts under F5. Offer provisional masters, pending input and unassigned roles. Keep uncomputable rows visible in draft. Preview the tax trace and AP once. Use J034 for matched receipt shares and J032 or J035 for fresh costs. For pending credit apply the J045 pending role in place of I, retaining the receipt accrual release on a match. Never accrue a matched receipt again.
5. [module: trade] [MOD-TRD-R-013](/modules/trade/#supplier-capture-and-claims) adds order and receipt comparisons to that draft. [module: inventory] Supply lot and unit references through MOD-INV-R-010. An outside receipt supplies evidence via [EXT-01](/core/external-subledgers/).

[core] Under the [registry contract](/product/layer-map/#operation-contract), POST `purchase-bills` / `draft.prepare_purchase_bill` takes the source or manual lines and returns proposed fields, evidence IDs, alternatives and checks. GET `purchase-bills/{id}` / `find.get_document` returns the scoped grid. Accept and post by document version. The Intake job proposes on arrival and queues unresolved differences for the buyer. It learns no new binding without consent. On a lost response restore the same proposal.

[pack] Supply supplier column names, unit aliases, tolerance suggestions, confidence display thresholds and review layout. Statutory computations stay with [core] [tax](/core/tax-engine/).

## Principal and supplier claims

[core] DOC-04 and DOC-07 extend [OPN-02 and OPN-05](/core/open-items/#rights-and-deductions) and [J037, J151 and J187](/core/posting-rule-catalogue/#claim-and-cost-variants). Distribution, electronics, pharmacy, retail, freight and marketplaces share the claim desk.

1. [core] Store claim ID, debtor, intermediary, beneficiary, contract or scheme version, currency, cause, incident, due date, evidence, owner and original line shares. Each share records quantity, amount, recognition basis, previous decision, outstanding balance and occurrence. A return case links sale unit, refund decision, service ticket, inspection, stock disposition and compensation separately. A refund need not wait for inspection. No status implies another event.
2. [core] Append proposed, raised, acknowledged, approved, disputed, rejected or lapsed decisions per share with actor, time and issuer proof. Derive partly settled, settled and closed from realised amounts and disposition of the residual. A dispute can reopen by linked decision. Show expected, admitted, accrued, collected and overdue separately in the ageing grid. Acknowledgement alone has no entry.
3. [core] Warn on missing support, deadlines or currency mismatch. Ask for a reason on overlapping eligibility, beneficiary conflict or withdrawal of an admitted right. Enforce independent approval grants. Lock eligible quantity, benefit, note, claim and remaining balances together. One note may fund many claims and one claim may use several notes. Show unsupported amounts as open. Undo only linked shares.
4. [core] Default to tracking only. Confirmed discounts use J037. On elected earned accrual use J037.1, settle by J037.2, resolve unused credit through J037.3 and adjust a failed accrual by J037.4. Apply cost differences via J187 and J186. J151.1 to J151.3 cover loss recoveries separately from stock write-off and input eligibility. Reconcile recognised claims to the receivable control at close.
5. [module: trade] [Eligibility](/modules/trade/#supplier-capture-and-claims) adds price snapshots, serials and scheme quantities. It passes one proposal to this desk. A commercial credit and service invoice cannot claim the same benefit.

[core] A claim has a kind: principal scheme, price protection, return, service charge, platform dispute or tax refund. The debtor of a tax refund claim is the tax authority. POST `claims` / `draft.prepare_claim` accepts origin shares and evidence and returns eligible and contested amounts. POST `claims/{id}:record` / `post.record_claim_event` takes decision, evidence, versions and optional note allocations and returns revised balances, events and posting IDs. GET `claims/{id}` / `find.get_document` shows the chain. The daily Collections job flags deadlines and proposes matches by issuer and reference. It cannot assert acceptance or pay a beneficiary.

[pack] Supply claim names, eligibility table inputs, proof lists, deadlines, letter templates and expected-margin reports.

## Evidence and mandates

[core] DOC-04, DOC-06 and DOC-07 extend [settlement evidence](/core/external-subledgers/#settlement-matching). Import, export, construction, contract supply, job work and field sales use one case file.

| [core] Record | Fields and behaviour |
|---|---|
| External case | Link many document lines to many issuer observations by signed quantity, unit, value, currencies and role. Keep issuer ID, revision, effective and received times, evidence digest and supersession. Track submission, assessment, remittance, claim and issuer closure independently. Late observations change the current view and preserve earlier cuts |
| Handover and replacement proof | Pair sender and receiver signatures, observed totals, differences and device IDs to one transfer. Link later supplier proof to the field voucher by expense share. If already expensed, apply only a supported cost or tax delta and substitute the payer under [OPN-02](/core/open-items/#rights-and-deductions) |
| Obligation or facility | Version limit, beneficiary, maturity, instalments, unit entitlement, expiry, renewals, guarantee, credit instrument or forward. Reserve coverage by underlying and interval. Record issue, use, release and expiry with remaining units. Show uncovered exposures. A schedule is evidence only. See [finance variants](/core/posting-rule-catalogue/#rights-and-finance-variants) |
| Restricted mandate | For developers, grants and client funds, version account, eligible receipts, cumulative certificate, issuer, authorised share and prior draw. Available equals certified eligible total less confirmed draws and pending reservations. Replace cumulative certificates by difference. Link pending transfers to confirmed bank legs. Keep unknown outcomes reserved. Release failed portions on evidence |
| Report submission | Freeze signed figures, filters, exclusions, margins, attachments, calculation versions, committed positions and as-known time. Compare later corrections to that exact lender or contract certificate by source line |
| Reminder intent | Bind bill and balance versions, language, contact, consent, scope, content digest and authority. Recheck on dispatch. Mark obsolete after payment, consent change or revision and offer a refreshed draft. Reconcile unknown delivery before retry |

[core] Operations that several sectors share:

| Operation | Route and tool | Use |
|---|---|---|
| `note` | POST `notes` / `draft.prepare_note` | Credit or debit note against original lines: returns, shortages, principal credits, price differences |
| `document.amend` | POST `documents/{id}:amend` / `draft.prepare_amendment` | Replacement version, or a linked document for the difference, after a mistake or later proof |
| `agreement` | POST `agreements` / `draft.prepare_agreement` | Version of a [recurring agreement](#recurring-agreements), or of the terms a platform or partner statement is checked against |
| `evidence.attach` | POST `evidence` / `draft.attach_evidence` | Bind a protected file to a record |
| `evidence.link` | POST `evidence-links` / `draft.link_evidence` | Propose links between issuer observations, declarations and document lines. It changes coverage, never a balance |

[core] Warn on stale proof, excess cover, expiry or mismatched observations. Ask for a reason on custody differences, lender or restricted-fund exposure. Show the affected beneficiary and residual. Keep unproved issuer states pending. Respect access and separate human payment release.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| DOC-01 | One lifecycle for all document types, including the Proposed state | P0 |
| DOC-02 | Pack-defined statutory sub-states | P0 |
| DOC-03 | Freeze levels computed per document, with the corrections for the level offered. A registered or reported document may also be cancelled in the books at level ask for a reason, with the consequence shown [decision SWEEP-R3-1] | P0 |
| DOC-04 | Versioned amendments and typed links; drill-down across links | P0 |
| DOC-05 | Configurable number series allocated at posting, with reserved blocks for offline issue. Warn on departures from the configured legal series and track provisional issues; orders and other internal documents use an ordinary series that may have gaps, and an entity may choose gapless [decision TRD-6] | P0 |
| DOC-06 | Approval as decision tables with delegation, escalation and maker-checker | P0 |
| DOC-07 | Immutable evidence with stored extraction results | P0 |
| DOC-08 | Recurring templates producing drafts or proposals | P1 |
