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
  Approved --> Posted: number allocated, journal written
  Posted --> Cancelled: reversal journal, if still allowed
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
| 1 Registered | A statutory identifier is issued (for example an invoice reference number) and its cancellation window has passed | No | No | Credit or debit note |
| 2 Reported | Included in a filed return | No | No | Credit or debit note in a later period; amendment tables of the return |
| 3 Period-locked | Accounting period closed | No | No | Adjustment in the current period, or reopen with approval |
| 4 Audited | Year signed off | No | No | Prior-period item in the current year |

The platform computes the level and offers only the legal correction. An agent asking to "fix invoice 42" receives the allowed options for that invoice's level.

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
- Each document line keeps a stable identifier across versions. Versions are compared by that identifier, never by row position. [gap GD-C-026]
- Links are typed: created-from, amends, adjusts, settles, reverses, mirrors (the counterparty's copy), evidence (attached source such as a scanned bill or bank line).
- Any figure in any report can be followed down to documents and across their links.

## Numbering

| Rule | Detail |
|---|---|
| Series scope | Per entity, registration, branch, document type and fiscal year, as configured |
| Pattern | Prefix, branch code, year, running number, suffix; pack validates legal limits such as maximum length and allowed characters |
| Allocation | At posting, never at draft, so drafts and rejected documents leave no gaps |
| Gaps | Not possible in legal series; cancelled numbers are retained and reported |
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

Templates create drafts or proposals on a schedule: rent invoices, subscriptions, monthly accruals, standing journals, loan instalments. Each run is an ordinary document with a link to its template.

## Detailed rules

### Settlement status of invoices

Every posted invoice and bill must have one derived **settlement status**, kept apart from the document state and never entered by a person. It is the first line that applies: [gap GD-A-001]

| Order | Status | Applies when |
|---|---|---|
| 1 | Internal transfer | The counterparty is an internal party representing the billing entity itself |
| 2 | Overdue | Outstanding is above zero and past due (below) |
| 3 | Partly paid | Outstanding is above zero and below the invoice total |
| 4 | Unpaid | Outstanding is above zero |
| 5 | Credit note issued (sales) or debit note issued (purchases) | The document is not itself a return and a posted return is linked to it |
| 6 | Return | The document is a return |
| 7 | Paid | Outstanding is zero or below |

- Outstanding is rounded to currency precision before the tests. The invoice total is the rounded total, or the grand total where total rounding is off, in the currency of the party balance.
- A document is past due when any [instalment](/core/open-items/#instalments-and-overdue) due before today still has a balance, even if its final due date is later; without a payment schedule it has one instalment, on its due date. A point-of-sale sale is also past due when its due date is before today.
- A sales invoice that is unpaid, partly paid or overdue and has been discounted with a lender whose discounting is disbursed (not yet settled) must also show "and discounted".
- The status must be recomputed on posting, on every settlement and un-allocation, when a note against the document is posted or cancelled, when its discounting changes, and by a daily job for documents that have become overdue. It is a view over posted data and changes no journal. [gap GL-B-012]

### Cancelling a posted document

Cancelling must undo everything that depends on the document, in one transaction. All refusals are checked first; if any later step fails, nothing changes and the message names the record to deal with first. In order: [gap GD-A-004]

1. Release every settlement against the document: each counterpart item gets its balance or unallocated amount back, advance totals on orders are recalculated, and each release is recorded. Releasing follows the period rule for un-allocation in [Open items](/core/open-items/#settlement). [gap GL-A-075]
2. Reverse every journal the system generated because of the document: credit or debit note journals, exchange difference journals and the netting journal between a party's customer and supplier balances. Notes and journals entered by people are not touched. The same cascade applies when a document is amended. [gap GL-A-076]
3. Remove the document from every bank statement line matched to it. The line recomputes its unallocated amount and status and loses its clearance date. A line split across several documents keeps the others. The user must be allowed to change each affected line, otherwise the cancellation is refused. [gap GL-A-094]
4. Post the reversal of the document's own journals.

Releasing settlements on cancel is an entity setting, on by default, with a separate setting for advances held against sales and purchase orders. Only an accountant with configuration rights may change them; changes are dated and audited. With the setting off, a settled document cannot be cancelled until a user un-allocates it.

| Document | Further effects | Refused when |
|---|---|---|
| Sales invoice or credit note | Gift-voucher and loyalty entries are reversed (a return restores the original's earnings); coupon use is released; withholding entries are cancelled; time-sheet and inter-company links are removed | Points it earned have been redeemed; it is included in a posted day-close or consolidated sale (cancel that first); it is not a return and a linked order is closed or on hold |
| Purchase bill or supplier note | Withholding entries are cancelled; asset records created from it are undone; the inter-company link is removed; stock is reversed by the [system that owns it](/core/external-subledgers/) | It is not a return and a linked order is closed or on hold |
| Receipt or payment | Settlements, exchange journals and bank matches as above | A release in step 1 cannot be completed |
| Journal | Settlements, exchange journals and bank matches as above; amounts that had been moved from an order advance return to the order; balances of the related payment requests are restored | A release in step 1 cannot be completed |

Two further refusals apply: [gap GD-C-021]

- With automatic release on, a payment that holds a negative allocation against the document and also references other documents blocks the cancellation. The user cancels and amends that payment first. For a linked return, the test is made against the original invoice.
- A credit note against a sale with deferred revenue cannot be cancelled while any recognition, including a draft recognition journal, is booked against the original lines it returns. That recognition must be cancelled or deleted first. [gap GL-A-017]

### Correcting the coding of a posted document

A wrong account or dimension on a posted document (cost centre and project included) must be corrected by reverse-and-repost through the document, never by editing. The user must give a reason, which is stored with the reversal and the new journal. [gap GL-A-018]

- It is allowed while the posting period is open. The document keeps its number and figures.
- The system must compare what returns report before and after. If any figure or detail in a filed return would differ, it refuses and offers the correction for the document's freeze level. [gap GD-B-006]
- It is refused if any line of the document carries a deferred revenue or deferred expense schedule, unless the schedule's recognition journals are reversed with it ([reverse-and-repost](/core/posting-engine/#reverse-and-repost)); otherwise use a reclassification journal.
- The document types that may be reposted this way are an entity setting (default: sales invoice, purchase bill, journal, receipt, payment), changed only by the entity's finance administrator, with the change dated and audited.

### Returns, credit and debit notes

A return that names its original must satisfy all of these, or posting is refused with the failed test: [gap GL-C-034]

| Test | Rule |
|---|---|
| Original | Posted, not cancelled, same entity and same type of trade (sale or purchase) |
| Party and control account | Same as the original |
| Currency and exchange rate | Exactly those of the original |
| Posting date and time | Not earlier than the original's; identical is accepted; a missing time counts as midnight |
| Quantities | Not positive; zero is accepted |
| Rates | Not negative, unless the entity setting for negative rates on that side (sales or purchases) allows it |

A return without a reference to an original must carry an explicit reason.

### Validation

- A line with zero quantity is refused, except on returns and debit notes and on unit-price lines of orders and quotations. A negative quantity is refused on a document that is not a return or debit note. [gap GL-C-037]
- Every validation must run again on every change to a record, including changes allowed after posting. For example, editing the fee or currency of an accepted bank statement line repeats the fee and currency checks. [gap GL-C-056]

### Due date limit

- A due date earlier than the posting date (sales) or the supplier's bill date (purchases; posting date if none) is refused. The same day is accepted.
- Where payment terms give a latest due date, counted in calendar days, a due date on that day passes. A later one is refused unless the user holds the entity's credit controller role, who gets a warning showing the excess days. With no role configured, nobody may exceed it. The setting is dated and audited.
- Returns, point-of-sale sales and documents that are set to ignore default terms skip the terms limit. [gap GL-C-043]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| DOC-01 | One lifecycle for all document types, including the Proposed state | P0 |
| DOC-02 | Pack-defined statutory sub-states | P0 |
| DOC-03 | Freeze levels computed per document, with only legal corrections offered | P0 |
| DOC-04 | Versioned amendments and typed links; drill-down across links | P0 |
| DOC-05 | Configurable number series allocated at posting, gapless, with reserved blocks for offline issue | P0 |
| DOC-06 | Approval as decision tables with delegation, escalation and maker-checker | P0 |
| DOC-07 | Immutable evidence with stored extraction results | P0 |
| DOC-08 | Recurring templates producing drafts or proposals | P1 |
