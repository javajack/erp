---
title: "Open items and settlement"
description: "Bill-by-bill tracking of receivables, payables and advances, and how payments are matched."
sidebar:
  order: 7
---

Indian businesses run on credit and track it **bill by bill**. Knowing a customer owes ₹4,20,000 is not enough; the accountant needs to know which invoices, how old, and what each receipt was against. The platform keeps this as first-class data called **open items**.

## What an open item is

Any ledger line on a control account creates or settles an open item.

| Created by | Open item kind | Sign |
|---|---|---|
| Sales invoice, debit note to customer | Receivable | Debit |
| Receipt, credit note to customer, advance from customer | Customer credit | Credit |
| Purchase bill | Payable | Credit |
| Payment, credit note from supplier, debit note to supplier, advance to supplier | Supplier debit | Debit |
| Expense claim, salary, staff advance | Employee payable or receivable | Either |
| Opening balance | As migrated, with original bill date and number | Either |

A supplier credit note debits AP and credits the cost or asset and any input tax reversed. It reduces the bill or leaves a supplier debit.

Each item holds: party, entity, branch, account, document, bill reference, bill date, due date, original amount, amount settled, balance, currency, and flags (disputed, on hold, under legal action, promised date).

## Settlement

A **settlement** links debit items to credit items for an amount. It is a record of matching, separate from the journals that created the items.

~~~mermaid
flowchart LR
  I1[Invoice 101<br/>₹50,000] --- S1((settle<br/>₹50,000))
  I2[Invoice 102<br/>₹30,000] --- S2((settle<br/>₹20,000))
  R[Receipt<br/>₹70,000] --- S1
  R --- S2
  I2 -. balance ₹10,000 .-> O[Still open]
~~~

A settlement produces a journal only when matching itself has an accounting effect:

| Effect | Journal lines |
|---|---|
| Exchange difference on a foreign-currency item | Realised gain or loss |
| Cash discount allowed or received | Discount account, with tax adjustment where the law requires a credit note |
| Tax withheld by the customer | TDS receivable |
| Small difference written off within tolerance | Round-off or write-off account |
| Items on different branches under branch balancing | Inter-branch lines |

Settlements can be undone (un-allocated) while the period is open; the undo is itself recorded.

## Ways of matching

| Method | Use |
|---|---|
| Against reference | The payer says which bills; the classic "against ref" |
| New reference | The document itself is the bill |
| Advance | Money before the bill; matched when the bill arrives |
| On account | Money received with no instruction; sits unallocated until matched |
| Oldest first | Automatic allocation to the oldest open bills |
| Suggested | The platform proposes matches from amount, reference text, remitter, UPI or virtual-account identifiers; an agent can accept within policy |

These map directly onto the bill-wise practice accountants already use, so migrated outstanding lists keep their meaning.

## What open items power

| Capability | Built on |
|---|---|
| Ageing by bill date or due date, by branch, salesperson or any dimension | Item dates and balances |
| Customer and supplier statements | Items and settlements in date order |
| Collections worklist and reminders | Overdue items with promise dates and dispute flags |
| Credit control | Open balance and overdue days checked against the party's limit when a new invoice is posted |
| Overdue interest | Rule per party or group applied to overdue items |
| Payment proposals | Items due within a horizon, net of debit notes and advances, grouped by bank and priority |
| Supplier payment deadlines set by law | Due date derived from a statutory rule where the supplier qualifies; see the [company law pack](/compliance/company-law-and-entities/) |
| Cash-basis view | Recognition when items settle |
| Cash-flow forecast | Expected dates of open items adjusted by each party's payment history |

## Netting and group settlement

- **Contra**: where a party is both customer and supplier, receivable and payable items can be set off by a contra settlement with a journal between the two control accounts.
- **Central payment**: one entity or branch pays on behalf of another; the settlement spans branches or entities and the engine adds inter-branch or inter-company lines.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| OPN-01 | Open item created for every control-account line, with bill reference and due date | P0 |
| OPN-02 | Many-to-many settlement with partial amounts and undo | P0 |
| OPN-03 | Settlement journals for exchange difference, discount, withholding and tolerance write-off | P0 |
| OPN-04 | Against-reference, advance, on-account, oldest-first and suggested matching | P0 |
| OPN-05 | Ageing, statements, credit control and collections worklist from open items | P0 |
| OPN-06 | Overdue interest rules | P1 |
| OPN-07 | Payment proposals | P1 |
| OPN-08 | Contra and central-payment settlements | P1 |
| OPN-09 | Opening open items migrated with original dates and numbers | P0 |
