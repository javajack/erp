---
title: "Sales and receivables"
description: "From invoice to cash: document types, tax, collections, credit control and the edge cases Indian businesses meet daily."
sidebar:
  order: 1
---

Scope: billing a customer and collecting the money. Quotations, orders and delivery are optional lead-ins; many users start at the invoice. Stock movement is outside the platform (see [External sub-ledgers](/core/external-subledgers/)).

## Documents

| Document | Purpose | Journal on posting |
|---|---|---|
| Quotation, proforma | Offer; no accounting effect | None |
| Sales order | Commitment; optional | None |
| Advance receipt | Money before supply | Dr bank, Cr customer advance; tax on advance where the law requires, with a receipt voucher |
| Sales invoice | Tax invoice or bill of supply | Dr customer, Cr revenue by line, Cr output tax by component, round-off |
| Cash or counter sale | Invoice settled at once | Dr cash or tender clearing, Cr revenue, Cr output tax |
| Credit note | Return, rate difference, post-sale discount, deficiency | Dr sales return or discount, Dr output tax (when tax is adjusted), Cr customer |
| Debit note to customer | Price increase, additional charge | Dr customer, Cr revenue, Cr output tax |
| Receipt | Money against bills | Dr bank, Cr customer; settlement of open items |
| Refund | Money back | Dr customer, Cr bank; refund voucher when it reverses a taxed advance |
| Write-off | Bad debt | Dr bad debts, Cr customer; tax relief only where law permits |
| Recurring invoice template | Subscriptions, rent, retainers | Creates invoices on schedule |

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
| Additional charges | Freight, packing, insurance, loading: taxed with the principal supply by pack rule |
| Bill-to and ship-to | Different parties and states; place of supply derived and shown |
| Multi-currency | Foreign-currency invoice with rate; export documentation references |
| Round-off | Per setting; explicit ledger line |
| Numbering | Series by branch, registration and document type; legal constraints enforced |
| Withholding by customer | Expected deduction shown on the invoice or on receipt; receivable for tax credit created on settlement |
| Tax collected at source | Added by the engine where applicable |
| Terms | Due date from payment terms; instalments; early-payment discount |
| Print and share | Templates per branch and language; payment QR and link; digital signature where required |
| Attachments | Order, delivery proof, timesheet, contract |

## Getting paid

| Capability | Detail |
|---|---|
| Payment links and QR | Dynamic UPI QR and link on every invoice carrying amount and reference, so the receipt matches itself |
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
| Credit limit and credit days | Per party and party group; checked at invoice posting; action is warn, require approval or block |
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
| Point-in-time sale | Revenue when risks and rewards or control pass under the applicable standard (`04-058`, `04-108`) |
| Advance billing for a period (subscriptions, annual maintenance, rent) | Invoice credits deferred revenue; a schedule releases it by period |
| Milestone or percentage of completion | Revenue recognised by milestone or progress journal; contract asset while conditional, receivable once unconditional even before invoicing (`04-114`) |
| Unbilled services at period end | Accrual journal that reverses when the invoice posts |
| Deposits and retention | Held in liability or receivable accounts until conditions are met |
| Gift vouchers and loyalty points | Liability on sale, revenue on redemption or expiry |

Schedules are documents with their own lifecycle, so a change of plan mid-term is an amendment with a visible trail.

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
| Match bank receipts to invoices | Matches on reference, amount and history | Posts within tolerance, proposes otherwise |
| Chase overdue invoices | Sends scheduled reminders, drafts personal follow-ups, logs promises | Sends templates automatically; drafts custom messages for approval |
| Flag risky customers | Watches payment drift and registration status | Alerts |
| Explain a customer's balance | Walks open items and settlements | Read-only |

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
| Review agent suggestions for invoicing, receipt matching and collections | [S15](/workflows/sales-scenarios/#s15-e-invoice-registration-and-cancellation), [S33](/workflows/sales-scenarios/#s33-cash-cheque-digital-and-unallocated-receipts), [S40](/workflows/sales-scenarios/#s40-customer-confirmations-and-ageing) |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| SAL-01 | Invoice, credit note, debit note, advance receipt, receipt, refund and write-off documents with the journals above | P0 |
| SAL-02 | All customer and supply kinds, bill-to and ship-to, inclusive and exclusive pricing, discounts and additional charges | P0 |
| SAL-03 | Statutory registration of documents through the country pack before sharing | P0 |
| SAL-04 | Payment QR and link on documents; receipts matched from bank feed | P0 |
| SAL-05 | Cheque and post-dated cheque handling including bounce | P1 |
| SAL-06 | Credit limit and credit days with warn, approve or block | P0 |
| SAL-07 | Reminder schedules across e-mail, SMS and WhatsApp with statements | P0 |
| SAL-08 | Deferred revenue and recognition schedules | P1 |
| SAL-09 | Recurring invoice templates with proration | P1 |
| SAL-10 | Customer withholding expected, recorded and reconciled against the tax-credit statement | P0 |
| SAL-11 | Virtual accounts per customer | P2 |
| SAL-12 | Overdue interest and bad-debt provisioning rules | P2 |
