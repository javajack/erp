---
title: "Sales and receivables"
description: "From invoice to cash: document types, tax, collections, credit control and the edge cases Indian businesses meet daily."
sidebar:
  order: 1
---

[core] Invoices and collections. [module: trade] Orders, pricing schemes and delivery. [module: inventory] Physical returns. [module: point of sale] Shift and tender capture.

Scope: billing a customer and collecting the money. Quotations, orders and delivery are optional lead-ins; many users start at the invoice. Stock movement belongs to the [inventory module](/modules/inventory/), or to an external system through a feed (see [External sub-ledgers](/core/external-subledgers/)).

## Documents

| Document | Purpose | Journal on posting |
|---|---|---|
| Quotation, proforma | Offer; no accounting effect | None |
| Sales order | Commitment; optional | None |
| Advance receipt | Money before supply | Dr bank, Cr customer advance; tax on advance where the law requires, with a receipt voucher |
| Sales invoice | Tax invoice or bill of supply | Dr customer, Cr revenue by line, Cr output tax by component, round-off. Where the sale earns loyalty points, also Dr loyalty deferral, Cr loyalty liability [decision CORE-12] |
| Cash or counter sale | Invoice settled at once | Dr cash or tender clearing, Cr revenue, Cr output tax. Where the sale earns loyalty points, also Dr loyalty deferral, Cr loyalty liability [decision CORE-12] |
| Credit note | Return, rate difference, post-sale discount, deficiency | Dr sales return or discount, Dr output tax (when tax is adjusted), Cr customer |
| Debit note to customer | Price increase, additional charge | Dr customer, Cr revenue, Cr output tax |
| Receipt | Money against bills | Dr bank, Cr customer; settlement of open items |
| Refund | Money back | Dr customer, Cr bank; refund voucher when it reverses a taxed advance. Any part above the unrefunded credit is debited as a sales allowance [decision SWEEP-R4-3] |
| Write-off | Bad debt | Dr bad debts, Cr customer; tax relief only where law permits |
| Recurring invoice template | Subscriptions, rent, retainers | Creates invoices on schedule. Each agreement states whether billing [continues, pauses or stops](#recurring-billing-while-earlier-invoices-are-unpaid) while earlier documents are overdue [decision GP-A-016] |

A sales document to another entity of the group is one side of a [mirrored pair](/multi-entity/inter-branch-and-inter-company/#mirrored-documents-1): the customer must be the party that stands for the buying entity, and cancelling either side clears the other side's link and returns the pair to unmatched. [gap GD-A-014]

## Flow

~~~mermaid
flowchart LR
  Q[Quotation] -.-> O[Order] -.-> I[Invoice]
  A[Advance] --> I
  I --> EI{Statutory registration<br/>needed?}
  EI -->|yes| IRN[Register with tax portal] --> SH[Share: PDF, link, WhatsApp, e-mail]
  EI -->|no| SH
  SH --> C[Collect: bank transfer, UPI, card, cheque, cash]
  C --> M[Match receipt to bills]
  M --> F[Follow up overdue]
  I --> CN[Credit or debit note]
~~~

## Invoice rules that the platform must handle

| Area | Detail |
|---|---|
| Customer kinds | Registered business, unregistered business, consumer, export customer, SEZ unit, government body, related party, own branch in another state |
| Supply kinds | Goods, services, mixed lines, exempt and nil-rated lines beside taxable ones, zero-rated exports |
| Pricing | Tax-exclusive or tax-inclusive per price list; line discount, document discount, discount after supply through credit note; free quantity or item |
| Additional charges | Test freight, packing, insurance and loading under S07. Follow the principal only for qualifying incidentals or composite supplies. Evaluate separate services independently [review S3-104] |
| Bill-to and ship-to | Different parties and states; place of supply derived and shown |
| Multi-currency | Foreign-currency invoice with rate; export documentation references. A missing rate never stops the posting ([finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate)). A person is asked for a rate. An unattended posting uses the latest earlier rate, marked provisional, with an exception. If the pair of currencies has never had a rate, the document is kept as "awaiting rate" and posts when a rate is entered [decision CORE-1] |
| Round-off | Per setting; explicit ledger line. The entity may choose nearest, up or down for invoice totals [decision CORE-13] |
| Numbering | Series by branch, registration and document type; allocate identities atomically, preserve gaps and voids, warn on format exceptions and use draft numbers if setup is missing [review S3-4] |
| Withholding by customer | Expected deduction shown on the invoice or on receipt; receivable for tax credit created on settlement |
| Tax collected at source | Added by the engine where applicable |
| Terms | Due date from payment terms; instalments; early-payment discount |
| Print and share | Templates per branch and language; payment QR and link; digital signature where required |
| Attachments | Order, delivery proof, timesheet, contract |

## Getting paid

| Capability | Detail |
|---|---|
| Payment links and QR | Offer a referenced QR and link. Only confirmed funds create a receipt. Warn on an unverified destination and use the verified account or queue setup [review S3-106] |
| Virtual accounts | A unique collection account number per customer; incoming transfers identify the payer |
| Bank-feed matching | Incoming bank lines are proposed against open invoices by amount, reference and payer |
| Cheques | Received, deposited, cleared, bounced (with bank charge and re-opening of the invoice); post-dated cheques held with reminders |
| Partial and bulk receipts | One receipt across many invoices and the reverse |
| Deductions at receipt | Tax withheld, cash discount, short payment within tolerance, with reason codes |
| On-account money | Parked until allocated; ageing shows it separately |
| Refunds and reversals | Linked to the original receipt |

## Credit control and collections

| Capability | Detail |
|---|---|
| Credit limit and credit days | Per party and party group, with an entity fallback for the limit. The credit limit check runs at order confirmation, delivery and invoice posting. It has one level by default, and the entity may set a different level for order, delivery and invoice. The default level is warn at every stage; the levels are off, inform, warn, ask for a reason, ask for approval and stop. An override is recorded (who, when, what the check said, the reason) and shown on the exception list [decision TRD-2]. The invoice check covers every invoice except returns and opening invoices, including one raised from an order or delivery [gap GD-B-002]. It measures [credit exposure and overdue amount](#credit-exposure-and-overdue-amount) |
| Ageing | By due date or bill date, by branch, salesperson or any dimension |
| Reminders | Schedules before and after due date by e-mail, SMS or WhatsApp with statement and pay link |
| Promise to pay and disputes | Recorded on the open item; suppress reminders; feed the forecast |
| Collections worklist | Prioritised by amount, age and payment behaviour |
| Overdue interest | By rule; raised as a debit note |
| Customer statement and balance confirmation | On demand and at period end, with a response link |
| Bad-debt provisioning | By ageing bucket rule |

## Revenue timing

| Pattern | Handling |
|---|---|
| Point-in-time sale | Revenue when risks and rewards or control pass under the applicable standard (`04-058`, `04-108`). Goods billed before delivery follow the next row [decision TRD-7] |
| Goods billed before delivery | Use invoice date as the default operational trigger. Warn if transfer is unsupported. Offer deferral by entity, item group or line. Dr customer, Cr deferred sales and applicable GST. At transfer Dr deferred sales, Cr sales and recognise cost once. List undelivered invoices and the profit impact at close [review S3-104] [decision TRD-7] |
| Advance billing for a period (subscriptions, annual maintenance, rent) | Invoice credits deferred revenue; a schedule releases it by period |
| Milestone or percentage of completion | Revenue recognised by milestone or progress journal; contract asset while conditional, receivable once unconditional even before invoicing (`04-114`) |
| Unbilled services at period end | Accrual journal that reverses when the invoice posts |
| Deposits and retention | Held in liability or receivable accounts until conditions are met |
| Gift vouchers | Liability on sale, revenue on redemption or expiry [decision CORE-12] |
| Loyalty points | A liability is posted at each sale that earns points. The debit goes, at that sale, to a contra-revenue account (default) or an expense account. Revenue on redemption or expiry ([loyalty points](#loyalty-points)) [decision CORE-12] |

Schedules are documents with their own lifecycle, so a change of plan mid-term is an amendment with a visible trail.

Loyalty points stay a liability from sale until redemption or expiry. At each sale the liability is posted at the entity's stated value per point: debit the loyalty deferral role (an account role is a named slot that the entity maps to an account), credit loyalty liability. The entity maps the deferral role to a contra-revenue account (default), which reduces revenue, or to an expense account [gap GD-B-008] [decision CORE-12].

## Sector variations

| Sector | Variation |
|---|---|
| Counter retail, restaurants, salons | Sales arrive as daily summaries from the POS; keep invoice detail for B2B and large interstate sales to unregistered buyers (`01-151`, `11-042`) |
| Hotels | Folio from the property system; revenue by department; advances and deposits; city-ledger (credit) customers and travel agents with commission |
| Marketplace and aggregator sellers | For example, Amazon settles delivered orders net of fees (`12-005`) |
| Services and consulting | Time and expense billing, retainers, milestone invoices, withholding by nearly every customer |
| Subscription and SaaS | Recurring invoices, proration, deferred revenue, usage charges |
| Contractors | Running bills, retention money, mobilisation advance, confirm notified reverse-charge coverage by recipient and purchase before use (`11-025` for unregistered suppliers) |
| Franchisors | Royalty as a percentage of franchisee sales, franchise fee allocated to obligations and recognised as performed, over the term only for matching performance (`04-108`, `04-109`), marketing fund collections |
| Education, healthcare | Test each line against the notified exemptions before use. Support fee schedules and concessions |

## Where agents help

| Task | Agent role | Default autonomy |
|---|---|---|
| Create invoice from an e-mail, order, timesheet or chat instruction | Drafts and previews | Proposes |
| Match bank receipts to invoices | Matches on reference, amount and history | Posts only within tolerance and delegated scope. Otherwise proposes [review S3-105] |
| Chase overdue invoices | Sends scheduled reminders, drafts personal follow-ups, logs promises | Drafts by default. Send templates only under explicit destination, template, volume and expiry grants. Obtain approval for custom text [review S3-105] |
| Flag risky customers | Watches payment drift and registration status | Alerts |
| Explain a customer's balance | Walks open items and settlements | Read-only |

## Detailed rules

Unless a rule says otherwise, the settings and limits below are changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), and each change is dated and audited [decision CORE-7].

### Pricing and charges

- Price-list lookup, typed discounts and free items are applied on the platform. Automatic pricing rules and promotional schemes are decided by the [selling and buying module](/modules/trade/) when it is enabled, or by the operational or commerce system that sends the sale. Every invoice line must record the price list, rule or scheme that set its price, with its version [gap GD-A-049]
- Where a price list has quantity tiers, both bounds of a tier are inclusive. Quantity and bounds, scaled to the line's unit, are rounded to nine decimal places before the test. A blank or zero upper bound means no upper limit [gap GD-C-019]
- The core does not calculate freight or shipping charges. They arrive as charge lines, typed, calculated by the shipping charge rules of the [selling and buying module](/modules/trade/) or sent by the operational system, and are taxed as stated under [additional charges](#invoice-rules-that-the-platform-must-handle) [gap GD-A-046]

### Price and exchange rate from the order or delivery

An invoice line made from an order or delivery takes its price from that source. The exchange rate is not inherited: the invoice takes the rate for its own date [gap GD-C-015]

An entity setting, off by default, holds the price to the source. When on, each line's rate, less the source rate, is rounded to the rate precision; a difference of a set amount or more either way (default 0.01) is a mismatch. Offer all six levels, default warn when enabled. [review S3-5] Stop lists every mismatched line and its source in one refusal, unless the user holds the named override permission. Source rates are shown only to a user who may read the source document. Returns and internal transfers are not checked [gap GD-C-015]

An invoice against an order or delivery is also subject to the [billing ceiling](/workflows/purchases-and-payables/#billing-ceiling-against-orders-and-receipts) , a check at level warn by default [gap GL-C-035] [decision SWEEP-R4-2]

### Rounding

The rounding method is fixed for each class of amount, except that the entity chooses nearest, up or down for invoice totals [decision CORE-13]. It is never taken from a programming library's default, and each class has tests for exact halves [gap GD-B-022] [gap GD-C-001]

| Class of amount | Method |
|---|---|
| Line amounts | Half away from zero, to the currency's precision [gap GD-C-001] |
| Tax components | Half away from zero, at the level (line or document) set by the [tax engine](/core/tax-engine/#rounding-level-and-functional-currency-amounts); a statutory method or unit named by the rule pack takes precedence [gap GD-B-022] |
| Document total | Half away from zero, to the rounding unit below [gap GD-C-001]. For invoice totals the entity may choose nearest (half away from zero, the default), up or down [decision CORE-13] |
| Converted ledger amounts | Half away from zero, to the currency's precision [gap GD-C-001] |
| Statutory sums in returns and payments | The method and unit in the rule pack in force on the date [gap GD-B-022] |

With nearest rounding, an exact half rounds away from zero [gap GD-B-022]. A credit note for a whole invoice reverses the invoice's rounded total exactly, whatever the rounding rule (nearest, up or down). A partial credit note rounds by the entity's rule [decision CORE-13]

- The entity sets the rounding unit of the total for each currency and document kind. Where one is set, the rounded total is the amount due, and the basis of the open item; otherwise the grand total is [gap GD-C-002]
- The difference between the two posts as its own line to the round-off account and cost centre. It is never part of the taxable value or of any tax. An opening invoice uses a separate opening round-off account. Where the round-off or opening round-off account is not set, the line posts to the unassigned postings account (a holding account on every chart) and an exception (an item on a list that someone must look at and clear) is raised; the posting is not refused for that reason [decision CORE-15]. Where the round-off cost centre is not set, the line takes the entity's default cost centre and an exception is raised; the posting is not refused for that reason [gap GD-C-002] [decision CORE-15]. If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15]

### Payment terms and due dates

- Warn on negative shares or a total other than 100 after rounding to two decimals. Offer corrected shares or one provisional instalment due on the document date. Assign rounding residue to the last instalment. [review S3-6] A template with no rows is not refused: the amount is due on the document date [gap GD-A-027] [decision SWEEP-R4-6]
- Two rows with the same payment term, credit days, credit months and due-date basis raise a warning as duplicates, even if their portions differ. The warning names the later row. The user may go on. The override is recorded (who, when, what the check said, the reason) and shown on the exception list [gap GD-A-027] [decision SWEEP-R4-6]
- A due date beyond the terms is a check at level warn for anyone, under the [due date limit](/core/documents/#due-date-limit). The override is recorded and shown on the exception list. The user may record a reason and attach evidence; both stay in the audit trail of the invoice. The credit controller permission is used only where the entity raises the check to ask for approval [gap GL-A-066] [decision SWEEP-R4-6] [decision SWEEP-R3-2]

### Credit exposure and overdue amount

The credit limit is taken from the customer, else the customer group, else the entity. A blank or zero limit means no limit. It is tested at order confirmation, at delivery and on every posting of an invoice except a return or an opening invoice [gap GD-C-013] [decision TRD-2]

Exposure is measured in functional currency, including the order, delivery or invoice being checked, and counts nothing twice [gap GD-A-009] [decision TRD-2]

| Part | Amount |
|---|---|
| Ledger | The customer's debits less credits on receivable and advance control accounts [gap GD-A-009] |
| Unbilled orders | For each approved order that is not closed and not fully billed: unbilled percentage × order grand total [gap GD-A-009] |
| Unbilled deliveries | For each delivery line without an order, including partly invoiced lines [review S3-7]: line net × unbilled share of its quantity, after billed and returned quantities, × the delivery's grand total ÷ net total [gap GD-A-009] |

- A customer or group setting may leave open orders out. Orders then count only the delivered, unbilled part: the positive part of (delivered quantity ÷ ordered quantity − billed amount ÷ line amount) × line net × order grand total ÷ net total [gap GD-A-009]
- Closed or stopped deliveries are left out. Order and delivery data come from the platform or the operational feed [gap GD-A-009]
- [review S3-7] Test projected balances under the customer lock. Replace the converted slice of an order or delivery by its invoice atomically. Use remaining amounts for value billing. For zero denominators use explicit unbilled values or warn and mark exposure incomplete. Show the rate and measurement date.
- Exposure is rounded to the limit's precision. The check applies, at the level set for that stage, only when exposure is strictly above the limit; equal passes [gap GD-C-013] [decision TRD-2]

A separate **overdue-amount limit** may be set per customer or customer group. It is off by default. When on, it is a check at level warn by default, made when the customer's overdue amount, as defined for [instalments](/core/open-items/#instalments-and-overdue), is strictly above the limit. The check shows the customer, the overdue amount and the limit, and the user may go on. An entity may raise or lower the level. Going on is an override: it is recorded (who, when, what the check said, the reason) and shown on the exception list. Where the entity raises the level to stop, only a user with its own override permission may proceed. A zero limit is no limit. Returns and opening invoices are not checked [gap GD-A-010] [decision F2]

### Collection worklist

[review S3-8] Filter instalments by collector, beat, broker, town, season, flat, site and cost centre. Show receipt and application dates, disputes, retention, promises and next contact. Split short receipts into documented deductions and a still-open residual. Expected tax alone clears nothing. Match credit evidence by deductor, year, provision and amount. Age missing and wrong-year credit separately.

For money identified late preview interest corrections from effective receipt date. Post linked adjustments. Recheck open amounts and contact rights before sending. Suppress disputed portions by default and keep delivery evidence by instalment.

### Overdue charges

- Each overdue charge must record the instalments and the days it covers, what has been collected and which later notice superseded it (see [reminder notices](/core/open-items/#reminder-notices)). The same instalment and days must never be charged twice [gap GD-A-012]
- Overdue interest and fees are raised as a debit note, with tax timing per S31. For a taxable charge accrued before collection Dr customer gross, Cr fee income and Cr GST pending receipt. On collection Dr bank, Cr customer and transfer the collected tax share Dr pending, Cr output GST [review S3-9]; `J169` is used only for a fee approved and collected together, with no earlier accrual [gap GD-B-011]
- An overdue-charge policy must name the annual interest rate, the fee, the income account, the cost centre and the letter texts. It may be set for the entity, a customer group or a customer (the customer's own first, then the group's, then the entity default), is effective-dated, and only one policy per entity is the default. [gap GP-A-021] An account or cost centre named must be an enabled leaf of the same entity, and the account an income account. A rate fixed by statute comes from the rule pack in force and is not typed. [gap GP-A-021]
- Interest is simple and computed per instalment: balance × annual rate ÷ 100 ÷ day-count basis × days. Statutory interest instead follows the method of the rule pack in force, which may compound, for example [monthly rests for micro and small enterprise dues](/reports/books-and-registers/). The basis is a policy setting (default 365). [gap GP-C-011]

| Item | Rule |
|---|---|
| Days | From the day after the due date, or after the last day covered by a live earlier charge, up to and including the notice date; never below zero [gap GP-C-011] |
| Part payments | Each stretch of days uses the balance outstanding in that stretch [gap GP-C-011] |
| Rate changes | Each day uses the policy or rule pack rate in force on that day [gap GP-C-011] |
| Rounding | Once per instalment row, to the currency's precision; totals add the rounded rows [gap GP-C-011] |

- A charge notice must be in one currency, that of the invoices it chases. A fee held in functional currency is divided by the selling rate at the notice date and then rounded. A missing rate, or one not above zero, does not stop the notice: a person is asked for a rate, and only a positive rate is used. An unattended run (API, agent or batch) uses the latest earlier rate, marks the journal "rate provisional" and raises an exception (an item on a list that someone must look at and clear). [gap GP-C-012] [decision CORE-1] If the pair of currencies has never had a rate, there is no earlier one to use: the document is kept as "awaiting rate" and posts when a rate is entered [decision CORE-1]. A fee overridden by a user, zero included, is kept when the rate or policy changes, and the override records who made it. Totals are built from rounded rows, and the functional charge is converted from the rounded charge. [gap GP-C-012]

### Reminder texts

- Reminder and notice texts must be held per language, at most one per language and at most one of them marked as default. They are rendered by a restricted template engine that can read only the notice's own data, and are checked when saved: warn on syntax errors and keep a draft. Never expose fields outside permitted data. [review S3-10] [gap GP-A-024]
- Where there is no text for the customer's language, the default language text is used; with neither, offer manual text or queue a missing-text task at level warn. Text edited by hand on a notice must not be overwritten without confirmation. [gap GP-C-013]

### Bulk write-off

- The user selects posted receivables (or payables) with an open balance, optionally up to an amount; a balance equal to the ceiling is included. The preview lists party, bill, balance and account, and marks disputed or held items [gap GD-A-056]
- The run needs approval by a person other than its preparer. It posts one line per bill, with party and bill reference, against the write-off account and cost centre. A foreign-currency bill is written off at the rate it is carried at, with both currency amounts. An empty selection returns an informational zero count [review S3-10] [gap GD-A-056]

### Payment requests and links

A payment request is a record against an order or invoice, behind a payment link or QR code [gap GD-A-023]

| Aspect | Rule |
|---|---|
| Ceiling | Warn if the rounded new amount plus other live requests on this reference exceeds remaining dues or nothing is due, and list it on the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views). The entity may raise the level. From 28 December 2026 this replaces the default level ask for a reason [decision OPUS-12]. Offer a separate advance. Equal positive amounts pass [review S3-11] [gap GD-A-023] |
| States | Draft, requested, initiated, partly paid, paid, expired, cancelled, failed. A draft for the same reference is reused, not duplicated [gap GD-A-023] |
| Expiry | Each request has an expiry date (configurable default) after which it can no longer be paid [gap GD-A-023] |
| Partial payment | The request stays open for the rest and only the rest may be collected [gap GD-A-023] |
| Resend | Warn once initiated or paid. Offer status or receipt without a second demand [review S3-11] [gap GD-A-023] |
| Callback | Verify provider, merchant, currency, amount and payment ID. Only confirmed success creates a receipt. Deduplicate by payment across callbacks, polling, QR, bank and settlement feeds. Clear through tender clearing where applicable. Excess stays on account [review S3-11] [gap GD-A-023] |
| Late callback | For a cancelled or expired request it must not settle the request. Money actually received is recorded as an on-account receipt with a task to review it [gap GD-A-023] |

A payment link or receipt raised from a reminder notice must recompute, at that moment, the principal still payable on each instalment (never above the amount demanded) and the unpaid charges. Exclude cancelled, waived or superseded charges. Ask for a reason to raise a distinct new charge. Keep unexpected receipts on account. Never settle the same debt twice. [review S3-11] [gap GP-A-025]

### Customer statements

The platform must produce two statements, per customer and currency, each of which may be filtered by account, cost centre and book (the activity statement also by project): [gap GP-A-026]

| Statement | Content |
|---|---|
| Activity statement, for a date range | Opening balance, dated movements, running balance and closing balance [gap GP-A-026] |
| Open-item statement, as of a date | For each bill: number, date, due date, amount, settled, balance and ageing; unallocated credits are shown; optionally grouped by payment term [gap GP-A-026] |

The closing balance, or the total of open items less unallocated credits, must equal the ledger balance on the control accounts for the same scope. A bill appears on the open-item statement only when its rounded balance is at least one smallest currency unit. [gap GP-A-026]

- Every figure on a statement, ageing included, must be as of the statement date (the end of the range for an activity statement) and use the same scope as its lines. Ages are never counted to the day of printing. [gap GP-C-016]
- A statement must name its currency, one of the currencies the party is posted in, and never net or add across currencies. [gap GP-C-018] [decision CORE-2]
- A customer with a non-zero opening or closing balance, or any movement in the range, must get a statement; the open-item statement is produced whenever anything is open. [gap GP-C-017]
- Ageing bucket limits are named settings with inclusive upper bounds (default 30, 60, 90 and 180 days, then a last open bucket, as in the [outstanding ageing](/reports/books-and-registers/#ageing)), with a separate not-due bucket, defined once and shared by statements and reports. Age is the as-of date less the due date (posting date if none) or the bill date, as chosen; on the due-date basis an instalment due on or after the as-of date is not due. Statutory ageing bands come from the rule pack and are not replaced by these. [gap GP-C-015]
- Customer-facing statements must leave out unrealised revaluation entries by default. Other internal entries may be left out only where their net effect in the statement currency is zero; the statement says which kinds were left out, and still closes to what the customer owes. [gap GP-A-027]
- The open-item statement must be able to show post-dated and unposted receipts separately against the bills, with the amount that would remain. They never reduce the posted balance. [gap GP-A-028]

### Statement runs and schedules

- A statement run must resolve recipients from a saved selection (customer group, territory, sales partner, salesperson or named customers) and named billing contacts, and must list every selected customer as sent, failed or skipped, with the reason. [gap GP-A-029]
- Each issued statement must be stored with its as-of date, figures, recipients and delivery result. A failure is isolated to its customer, raises a task and can be retried without sending again to those already served. A run does not report success for a message that did not go out. [gap GP-C-019]
- A statement schedule is a setting: daily, weekly, fortnightly, monthly or quarterly. A scheduled activity statement runs from its end date less a set number of months to the end date, both inclusive. [gap GP-A-030] After missed runs, one current statement is sent, the missed periods are recorded, and the next date is the first one on the original schedule that is after today. [gap GP-A-030]

### Recurring billing while earlier invoices are unpaid

Each recurring agreement states what happens while an earlier document of it is overdue [decision GP-A-016]

| Choice | Effect |
|---|---|
| Continue (default) | Billing goes on, with a warning on the agreement [decision GP-A-016] |
| Pause | No billing until nothing is overdue [decision GP-A-016] |
| Stop | No billing until a user resumes it [decision GP-A-016] |

A period not billed because of pause or stop is recorded as skipped, with the reason, and is billed later only on an explicit request [decision GP-A-016]. A pause or stop that would delay an invoice beyond the date by which the rule pack in force requires it is a check at level warn by default. The check shows the statutory consequence, and the user may go on. The override is recorded (who, when, what the check said, the reason) and shown on the exception list [gap GP-A-016] [decision SWEEP-R4-5]. The detail is in [documents](/core/documents/).

### Tax and charge lines on receipts and payments

A receipt or payment may carry ordered tax and charge rows, for example bank charges, tax on an advance or an amount deducted at source. Statutory rates come from the tax engine, never typed [gap GD-A-019]

- Each row names an account, **add** or **deduct**, and a basis: a percentage of the payment amount, of an earlier row's amount or of an earlier row's running total, or a fixed amount. Warn on unresolved or forward references. Keep the row pending and offer a fixed split or elected unassigned difference. [review S3-12] Each running total is the previous one plus the signed row, rounded to currency precision [gap GD-A-019]
- Each row states whether it is **inside** the amount paid [gap GD-A-019]

| Row | Bank or cash movement | Party settled for |
|---|---|---|
| Outside | Payment amount plus additions, less deductions [gap GD-A-019] | Payment amount [gap GD-A-019] |
| Inside | Payment amount [gap GD-A-019] | Payment amount less additions, plus deductions [gap GD-A-019] |

- [review S3-12] Express each signed inside row as a fraction of base plus a fixed part, expanding earlier references in order. Base = (payment amount less signed fixed parts) ÷ (1 plus signed fractions). For 115 including 5 fixed and 10% of base, settle 100. Outside rows change only the bank leg. Warn on a nonpositive divisor and offer explicit amounts. Use bounded round-off or an elected unassigned line [gap GD-A-019]
- On money paid out, an addition debits the row's account and a deduction credits it; on money received the sides are reversed. Warn on other account currencies and offer conversion or an unassigned line [review S3-12] [gap GD-A-019]

### Bulk allocation runs

Automatic allocation of many receipts or payments runs as described under [scheduled matching](/core/open-items/#scheduled-matching), and also: [gap GD-A-022]

- The run has a record with its filters and each item's result. Each item is the unit that succeeds or fails by default, so one failure does not hold back the rest. The caller may ask for all-or-nothing for a batch; that batch then commits or rolls back as a whole. A run with failures is marked partly done, or failed if nothing succeeded, with the errors [gap GD-A-022] [decision CORE-11]
- Recheck both balances under lock. Warn on excess. Offer the available portion with excess on account or re-preview changed allocations. Never overconsume a balance [review S3-13] [gap GD-A-022] [decision CORE-11]
- Resume processes only items not done [decision CORE-11]. Cancel stops the run before its next batch, and a later step never overwrites the cancelled status [gap GD-A-022]
- While a run is queued, running or paused for a party and control account, warn with a link. Permit manual allocation under the same locks and re-evaluate affected queued rows [review S3-13] [gap GD-A-022]

### Advance balance on an order

For each sales order or contract the platform must keep a derived advance balance: advances linked to it, less those since applied to invoices, refunded or released. It is recalculated from settlement records after every change and never typed [gap GD-A-025]

### Billable time

Time to be billed arrives from the [fixed assets and projects module](/modules/assets-and-projects/) or as an external feed of approved, billable entries: project, customer (may be blank), start and end, hours, amount and currency [gap GD-A-013]

- Each entry can be billed once. A repeated entry or slice returns its existing billing link within scope. Never consume the same hours twice [review S3-5] [gap GD-A-013]
- Warn on a customer mismatch or missing operational sign-off. Offer a documented reassignment within access rights. Claim each entry or distinct slice atomically [review S3-5] [gap GD-A-013]
- An amount in another currency is converted at the rate for the invoice date [gap GD-A-013]. A missing rate never stops it: a person is asked for a rate, and only a positive rate is used. An unattended posting (API, agent or batch) uses the latest earlier rate, marks the journal "rate provisional" and raises an exception (an item on a list that someone must look at and clear). The maximum rate age is a check at level warn ([finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate)) [decision CORE-1]. If the pair of currencies has never had a rate, there is no earlier one to use: the document is kept as "awaiting rate" and posts when a rate is entered [decision CORE-1]
- Cancelling the invoice frees its entries. A credit retains the original link. Only explicit release of a credited slice makes it billable again [review S3-5] [gap GD-A-013]

### Returns and credit notes

These also apply to supplier debit notes.

- Each original line keeps a returnable quantity and value: the original less all posted returns and credits against it, in the stock unit. A note for more is a check at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level. Cancelling a note restores what it used [gap GD-A-042] [decision SWEEP-R4-3]
- A note starts from the original lines with only the remaining quantity; going above it is the check just described [decision SWEEP-R4-3]. Prefer the underlying counter receipt. If absent warn and link an exception to the summary, reconciling tender once [review S3-14] [gap GD-A-042]
- A note takes rate, place of supply and tax components from the original lines. Pricing rules are not applied again and no advance is carried over. Reverse only attributable shares of charges and discount. Under the original line lock track quantity, price-only credits, tax by head and rounded value separately. The final full return uses the residual. Treat approved excess as a separate allowance. [review S3-14] Tax reversed is capped at the original tax less earlier notes [gap GD-C-023]

### Refunds

- A refund above the unrefunded, unapplied balance of the credit it pays back, counting every earlier refund, is a check at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level [gap GD-A-044] [decision SWEEP-R4-3]
- [review S3-106] Lock the tender, credit, related allocations and pending refund attempts before release. Reserve the refundable share until confirmed or definitively failed. A retry cannot create a second payout. Reconcile provider refund IDs and confirmations before reopening capacity. Separate any additional allowance and ask for a reason on a changed destination. Human release and beneficiary rights apply.
- The excess posts as a sales allowance (a price reduction given to the customer): debit the sales allowance role, which reduces revenue, and credit the tender or the customer account ([`J228`](/core/posting-rule-catalogue/)) [decision SWEEP-R4-3] [decision SWEEP-R1-13]
- On a return, money refunded plus any write-off above the return's total (rounded total where used), by more than one tenth of the smallest currency unit, is the same check, and the excess posts the same way [gap GD-A-044] [decision SWEEP-R4-3]
- Each refund records its tender and the original receipt. It is proposed in the original tender, net of change already given, taking change from cash first [gap GD-A-044]. A counter return without the original bill has no original receipt to record. It is still allowed, with a reason (level: ask for a reason), and may be refunded in cash unless the entity limits such a refund to a voucher [decision POS-6]

### Deferred revenue after returns

Before each release, the amount left to recognise on a line is its net less returns (not below zero), less what is already recognised. Recognised includes posted entries and pending recognition journals that are not cancelled. This is computed in both document and functional currency, with the original invoice locked while returns are read [gap GL-A-087]

[review S3-15] Split by service affected. Dr deferred revenue for cancelled unearned service and Dr returns for the earned share, Cr customer for the net plus any eligible tax correction with matching Dr output GST. Rebuild the remaining schedule under the same lock, superseding affected pending releases. Reserve pending releases once. On 100 deferred, 40 posted and 30 future service cancelled, release 30 more [gap GL-A-087]

### Coupons

Redemptions are an append-only ledger of uses, each tied to its document. The [posting engine](/core/posting-engine/) counts distinct uses under a programme and coupon lock. Warn on excess and post any permitted extra discount separately [review S3-16] [gap GD-A-050]

- A coupon is valid from its start to its end date, both inclusive, tested against the day of use, not the posting date. A blank or zero use limit is no limit. A gift-card coupon is issued to one customer and asks for a reason on reassignment within rights, preserving owner history [review S3-16] [gap GD-A-050]
- One use is counted when the order or invoice posts and given back when it is cancelled. Returns, debit notes, consolidated invoices and invoices drawn wholly from an order that already used the same coupon for the same customer count nothing [gap GD-A-050]

### Loyalty points

Points are kept in an append-only ledger per customer and programme: earn, redeem, expire and reverse [gap GD-A-051]

- A posted sale that is not a return earns points while the programme is in force (both dates inclusive). Points = (grand total less value redeemed less linked returns) ÷ the tier's amount per point, truncated to a whole number. The entry records its tier and expiry date; no duration means no expiry [gap GD-A-051]
- Each sale that earns points posts a liability at the entity's stated value per point: debit the loyalty deferral role, credit loyalty liability. The deferral role maps to a contra-revenue account (default) or an expense account [decision CORE-12]
- A period-end adjustment for points expected to lapse is optional [decision CORE-12]
- Redemption draws on unexpired points, earliest expiry first. Redeeming more points than are available is a check at level warn by default. The user may go on: the customer's points balance may then go negative and shows on the exception list. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. Dr loyalty liability for value released, Dr promotion expense for any uncovered grant and Cr customer for the total. When later earnings cover a deficit, Dr newly funded liability and Cr that expense up to the value advanced. Keep each lot and expiry adjustment linked [review S3-16] [gap GD-A-051] [decision CORE-12] [decision SWEEP-R4-4]
- A linked return or its cancellation reverses the original earning and records it afresh. Cancelling a sale whose points have been redeemed is allowed. The customer's points balance may go negative and then shows on the exception list [gap GD-A-051] [decision POS-8]. The level is warn by default, and a reason is optional [decision OPUS-12]
- A redemption is tested as of its date and against every later use. For loyalty points, one that would leave a later redemption uncovered, such as a back-dated one, is the same check at level warn [decision SWEEP-R4-4]. The same test applies to every other expiring balance, such as vouchers, where uncovered value is the same check at level warn [decision SWEEP-WF-18] and becomes a separately funded concession. Recompute affected lots and post deltas only [review S3-16] [gap GD-C-024]

## Scenario catalogue

| Stage or topic | Scenarios |
|---|---|
| Invoice a business or consumer for goods or services | [S01](/workflows/sales-scenarios/#s01-intra-state-b2b-goods-sale), [S02](/workflows/sales-scenarios/#s02-inter-state-b2b-goods-sale), [S03](/workflows/sales-scenarios/#s03-consumer-and-unregistered-sales), [S04](/workflows/sales-scenarios/#s04-services-and-place-of-supply) |
| Determine delivery, export or special zone treatment | [S05](/workflows/sales-scenarios/#s05-bill-to-ship-to-sale), [S13](/workflows/sales-scenarios/#s13-goods-and-service-exports), [S14](/workflows/sales-scenarios/#s14-special-economic-zones-and-deemed-exports) |
| Identify own registrations and related buyers | [S17](/workflows/sales-scenarios/#s17-transfers-between-own-registrations), [S18](/workflows/sales-scenarios/#s18-related-party-sale) |
| Classify lines, incidentals, inclusive prices and special values | [S06](/workflows/sales-scenarios/#s06-exempt-nil-rated-and-non-gst-lines), [S07](/workflows/sales-scenarios/#s07-composite-and-mixed-supplies-with-incidentals), [S08](/workflows/sales-scenarios/#s08-tax-inclusive-pricing-and-mrp), [S38](/workflows/sales-scenarios/#s38-second-hand-margin-and-pure-agent-costs) |
| Apply discounts, advances, refunds and security deposits | [S09](/workflows/sales-scenarios/#s09-invoice-post-sale-and-cash-discounts), [S10](/workflows/sales-scenarios/#s10-goods-and-service-advances), [S34](/workflows/sales-scenarios/#s34-security-deposits-and-retention) |
| Number, round, sign, register and share the invoice | [S15](/workflows/sales-scenarios/#s15-e-invoice-registration-and-cancellation), [S32](/workflows/sales-scenarios/#s32-invoice-series-fields-rounding-and-signature), [S37](/workflows/sales-scenarios/#s37-consumer-dynamic-qr-code) |
| Document movement, free issues and asset disposals | [S16](/workflows/sales-scenarios/#s16-movement-approval-sales-and-job-work), [S19](/workflows/sales-scenarios/#s19-samples-gifts-and-free-supplies), [S20](/workflows/sales-scenarios/#s20-disposal-of-used-capital-goods) |
| Correct a bill or a reported sale | [S11](/workflows/sales-scenarios/#s11-returns-rate-differences-and-deficiencies), [S12](/workflows/sales-scenarios/#s12-debit-note-or-supplementary-invoice), [S29](/workflows/sales-scenarios/#s29-correcting-a-reported-invoice) |
| Check who pays tax and which document to issue | [S21](/workflows/sales-scenarios/#s21-outward-reverse-charge), [S28](/workflows/sales-scenarios/#s28-composition-seller) |
| Reconcile customer deductions and seller collections | [S22](/workflows/sales-scenarios/#s22-customer-deducts-income-tax), [S23](/workflows/sales-scenarios/#s23-gst-deduction-by-government-and-notified-customers), [S24](/workflows/sales-scenarios/#s24-seller-collects-income-tax) |
| Match marketplace payouts, receipts, cheques and QR payments | [S25](/workflows/sales-scenarios/#s25-marketplace-sales-and-settlements), [S33](/workflows/sales-scenarios/#s33-cash-cheque-digital-and-unallocated-receipts), [S37](/workflows/sales-scenarios/#s37-consumer-dynamic-qr-code) |
| Follow up overdue bills, interest, write-offs and confirmations | [S30](/workflows/sales-scenarios/#s30-bad-debt-and-recovery), [S31](/workflows/sales-scenarios/#s31-interest-and-late-fees), [S40](/workflows/sales-scenarios/#s40-customer-confirmations-and-ageing) |
| Recognise recurring revenue, vouchers and unbilled work | [S26](/workflows/sales-scenarios/#s26-recurring-and-continuous-services), [S27](/workflows/sales-scenarios/#s27-vouchers-and-gift-cards), [S39](/workflows/sales-scenarios/#s39-turnover-cut-off-and-unbilled-revenue) |
| Handle retention, progress bills and agency arrangements | [S34](/workflows/sales-scenarios/#s34-security-deposits-and-retention), [S35](/workflows/sales-scenarios/#s35-works-contracts-and-running-account-bills), [S36](/workflows/sales-scenarios/#s36-agents-and-consignment) |
| Work through rate changes and further month-end cases | [S08A](/workflows/sales-scenarios/#s08a-rate-transition-and-retail-valuation), [S41](/workflows/sales-scenarios/#s41-combined-government-deductions) to [S51](/workflows/sales-scenarios/#s51-wrong-gst-head) |
| Review agent suggestions for invoicing, receipt matching and collections | [S15](/workflows/sales-scenarios/#s15-e-invoice-registration-and-cancellation), [S33](/workflows/sales-scenarios/#s33-cash-cheque-digital-and-unallocated-receipts), [S40](/workflows/sales-scenarios/#s40-customer-confirmations-and-ageing) |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| SAL-01 | Invoice, credit note, debit note, advance receipt, receipt, refund and write-off documents with the journals above | P0 |
| SAL-02 | All customer and supply kinds, bill-to and ship-to, inclusive and exclusive pricing, discounts and additional charges | P0 |
| SAL-03 | Offer registration before sharing. Warn on missing registration, show consequences and permit sharing with actual status, never an invented IRN [review S3-4] | P0 |
| SAL-04 | Payment QR and link on documents; receipts matched from bank feed | P0 |
| SAL-05 | Cheque and post-dated cheque handling including bounce | P1 |
| SAL-06 | Credit limit and credit days; the credit limit check is at level warn by default at order, delivery and invoice, and the entity may set a different level for each [decision TRD-2] | P0 |
| SAL-07 | Reminder schedules across e-mail, SMS and WhatsApp with statements | P0 |
| SAL-08 | Deferred revenue and recognition schedules | P1 |
| SAL-09 | Recurring invoice templates with proration | P1 |
| SAL-10 | Customer withholding expected, recorded and reconciled against the tax-credit statement | P0 |
| SAL-11 | Virtual accounts per customer | P2 |
| SAL-12 | Overdue interest and bad-debt provisioning rules | P2 |
