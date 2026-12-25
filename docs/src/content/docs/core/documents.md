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

## Attachments and evidence

Every document can hold files, emails, images and extracted data. Evidence is immutable once the document is posted. Extraction results (fields read from a bill image, with positions and confidence) are stored beside the file so a reviewer sees what was read from where.

## Recurring and scheduled documents

Templates create drafts or proposals on a schedule: rent invoices, subscriptions, monthly accruals, standing journals, loan instalments. Each run is an ordinary document with a link to its template.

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
