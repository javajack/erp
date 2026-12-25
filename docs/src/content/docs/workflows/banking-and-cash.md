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

Each line is stored once with a stable fingerprint so re-imports and overlapping statements never duplicate.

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

A **reconciliation statement** per account and date shows book balance, bank balance, and the items explaining the difference (cheques issued not presented, deposits not credited, bank lines not booked). It can be frozen at period end.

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
| Negative cash | Blocked or warned per setting |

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

## Controls

- A bank account's ledger can be posted only by bank documents and reconciled lines.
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
