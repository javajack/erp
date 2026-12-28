---
title: "Open items and settlement"
description: "Bill-by-bill tracking of receivables, payables and advances, and how payments are matched."
sidebar:
  order: 7
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

Indian businesses run on credit and track it **bill by bill**. Knowing a customer owes ₹4,20,000 is not enough; the accountant needs to know which invoices, how old, and what each receipt was against. The platform keeps this as first-class data called **open items**.

## What an open item is

[review S1-33] A line on a bill-tracked control (trade, advances, employee or explicitly configured) creates or settles an open item, with the manual journal case below [decision CORE-10]. The other exception is salary payable where the entity keeps it as a total instead of per employee (the default): its lines carry no party, no open item is kept per employee, and the per-employee detail is in the payroll register. [decision PAY-1]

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

[review S1-33] Identify by tenant, entity, book, immutable origin line and item ordinal. Store side separately from positive amounts in document, account and functional currencies. Link instalment IDs and schedule revision. Derive outstanding magnitudes from append-only applications, undo and transfer records. Track debit-positive signed totals for reconciliation. Bank, tax and asset references use their own registers.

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

[review S1-34] Allow undo under the period rule below. For a customer deduction debit evidenced TDS receivable, discount or approved loss and credit AR. For a supplier discount debit AP and credit discount received or the related cost. Apply each control leg once. For cross-branch AR debit the collecting branch's AR and credit the invoice branch's AR, with reciprocal due balances under full balancing. For AP mirror the sides. Skip any leg already recorded with the payment.

- A settlement and its undo must be separate appended records that never rewrite each other or a posted line, and links on posted rows are never cleared or redirected. An undo must reverse any journal the settlement posted. [gap GL-B-015] [gap GD-B-007]
- Every settlement and undo must record its effective date, the time it was recorded and who made it. This includes later allocation of money already received or paid, and later application of a credit or debit note, which follow the same rules as any other settlement. [gap GD-A-021]
- Cancelling a document, or any other true reversal of a journal (but not an amendment that keeps the party, covered below [decision CORE-3]), must undo, in the same transaction, affected applications on cancelled source items exactly once. Follow dependent allocations in reverse order and leave other pairs intact. The counterpart items reopen, and the undo takes the reversal date. [gap GL-A-016] [decision CORE-3] [review S1-35]
- An amendment that keeps the party carries compatible applications in effective-date then ID order up to each new balance by appended transfer. Release incompatible currency or party allocations to their original owners. For a partial release unwind only its recorded shares. If retained carrying amounts change, post the linked FX delta. Any excess becomes an unallocated advance. [decision CORE-3] Exchange difference journals are reversed only for payments that are released; for payments that stay allocated they stay. [decision CORE-3] [review S1-35]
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

[review S1-36] Give the owner a daily shortfall list and the accountant a bill drill-down by beat, broker, town, site, traveller, member, season and collector. Show disputed amounts, deductions, promised dates, broken promises and delivery evidence. Keep contractual, statutory and expected dates separate. Combine likely receipts with supplier, tax, payroll and payout dates by currency. Show daily low cash and customer funding cost using dated outstanding × annual assumption × days / declared day basis. Offer a scoped invoice-financing export, tracking assignment, proceeds and recourse separately from debtor payment.

## Netting and group settlement

- **Contra**: where a party is both customer and supplier, receivable and payable items can be set off by a contra settlement with a journal between the two control accounts.
- **Central payment**: one entity or branch pays on behalf of another; link separate local settlements. Payer debits due from beneficiary and credits bank. Beneficiary debits AP and credits due to payer on acceptance. One party cannot clear another entity's item directly. [review S1-37]
- **Automatic netting**: an entity may link a party's two sides (or two records of one business) and name one side as primary. The setting is off by default; a user with accounting configuration permission changes it, and the change is dated and audited. When on, posting an invoice on the secondary side with a non-zero balance moves that balance to the primary side by a system journal on the invoice's posting date, recorded as a settlement. Amounts are rounded to the currency's precision at posting-date rates. A missing rate does not stop the posting: the rules for [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate) apply [decision CORE-1]. Invoices on the primary side are not moved. [gap GL-A-071] The link must be an effective-dated, audited record naming the primary side. Each customer or supplier side may belong to at most one active link, on either side of it, and overlapping instructions warn and await selection before automatic matching. Ending a link does not move balances already netted. [gap GP-A-040] [review S1-37]
- The netting settlement must be undone, and its journal reversed, when the invoice is cancelled or reversed. Cancellation of either side must never leave the transfer standing. [gap GD-A-015] A coding correction is not a cancellation: the settlement moves to the new journal. [decision CORE-3]

[review S1-37] Show gross exposures and set-off authority. For AP against AR debit AP and credit AR for the matched amount. A transfer without an offsetting bill opens the same residual on the primary control, with original due date, currency and source. Keep currencies separate unless an explicit conversion journal bridges both.

## Detailed rules

### Instalments and overdue

- An open item must carry one or more instalments. Each has its own due date, amount, amount paid, discount taken and balance. Settlement, ageing, reminders and discounts work on instalments. The item balance must always equal the sum of its instalment balances. A settlement records what it took from each instalment, and undoing it restores exactly that. [gap GD-A-029]
- A payment against a bill that names no instalment must be spread over them earliest due date first, then lowest sequence number. An undo takes amounts back only from the instalments that settlement recorded. [gap GL-A-068]
- An instalment is overdue when its due date is before the as-of date and its balance is above zero. An instalment due on the as-of date is not overdue. A bill is overdue when any instalment is, so a part-overdue bill appears on collection lists with only its overdue amount. [gap GL-A-069]
- The overdue test must round each instalment balance to the currency's precision before comparing it with zero, and the overdue amount is the sum of those rounded balances. A document without a payment schedule, such as a counter sale, has one instalment for its payable total (the rounded total where it is rounded) on its due date. [gap GL-C-042]

[review S1-134] Keep delivery, acceptance, objection, resolution, invoice and agreed dates separately with supplier classification evidence and dated pack result. Show the commercial due date beside any earlier statutory deadline, exposure, interest and tax adjustment review. Age gross dues and available credits separately. For an as-of statement replay only recorded events through its cut that are effective by that date. Split interest at each principal, rate, waiver or policy change. Default contractual interest to simple daily accrual on overdue principal from the day after the due date up to and including the day of payment, the same day count as [reminder charges](/workflows/sales-and-receivables/). Store day basis, compounding policy, rounded amounts and notice links. A recalculation produces a linked difference.

### Balance and status

- At posting, the open balance of an invoice must be: amount payable (the rounded total, or the grand total where there is no rounding), less advances applied, less write-off, less money tendered with the invoice, plus change returned. It is computed in the document currency when the party account is kept in that currency, and otherwise in the functional currency from the rounded functional total. It is rounded to that currency's precision. Split a negative result into zero invoice balance and a separate credit for the excess. Represent every subtraction as one application against gross, including deductions already posted. Do not subtract it again on replay. [gap GD-C-005] [review S1-38]
- Tenders in the document currency are converted at the document rate. Change arises only on a sale that is not a return, when advances applied plus tenders and write-off exceed the amount payable, and needs a change account. [gap GD-C-005] Where none is set, the line posts to the unassigned postings account and an exception is raised. [decision CORE-15] [review S1-38]
- The balance and status of an item must be derived again from the settlement records after every settlement or undo, and never typed in. An invoice or bill, including a credit or debit note, takes the [settlement status](/core/documents/#settlement-status-of-invoices) defined for documents. Any other item takes the first that applies: overdue; partly paid (balance above zero and below the original); unpaid (balance equals the original); paid (no balance). [gap GL-A-072]
- Some documents create no open item of their own: an invoice where the entity is its own counterparty (an internal transfer), which must not post to a trade control account; and a linked return set to reduce its invoice, whose amount settles that invoice in the same transaction up to the open balance. [gap GL-C-038]
- The advance status of a sales or purchase order must be derived, not typed. The amount paid is the sum of distinct confirmed payment shares linked through advances or payment requests, net of reversals. Count a shared receipt once and show unmatched evidence separately. With nothing paid, a sales order shows not requested or requested, and a purchase order not initiated or initiated. Otherwise it is partly paid, or fully paid once the paid amount, rounded to the currency's precision, reaches the order total. [gap GL-C-047] [review S1-38]

### Which items may settle which

| Item | May be settled against |
|---|---|
| Receivable (invoice, debit note, refund to customer) | Customer credit of the same party |
| Payable (bill, refund from supplier) | Supplier debit of the same party |
| Employee payable | Employee receivable of the same employee |
| Opening item | As the kind it was migrated as |
| Receivable against payable | Contra settlement only |
| Items of other party types (for example a shareholder) | Journal-created items of the same party |

[review S1-39] Warn on other pairs. Offer a documented balanced transfer between authorised parties, or retain the amount on account. Keep the original payer and beneficiary distinct. [gap GD-A-026]

### Allocation limits

- Every settlement request must carry the balance version of each source and target item that it was computed from. On a version change warn, refresh the shares and return the revised proposal before committing. Never reuse spent capacity. [gap GD-A-007]

[review S1-40] Use the [command contract](/core/posting-engine/#command-contract). Lock sources, requests, instalments and targets in stable order. Sum all simultaneous demands per resource including discounts. Check availability at the proposed effective date and every subsequent affected balance, counting reservations once. Before both sides exist, show a pending application and preserve the advance. Insert pair ID, item versions, both currency shares, functional carrying amounts, date and effect IDs with the journal. Uniquely reference the original on undo. Return changed balances and a refreshed proposal on conflict.
- Over-allocation is tested at three levels, naming the row and the limit: per target document, adding all rows of one request against it; per instalment; and per payment request, where a row linked to a request is compared with the request's balance. [gap GD-A-020] It is a check at level warn: the allocation is capped at the limit and the excess stays as an unallocated advance, so no document is ever settled for more than it is worth. [decision SWEEP-OI-2] In the same way, a [journal line that refers to an order or invoice](/workflows/journals-and-adjustments/#lines-that-refer-to-a-document) and goes above the order total or the open balance is a check at level warn. If the user goes on, the excess becomes an unallocated advance (money held for the party and not yet set against a bill). [decision SWEEP-R4-7]
- A later allocation takes from the source's unallocated balance. The source must be re-read inside the posting transaction. Offer undo for a negative amount. Then the allocation and the unallocated balance are both rounded to the currency's configured precision; show both amounts and cap at available funds, leaving any shortfall open, and an equal one passes. A source with no remainder closes and is not deleted. [gap GL-A-074] [gap GL-C-048] [gap GL-C-049] [review S1-40]
- A part allocation of a foreign-currency item takes functional value as a cumulative rounded share of carrying value less earlier shares. The remainder keeps the original functional value less that. The last allocation takes all that remains, so the parts always add up to the original. [gap GL-C-046] [review S1-41]

### Unallocated amount and difference on a payment

- The unallocated amount of a receipt or payment must be computed as below. It is zero when there is no party and for a transfer between own accounts. [gap GL-A-077]

| Step | Rule |
|---|---|
| Value given to the party | Functional amount through bank or cash, plus what the customer deducted (receipt), or plus what was withheld or allowed to us (payment) |
| Less | Functional amount allocated, at the payment's rate |
| Less | Other tax included in the amount, excluding any component already counted above (a tax added counts as positive, a tax deducted as negative) [review S1-41] |
| Floor | Zero for display only. A negative remainder is an exception to resolve by reducing allocations or recording the missing consideration. Never create funds [review S1-41] |
| Convert | Divide by the positive party-currency rate and round to the party currency's precision [review S1-41] |

- The difference on a payment is what is left of the functional value of allocations plus unallocated amount, compared with the bank or cash amount, after included taxes, deductions (each in a functional-currency account) and round-off. Exchange differences on allocated items post as their own lines. A difference left after that, above the [round-off bound](/core/posting-engine/#round-off-and-conversion-residue), may be placed on a line to the unassigned postings account if the user chooses, with a reason; an API caller may ask for the same. The journal still balances. Without that choice the payment is returned for correction. [gap GD-C-006] [decision SWEEP-R3-9]

### Exchange differences

- When a foreign-currency advance is applied to an invoice, the realised difference for each allocation is: round(allocation × advance rate) less round(allocation × invoice rate), in functional currency. Use the allocated carrying amounts after unreversed revaluations even on a functional control. For a nonmonetary advance use its historical rate on the covered consideration instead of booking settlement FX. A positive result is a gain on a receivable and a loss on a payable. [gap GL-C-044] [review S1-42]
- A difference journal must belong to the settlement that caused it. It is posted once per settlement and reversed whenever that settlement is undone or its source is reversed. [gap GD-A-031] A coding correction does neither: the settlement moves to the new journal and keeps its difference journal. [decision CORE-3]
- Setting a credit or debit note against its invoice is a settlement. Where the two rates differ, it posts its own exchange difference journal, dated as the entity's [setting for the date of an exchange difference journal](/core/configuration-model/#settings-that-affect-money) says. Undoing the settlement reverses that journal through the recorded link, never by searching for journals that look alike. Recheck availability and cap as above. [gap GL-A-079] [review S1-42]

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
- The advances applied, each rounded and the sum rounded again, must not exceed the invoice's amount payable less write-off. It is compared in the party account currency; warn and cap with the excess still available. [gap GL-C-045] [review S1-40]

### Cash discount

- An early-payment discount applies only if the payment's reference date (else its posting date) is on or before the instalment's discount deadline, the instalment has a balance and no discount has been taken on it. A percentage is taken on the instalment amount; a fixed discount is that amount. The discount used is capped by remaining discount, money allocated and the balance after that money. Warn on changed terms and offer an explicit concession. The settlement records money and discount separately, and undo or reversal restores both and reverses the discount journal and any credit note. [gap GD-A-028] A coding correction is neither: the settlement and its discount stay. [decision CORE-3] [review S1-43]
- A discount that reduces tax must be given through a credit note; without one the whole discount is commercial, goes to the discount account and leaves tax accounts untouched. [gap GD-B-010]

### Write-off and tolerance

- Write-off within tolerance needs limits set per currency and party type, both as an amount and as a percentage of the document. The default is zero. A write-off within both limits posts without a reason or approval. Above either, it is a check at level ask for a reason by default; the entity may set ask for approval. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R3-13] A user with accounting configuration permission sets the limits; changes are dated and audited. [gap GD-C-007]
- [review S1-43] Cap write-off at the remaining balance after payments and credits. Warn and show excess funds separately. Use a same-entity income or expense leaf or the holding fallback. [gap GD-C-007]
- A counter profile may set a limit for automatic write-off on consolidated counter-sale invoices. If the absolute balance is within a non-zero limit, the platform writes it off with an explicit line; no other document is written off automatically. [gap GL-C-038]

### Suggested matching

- Proposing the party for a bank line must try identifiers first: bank account number or IBAN, UPI handle or virtual account, against party bank records and then employee records. Name and description matching runs only if no identifier matches and the entity has enabled it (off by default). A name match needs a score above a configurable threshold (default 80 on a 0 to 100 scale) and a single best candidate; a tie proposes nobody. A name match must be confirmed by a person, or by an agent within its policy, before it is used to settle. A party already chosen on the line is not replaced. [gap GL-A-101]

[review S1-44] Multiple owners of the same identifier go to review with masked candidates. Retain value date and receipt evidence on later identification. Recalculate affected interest intervals and suggest a linked credit for overcharges. Keep dated notices, delivery results and a reproducible statement for disputes.

### Scheduled matching

- Automatic matching of waiting payments is off by default. When on, it runs on a schedule (default every 15 minutes, allowed 1 to 59), taking at most a set number of queue entries per cycle (default 5, allowed 5 to 100), oldest queued first with stable ID order and expiring leases fenced by generation and one per combination of entity, party, control account and advance account. Only one run per combination may be queued or running; the check and the start must be one atomic step. A paused or failed run resumes where it stopped, and idempotency keys stop any settlement being made twice. A user with accounting configuration permission changes these settings; changes are dated and audited. [gap GL-A-078] [review S1-44]
- In a bulk allocation run, each item is the unit that succeeds or fails by default, so one failure does not hold back the rest. The caller may ask for all-or-nothing for a batch. [decision CORE-11]

### Reminder notices

- A reminder notice must be a record of the instalments it chases and any charge it adds, with a status of unresolved or resolved. It is reviewed whenever a chased balance changes: it resolves when nothing it chases is overdue and its charge is collected, and reopens when a reversal makes an amount overdue again. A waiver resolves it by hand and stays while nothing it chases is overdue. An earlier notice with only its charge unpaid is also resolved by a later notice (dated no earlier) to the same customer, in the same currency, that covers all its instalments with at least the same charge and is itself fully paid. The earlier notice records its successor. [gap GL-A-070]
- Every row of a notice is tested as below. A row that fails is left off the notice and listed in a warning; the notice posts with the rows that pass, and is not posted only if no row passes. Offer correction, inclusion of authorised exceptions with actual exposure shown, or a saved draft. Keep recipients isolated. [gap GP-A-022] [decision SWEEP-OI-1] [review S1-45]

| Test | Rule |
|---|---|
| Invoice | Posted, not cancelled, not a return, of the same party, entity and currency as the notice [gap GP-A-022] |
| Instalment | Belongs to that invoice, its terms agree with the schedule, and it appears only once on the notice [gap GP-A-022] |
| Due | Due strictly before the notice date [gap GP-A-022] |
| Amount | Above zero and not above the current balance of the instalment; the rows of one invoice together not above its balance. Equal passes [gap GP-A-022] |

- Each row must carry its reminder level: one plus the number of rows for the same invoice and instalment on notices posted earlier and not cancelled, resolved ones included. The level is fixed at posting. A policy may select text, fee and escalation by level. [gap GP-A-023]
- Cancelling a notice must, in the same transaction, cancel each uncollected charge document it raised, or credit it instead, with tax as the rule pack in force requires. A locked period or a signed-off year does not bar the cancellation: it follows the [period rule](/core/ledger-kernel/#period-locks-k5). [decision SWEEP-R1-2] A registered or reported charge document may be cancelled in the books at level ask for a reason, with the consequence shown, or credited instead [decision SWEEP-R3-1]. Where any of its charges has been collected, cancelling is a check at level ask for a reason that names the receipt; if the user goes on, each collected charge document is cancelled or credited in the same way, the receipt is released from it and the collected amount becomes an unallocated customer credit, so it counts once. [gap GP-C-014] [decision SWEEP-WF-19]

### Opening items

- Opening invoices may be loaded in bulk against a temporary opening account. They post no stock or counter-sale effect. Keep zero rows as evidence only. Replace the corresponding trial balance control total with item detail or reclassify through opening clearing once. Hold missing-party rows visibly until assigned; a negative amount creates an item of the opposite side. A party that does not yet exist may be created only after a person reviews and accepts it. The batch is not all-or-nothing: it commits as the resumable, idempotent job in [Migration and onboarding](/platform/migration-and-onboarding/), lists each refused row in the rejection log and must tie out to the control accounts. [gap GD-A-057] [review S1-45]

## Rights and deductions

[core] OPN-02, OPN-03 and OPN-05 use [DOC-04](/core/documents/#evidence-and-mandates), [J020 and J021](/core/posting-rule-catalogue/) and [settlement variants](/core/posting-rule-catalogue/#rights-and-finance-variants). Contractors, service firms, textile sellers, distributors, exporters and brokers share the following records.

| [core] Worklist | Action and reconciliation |
|---|---|
| Rights and security | Store original entitlement, conditional and unconditional shares, issuer, due milestone, release schedule, confirmations and proof. J020 consumes only unconditional earned shares. Release the remaining conditional balance through J021 once. Track measured, certified, invoiced, due and released dates independently. J055.3 collects retention. Show funded security apart from guarantee face |
| Signed advice | Allocate each signed deduction by instalment, amount, reason, origin and earlier effect. A prior holdback is a reference. Split disputed, collectible now and deferred balances within the same outstanding amount. On acceptance propose a linked note or retrospective price delta. On rejection restore collection status. Partial decisions, undo and follow-up tasks retain evidence and original ageing |
| Principal credit | J037.2 creates unused capacity by note after tax and recognised shares. Consume capacity under J037.3 once across claims. Reconcile note face, AP relief, pending amount and claims by principal. Keep broker fees separate. Match third-party discharge only to evidence of authority and original debt |
| Payer and deposit | Link payer, beneficiary, authority, outlay proof, original liability and reusable deposit. J173.1 substitutes broker AP or applies deposit by share. Report remaining deposit and unpaid broker separately. Undo restores the same proof capacity |
| Declaration attribution | Split one existing application across declarations in remitted and invoice units with rate evidence, dated carrying values and residual per currency. Reassignment changes coverage only. The settlement owns J114. Use J114.1 for net proceeds and J114.2 for an approved bilateral set-off |

[core] POST `rights`, `securities`, `advices` and `follow-ups` with the corresponding `draft.prepare_right`, `draft.prepare_security`, `draft.prepare_advice` and `draft.prepare_follow_up` tools. A right covers retention, deposits, recoveries, finance transfers and draws from a restricted account. A security covers deposits, guarantees, credit instruments, facilities, licences and forward cover, with issue, use, release and expiry. An advice covers deductions, disputes and payments made for the entity by a third party. A follow-up covers tasks, letters and reminders. Return proposals, due tasks and unresolved shares. Warn on missing links or expired milestones and ask for a reason on contested offsets and entrusted amounts. Never consume an allocation twice.

## Cash and field custody

[core] OPN-02 extends [BNK-06 and BNK-08](/workflows/banking-and-cash/#field-collections-and-cash-exceptions) and [DOC-04](/core/documents/#evidence-and-mandates) with [J055.1, J065.1, J108.1 and J109.1](/core/posting-rule-catalogue/#settlement-and-custody-variants). Use it for retail tills, routes, schools, construction sites and transport crews.

1. [core] Open a session by entity, branch, holder, device epoch, shift or run, opening float and currency. Each signed receipt or voucher carries local sequence, issue and sync times, tender, authorised payee, party, bill shares, amount, evidence and permanent origin. Separate entrusted collections from employee advances and broker balances.
2. [core] Record issued or collected → offered → counted → acknowledged by share. Track disputed, in transit, deposited, liquidated and returned amounts separately. J055.1 records collections. J108 or J108.1 funds staff. Match handover proof from both holders. Move only the counted share by J065.1 or J108.1. Use J109.1 for partial expenses and return, J066 on bank deposit and J071 to J073.1 for cheques.
3. [core] The count screen compares actual with opening plus inflows less transfers, deposits, accepted expenses and hand-backs per holder. Of 1,000 collected and 970 accepted leave 30 with the collector until evidenced. Warn on stale runs, missing sequences and limit exceptions. Warn on a short close and list it for the owner, because it protects only the business itself [decision OPUS-12]. Ask for a reason on a changed beneficiary, on disputed custody, and where the money is held for someone else. Close with open tasks. Confirmed shortages use J198, then J198.1 only on separate recovery proof. Reverse wrong allocations by link.
4. [core] POST `receipts` / `draft.prepare_receipt` or `custody-vouchers` / `draft.prepare_custody` with session and shares for a proposal. POST `handovers` / `draft.prepare_handover` creates the paired count draft. POST `handovers/{id}:record` / `post.record_handover` with versions, action, signatures and amounts returns both balances and transfer ID, and emits `handover.recorded`. GET `open-items` / `find.list_open_items` filters by holder and due date. The close job compares receipts to shifts, bank and counted cash, assigns missing-proof and overdue remittance tasks daily and proposes adjustments. A person confirms counts and releases money.

[pack] Name routes and holders, set tolerance and due defaults, map slips and print the dual-signature sheet. [module: point of sale] Attach shift IDs. [module: trade] Attach visit and load IDs. Neither books a second receipt.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| OPN-01 | Open item created for each originating bill-tracked control line, with bill reference and due date, except salary payable kept as a total [decision PAY-1] and a manual journal line without its party, until it is assigned [decision CORE-10] [review S1-33] | P0 |
| OPN-02 | Many-to-many settlement with partial amounts and undo | P0 |
| OPN-03 | Settlement journals for exchange difference, discount, withholding and tolerance write-off | P0 |
| OPN-04 | Against-reference, advance, on-account, oldest-first and suggested matching | P0 |
| OPN-05 | Ageing, statements, credit control and collections worklist from open items | P0 |
| OPN-06 | Overdue interest rules | P1 |
| OPN-07 | Payment proposals | P1 |
| OPN-08 | Contra and central-payment settlements | P1 |
| OPN-09 | Opening open items migrated with original dates and numbers | P0 |
