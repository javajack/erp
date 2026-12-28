---
title: "Banking and cash"
description: "Bank feeds, reconciliation, cash handling, tender clearing, transfers and the cash position."
sidebar:
  order: 3
---

[core] Bank, till cash and handover controls. [module: point of sale] Supply checkout and shift facts through [C1](/modules/module-contract/).

Bank reconciliation is where most small-business books fall behind. The design goal is that the bank statement **drives** bookkeeping: every bank line either matches something already recorded or becomes a proposed entry, so the books are current whenever the feed is.

## Sources of bank data

| Source | Freshness | Notes |
|---|---|---|
| Bank API (connected banking) | Near real time | Balance, statement and payment initiation where the bank offers it |
| Consent-based account data sharing | On demand and scheduled | Works across many banks without per-bank integration; consent has scope and expiry |
| Statement upload | Manual | PDF, spreadsheet and bank-specific formats parsed; password-protected files supported |
| E-mail forwarding | Daily | Statements and alerts sent to a dedicated address |
| Manual entry | As typed | Always available |

[review S3-23] Store each booked movement once by tenant, entity, account, provider and stable transaction ID. Retain file digest, page and row for replay. Fingerprints suggest overlaps. Without a shared ID compare ordered occurrences, running balances and adjacent statement boundaries. Warn and show unresolved overlaps for confirmation. Preserve identical legitimate debits. Link pending to booked, reversals and corrections by evidence. Pending lines never duplicate posted cash. An import must report every line it left out as already present, with the line it matched. [gap GL-B-017]

## Reconciliation model

~~~mermaid
flowchart TD
  BL[Bank line] --> M{Match?}
  M -->|exact: reference and amount| AUTO[Auto-match]
  M -->|probable: amount, date window, party| SUG[Suggest with reason]
  M -->|rule: known pattern| RULE[Create proposed entry by rule]
  M -->|unknown| ASK[Ask: who and what was this?]
  AUTO --> DONE[Reconciled]
  SUG --> REV[Review] --> DONE
  RULE --> REV
  ASK --> REV
~~~

| Match type | Example | Result |
|---|---|---|
| One to one | Supplier payment released from the platform | Matched by bank reference |
| One to many | A customer transfer covering five invoices | Receipt proposed with allocation |
| Many to one | Card settlements for three days against one clearing balance | Clearing account cleared; fees posted |
| Rule-based | "Bank charges", "interest", loan instalment, rent standing instruction | Proposed entry from a bank rule |
| Transfer | Debit in one own account and credit in another | Paired as a transfer; no income or expense |
| Unknown | Cash deposit, unexplained credit or debit | Task to the owner or branch; parked in a suspense list |

**Bank rules** are decision tables on description text, amount range, counter-party and account. They are suggested from repeated manual treatment ("you coded this description the same way four times; make it a rule?") and stay visible and editable.

A **reconciliation statement** per account and date shows book balance, bank balance, and the items explaining the difference (cheques issued not presented, deposits not credited, bank lines not booked, and book entries not yet matched, such as manual journals and payroll [decision CORE-10]). It can be frozen at period end.

Follow customer receipts in [S33](/workflows/sales-scenarios/#s33-cash-cheque-digital-and-unallocated-receipts), supplier payment runs in [P37](/workflows/purchase-scenarios/#p37-payment-runs-netting-and-failure) and foreign-currency settlements in [S13](/workflows/sales-scenarios/#s13-goods-and-service-exports) and [P33](/workflows/purchase-scenarios/#p33-foreign-currency-supplier-bills).

## Clearing accounts

Intermediaries may settle later and deduct fees (`10-339`, `12-004`). Each tender has a clearing account.

| Tender | Expected settlement | Reconciliation |
|---|---|---|
| Cards | Per acquirer. Razorpay’s standard cycle is T+2 working days from capture (`12-003`). Match fee and tax deductions where shown (`12-004`) | Day's card sales versus settlement lines; fee and tax posted; shortfall flagged |
| UPI through a provider | Use the provider cycle and actual deductions (Razorpay fee example `12-032`) | As above |
| Wallets and pay-later | Per provider cycle | As above |
| Payment gateway | Per settlement report | From the [settlement feed](/core/external-subledgers/#settlement-report) |
| Marketplace or aggregator | By cycle, which depends on the operator and the seller tier. For example, Amazon India states weekly payouts after fees for most sellers, and reserve periods affect when funds become eligible (`12-005`). Match returns and taxes as reported | From the settlement feed |
| Cash | Deposited by the branch | Cash book versus deposit slips versus bank credits |

### Reconcile a net payout

[review S3-29] Use [EXT-03](/core/external-subledgers/#settlement-matching) and [J028.1 to J028.3](/core/posting-rule-catalogue/#settlement-and-custody-variants). Import versioned advice by payer, merchant, currency, cycle and row. Link order, stay, claim, invoice, remittance certificate or shipping bill and bank reference many to many. Compare contractual fees to deductions. Reconcile opening clearing plus new gross claims less returns, fees, taxes, reserves transferred and bank receipts to closing clearing. Track reserve releases and chargebacks as linked events. Age missing advice and unexplained amounts by payer, with a dispute deadline.

For 1,000 already in clearing Dr bank 910, Dr fee 40, Dr eligible input 7.20, Dr evidenced withholding 20, Dr reserve receivable 22.80, Cr clearing 1,000. Use actual tax evidence and test fee withholding separately. With a booked fee bill debit that payable for its settled share instead of rebooking cost. An unexplained 23 stays open in clearing. A bank match to an existing receipt adds no cash. Open a dispute on a chargeback, Dr disputed receivable if recoverable or loss, Cr bank on debit. Reverse on recovery. Review GST and withholding separately from the bank reversal.

## Cash

| Capability | Detail |
|---|---|
| Cash books | One per branch or till; custodian named |
| Day-end cash-up | Counted denominations versus book; over or short posted to its own account with reason |
| Deposits | Cash in transit until the bank credits it |
| Petty cash and imprest | Float per custodian, replenished against submitted vouchers |
| Limits | Legal limits on cash receipts and payments checked at entry by the country pack; high-value cash transactions listed for statutory reporting |
| Negative cash | Warn or stop, per setting |

## Cheques and instruments

[review S3-113] Keep issued and received registers. Diary post-dated instruments off ledger until the selected recognition event. Record actual presentation separately. For an issued cheque Dr supplier, Cr bank at issue under issue-date posting. Show it as outstanding until matched. On confirmed stop, expiry or return with debt reinstated Dr bank, Cr supplier once. Under presentation-date posting reserve the amount and post only on presentation. Received bounced cheques reverse the receipt, restore the invoice, add the bank's charge and can raise a recovery charge to the customer.

## Transfers and treasury basics

| Capability | Detail |
|---|---|
| Own-account transfer | Within one entity Dr transit, Cr sending bank then Dr receiving bank, Cr transit. Across entities use authorised mirrored Dr due from, Cr bank and Dr bank, Cr due to for a loan, or the underlying settlement. Reconcile both independently [review S3-28] |
| Sweeps and fixed deposits | Booked from bank lines by rule; interest accrual schedule |
| Cash credit and overdraft | Limit, drawing power, interest; utilisation shown in the cash position |
| Foreign currency accounts | Revalued at period end |
| Cash position | All accounts and clearing balances today, by entity and branch |
| Short-term forecast | Expected receipts from open receivables, scheduled payments, payroll, tax dues and loan instalments over the next weeks |

A transfer in one currency that arrives short must stay in transit, or the shortfall must be booked to a named charge account with a reason; it is never posted as an exchange difference. [gap GD-B-012]

## Controls

- Bank documents, reconciled lines, manual journals, payroll and other events may post to a bank account's ledger. A posting that did not come from a bank line appears as a book entry to be matched in reconciliation [decision CORE-10].
- Changing supplier bank details needs independent approval. Bind release to the verified version. Ask for a reason during the configurable cooling period and show the old and new masked destination. [review S3-28]
- Payment release requires maker-checker and a second factor; agents can prepare but not release.
- Signatory and limit data are kept per account to route approvals.

## Where agents help

| Task | Agent role | Default autonomy |
|---|---|---|
| Daily reconciliation | Matches, applies rules, proposes entries, asks people about unknown lines over chat | Auto-match exact; propose the rest |
| Clearing-account watch | Flags short or late settlements per tender | Alerts |
| Cash-up review | Compares branch cash-ups with deposits and patterns | Alerts |
| Cash forecast | Maintains the forecast and explains changes | Read-only |

## Detailed rules

Every setting named below is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and each change is dated and audited [decision CORE-7].

### Importing a statement

- A file import is all or nothing: stage in bounded chunks then publish the accepted set atomically. List unresolved and excluded rows and reconcile opening plus signed movements to closing. Warn on gaps and mark coverage incomplete. [review S3-24] Retrying the same file or request must create nothing twice. [gap GL-C-061]
- For each file, and for each table of a PDF, the platform must detect one date format and one amount layout: separate withdrawal and deposit columns, a signed amount, a debit or credit marker in the amount cell, or a separate direction column. A person must confirm both, with sample rows shown, before the first import of a layout for that bank account; a confirmed layout is reused. [gap GL-A-099]
- Where more than one date format reads every row (for example, day and month are never above 12), the platform must say so and ask the person to choose. It may preselect day, month, year but never accept it silently. [gap GL-A-099]
- A row that does not fit the confirmed formats raises a warning and stays in a review queue with its row number. [review S3-24] It is never read in another format, taken as zero or assumed to be a withdrawal. The user corrects the file or the choice, or excludes the row explicitly. [gap GL-A-099]

| Amount layout | How direction is read [gap GL-A-099] |
|---|---|
| Separate columns | Exactly one nonzero column under the confirmed convention. Otherwise ask for direction [review S3-24] |
| Signed amount | Positive is a deposit, negative a withdrawal |
| Marker in the amount cell | `cr` is a deposit and `dr` a withdrawal. Warn on sign conflict or missing markers. Ask for explicit mapping or keep unresolved. Never infer from which markers appeared [review S3-24] |
| Direction column | The confirmed words or letters (credit or deposit, debit or withdrawal). Warn on missing or unknown values and keep unresolved [review S3-24] |

### Statement line and matching

- A statement line holds its amount (the absolute difference of withdrawal and deposit), the sum of its allocations and the unallocated remainder, each rounded to the currency precision and recalculated on every change. It is **unreconciled** while the remainder is above zero and **reconciled** when it is zero. [review S3-112] Never consume a movement twice or leave a negative remainder. Warn and offer the available portion or a linked adjustment [review S3-28]. [gap GL-A-091]
- A voucher may be matched only if it moves that bank account's ledger by a positive net amount in the line's direction. What is available is that movement less what other statement lines already hold for the same account. Default to the smaller of available amount and remainder. Permit a smaller positive portion. [review S3-25] Warn when a voucher has no eligible movement. Keep the line open and offer a separate supported entry. [review S3-112] The check and the allocation run in one transaction. [gap GL-A-090]
- [review S3-26] Record each allocation date per bank leg. A voucher gets a completion date for this account when fully allocated here, independent of its other accounts. The date is the latest date among the statement lines allocated to it for this account. A partial use sets no completion date. [gap GL-A-090]

Candidates for a line are posted vouchers on the same bank account, in the same direction, not yet cleared and with an amount available. [gap GL-C-058] Vouchers include manual journals, payroll and other events posted to the bank ledger [decision CORE-10].

| Step | Rule [gap GL-C-058] |
|---|---|
| Date window | Applies to every candidate type, invoices paid at entry included, on the posting date or, by setting, the instrument date; both ends count. A scheduled run uses a configurable window (default 30 days each side of the line date) |
| Rank | One point each for an equal reference, an available amount equal to the line's remainder, and the same party |
| Order | Higher rank, then date nearest the line date, then earlier posting date, then document number |
| Automatic match | [review S3-25] Require a nonblank unique reference and equal amount with no conflicting identifiers. A tie or reused reference is suggestion only. Apply the same rule to the diagram. Index account, currency, direction, reference and date. Lock line and voucher portions in stable order and recheck uniqueness and remaining amounts before commit |

### Undoing a match

- Every link between a statement line and a voucher must record whether the match created the voucher. [review S3-27] Append an unlink event. Default to reversing a solely created voucher only if no independent use remains. For a shared voucher warn and default to unlink only. Offer a separately authorised reversal with all affected allocations previewed. Preserve prior snapshots. [gap GL-A-093]
- Undo a whole line and its selected reversals atomically. Use the first open period for locked dates. On stale dependencies refresh the preview. [review S3-27] The line's remainder, status and the affected clearance dates are recalculated. [gap GL-A-093]
- Undo needs the right to reconcile the account and, for a created voucher, the right to cancel it. A missing link returns a scoped no-op. [gap GL-A-093]

### Clearance date and reconciliation statement

Clearance is recorded outside the ledger ([ledger kernel](/core/ledger-kernel/#projections-and-integrity-checks)). [gap GL-A-088]

- [review S3-26] Warn when a manually entered clearance date is before the voucher's posting date, or before its instrument date (the cheque date, else the reference date). The same day is accepted; a voucher with no instrument date is tested against the posting date only, and stays on the exception list as undated [decision OPUS-11]. [gap GL-A-088]
- A match takes the date from the bank line. That date may be before the posting date (money moved before it was booked) and raises a warning before the instrument date. Keep the actual bank date. [review S3-26] [gap GL-A-088]
- While a statement line holds an allocation to a voucher, its clearance date cannot be changed or removed by hand; undo the match first. [gap GL-A-088]

The statement for a date D must compute the expected bank balance in the bank account's currency, from statutory-layer lines, as follows. It needs read access to the bank account. [gap GL-A-089]

| Term | Lines counted [gap GL-A-089] |
|---|---|
| Book balance at D | All posted lines up to and including D |
| Less uncleared debits | Posted on or before D, with no clearance date or one after D |
| Plus uncleared credits | Same test |
| Plus debits less credits cleared early | Posted after D but cleared on or before D |

[review S3-26] Apply each term per allocated portion at its own clearance date. The residual remains uncleared. For Dr bank 100 with 60 matched by D, subtract 40 even if the voucher completes later. A manual clearance covers only an unmatched movement and is superseded with history on matching. Carry opening outstanding instruments separately. Only reconciled opening amounts count as cleared. The statement lists each item and shows the bank's balance less the expected balance as the difference still to be explained by unbooked or unexplained bank lines. [gap GL-A-089]

### Bank rules and scheduled runs

- Rules run in priority order, lowest number first, and the first rule that matches wins. Warn on equal priority. Show conflicts, prefer the more permissive action and use stable rule ID to break remaining ties. [review S3-112] Amount limits are inclusive. Description tests (contains, starts with, ends with, pattern) ignore letter case. A pattern search has a time limit (configurable default 100 milliseconds); on timeout the rule does not match, the event is logged and the line is kept. A rule classifies the line and proposes an entry; the rule run itself posts nothing. [gap GL-A-095]
- Rule evaluation runs on a schedule (default hourly, on by default) or on request. An ordinary run evaluates only unreconciled lines not yet evaluated. A forced run evaluates all unreconciled lines again, replaces each line's rule and clears it where none matches any more. Reconciled lines are never touched. [gap GL-C-059]
- Run one job of each kind at a time per bank account. An identical request returns the first job. [review S3-114] Queue different filters or versions behind it. Bound the candidate scan by indexed date ranges and stable IDs. Recheck line versions and consent at fetch. A revoked connection queues manual import. Fence expired workers by job generation. Large runs go to the background in batches, and running a job again creates no second proposal or allocation. [gap GL-C-059]

### Receipts, payments and transfers

These tests run before anything is posted and name the field or row. [review S3-28] Default to warn. Offer corrected direction, a non-cash settlement for zero net cash or a pending row for missing figures. A nonpositive rate never enters a calculation. Missing rates follow [decision CORE-1]. A check lets the user go on. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level [decision SWEEP-R4-11] [decision SWEEP-R4-12].

| Case | Rule |
|---|---|
| Paid amount, received amount or exchange rate | The paid and received amounts must be present and above zero. A rate that is given must be above zero [gap GD-C-016]. A net-negative receipt or payment follows its own row below [decision SWEEP-R4-12]. A missing rate never stops the posting: a person is asked for a rate, and only a positive rate is accepted for computation. An unattended posting (API, agent or batch) uses the latest earlier rate, marks the journal "rate provisional" and raises an exception (an item on a list that someone must look at and clear). The maximum rate age is a check at level warn ([finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate)) [decision CORE-1]. If the pair of currencies has never had a rate, there is no earlier one to use: the document is kept as "awaiting rate" and posts when a rate is entered [decision CORE-1] |
| Allocation row | Warn above current outstanding across all rows. Apply only the available amount and put excess on account. [review S3-112] A negative (credit) allocation is tested the same way on its own side. Amounts are compared after rounding to the currency precision, with no tolerance; see [allocation limits](/core/open-items/#allocation-limits) [gap GD-C-016] |
| Customer receipt or supplier payment whose signed allocations total below zero | The money would move the other way, so the user is offered the opposite document. If they go on, it is a check at level ask for a reason [gap GD-A-018] [decision SWEEP-R4-12] |
| Own-account transfer | Needs two different accounts [gap GD-A-018] |
| Both accounts in one currency | An amount received above the amount paid is a check at level warn; equal passes. Dr receiving bank for actual receipts and Cr transit for the funded amount. Credit any unexplained excess to unassigned postings with an exception. For a short receipt clear only that share until the deficit is explained. For evidenced fees Dr bank charges, Cr transit [review S3-113] [gap GD-A-018] [decision SWEEP-R4-11] |
| Payment that moves a bank account | Where the payment method says so (the default for every method), an instrument reference and date are expected. A missing instrument reference is a check at level warn; warn if the date is missing and keep the instrument undated [review S3-28]. The payment posts on its posting date, the instrument date stays empty and is never filled with a guess, and the instrument is listed as an exception until someone enters the date from the instrument (F6) [decision OPUS-11]. Both sides of a transfer are tested [gap GD-A-017] [decision SWEEP-R4-11] |

### Till and cashier sessions

- A till or cashier session must be a record for one user and one till, with a start and end, the opening float, payouts, hand-overs, refunds and credit sales. [gap GP-A-041] For each tender it holds the system total and the counted or declared amount; the difference is counted or declared less expected. For a tender other than cash the expected amount is the system total. Expected cash is the opening float plus cash received, less payouts, refunds and hand-overs. Credit sales are shown but are not money in any tender. [gap GP-A-041] A session must be approved, and any over or short is posted once, with its reason, as in day-end cash-up. Shifts of an external counter system arrive by [feed](/core/external-subledgers/) and are not re-keyed as sessions. [gap GP-A-041]
- A session's start and end are each a date and time, and the start must be before the end. A session may cross midnight and the business day. [gap GP-C-035]

### Field collections and cash exceptions

[review S3-30] [core] Use [custody sessions](/core/open-items/#cash-and-field-custody) and [J055.1, J065.1 and J198.1](/core/posting-rule-catalogue/#settlement-and-custody-variants). Issue a uniquely numbered receipt offline by device and local sequence, sync by immutable event ID and give the payer a copy. Dr collector cash, Cr party or unapplied receipts. At signed handover Dr till or transit, Cr collector cash. Dr bank, Cr transit on deposit confirmation. Age each outstanding handover and show counted versus expected to both custodians. Post a confirmed shortage Dr shortage, Cr cash, reversing the sides for an excess against cash overage. Never repeat a variance already included in a shift feed.

Warn on post-payment voids, concessions, backdating and missing receipt numbers, and on a till or count difference, and carry each to the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views). The entity may raise any of them. From 28 December 2026 this replaces the default level ask for a reason [decision OPUS-12]. A refund without its original bill still asks for a reason [decision POS-6]. Ask for a reason also where the money belongs to someone else or a handover is disputed. Keep linked original, approver, tender, time and changes. Send the owner one daily list by cashier with unbanked money, unexplained differences and mismatches to independent occupancy, attendance, meter or POS counts. Show missing feeds as unknown.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| BNK-01 | Bank data from API, consent-based sharing, upload, e-mail and manual entry, deduplicated by confirmed source identity [review S3-23] | P0 |
| BNK-02 | Matching: exact, suggested, one-to-many, many-to-one, transfers | P0 |
| BNK-03 | Visible bank rules suggested from behaviour | P0 |
| BNK-04 | Reconciliation statement that can be frozen at period end | P0 |
| BNK-05 | Tender clearing accounts with expected-settlement checks | P0 |
| BNK-06 | Cash books, cash-up, deposits in transit, petty cash and imprest | P0 |
| BNK-07 | Statutory cash limits checked at entry | P0 |
| BNK-08 | Cheque registers including post-dated and bounced cheques | P1 |
| BNK-09 | Cash position and short-term forecast | P1 |
| BNK-10 | Bank-detail change approval and cooling period | P1 |
