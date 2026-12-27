---
title: "Banking and cash"
description: "Bank feeds, reconciliation, cash handling, tender clearing, transfers and the cash position."
sidebar:
  order: 3
---

Bank reconciliation is where most small-business books fall behind. The design goal is that the bank statement **drives** bookkeeping: every bank line either matches something already recorded or becomes a proposed entry, so the books are current whenever the feed is.

## Sources of bank data

| Source | Freshness | Notes |
|---|---|---|
| Bank API (connected banking) | Near real time | Balance, statement and payment initiation where the bank offers it |
| Consent-based account data sharing | On demand and scheduled | Works across many banks without per-bank integration; consent has scope and expiry |
| Statement upload | Manual | PDF, spreadsheet and bank-specific formats parsed; password-protected files supported |
| E-mail forwarding | Daily | Statements and alerts sent to a dedicated address |
| Manual entry | As typed | Always available |

Each line is stored once with a stable fingerprint so re-imports and overlapping statements never duplicate. An import must report every line it left out as already present, with the line it matched. [gap GL-B-017]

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

Issued and received registers; post-dated cheques held outside the ledger until their date and then presented; stop-payment and stale cheques; bounced cheques reverse the receipt, restore the invoice, add the bank's charge and can raise a recovery charge to the customer.

## Transfers and treasury basics

| Capability | Detail |
|---|---|
| Own-account transfer | Between bank accounts, branches or entities; in transit until both sides appear |
| Sweeps and fixed deposits | Booked from bank lines by rule; interest accrual schedule |
| Cash credit and overdraft | Limit, drawing power, interest; utilisation shown in the cash position |
| Foreign currency accounts | Revalued at period end |
| Cash position | All accounts and clearing balances today, by entity and branch |
| Short-term forecast | Expected receipts from open receivables, scheduled payments, payroll, tax dues and loan instalments over the next weeks |

A transfer in one currency that arrives short must stay in transit, or the shortfall must be booked to a named charge account with a reason; it is never posted as an exchange difference. [gap GD-B-012]

## Controls

- Bank documents, reconciled lines, manual journals, payroll and other events may post to a bank account's ledger. A posting that did not come from a bank line appears as a book entry to be matched in reconciliation [decision CORE-10].
- Changing a supplier's bank details needs approval and a cooling period before the next payment.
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

- A file import is all or nothing: every accepted line is committed in one transaction, or none is, and the refusal lists every failing row with its reason. Retrying the same file or request must create nothing twice. [gap GL-C-061]
- For each file, and for each table of a PDF, the platform must detect one date format and one amount layout: separate withdrawal and deposit columns, a signed amount, a debit or credit marker in the amount cell, or a separate direction column. A person must confirm both, with sample rows shown, before the first import of a layout for that bank account; a confirmed layout is reused. [gap GL-A-099]
- Where more than one date format reads every row (for example, day and month are never above 12), the platform must say so and ask the person to choose. It may preselect day, month, year but never accept it silently. [gap GL-A-099]
- A row that does not fit the confirmed formats blocks the import and is listed with its row number. It is never read in another format, taken as zero or assumed to be a withdrawal. The user corrects the file or the choice, or excludes the row explicitly. [gap GL-A-099]

| Amount layout | How direction is read [gap GL-A-099] |
|---|---|
| Separate columns | The column that holds the value |
| Signed amount | Positive is a deposit, negative a withdrawal |
| Marker in the amount cell | `cr` is a deposit and `dr` a withdrawal, whatever the sign. If the file shows only one of the two markers, an unmarked positive amount takes the other direction and a negative one the marked direction. If it shows both, an unmarked row is refused |
| Direction column | The confirmed words or letters (credit or deposit, debit or withdrawal). A blank or unknown value is refused |

### Statement line and matching

- A statement line holds its amount (the absolute difference of withdrawal and deposit), the sum of its allocations and the unallocated remainder, each rounded to the currency precision and recalculated on every change. It is **unreconciled** while the remainder is above zero and **reconciled** when it is zero. An allocation that would make the remainder negative, or a second allocation of the same voucher on the same line, must be refused. [gap GL-A-091]
- A voucher may be matched only if it moves that bank account's ledger by a positive net amount in the line's direction. What is available is that movement less what other statement lines already hold for the same account. The allocation is the smaller of the available amount and the line's remainder. A voucher that does not touch the account, or has nothing available, is refused, naming the voucher and account. The check and the allocation run in one transaction. [gap GL-A-090]
- A voucher gets a clearance date only when its whole available amount on this account is used and every other bank account it moves is fully allocated. The date is the latest date among the statement lines allocated to it for this account. A partial use sets no date. [gap GL-A-090]

Candidates for a line are posted vouchers on the same bank account, in the same direction, not yet cleared and with an amount available. [gap GL-C-058] Vouchers include manual journals, payroll and other events posted to the bank ledger [decision CORE-10].

| Step | Rule [gap GL-C-058] |
|---|---|
| Date window | Applies to every candidate type, invoices paid at entry included, on the posting date or, by setting, the instrument date; both ends count. A scheduled run uses a configurable window (default 30 days each side of the line date) |
| Rank | One point each for an equal reference, an available amount equal to the line's remainder, and the same party |
| Order | Higher rank, then date nearest the line date, then earlier posting date, then document number |
| Automatic match | Needs an equal reference and an equal amount, and exactly one candidate at the top rank. Otherwise the candidates are only suggested |

### Undoing a match

- Every link between a statement line and a voucher must record whether the match created the voucher. Undoing a created link removes the link and cancels that voucher by reversal, including its allocations on other lines. Undoing any other link only removes it; the voucher stands. [gap GL-A-093]
- Undoing a whole line removes every link first and then cancels the created vouchers, all in one transaction. If any cancellation is refused (a locked period, a later dependency), nothing changes. The line's remainder, status and the affected clearance dates are recalculated. [gap GL-A-093]
- Undo needs the right to reconcile the account and, for a created voucher, the right to cancel it. A request that names no existing link is refused. [gap GL-A-093]

### Clearance date and reconciliation statement

Clearance is recorded outside the ledger ([ledger kernel](/core/ledger-kernel/#projections-and-integrity-checks)). [gap GL-A-088]

- A clearance date entered by a person must not be before the voucher's posting date, or before its instrument date (the cheque date, else the reference date). The same day is accepted; a voucher with no instrument date is tested against the posting date only. [gap GL-A-088]
- A match takes the date from the bank line. That date may be before the posting date (money moved before it was booked) but not before the instrument date. [gap GL-A-088]
- While a statement line holds an allocation to a voucher, its clearance date cannot be changed or removed by hand; undo the match first. [gap GL-A-088]

The statement for a date D must compute the expected bank balance in the bank account's currency, from statutory-layer lines, as follows. It needs read access to the bank account. [gap GL-A-089]

| Term | Lines counted [gap GL-A-089] |
|---|---|
| Book balance at D | All posted lines up to and including D |
| Less uncleared debits | Posted on or before D, with no clearance date or one after D |
| Plus uncleared credits | Same test |
| Plus debits less credits cleared early | Posted after D but cleared on or before D |

Opening balance lines count as cleared. The statement lists each item and shows the bank's balance less the expected balance as the difference still to be explained by unbooked or unexplained bank lines. [gap GL-A-089]

### Bank rules and scheduled runs

- Rules run in priority order, lowest number first, and the first rule that matches wins. Two active rules of an entity cannot share a priority. Amount limits are inclusive. Description tests (contains, starts with, ends with, pattern) ignore letter case. A pattern search has a time limit (configurable default 100 milliseconds); on timeout the rule does not match, the event is logged and the line is kept. A rule classifies the line and proposes an entry; the rule run itself posts nothing. [gap GL-A-095]
- Rule evaluation runs on a schedule (default hourly, on by default) or on request. An ordinary run evaluates only unreconciled lines not yet evaluated. A forced run evaluates all unreconciled lines again, replaces each line's rule and clears it where none matches any more. Reconciled lines are never touched. [gap GL-C-059]
- Only one evaluation or matching job of a kind may be queued or running for a bank account; a second request returns the first. Large runs go to the background in batches, and running a job again creates no second proposal or allocation. [gap GL-C-059]

### Receipts, payments and transfers

These tests run before anything is posted and name the field or row. A case that fails is refused, except a missing exchange rate [decision CORE-1] and the cases marked below as checks. A check lets the user go on. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level [decision SWEEP-R4-11] [decision SWEEP-R4-12].

| Case | Rule |
|---|---|
| Paid amount, received amount or exchange rate | The paid and received amounts must be present and above zero. A rate that is given must be above zero [gap GD-C-016]. A net-negative receipt or payment follows its own row below [decision SWEEP-R4-12]. A missing rate never stops the posting: a person is asked for a rate, and the rate they give is accepted and stored. An unattended posting (API, agent or batch) uses the latest earlier rate, marks the journal "rate provisional" and raises an exception (an item on a list that someone must look at and clear). The maximum rate age is a check at level warn ([finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate)) [decision CORE-1]. If the pair of currencies has never had a rate, there is no earlier one to use: the document is kept as "awaiting rate" and posts when a rate is entered [decision CORE-1] |
| Allocation row | Must not take an invoice or instalment beyond its current outstanding, counting all rows of the request; a negative (credit) allocation is tested the same way on its own side. Amounts are compared after rounding to the currency precision, with no tolerance; see [allocation limits](/core/open-items/#allocation-limits) [gap GD-C-016] |
| Customer receipt or supplier payment whose signed allocations total below zero | The money would move the other way, so the user is offered the opposite document. If they go on, it is a check at level ask for a reason [gap GD-A-018] [decision SWEEP-R4-12] |
| Own-account transfer | Needs two different accounts [gap GD-A-018] |
| Both accounts in one currency | An amount received above the amount paid is a check at level warn; equal passes. The difference goes to bank charges or, if the user does not say, to the unassigned postings account (a holding account on every chart), with an exception [gap GD-A-018] [decision SWEEP-R4-11] |
| Payment that moves a bank account | Where the payment method says so (the default for every method), an instrument reference and date are expected. A missing instrument reference is a check at level warn; the date stays mandatory. Both sides of a transfer are tested [gap GD-A-017] [decision SWEEP-R4-11] |

### Till and cashier sessions

- A till or cashier session must be a record for one user and one till, with a start and end, the opening float, payouts, hand-overs, refunds and credit sales. [gap GP-A-041] For each tender it holds the system total and the counted or declared amount; the difference is counted or declared less expected. For a tender other than cash the expected amount is the system total. Expected cash is the opening float plus cash received, less payouts, refunds and hand-overs. Credit sales are shown but are not money in any tender. [gap GP-A-041] A session must be approved, and any over or short is posted once, with its reason, as in day-end cash-up. Shifts of an external counter system arrive by [feed](/core/external-subledgers/) and are not re-keyed as sessions. [gap GP-A-041]
- A session's start and end are each a date and time, and the start must be before the end. A session may cross midnight and the business day. [gap GP-C-035]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| BNK-01 | Bank data from API, consent-based sharing, upload, e-mail and manual entry, de-duplicated by fingerprint | P0 |
| BNK-02 | Matching: exact, suggested, one-to-many, many-to-one, transfers | P0 |
| BNK-03 | Visible bank rules suggested from behaviour | P0 |
| BNK-04 | Reconciliation statement that can be frozen at period end | P0 |
| BNK-05 | Tender clearing accounts with expected-settlement checks | P0 |
| BNK-06 | Cash books, cash-up, deposits in transit, petty cash and imprest | P0 |
| BNK-07 | Statutory cash limits checked at entry | P0 |
| BNK-08 | Cheque registers including post-dated and bounced cheques | P1 |
| BNK-09 | Cash position and short-term forecast | P1 |
| BNK-10 | Bank-detail change approval and cooling period | P1 |
