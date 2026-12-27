---
title: "Open items and settlement"
description: "Bill-by-bill tracking of receivables, payables and advances, and how payments are matched."
sidebar:
  order: 7
---

Indian businesses run on credit and track it **bill by bill**. Knowing a customer owes ₹4,20,000 is not enough; the accountant needs to know which invoices, how old, and what each receipt was against. The platform keeps this as first-class data called **open items**.

## What an open item is

Any ledger line on a control account creates or settles an open item, with the manual journal case below [decision CORE-10]. The other exception is salary payable where the entity keeps it as a total instead of per employee (the default): its lines carry no party, no open item is kept per employee, and the per-employee detail is in the payroll register. [decision PAY-1]

A manual journal line without its party on an employee control account, or on another party control account that is not receivable or payable, creates no open item until assigned. It is shown as an unallocated item on the control account reconciliation. [decision CORE-10]

A receivable or payable line that lands on the unassigned postings account (where a line goes when its account cannot be resolved) has no open item. Reassigning it is a correction journal, which creates the open item with the original document date and due date. [decision CORE-15] Until then the document's [settlement status](/core/documents/#settlement-status-of-invoices) is "Unassigned", never "Paid". [decision CORE-15]

| Created by | Open item kind | Sign |
|---|---|---|
| Sales invoice, debit note to customer | Receivable | Debit |
| Receipt, credit note to customer, advance from customer | Customer credit | Credit |
| Purchase bill | Payable | Credit |
| Payment, credit note from supplier, debit note to supplier, advance to supplier | Supplier debit | Debit |
| Expense claim, salary, staff advance | Employee payable or receivable | Either |
| Opening balance | As migrated, with original bill date and number | Either |

A supplier credit note debits AP and credits the cost or asset and any input tax reversed. It reduces the bill or leaves a supplier debit.

A credit or debit note linked to an earlier invoice must state which of two things it does: reduce that invoice's balance (the default), or stand as its own open item. The choice is shown on statements. [gap GD-A-043] A note that reduces the invoice does so only up to the invoice's open balance. Any excess must stay as a separate open item on the note; the invoice balance must not turn negative. [gap GL-C-036]

Each item holds: party, entity, branch, account, document, bill reference, bill date, due date, original amount, amount settled, balance, currency, and flags (disputed, on hold, under legal action, promised date).

Where a party is posted in more than one currency (allowed with a warning by default; the setting [several currencies per party](/core/dimensions-and-books/#one-currency-per-party) may set stop) [decision SWEEP-R3-6], open items, balances, statements and revaluation are kept per party and currency. [decision CORE-2]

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
| Small difference written off, within tolerance or above it with a reason [decision SWEEP-R3-13] | Round-off or write-off account |
| Items on different branches under branch balancing | Inter-branch lines |

Settlements can be undone (un-allocated) while the period is open; the undo is itself recorded.

- A settlement and its undo must be separate appended records that never rewrite each other or a posted line, and links on posted rows are never cleared or redirected. An undo must reverse any journal the settlement posted. [gap GL-B-015] [gap GD-B-007]
- Every settlement and undo must record its effective date, the time it was recorded and who made it. This includes later allocation of money already received or paid, and later application of a credit or debit note, which follow the same rules as any other settlement. [gap GD-A-021]
- Cancelling a document, or any other true reversal of a journal (but not an amendment that keeps the party, covered below [decision CORE-3]), must undo, in the same transaction, every settlement of the open items that journal created or settled. The counterpart items reopen, and the undo takes the reversal date. [gap GL-A-016] [decision CORE-3]
- An amendment that keeps the party keeps its payments allocated up to the new amount. Any excess becomes an unallocated advance. [decision CORE-3] Exchange difference journals are reversed only for payments that are released; for payments that stay allocated they stay. [decision CORE-3]
- A coding correction ([reverse-and-repost](/core/posting-engine/#reverse-and-repost)) keeps its payments allocated. In the same transaction the settlements move to the new journal, with the same amounts and effective dates. The move is recorded as new records; no earlier record or posted line is rewritten. [decision CORE-3]
- A settlement dated in a closed or locked period may be un-allocated on its own; the undo is dated in the first open period, unless the actor has the right to post in the closed one. [decision SWEEP-R1-2] When a document whose item was settled there is cancelled or otherwise truly reversed, the reversal and the undo are dated in an open period, so balances as at any date in the closed period do not change. [gap GL-B-014] [decision CORE-3]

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
- **Automatic netting**: an entity may link a party's two sides (or two records of one business) and name one side as primary. The setting is off by default; a user with accounting configuration permission changes it, and the change is dated and audited. When on, posting an invoice on the secondary side with a non-zero balance moves that balance to the primary side by a system journal on the invoice's posting date, recorded as a settlement. Amounts are rounded to the currency's precision at posting-date rates. A missing rate does not stop the posting: the rules for [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate) apply [decision CORE-1]. Invoices on the primary side are not moved. [gap GL-A-071] The link must be an effective-dated, audited record naming the primary side. Each customer or supplier side may belong to at most one active link, on either side of it, and a second is refused. Ending a link does not move balances already netted. [gap GP-A-040]
- The netting settlement must be undone, and its journal reversed, when the invoice is cancelled or reversed. Cancellation of either side must never leave the transfer standing. [gap GD-A-015] A coding correction is not a cancellation: the settlement moves to the new journal. [decision CORE-3]

## Detailed rules

### Instalments and overdue

- An open item must carry one or more instalments. Each has its own due date, amount, amount paid, discount taken and balance. Settlement, ageing, reminders and discounts work on instalments. The item balance must always equal the sum of its instalment balances. A settlement records what it took from each instalment, and undoing it restores exactly that. [gap GD-A-029]
- A payment against a bill that names no instalment must be spread over them earliest due date first, then lowest sequence number. An undo takes amounts back only from the instalments that settlement recorded. [gap GL-A-068]
- An instalment is overdue when its due date is before the as-of date and its balance is above zero. An instalment due on the as-of date is not overdue. A bill is overdue when any instalment is, so a part-overdue bill appears on collection lists with only its overdue amount. [gap GL-A-069]
- The overdue test must round each instalment balance to the currency's precision before comparing it with zero, and the overdue amount is the sum of those rounded balances. A document without a payment schedule, such as a counter sale, has one instalment for its payable total (the rounded total where it is rounded) on its due date. [gap GL-C-042]

### Balance and status

- At posting, the open balance of an invoice must be: amount payable (the rounded total, or the grand total where there is no rounding), less advances applied, less write-off, less money tendered with the invoice, plus change returned. It is computed in the document currency when the party account is kept in that currency, and otherwise in the functional currency from the rounded functional total. It is rounded to that currency's precision and is not floored at zero: a negative result is credit owed to the party. [gap GD-C-005]
- Tenders in the document currency are converted at the document rate. Change arises only on a sale that is not a return, when tenders plus write-off exceed the amount payable, and needs a change account. [gap GD-C-005] Where none is set, the line posts to the unassigned postings account and an exception is raised. [decision CORE-15]
- The balance and status of an item must be derived again from the settlement records after every settlement or undo, and never typed in. An invoice or bill, including a credit or debit note, takes the [settlement status](/core/documents/#settlement-status-of-invoices) defined for documents. Any other item takes the first that applies: overdue; partly paid (balance above zero and below the original); unpaid (balance equals the original); paid (no balance). [gap GL-A-072]
- Some documents create no open item of their own: an invoice where the entity is its own counterparty (an internal transfer), which must not post to a trade control account; and a linked return set to reduce its invoice, whose amount settles that invoice in the same transaction up to the open balance. [gap GL-C-038]
- The advance status of a sales or purchase order must be derived, not typed. The amount paid is the larger of the advances settled against the order and the amount paid on its payment requests; the two are not added. With nothing paid, a sales order shows not requested or requested, and a purchase order not initiated or initiated. Otherwise it is partly paid, or fully paid once the paid amount, rounded to the currency's precision, reaches the order total. [gap GL-C-047]

### Which items may settle which

| Item | May be settled against |
|---|---|
| Receivable (invoice, debit note, refund to customer) | Customer credit of the same party |
| Payable (bill, refund from supplier) | Supplier debit of the same party |
| Employee payable | Employee receivable of the same employee |
| Opening item | As the kind it was migrated as |
| Receivable against payable | Contra settlement only |
| Items of other party types (for example a shareholder) | Journal-created items of the same party |

Any other pair must be refused, with a message that lists the allowed choices. [gap GD-A-026]

### Allocation limits

- Every settlement request must carry the balance version of each source and target item that it was computed from. If any has changed, the whole request is refused as stale and the user must fetch the items again. [gap GD-A-007]
- Over-allocation is tested at three levels, naming the row and the limit: per target document, adding all rows of one request against it; per instalment; and per payment request, where a row linked to a request is compared with the request's balance. [gap GD-A-020] It is a check at level warn: the allocation is capped at the limit and the excess stays as an unallocated advance, so no document is ever settled for more than it is worth. [decision SWEEP-OI-2] In the same way, a [journal line that refers to an order or invoice](/workflows/journals-and-adjustments/#lines-that-refer-to-a-document) and goes above the order total or the open balance is a check at level warn. If the user goes on, the excess becomes an unallocated advance (money held for the party and not yet set against a bill). [decision SWEEP-R4-7]
- A later allocation takes from the source's unallocated balance. The source must be re-read inside the posting transaction. An allocation that is negative before rounding is refused first. Then the allocation and the unallocated balance are both rounded to the currency's configured precision; a larger allocation is refused, showing the attempted and available amounts, and an equal one passes. A source with no remainder closes and is not deleted. [gap GL-A-074] [gap GL-C-048] [gap GL-C-049]
- A part allocation of a foreign-currency item takes functional value equal to the allocated amount times the item's rate, rounded to functional precision. The remainder keeps the original functional value less that. The last allocation takes all that remains, so the parts always add up to the original. [gap GL-C-046]

### Unallocated amount and difference on a payment

- The unallocated amount of a receipt or payment must be computed as below. It is zero when there is no party and for a transfer between own accounts. [gap GL-A-077]

| Step | Rule |
|---|---|
| Value given to the party | Functional amount through bank or cash, plus what the customer deducted (receipt), or plus what was withheld or allowed to us (payment) |
| Less | Functional amount allocated, at the payment's rate |
| Less | Tax included in the amount (a tax added counts as positive, a tax deducted as negative) |
| Floor | Zero |
| Convert | Divide by the payment's rate and round to the party currency's precision |

- The difference on a payment is what is left of the functional value of allocations plus unallocated amount, compared with the bank or cash amount, after included taxes, deductions (each in a functional-currency account) and round-off. Exchange differences on allocated items post as their own lines. A difference left after that, above the [round-off bound](/core/posting-engine/#round-off-and-conversion-residue), may be placed on a line to the unassigned postings account if the user chooses, with a reason; an API caller may ask for the same. The journal still balances. Without that choice the payment is returned for correction. [gap GD-C-006] [decision SWEEP-R3-9]

### Exchange differences

- When a foreign-currency advance is applied to an invoice, the realised difference for each allocation is: round(allocation × advance rate) less round(allocation × invoice rate), in functional currency. It applies only when the invoice is in a foreign currency and the party account is kept in that currency, and the two rates differ. A positive result is a gain on a receivable and a loss on a payable. [gap GL-C-044]
- A difference journal must belong to the settlement that caused it. It is posted once per settlement and reversed whenever that settlement is undone or its source is reversed. [gap GD-A-031] A coding correction does neither: the settlement moves to the new journal and keeps its difference journal. [decision CORE-3]
- Setting a credit or debit note against its invoice is a settlement. Where the two rates differ, it posts its own exchange difference journal, dated as the entity's [setting for the date of an exchange difference journal](/core/configuration-model/#settings-that-affect-money) says. Undoing the settlement reverses that journal through the recorded link, never by searching for journals that look alike. It is refused if the note no longer has the balance to be allocated. [gap GL-A-079]

### Effective date of a settlement

A setting per entity decides the date on which a later settlement takes effect. [gap GL-C-050]

| Option | Effective date |
|---|---|
| Later of invoice date and payment date (default) | The later of the two |
| Payment date | The payment's posting date |
| Date of matching | The day the match is made |

A user with accounting configuration permission may change the setting; the change is dated and audited. A date that falls in a closed or locked period, or is covered by a year-end close, is never refused. An actor with the right to post there (an access permission) posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note. [gap GL-C-050] [decision SWEEP-R3-11]

### Advances at invoice time

- When an invoice is prepared, the platform must offer the party's open advances: first those linked to the orders on the invoice, then other unallocated ones, each group oldest first. A setting on the invoice limits the offer to order-linked advances. Each takes the smaller of the amount still to be covered and its own balance; allocation stops at zero. Returns are offered none. [gap GL-A-062]
- The advances applied, each rounded and the sum rounded again, must not exceed the invoice's amount payable less write-off. It is compared in the party account currency; a larger total is refused, showing the currency and the maximum. [gap GL-C-045]

### Cash discount

- An early-payment discount applies only if the payment's reference date (else its posting date) is on or before the instalment's discount deadline, the instalment has a balance and no discount has been taken on it. A percentage is taken on the instalment amount; a fixed discount is that amount. The discount used is at most the smaller of the remaining discount and the amount allocated. The settlement records money and discount separately, and undo or reversal restores both and reverses the discount journal and any credit note. [gap GD-A-028] A coding correction is neither: the settlement and its discount stay. [decision CORE-3]
- A discount that reduces tax must be given through a credit note; without one the whole discount is commercial, goes to the discount account and leaves tax accounts untouched. [gap GD-B-010]

### Write-off and tolerance

- Write-off within tolerance needs limits set per currency and party type, both as an amount and as a percentage of the document. The default is zero. A write-off within both limits posts without a reason or approval. Above either, it is a check at level ask for a reason by default; the entity may set ask for approval. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R3-13] A user with accounting configuration permission sets the limits; changes are dated and audited. [gap GD-C-007]
- A write-off must not exceed, in absolute value, the document total. It needs an income or expense leaf account of the entity, and any cost centre on it must be a leaf of the same entity. On a bill paid at entry, payment plus write-off must not exceed the total. [gap GD-C-007]
- A counter profile may set a limit for automatic write-off on consolidated counter-sale invoices. If the absolute balance is within a non-zero limit, the platform writes it off with an explicit line; no other document is written off automatically. [gap GL-C-038]

### Suggested matching

- Proposing the party for a bank line must try identifiers first: bank account number or IBAN, UPI handle or virtual account, against party bank records and then employee records. Name and description matching runs only if no identifier matches and the entity has enabled it (off by default). A name match needs a score above a configurable threshold (default 80 on a 0 to 100 scale) and a single best candidate; a tie proposes nobody. A name match must be confirmed by a person, or by an agent within its policy, before it is used to settle. A party already chosen on the line is not replaced. [gap GL-A-101]

### Scheduled matching

- Automatic matching of waiting payments is off by default. When on, it runs on a schedule (default every 15 minutes, allowed 1 to 59), taking at most a set number of queue entries per cycle (default 5, allowed 5 to 100), newest first and one per combination of entity, party, control account and advance account. Only one run per combination may be queued or running; the check and the start must be one atomic step. A paused or failed run resumes where it stopped, and idempotency keys stop any settlement being made twice. A user with accounting configuration permission changes these settings; changes are dated and audited. [gap GL-A-078]
- In a bulk allocation run, each item is the unit that succeeds or fails by default, so one failure does not hold back the rest. The caller may ask for all-or-nothing for a batch. [decision CORE-11]

### Reminder notices

- A reminder notice must be a record of the instalments it chases and any charge it adds, with a status of unresolved or resolved. It is reviewed whenever a chased balance changes: it resolves when nothing it chases is overdue and its charge is collected, and reopens when a reversal makes an amount overdue again. A waiver resolves it by hand and stays while nothing it chases is overdue. An earlier notice with only its charge unpaid is also resolved by a later notice (dated no earlier) to the same customer, in the same currency, that covers all its instalments with at least the same charge and is itself fully paid. The earlier notice records its successor. [gap GL-A-070]
- Every row of a notice is tested as below. A row that fails is left off the notice and listed in a warning; the notice posts with the rows that pass, and is not posted only if no row passes. [gap GP-A-022] [decision SWEEP-OI-1]

| Test | Rule |
|---|---|
| Invoice | Posted, not cancelled, not a return, of the same party, entity and currency as the notice [gap GP-A-022] |
| Instalment | Belongs to that invoice, its terms agree with the schedule, and it appears only once on the notice [gap GP-A-022] |
| Due | Due strictly before the notice date [gap GP-A-022] |
| Amount | Above zero and not above the current balance of the instalment; the rows of one invoice together not above its balance. Equal passes [gap GP-A-022] |

- Each row must carry its reminder level: one plus the number of rows for the same invoice and instalment on notices posted earlier and not cancelled, resolved ones included. The level is fixed at posting. A policy may select text, fee and escalation by level. [gap GP-A-023]
- Cancelling a notice must, in the same transaction, cancel each uncollected charge document it raised, or credit it instead, with tax as the rule pack in force requires. A locked period or a signed-off year does not bar the cancellation: it follows the [period rule](/core/ledger-kernel/#period-locks-k5). [decision SWEEP-R1-2] A registered or reported charge document may be cancelled in the books at level ask for a reason, with the consequence shown, or credited instead [decision SWEEP-R3-1]. Where any of its charges has been collected, cancelling is a check at level ask for a reason that names the receipt; if the user goes on, each collected charge document is cancelled or credited in the same way, the receipt is released from it and the collected amount becomes an unallocated customer credit, so it counts once. [gap GP-C-014] [decision SWEEP-WF-19]

### Opening items

- Opening invoices may be loaded in bulk against a temporary opening account. They post no stock or counter-sale effect. An amount of zero is refused; a negative amount creates an item of the opposite side. A party that does not yet exist may be created only after a person reviews and accepts it. The batch is not all-or-nothing: it commits as the resumable, idempotent job in [Migration and onboarding](/platform/migration-and-onboarding/), lists each refused row in the rejection log and must tie out to the control accounts. [gap GD-A-057]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| OPN-01 | Open item created for every control-account line, with bill reference and due date, except salary payable kept as a total [decision PAY-1] and a manual journal line without its party, until it is assigned [decision CORE-10] | P0 |
| OPN-02 | Many-to-many settlement with partial amounts and undo | P0 |
| OPN-03 | Settlement journals for exchange difference, discount, withholding and tolerance write-off | P0 |
| OPN-04 | Against-reference, advance, on-account, oldest-first and suggested matching | P0 |
| OPN-05 | Ageing, statements, credit control and collections worklist from open items | P0 |
| OPN-06 | Overdue interest rules | P1 |
| OPN-07 | Payment proposals | P1 |
| OPN-08 | Contra and central-payment settlements | P1 |
| OPN-09 | Opening open items migrated with original dates and numbers | P0 |
