---
title: "Sales invoice and point of sale"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 5
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,542 lines of logic in 49 files). **900 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **26 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

An invoice can record what a customer owes, move goods, collect money and release or consume rewards. These events need not happen together. The first design decision is which document the cashier creates. The global choice defaults to **Sales Invoice** ([E-ACC-SINV-473](/kb/rules/e-acc-sinv-4/#e-acc-sinv-473)). In that mode each checkout runs the sales accounting process immediately. Closing the till records the link to those sales. In **POS Invoice** mode a receipt records payments and consumes available stock pending consolidation. A later merge produces the Sales Invoices that run the accounting process. A closing can include both types, even though only the receipt rows feed the merge ([E-ACC-SINV-033](/kb/rules/e-acc-sinv-1/#e-acc-sinv-033), [E-ACC-SINV-039](/kb/rules/e-acc-sinv-1/#e-acc-sinv-039), [E-ACC-SINV-046](/kb/rules/e-acc-sinv-1/#e-acc-sinv-046), [E-ACC-SINV-079](/kb/rules/e-acc-sinv-1/#e-acc-sinv-079), [E-ACC-SINV-092](/kb/rules/e-acc-sinv-1/#e-acc-sinv-092)–[E-ACC-SINV-095](/kb/rules/e-acc-sinv-1/#e-acc-sinv-095), [E-ACC-SINV-191](/kb/rules/e-acc-sinv-2/#e-acc-sinv-191)–[E-ACC-SINV-195](/kb/rules/e-acc-sinv-2/#e-acc-sinv-195)).

This chapter follows the ERPNext snapshot at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`. The numbered rules give the evidence, field precision, failure cases and test references. The field dictionary at the end separates form metadata from the checks in the controllers. Inherited services whose full policies remain outside this account are listed under Open questions.

## Entities

Child records belong to the parent transaction or configuration. The final column indexes each schema, including its naming and role rules where applicable. Required fields and defaults appear in the dictionary. A definition can carry an `amended_from` field while granting no role the amend right, as the closing entry does ([E-ACC-SINV-368](/kb/rules/e-acc-sinv-3/#e-acc-sinv-368)). Declared fetches are applied again by the server on save and submission, not only by the form ([E-ACC-SINV-373](/kb/rules/e-acc-sinv-3/#e-acc-sinv-373), [E-ACC-SINV-414](/kb/rules/e-acc-sinv-4/#e-acc-sinv-414), [E-ACC-SINV-522](/kb/rules/e-acc-sinv-5/#e-acc-sinv-522), [E-ACC-SINV-554](/kb/rules/e-acc-sinv-5/#e-acc-sinv-554)).

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| POS Closing Entry | Reconciliation of a shift | Period, cashier, totals, variance and failure detail | Opening, profile, both sales tables, taxes and payment reconciliation | submittable document, amendment link | [E-ACC-SINV-366](/kb/rules/e-acc-sinv-3/#e-acc-sinv-366)–[E-ACC-SINV-375](/kb/rules/e-acc-sinv-3/#e-acc-sinv-375), [E-ACC-SINV-815](/kb/rules/e-acc-sinv-7/#e-acc-sinv-815)–[E-ACC-SINV-817](/kb/rules/e-acc-sinv-7/#e-acc-sinv-817), [E-ACC-SINV-903](/kb/rules/e-acc-sinv-8/#e-acc-sinv-903) |
| POS Closing Entry Detail | Count of one tender | Mode, float, expected, counted and difference | Closing and payment mode | child table | [E-ACC-SINV-376](/kb/rules/e-acc-sinv-3/#e-acc-sinv-376)–[E-ACC-SINV-377](/kb/rules/e-acc-sinv-3/#e-acc-sinv-377), [E-ACC-SINV-818](/kb/rules/e-acc-sinv-7/#e-acc-sinv-818) |
| POS Closing Entry Taxes | Tax collected in a shift | Tax account and amount | Closing and account | child table | [E-ACC-SINV-378](/kb/rules/e-acc-sinv-3/#e-acc-sinv-378), [E-ACC-SINV-819](/kb/rules/e-acc-sinv-7/#e-acc-sinv-819) |
| POS Customer Group | Customer scope | Customer group | Profile and group tree | child table | [E-ACC-SINV-379](/kb/rules/e-acc-sinv-3/#e-acc-sinv-379), [E-ACC-SINV-820](/kb/rules/e-acc-sinv-7/#e-acc-sinv-820) |
| POS Field | Additional checkout input | Field, label, type, options, default and access flags | Settings and invoice metadata | child table | [E-ACC-SINV-380](/kb/rules/e-acc-sinv-3/#e-acc-sinv-380)–[E-ACC-SINV-381](/kb/rules/e-acc-sinv-3/#e-acc-sinv-381), [E-ACC-SINV-821](/kb/rules/e-acc-sinv-7/#e-acc-sinv-821) |
| POS Invoice | Receipt awaiting consolidation | Customer, currency, cart, payments, outstanding and return flags | Profile, source receipt and consolidated sale | submittable document, amendment link | [E-ACC-SINV-382](/kb/rules/e-acc-sinv-3/#e-acc-sinv-382)–[E-ACC-SINV-418](/kb/rules/e-acc-sinv-4/#e-acc-sinv-418), [E-ACC-SINV-822](/kb/rules/e-acc-sinv-7/#e-acc-sinv-822)–[E-ACC-SINV-836](/kb/rules/e-acc-sinv-7/#e-acc-sinv-836), [E-ACC-SINV-901](/kb/rules/e-acc-sinv-8/#e-acc-sinv-901) |
| POS Invoice Item | Product or service on a receipt | Units, quantity, prices, stock tracking and income | Receipt, source item, order and delivery detail | child table | [E-ACC-SINV-419](/kb/rules/e-acc-sinv-4/#e-acc-sinv-419)–[E-ACC-SINV-439](/kb/rules/e-acc-sinv-4/#e-acc-sinv-439), [E-ACC-SINV-837](/kb/rules/e-acc-sinv-7/#e-acc-sinv-837)–[E-ACC-SINV-844](/kb/rules/e-acc-sinv-7/#e-acc-sinv-844) |
| POS Invoice Merge Log | Batch linking receipts to accounting documents | Customer or group, posting clock and output names | Closing, receipts, sale and credit | submittable document, amendment link | [E-ACC-SINV-440](/kb/rules/e-acc-sinv-4/#e-acc-sinv-440)–[E-ACC-SINV-445](/kb/rules/e-acc-sinv-4/#e-acc-sinv-445), [E-ACC-SINV-845](/kb/rules/e-acc-sinv-7/#e-acc-sinv-845) |
| POS Invoice Reference | Receipt selected for processing | Receipt, customer, date, amount and return link | Closing or merge log and POS Invoice | child table | [E-ACC-SINV-446](/kb/rules/e-acc-sinv-4/#e-acc-sinv-446)–[E-ACC-SINV-448](/kb/rules/e-acc-sinv-4/#e-acc-sinv-448), [E-ACC-SINV-846](/kb/rules/e-acc-sinv-7/#e-acc-sinv-846) |
| POS Item Group | Catalog scope | Item group | Profile and group tree | child table | [E-ACC-SINV-449](/kb/rules/e-acc-sinv-4/#e-acc-sinv-449), [E-ACC-SINV-847](/kb/rules/e-acc-sinv-7/#e-acc-sinv-847) |
| POS Opening Entry | Cashier session | Cashier, profile, company, start and status | Opening balances and eventual closing | submittable document, amendment link | [E-ACC-SINV-450](/kb/rules/e-acc-sinv-4/#e-acc-sinv-450), [E-ACC-SINV-452](/kb/rules/e-acc-sinv-4/#e-acc-sinv-452)–[E-ACC-SINV-455](/kb/rules/e-acc-sinv-4/#e-acc-sinv-455), [E-ACC-SINV-848](/kb/rules/e-acc-sinv-7/#e-acc-sinv-848) |
| POS Opening Entry Detail | Starting float | Mode and opening amount | Opening and payment mode | child table | [E-ACC-SINV-456](/kb/rules/e-acc-sinv-4/#e-acc-sinv-456)–[E-ACC-SINV-457](/kb/rules/e-acc-sinv-4/#e-acc-sinv-457), [E-ACC-SINV-849](/kb/rules/e-acc-sinv-7/#e-acc-sinv-849) |
| POS Payment Method | Tender enabled at a till | Mode, default and refund eligibility | Profile and payment mode | child table | [E-ACC-SINV-458](/kb/rules/e-acc-sinv-4/#e-acc-sinv-458)–[E-ACC-SINV-460](/kb/rules/e-acc-sinv-4/#e-acc-sinv-460), [E-ACC-SINV-850](/kb/rules/e-acc-sinv-7/#e-acc-sinv-850) |
| POS Profile | Till policy | Company, currency, warehouse, accounts, editing and payment options | Users, groups, payment methods and print defaults | standalone non-submittable document, disabled flag | [E-ACC-SINV-461](/kb/rules/e-acc-sinv-4/#e-acc-sinv-461)–[E-ACC-SINV-467](/kb/rules/e-acc-sinv-4/#e-acc-sinv-467), [E-ACC-SINV-851](/kb/rules/e-acc-sinv-7/#e-acc-sinv-851)–[E-ACC-SINV-854](/kb/rules/e-acc-sinv-7/#e-acc-sinv-854), [E-ACC-SINV-902](/kb/rules/e-acc-sinv-8/#e-acc-sinv-902) |
| POS Profile User | Cashier assignment | User and default choice | Profile and user | child table | [E-ACC-SINV-468](/kb/rules/e-acc-sinv-4/#e-acc-sinv-468)–[E-ACC-SINV-469](/kb/rules/e-acc-sinv-4/#e-acc-sinv-469), [E-ACC-SINV-855](/kb/rules/e-acc-sinv-7/#e-acc-sinv-855) |
| POS Search Fields | Catalog search attribute | Selected field and stored field name | Settings and Item metadata | child table | [E-ACC-SINV-470](/kb/rules/e-acc-sinv-4/#e-acc-sinv-470), [E-ACC-SINV-856](/kb/rules/e-acc-sinv-7/#e-acc-sinv-856) |
| POS Settings | Site checkout policy | Invoice type and change posting switch | Extra fields and search fields | singleton | [E-ACC-SINV-471](/kb/rules/e-acc-sinv-4/#e-acc-sinv-471)–[E-ACC-SINV-473](/kb/rules/e-acc-sinv-4/#e-acc-sinv-473), [E-ACC-SINV-857](/kb/rules/e-acc-sinv-7/#e-acc-sinv-857) |
| Sales Invoice | Customer bill, credit or debit adjustment | Company, party, dates, currency, totals, debt and stock flags | Orders, deliveries, projects, customer, source sale and closing | submittable document, amendment link | [E-ACC-SINV-474](/kb/rules/e-acc-sinv-4/#e-acc-sinv-474)–[E-ACC-SINV-526](/kb/rules/e-acc-sinv-5/#e-acc-sinv-526), [E-ACC-SINV-858](/kb/rules/e-acc-sinv-7/#e-acc-sinv-858)–[E-ACC-SINV-874](/kb/rules/e-acc-sinv-8/#e-acc-sinv-874), [E-ACC-SINV-899](/kb/rules/e-acc-sinv-8/#e-acc-sinv-899), [E-ACC-SINV-900](/kb/rules/e-acc-sinv-8/#e-acc-sinv-900) |
| Sales Invoice Advance | Advance applied to a bill | Available and allocated values, rate and exchange difference | Invoice and source voucher or row | child table | [E-ACC-SINV-527](/kb/rules/e-acc-sinv-5/#e-acc-sinv-527)–[E-ACC-SINV-530](/kb/rules/e-acc-sinv-5/#e-acc-sinv-530), [E-ACC-SINV-875](/kb/rules/e-acc-sinv-8/#e-acc-sinv-875) |
| Sales Invoice Item | Billed good, service or asset | Quantity, prices, income, deferral, inventory and dimensions | Invoice, item, asset, order, delivery and source detail | child table | [E-ACC-SINV-531](/kb/rules/e-acc-sinv-5/#e-acc-sinv-531)–[E-ACC-SINV-559](/kb/rules/e-acc-sinv-5/#e-acc-sinv-559), [E-ACC-SINV-876](/kb/rules/e-acc-sinv-8/#e-acc-sinv-876)–[E-ACC-SINV-885](/kb/rules/e-acc-sinv-8/#e-acc-sinv-885) |
| Sales Invoice Payment | Tender received or refunded | Mode, account, amount, company amount and clearance | Both invoice types and payment mode | child table | [E-ACC-SINV-560](/kb/rules/e-acc-sinv-5/#e-acc-sinv-560), [E-ACC-SINV-562](/kb/rules/e-acc-sinv-5/#e-acc-sinv-562)–[E-ACC-SINV-564](/kb/rules/e-acc-sinv-5/#e-acc-sinv-564), [E-ACC-SINV-886](/kb/rules/e-acc-sinv-8/#e-acc-sinv-886) |
| Sales Invoice Reference | Direct sale included in a shift | Invoice, date, customer, amount and return link | Closing and Sales Invoice | child table | [E-ACC-SINV-565](/kb/rules/e-acc-sinv-5/#e-acc-sinv-565)–[E-ACC-SINV-567](/kb/rules/e-acc-sinv-5/#e-acc-sinv-567), [E-ACC-SINV-887](/kb/rules/e-acc-sinv-8/#e-acc-sinv-887) |
| Sales Invoice Timesheet | Time billed to a customer | Interval, hours, value and activity | Invoice, timesheet and time log | child table | [E-ACC-SINV-568](/kb/rules/e-acc-sinv-5/#e-acc-sinv-568)–[E-ACC-SINV-569](/kb/rules/e-acc-sinv-5/#e-acc-sinv-569), [E-ACC-SINV-888](/kb/rules/e-acc-sinv-8/#e-acc-sinv-888) |

## Lifecycle and states

Keep the document lifecycle separate from the operational status. Draft, submitted and cancelled are the persistence states. A submitted record can have a changing payment, shift or processing status.

* **Opening.** A new shift uses the POS-OPE year series with a five-digit counter, today’s posting date, manual date entry off and Draft status. Submission makes it Open. A closing reference makes a submitted shift Closed. Removing it restores Open. Cancellation sets Cancelled and publishes a session event. Cancellation requires the session query through now to find no pending transactions. An invoice dated before the period start, or owned by another user, does not block it ([E-ACC-SINV-023](/kb/rules/e-acc-sinv-1/#e-acc-sinv-023), [E-ACC-SINV-030](/kb/rules/e-acc-sinv-1/#e-acc-sinv-030), [E-ACC-SINV-043](/kb/rules/e-acc-sinv-1/#e-acc-sinv-043), [E-ACC-SINV-450](/kb/rules/e-acc-sinv-4/#e-acc-sinv-450)).
* **Closing.** Submission initiates work and broadcasts closure. An asynchronous job can still be Queued when clients hear the broadcast. Successful creation records Submitted, clears the error and links the opening. Reversal unwinds the logs and restores the opening. Failed work may leave a submitted or cancelled document with a failure status. A queued reversal asks for Queued, yet a cancelled closing stores Cancelled while the job is still pending, and a later failure overwrites it with Failed. The closing links of direct sales are cleared at once even when the reversal is queued. Recovery must check both states ([E-ACC-SINV-039](/kb/rules/e-acc-sinv-1/#e-acc-sinv-039)–[E-ACC-SINV-043](/kb/rules/e-acc-sinv-1/#e-acc-sinv-043), [E-ACC-SINV-079](/kb/rules/e-acc-sinv-1/#e-acc-sinv-079)–[E-ACC-SINV-088](/kb/rules/e-acc-sinv-1/#e-acc-sinv-088), [E-ACC-SINV-910](/kb/rules/e-acc-sinv-8/#e-acc-sinv-910)).
* **Receipt.** A submitted receipt with a consolidation link is Consolidated even if it has a balance. Otherwise test overdue debt, partial payment and unpaid debt in that order. A settled sale with a submitted return becomes Credit Note Issued. A return then takes precedence over Paid, with Submitted as the fallback. A receipt submission posts no general ledger or stock ledger entries of its own ([E-ACC-SINV-093](/kb/rules/e-acc-sinv-1/#e-acc-sinv-093)). Later collections and changes to the original's returns can refresh status ([E-ACC-SINV-097](/kb/rules/e-acc-sinv-1/#e-acc-sinv-097)–[E-ACC-SINV-098](/kb/rules/e-acc-sinv-1/#e-acc-sinv-098), [E-ACC-SINV-118](/kb/rules/e-acc-sinv-1/#e-acc-sinv-118)–[E-ACC-SINV-120](/kb/rules/e-acc-sinv-1/#e-acc-sinv-120), [E-ACC-SINV-134](/kb/rules/e-acc-sinv-2/#e-acc-sinv-134)).
* **Loading and status refresh.** A status refresh given an explicit status derives nothing and does not assign it, and the word Cancelled is computed but not written by the refresh ([E-ACC-SINV-317](/kb/rules/e-acc-sinv-3/#e-acc-sinv-317)).
* **Sales Invoice.** For submitted records, test Internal Transfer, Overdue, Partly Paid, Unpaid, Credit Note Issued, Return, Paid and finally Submitted in order. Debt statuses carry the discounting suffix only while financing is Disbursed. Disbursed outranks Settled in the financing lookup. The portal indicator uses a simpler sign and due-date test, so its label can differ ([E-ACC-SINV-174](/kb/rules/e-acc-sinv-2/#e-acc-sinv-174), [E-ACC-SINV-317](/kb/rules/e-acc-sinv-3/#e-acc-sinv-317)–[E-ACC-SINV-319](/kb/rules/e-acc-sinv-3/#e-acc-sinv-319), [E-ACC-SINV-915](/kb/rules/e-acc-sinv-8/#e-acc-sinv-915), [E-ACC-SINV-321](/kb/rules/e-acc-sinv-3/#e-acc-sinv-321)–[E-ACC-SINV-322](/kb/rules/e-acc-sinv-3/#e-acc-sinv-322)).
* **Amendment and reversal.** New amendments start as drafts and enable the explicit posting clock for sales. The generic status setters skip derivation under an explicit override and the cancellation branch changes a local parameter. Preserve the explicit cancellation writes. A cancelled intercompany document keeps its own reference to support amendment, while the other side can be cleared or redirected ([E-ACC-SINV-097](/kb/rules/e-acc-sinv-1/#e-acc-sinv-097), [E-ACC-SINV-202](/kb/rules/e-acc-sinv-2/#e-acc-sinv-202), [E-ACC-SINV-239](/kb/rules/e-acc-sinv-2/#e-acc-sinv-239), [E-ACC-SINV-317](/kb/rules/e-acc-sinv-3/#e-acc-sinv-317), [E-ACC-SINV-326](/kb/rules/e-acc-sinv-3/#e-acc-sinv-326)).

## Main flows

### Open and operate a till

1. Select the site invoice type, validate extra fields and catalog search keys, then configure the profile. A mode change is blocked by a submitted open shift anywhere. A move to direct billing also requires the unconsolidated receipt backlog to be empty ([E-ACC-SINV-001](/kb/rules/e-acc-sinv-1/#e-acc-sinv-001)–[E-ACC-SINV-009](/kb/rules/e-acc-sinv-1/#e-acc-sinv-009)). Saving or deleting a profile rebuilds the stored checkout preference of every default profile user ([E-ACC-SINV-019](/kb/rules/e-acc-sinv-1/#e-acc-sinv-019)). Profile validation covers selling terms, disabled status, company ownership, accounts, dimensions, groups and a single default tender ([E-ACC-SINV-010](/kb/rules/e-acc-sinv-1/#e-acc-sinv-010)–[E-ACC-SINV-019](/kb/rules/e-acc-sinv-1/#e-acc-sinv-019)).
2. Look up the user's active openings, choose an eligible profile and submit the starting balances. An empty user table or any blank user row admits users outside the list. An Open shift reserves both its cashier and its profile even without a separate submission or company test. Each opening mode needs a company account and a unique nonnegative balance. The checkout page resumes the newest unclosed session; otherwise it opens the dialog only for a user who may create the configured invoice type, and the server creates and submits the opening ([E-ACC-SINV-022](/kb/rules/e-acc-sinv-1/#e-acc-sinv-022)–[E-ACC-SINV-029](/kb/rules/e-acc-sinv-1/#e-acc-sinv-029), [E-ACC-SINV-617](/kb/rules/e-acc-sinv-5/#e-acc-sinv-617)–[E-ACC-SINV-619](/kb/rules/e-acc-sinv-5/#e-acc-sinv-619), [E-ACC-SINV-930](/kb/rules/e-acc-sinv-8/#e-acc-sinv-930), [E-ACC-SINV-931](/kb/rules/e-acc-sinv-8/#e-acc-sinv-931)).
3. Select a customer, then search or scan. Apply the profile's catalog scope, price list, selling unit and availability. The scanner checks a cached result before barcode, serial, batch and warehouse, with item access checks even for cached products ([E-ACC-SINV-670](/kb/rules/e-acc-sinv-6/#e-acc-sinv-670)–[E-ACC-SINV-671](/kb/rules/e-acc-sinv-6/#e-acc-sinv-671)). A selector click requests one more unit. A new line needs a customer, code and nonzero rate. Enter selects and clears a sole match. A scanned miss resets the search and scan flag, while multiple matches remain for selection. The browser distinguishes rows by their item and tracking data, edits quantities in selling units, keeps the first serial group on the original line and clones one row per additional batch with quantity equal to its serial count, and restricts rate and discount edits separately. Choosing a customer pulls party details and pricing, and profile data arrives with customer groups expanded to their subtrees. Cart images can be hidden, clicking a quantity, rate or discount field in the item panel arms the keypad, and the cart, search, panel and summary have keyboard shortcuts ([E-ACC-SINV-151](/kb/rules/e-acc-sinv-2/#e-acc-sinv-151)–[E-ACC-SINV-162](/kb/rules/e-acc-sinv-2/#e-acc-sinv-162), [E-ACC-SINV-622](/kb/rules/e-acc-sinv-5/#e-acc-sinv-622), [E-ACC-SINV-625](/kb/rules/e-acc-sinv-6/#e-acc-sinv-625)–[E-ACC-SINV-648](/kb/rules/e-acc-sinv-6/#e-acc-sinv-648), [E-ACC-SINV-768](/kb/rules/e-acc-sinv-7/#e-acc-sinv-768)–[E-ACC-SINV-774](/kb/rules/e-acc-sinv-7/#e-acc-sinv-774), [E-ACC-SINV-577](/kb/rules/e-acc-sinv-5/#e-acc-sinv-577), [E-ACC-SINV-892](/kb/rules/e-acc-sinv-8/#e-acc-sinv-892)–[E-ACC-SINV-898](/kb/rules/e-acc-sinv-8/#e-acc-sinv-898), [E-ACC-SINV-905](/kb/rules/e-acc-sinv-8/#e-acc-sinv-905), [E-ACC-SINV-906](/kb/rules/e-acc-sinv-8/#e-acc-sinv-906), [E-ACC-SINV-929](/kb/rules/e-acc-sinv-8/#e-acc-sinv-929), [E-ACC-SINV-932](/kb/rules/e-acc-sinv-8/#e-acc-sinv-932), [E-ACC-SINV-933](/kb/rules/e-acc-sinv-8/#e-acc-sinv-933)).
4. Choose tenders, a coupon or rewards. The keypad operates on scaled integer digits. Full discount can bypass the browser's zero-payment check. Receipt validation checks tender presence, signs, profile company and coverage. Before submission the receipt checks configured mandatory fields and recalculates outstanding. A browser completion check can prompt for a falsy value even when the server would skip that field. Disabled modes fail outside runtime consolidation ([E-ACC-SINV-673](/kb/rules/e-acc-sinv-6/#e-acc-sinv-673)). The phone request route handles the first phone row and may resend an existing request. A qualifying paid request is checked again at receipt submission. Server validation of a receipt first applies the profile again, which can replace the change account, warehouse, price list and currency chosen by hand, and then runs the receipt checks in a fixed order ([E-ACC-SINV-090](/kb/rules/e-acc-sinv-1/#e-acc-sinv-090), [E-ACC-SINV-123](/kb/rules/e-acc-sinv-2/#e-acc-sinv-123), [E-ACC-SINV-907](/kb/rules/e-acc-sinv-8/#e-acc-sinv-907), [E-ACC-SINV-091](/kb/rules/e-acc-sinv-1/#e-acc-sinv-091), [E-ACC-SINV-102](/kb/rules/e-acc-sinv-1/#e-acc-sinv-102), [E-ACC-SINV-110](/kb/rules/e-acc-sinv-1/#e-acc-sinv-110)–[E-ACC-SINV-117](/kb/rules/e-acc-sinv-1/#e-acc-sinv-117), [E-ACC-SINV-128](/kb/rules/e-acc-sinv-2/#e-acc-sinv-128)–[E-ACC-SINV-131](/kb/rules/e-acc-sinv-2/#e-acc-sinv-131), [E-ACC-SINV-197](/kb/rules/e-acc-sinv-2/#e-acc-sinv-197), [E-ACC-SINV-242](/kb/rules/e-acc-sinv-2/#e-acc-sinv-242)–[E-ACC-SINV-247](/kb/rules/e-acc-sinv-2/#e-acc-sinv-247), [E-ACC-SINV-654](/kb/rules/e-acc-sinv-6/#e-acc-sinv-654)–[E-ACC-SINV-662](/kb/rules/e-acc-sinv-6/#e-acc-sinv-662)).
5. Submit the configured type. A receipt updates rewards, checks phone payments, stores its status and the original's status, prepares tracking bundles and counts coupon use before pruning tenders without an amount. A direct checkout runs the invoice sequence below. Later receipt payments require positive profile-approved tenders and a status other than Consolidated. Each new payment child requires a company default account for its mode and receives an unrounded base product before submission. The service appends submitted payment rows and updates balances, then reloads before persisting status ([E-ACC-SINV-089](/kb/rules/e-acc-sinv-1/#e-acc-sinv-089)–[E-ACC-SINV-099](/kb/rules/e-acc-sinv-1/#e-acc-sinv-099), [E-ACC-SINV-129](/kb/rules/e-acc-sinv-2/#e-acc-sinv-129)–[E-ACC-SINV-134](/kb/rules/e-acc-sinv-2/#e-acc-sinv-134), [E-ACC-SINV-150](/kb/rules/e-acc-sinv-2/#e-acc-sinv-150), [E-ACC-SINV-623](/kb/rules/e-acc-sinv-5/#e-acc-sinv-623)–[E-ACC-SINV-624](/kb/rules/e-acc-sinv-5/#e-acc-sinv-624)).

### Bill, deliver and reverse a sale

1. Populate party, profile, pricing, payment and line defaults: profile defaults first, then an empty debtor account and due date, then the inherited selling defaults ([E-ACC-SINV-911](/kb/rules/e-acc-sinv-8/#e-acc-sinv-911)). Outside validation the profile values apply even when empty ([E-ACC-SINV-224](/kb/rules/e-acc-sinv-2/#e-acc-sinv-224)). Validation first clears an untrusted consolidation flag, establishes the clock, unlinks the order and delivery rows of a nonreturn debit note, calculates redemption before inherited totals, flags subcontracting (which forces stock update off) and checks source dependencies ([E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176), [E-ACC-SINV-915](/kb/rules/e-acc-sinv-8/#e-acc-sinv-915)). Only coded nonreturn lines outside POS and debit notes face the order and delivery mandates, subject to customer exemptions. Stock updates and supplier-delivered order lines also bypass the delivery mandate. When comparing linked rows, returns skip the unit and conversion-factor comparisons. Resolve the receivable currency and asset accounts before building the posting. For project time, resolve individual log rows before summing hours and amounts ([E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176)–[E-ACC-SINV-180](/kb/rules/e-acc-sinv-2/#e-acc-sinv-180), [E-ACC-SINV-182](/kb/rules/e-acc-sinv-2/#e-acc-sinv-182)–[E-ACC-SINV-187](/kb/rules/e-acc-sinv-2/#e-acc-sinv-187), [E-ACC-SINV-927](/kb/rules/e-acc-sinv-8/#e-acc-sinv-927), [E-ACC-SINV-189](/kb/rules/e-acc-sinv-2/#e-acc-sinv-189)–[E-ACC-SINV-190](/kb/rules/e-acc-sinv-2/#e-acc-sinv-190), [E-ACC-SINV-911](/kb/rules/e-acc-sinv-8/#e-acc-sinv-911), [E-ACC-SINV-672](/kb/rules/e-acc-sinv-6/#e-acc-sinv-672), [E-ACC-SINV-240](/kb/rules/e-acc-sinv-2/#e-acc-sinv-240), [E-ACC-SINV-258](/kb/rules/e-acc-sinv-3/#e-acc-sinv-258)–[E-ACC-SINV-266](/kb/rules/e-acc-sinv-3/#e-acc-sinv-266), [E-ACC-SINV-268](/kb/rules/e-acc-sinv-3/#e-acc-sinv-268), [E-ACC-SINV-269](/kb/rules/e-acc-sinv-3/#e-acc-sinv-269)).
2. On submission check payments, authorization and previous document states. Submit withholding, update source billing and remove unused tenders. A stock-updating return that skips order billing still receives the delivery, pick list and returned quantity updates. If moving inventory, prepare regular and packed tracking data, refresh reservations and post stock before testing produced serial reservations ([E-ACC-SINV-191](/kb/rules/e-acc-sinv-2/#e-acc-sinv-191)–[E-ACC-SINV-192](/kb/rules/e-acc-sinv-2/#e-acc-sinv-192), [E-ACC-SINV-787](/kb/rules/e-acc-sinv-7/#e-acc-sinv-787)–[E-ACC-SINV-800](/kb/rules/e-acc-sinv-7/#e-acc-sinv-800)).
3. Split partial asset disposals. On sales run depreciation before reading values for accounting. On returns capture values and post before processing depreciation. A repost reuses the captured values only when the stored gross value is nonzero ([E-ACC-SINV-926](/kb/rules/e-acc-sinv-8/#e-acc-sinv-926)). Build the general ledger, refresh outstanding and handle future stock and ledger reposting ([E-ACC-SINV-193](/kb/rules/e-acc-sinv-2/#e-acc-sinv-193), [E-ACC-SINV-270](/kb/rules/e-acc-sinv-3/#e-acc-sinv-270)–[E-ACC-SINV-293](/kb/rules/e-acc-sinv-3/#e-acc-sinv-293), [E-ACC-SINV-920](/kb/rules/e-acc-sinv-8/#e-acc-sinv-920), [E-ACC-SINV-295](/kb/rules/e-acc-sinv-3/#e-acc-sinv-295)–[E-ACC-SINV-304](/kb/rules/e-acc-sinv-3/#e-acc-sinv-304)).
4. Check credit and overdue exposure on eligible sales, link journals and time logs, refresh projects, update any counterpart and process coupon, points, common-party and subcontract effects. The per-transaction sales update recalculates the current calendar month even when the voucher was backdated. Recalculate the source sale status for linked credits ([E-ACC-SINV-194](/kb/rules/e-acc-sinv-2/#e-acc-sinv-194)–[E-ACC-SINV-195](/kb/rules/e-acc-sinv-2/#e-acc-sinv-195), [E-ACC-SINV-679](/kb/rules/e-acc-sinv-6/#e-acc-sinv-679), [E-ACC-SINV-214](/kb/rules/e-acc-sinv-2/#e-acc-sinv-214)–[E-ACC-SINV-216](/kb/rules/e-acc-sinv-2/#e-acc-sinv-216), [E-ACC-SINV-305](/kb/rules/e-acc-sinv-3/#e-acc-sinv-305)–[E-ACC-SINV-316](/kb/rules/e-acc-sinv-3/#e-acc-sinv-316), [E-ACC-SINV-748](/kb/rules/e-acc-sinv-7/#e-acc-sinv-748)–[E-ACC-SINV-750](/kb/rules/e-acc-sinv-7/#e-acc-sinv-750)).
5. A submitted sale can supply a delivery, maintenance schedule, credit, purchase counterpart, discounting application or overdue reminder. A proposal still needs its target lifecycle. The form restricts when each action is offered, sometimes more tightly than the server does ([E-ACC-SINV-330](/kb/rules/e-acc-sinv-3/#e-acc-sinv-330), [E-ACC-SINV-919](/kb/rules/e-acc-sinv-8/#e-acc-sinv-919), [E-ACC-SINV-921](/kb/rules/e-acc-sinv-8/#e-acc-sinv-921), [E-ACC-SINV-922](/kb/rules/e-acc-sinv-8/#e-acc-sinv-922), [E-ACC-SINV-925](/kb/rules/e-acc-sinv-8/#e-acc-sinv-925)). Intercompany mapping (which carries the source target warehouse to the target source warehouse, [E-ACC-SINV-345](/kb/rules/e-acc-sinv-3/#e-acc-sinv-345)) checks parties and price lists, accepts populated address keys with matching dynamic links, refreshes each accepted address’s fetched fields and display, limits quantities to the unreceived balance when applicable and traces order, receipt and delivery details. On purchase targets the supplier address is the party address and the shipping address is the company address for tax selection. Only sales targets pass a distinct shipping argument. Both paths replace the template and tax rows ([E-ACC-SINV-745](/kb/rules/e-acc-sinv-6/#e-acc-sinv-745)–[E-ACC-SINV-746](/kb/rules/e-acc-sinv-6/#e-acc-sinv-746), [E-ACC-SINV-323](/kb/rules/e-acc-sinv-3/#e-acc-sinv-323)–[E-ACC-SINV-328](/kb/rules/e-acc-sinv-3/#e-acc-sinv-328), [E-ACC-SINV-919](/kb/rules/e-acc-sinv-8/#e-acc-sinv-919), [E-ACC-SINV-330](/kb/rules/e-acc-sinv-3/#e-acc-sinv-330), [E-ACC-SINV-921](/kb/rules/e-acc-sinv-8/#e-acc-sinv-921), [E-ACC-SINV-332](/kb/rules/e-acc-sinv-3/#e-acc-sinv-332)–[E-ACC-SINV-355](/kb/rules/e-acc-sinv-3/#e-acc-sinv-355), [E-ACC-SINV-925](/kb/rules/e-acc-sinv-8/#e-acc-sinv-925), [E-ACC-SINV-361](/kb/rules/e-acc-sinv-3/#e-acc-sinv-361)–[E-ACC-SINV-364](/kb/rules/e-acc-sinv-3/#e-acc-sinv-364)).
6. Before cancellation check deferred credits, closing links and time links. During cancellation check payment allocations, remove bank transaction links, cancel related system journals, unlink payments when configured, update source billing, cancel withholding, process stock, depreciation and ledger reversal in order, then reverse coupon, reward, project, counterpart and time connections. Remove automatic batches and refresh subcontract and original sale balances. An eligible standalone checkout credit also cancels receipts pointing at it ([E-ACC-SINV-198](/kb/rules/e-acc-sinv-2/#e-acc-sinv-198)–[E-ACC-SINV-204](/kb/rules/e-acc-sinv-2/#e-acc-sinv-204), [E-ACC-SINV-365](/kb/rules/e-acc-sinv-3/#e-acc-sinv-365)).

### Count the till and consolidate

1. Fetch submitted, unclosed checkout sales for the profile and owner between both timestamps inclusively. In receipt mode also include submitted unmerged receipts. A closing refresh uses the selected end. Completeness validation looks through the current instant, so a sale posted after the selected end can prevent submission ([E-ACC-SINV-031](/kb/rules/e-acc-sinv-1/#e-acc-sinv-031)–[E-ACC-SINV-038](/kb/rules/e-acc-sinv-1/#e-acc-sinv-038), [E-ACC-SINV-046](/kb/rules/e-acc-sinv-1/#e-acc-sinv-046), [E-ACC-SINV-572](/kb/rules/e-acc-sinv-5/#e-acc-sinv-572)).
2. Compare actual counts with expected payments by mode. The browser starts with opening balances. The server's standalone closing builder starts each received mode with zero opening. Preserve that distinction when reconstructing a shift outside the browser ([E-ACC-SINV-047](/kb/rules/e-acc-sinv-1/#e-acc-sinv-047)–[E-ACC-SINV-052](/kb/rules/e-acc-sinv-1/#e-acc-sinv-052), [E-ACC-SINV-572](/kb/rules/e-acc-sinv-5/#e-acc-sinv-572)–[E-ACC-SINV-574](/kb/rules/e-acc-sinv-5/#e-acc-sinv-574)).
3. On submission start consolidation, publish the Closed message and then set the closing link on direct sales, without waiting for a queued merge ([E-ACC-SINV-039](/kb/rules/e-acc-sinv-1/#e-acc-sinv-039)). For receipts partition first by customer. Within each customer hash the encoded JSON of stored dimension values, cost center and project using SHA-256. Include only enabled dimensions with detail rows, regardless of company or mandatory flags. Independently order receipts by posting date, posting time, creation and name. Split at each change between sale and return, then group within each run. This keeps a later sale from moving ahead of an earlier credit. Each log takes its date and time from the closing and always the Customer basis. A closing without receipts creates no log but is still marked Submitted and closes its opening ([E-ACC-SINV-039](/kb/rules/e-acc-sinv-1/#e-acc-sinv-039), [E-ACC-SINV-078](/kb/rules/e-acc-sinv-1/#e-acc-sinv-078)–[E-ACC-SINV-082](/kb/rules/e-acc-sinv-1/#e-acc-sinv-082)).
4. A merge log validates customer or descendant-group membership, receipt submission and original-sale eligibility. Build the sale first, then bucket credits by the original receipt's consolidated sale, falling back to the new sale or an empty target. A manual log may produce more credits than its single credit field can hold. Save the mapping on each receipt. Of the child tables only items, payments, taxes and item-wise tax details are carried over ([E-ACC-SINV-053](/kb/rules/e-acc-sinv-1/#e-acc-sinv-053)–[E-ACC-SINV-062](/kb/rules/e-acc-sinv-1/#e-acc-sinv-062), [E-ACC-SINV-074](/kb/rules/e-acc-sinv-1/#e-acc-sinv-074), [E-ACC-SINV-908](/kb/rules/e-acc-sinv-8/#e-acc-sinv-908)).
5. Retain line provenance. The last dated receipt supplies the clock. Sum taxes after discount by account and cost center, payments by account and mode, and rounding, change and write-offs separately in each currency. Reattach item tax details, suppress repricing and header discount duplication, and remove commission. Other copied header fields are overwritten by each later receipt that has a value. The first receipt supplies dimensions with profile fallbacks. A mandatory detail for either account class can require a value even across companies. Merging by customer group clears the profile ([E-ACC-SINV-063](/kb/rules/e-acc-sinv-1/#e-acc-sinv-063)–[E-ACC-SINV-073](/kb/rules/e-acc-sinv-1/#e-acc-sinv-073)).
6. To undo, cancel logs newest first, skipping only logs already cancelled and without checking for another open session. Capture the distinct credit links before clearing receipt references. Cancel credits before the sale, restore bundle links and detach bundles from cancelled stock ledger rows ([E-ACC-SINV-909](/kb/rules/e-acc-sinv-8/#e-acc-sinv-909)). A receipt with a submitted consolidated sale has a cancellation guard. A late receipt return after switching to direct mode produces a consolidated credit immediately ([E-ACC-SINV-075](/kb/rules/e-acc-sinv-1/#e-acc-sinv-075)–[E-ACC-SINV-076](/kb/rules/e-acc-sinv-1/#e-acc-sinv-076), [E-ACC-SINV-084](/kb/rules/e-acc-sinv-1/#e-acc-sinv-084), [E-ACC-SINV-085](/kb/rules/e-acc-sinv-1/#e-acc-sinv-085), [E-ACC-SINV-086](/kb/rules/e-acc-sinv-1/#e-acc-sinv-086), [E-ACC-SINV-094](/kb/rules/e-acc-sinv-1/#e-acc-sinv-094)–[E-ACC-SINV-097](/kb/rules/e-acc-sinv-1/#e-acc-sinv-097)).

## Calculations

### Stock, reservations and order fulfillment

Work in stock units per item and warehouse. The bin balance is physical quantity less reserved stock. Deduct the signed quantities of submitted, unconsolidated receipts, including packed components. A return can reduce that deduction. For a product bundle, start at a capacity of 1,000,000, take the smaller of that and each stock component's bin balance divided by its required units, then deduct pending bundles. There is no flooring at this stage, and the division has no guard against a zero component quantity. Barcode scans floor-divide availability even at a factor of one. An explicit zero factor fails. Ordinary catalog results floor-divide only for a different unit and use one for a falsy resolved factor ([E-ACC-SINV-136](/kb/rules/e-acc-sinv-2/#e-acc-sinv-136)–[E-ACC-SINV-144](/kb/rules/e-acc-sinv-2/#e-acc-sinv-144), [E-ACC-SINV-152](/kb/rules/e-acc-sinv-2/#e-acc-sinv-152), [E-ACC-SINV-160](/kb/rules/e-acc-sinv-2/#e-acc-sinv-160), [E-ACC-SINV-733](/kb/rules/e-acc-sinv-6/#e-acc-sinv-733)).

Validation aggregates demand across repeated lines and common components. A component contributes its multiplier times the parent's stock quantity. The stock check skips returns, global negative-stock permission and drafts without validation on save. A positive bin reservation can override an item's individual negative-stock exemption. An ordinary item with nonpositive availability fails even before comparing demand. For a component, equality with required units passes ([E-ACC-SINV-103](/kb/rules/e-acc-sinv-1/#e-acc-sinv-103)–[E-ACC-SINV-105](/kb/rules/e-acc-sinv-1/#e-acc-sinv-105), [E-ACC-SINV-139](/kb/rules/e-acc-sinv-2/#e-acc-sinv-139)–[E-ACC-SINV-144](/kb/rules/e-acc-sinv-2/#e-acc-sinv-144)).

Order delivery accumulates quantity times conversion factor. A return reverses the sign for returned units. Delivery billing sums submitted invoice line amounts per delivery detail. Return switches controlling order and delivery billing are separate. With no received quantity the intercompany mapper keeps the numeric source quantity. Otherwise the remaining stock quantity is rounded at stock precision, floored at zero, divided by the effective unit factor and rounded at transaction quantity precision ([E-ACC-SINV-173](/kb/rules/e-acc-sinv-2/#e-acc-sinv-173), [E-ACC-SINV-205](/kb/rules/e-acc-sinv-2/#e-acc-sinv-205)–[E-ACC-SINV-207](/kb/rules/e-acc-sinv-2/#e-acc-sinv-207), [E-ACC-SINV-305](/kb/rules/e-acc-sinv-3/#e-acc-sinv-305)–[E-ACC-SINV-306](/kb/rules/e-acc-sinv-3/#e-acc-sinv-306), [E-ACC-SINV-342](/kb/rules/e-acc-sinv-3/#e-acc-sinv-342), [E-ACC-SINV-348](/kb/rules/e-acc-sinv-3/#e-acc-sinv-348)).

For an order-only reference, allocate the remaining invoice amount across submitted deliveries in posting order. Reserve invoice-linked deliveries net of credits first. Apply each credit only once. On return notes use absolute amounts for the billing percentage, switching to quantities only when every amount is zero. Overbilling and the stock quantity available for credit are separate tests ([E-ACC-SINV-739](/kb/rules/e-acc-sinv-6/#e-acc-sinv-739)–[E-ACC-SINV-744](/kb/rules/e-acc-sinv-6/#e-acc-sinv-744), [E-ACC-SINV-751](/kb/rules/e-acc-sinv-7/#e-acc-sinv-751)–[E-ACC-SINV-753](/kb/rules/e-acc-sinv-7/#e-acc-sinv-753)).

Both invoice types clear packed rows when stock updates are off. Otherwise the packing service matches component occurrences to their source, preserves ordered ratios when conversions changed and can split by pick location. A linked return keeps original prices. Editable component pricing can reset parent discounts and recalculate totals ([E-ACC-SINV-257](/kb/rules/e-acc-sinv-3/#e-acc-sinv-257), [E-ACC-SINV-779](/kb/rules/e-acc-sinv-7/#e-acc-sinv-779)–[E-ACC-SINV-785](/kb/rules/e-acc-sinv-7/#e-acc-sinv-785)).

For a stock-moving sale, subtract at source and add at any target. Reverse the order for return submission or sale cancellation. Unbundled returns without a target can take only the posted remainder of the original across warehouses. The final row absorbs rounding residue. Cancellation uses the posted quantity, reverses signs and can skip a queued valuation repost, but an active repost blocks cancellation ([E-ACC-SINV-787](/kb/rules/e-acc-sinv-7/#e-acc-sinv-787)–[E-ACC-SINV-794](/kb/rules/e-acc-sinv-7/#e-acc-sinv-794)).

On nonreturns consume tracked reservations before quantity reservations. A batch shortfall below one stored unit after nine-place rounding closes the reservation without consuming the extra quantity from the invoice. Cancellation restores tracked units free of other deliveries first, quantity reservations next and remaining tracked units last. Reservation checks protect produced serials and minimum future batch balances ([E-ACC-SINV-795](/kb/rules/e-acc-sinv-7/#e-acc-sinv-795)–[E-ACC-SINV-800](/kb/rules/e-acc-sinv-7/#e-acc-sinv-800)).

### Partial returns and refunds

The return proposal requires a submitted source. A consolidated payment-inclusive Sales Invoice cannot be credited through this action. Clear advances, automatic allocation, pricing rules and closing links. Negate fixed charges, the mapped discount where applicable and each scheduled payment. Keep the party account currency ([E-ACC-SINV-691](/kb/rules/e-acc-sinv-6/#e-acc-sinv-691)–[E-ACC-SINV-692](/kb/rules/e-acc-sinv-6/#e-acc-sinv-692)).

For every original line collect submitted credits for the same invoice, customer and line. Convert each absolute quantity to stock units at its own factor before deducting it. An original sale of two boxes of six with three single units already returned has nine stock units left. If boxes must be whole, the return requires nine individual units. Switch to the stock unit and divide unit prices, discounts and amount-based margins by the original factor, rounding each field separately. Carry order and delivery references and prefer the configured return warehouse for items and packed rows ([E-ACC-SINV-693](/kb/rules/e-acc-sinv-6/#e-acc-sinv-693)–[E-ACC-SINV-696](/kb/rules/e-acc-sinv-6/#e-acc-sinv-696)).

Rebuild negative tender rows after deducting change. The preferred row is the same as at closing, but here excess change spills over to the remaining rows in source order. For instance, if a preferred cash row holds 4 and change is 6, its net refund is zero and another 2 comes off the next payment. Round each net refund at row amount precision and its conversion at source base paid precision. With payment inclusion set paid to original change less original paid at target paid precision. Reverse packed quantities and relink their parent indices. The eligibility endpoint rejects drafts and returns. It allows another return if even one quantity differs, including an excess. The history view separately queries returned quantities for nondraft nonreturns, displays truthy values and expects a result object. Ineligibility keeps the summary open. Success dispatches the invoice type and name and resets the summary ([E-ACC-SINV-650](/kb/rules/e-acc-sinv-6/#e-acc-sinv-650), [E-ACC-SINV-692](/kb/rules/e-acc-sinv-6/#e-acc-sinv-692)–[E-ACC-SINV-698](/kb/rules/e-acc-sinv-6/#e-acc-sinv-698)).

### Advances and balance computation

A nonreturn invoice still needs a nonnegative base grand total when orders permit negative rates. Sales Invoice validation also needs a company currency and a nonzero conversion rate, exactly 1.00 in company currency; a rate of 1.00 in another currency only warns ([E-ACC-SINV-912](/kb/rules/e-acc-sinv-8/#e-acc-sinv-912)). Shared totals go through discount, tax template, shipping and advance calculation before displaying item tax details. A template change can trigger one more calculation with template validation suppressed ([E-ACC-SINV-709](/kb/rules/e-acc-sinv-6/#e-acc-sinv-709), [E-ACC-SINV-715](/kb/rules/e-acc-sinv-6/#e-acc-sinv-715)).

For automatic allocation on a non-POS Sales Invoice, calculate before fetching advances and again if advances were found. The separate manual lookup checks read permission on both payment and journal vouchers. Resolve customer accounts in the invoice company, collect journals before payments, allocate up to the remaining total net of write-off and prune unused rows. Compare rounded allocations with the party-currency cap only when that cap is nonnegative. Clear a saved automatic write-off before computing this limit ([E-ACC-SINV-710](/kb/rules/e-acc-sinv-6/#e-acc-sinv-710)–[E-ACC-SINV-714](/kb/rules/e-acc-sinv-6/#e-acc-sinv-714), [E-ACC-SINV-716](/kb/rules/e-acc-sinv-6/#e-acc-sinv-716)).

The shared sales totals pass adds unrounded converted tenders, then rounds the sum. The invoice's separate setter rounds individual base tenders first. Keep these stages distinct. For sales, outstanding is the signed obligation after advances and write-off, less payment plus change. Internal transfers and linked non-POS returns that do not update their own outstanding take zero. For a partial POS credit with excessive refund tenders, resize the single paid mode on a linked credit or fall back to the profile default when present ([E-ACC-SINV-717](/kb/rules/e-acc-sinv-6/#e-acc-sinv-717)–[E-ACC-SINV-718](/kb/rules/e-acc-sinv-6/#e-acc-sinv-718), [E-ACC-SINV-721](/kb/rules/e-acc-sinv-6/#e-acc-sinv-721)).

Cash matters even after merging. Retain stored change only if the preservation flag and a cash row are present. Otherwise reset it, computing new change on an overpaid ordinary cash sale separately in each currency. The merger initially disables automatic write-off. Internal transfers exit with zero outstanding before the limit test. The automatic write-off first replaces summed receipt write-offs with only the remaining balance, and the next totals pass writes off the whole gap; a zero residual also sets the flag, which the limit test never clears. The outstanding pass can enable automatic write-off again when a consolidated payment invoice has a profile with a nonzero limit covering the absolute remaining balance. Round the signed write-off, convert and round the base value, then calculate outstanding again ([E-ACC-SINV-070](/kb/rules/e-acc-sinv-1/#e-acc-sinv-070), [E-ACC-SINV-719](/kb/rules/e-acc-sinv-6/#e-acc-sinv-719)–[E-ACC-SINV-720](/kb/rules/e-acc-sinv-6/#e-acc-sinv-720)).

The browser calculates payment on a different schedule. It rounds each advance before summing, uses the party currency for the obligation, and can put a positive residual after redemption on the first default tender. It rounds each converted tender at row base precision, then rounds the paid totals. For a payment-inclusive return with a mismatched tender sum, a single payment row on the original directs the refund to that mode. Otherwise each default gets the obligation and all other amounts become zero ([E-ACC-SINV-756](/kb/rules/e-acc-sinv-7/#e-acc-sinv-756)–[E-ACC-SINV-763](/kb/rules/e-acc-sinv-7/#e-acc-sinv-763)).

### Cash, debt and rounding

For server amounts, numeric conversion without precision does no rounding. With precision, use an explicit method, then the system preference, then legacy banker’s rounding. At zero precision legacy ties go to even. At other precisions the server sends exact halves toward positive infinity, while the browser rounds the magnitude and restores the sign. Modern banker and commercial methods use different tolerances. Preserve the separate field precisions at conversion and summation ([E-ACC-SINV-728](/kb/rules/e-acc-sinv-6/#e-acc-sinv-728)–[E-ACC-SINV-729](/kb/rules/e-acc-sinv-6/#e-acc-sinv-729), [E-ACC-SINV-754](/kb/rules/e-acc-sinv-7/#e-acc-sinv-754)–[E-ACC-SINV-755](/kb/rules/e-acc-sinv-7/#e-acc-sinv-755)).

* **Original payment.** Multiply each tender by the conversion rate and round each result at base paid precision before summing. Include eligible redemption at base value and divide it by the rate for the document amount. Round each final paid total at its own precision ([E-ACC-SINV-219](/kb/rules/e-acc-sinv-2/#e-acc-sinv-219)).
* **Receipt.** Use the nonzero rounded total or fall back to grand total. For change, compare paid plus write-off at grand total precision with this total. Round positive excess at change precision before conversion to base. For outstanding, round the total less write-off and the payment separately at outstanding precision, then round a positive shortfall again. The branch that yields zero is significant on returns. A return refunded for less than its total stores zero outstanding and is given a change amount, so it needs a change account ([E-ACC-SINV-112](/kb/rules/e-acc-sinv-1/#e-acc-sinv-112)–[E-ACC-SINV-116](/kb/rules/e-acc-sinv-1/#e-acc-sinv-116)).
* **Later collection.** The server first deducts write-off from the chosen total, rounds the result at grand total precision and rejects a payment against an already settled balance. The browser previews change against the chosen total before that deduction. For example, with a total of 100, a write-off of 5, prior payment of 80 and new cash of 20, the dialog previews no change. The service records paid of 100, outstanding of zero and change of 5, assuming those amounts are exactly representable at the configured precisions ([E-ACC-SINV-132](/kb/rules/e-acc-sinv-2/#e-acc-sinv-132)–[E-ACC-SINV-134](/kb/rules/e-acc-sinv-2/#e-acc-sinv-134), [E-ACC-SINV-579](/kb/rules/e-acc-sinv-5/#e-acc-sinv-579)–[E-ACC-SINV-580](/kb/rules/e-acc-sinv-5/#e-acc-sinv-580)).
* **Refunds.** A receipt checks the nonzero signed tender sum outside draft. Sales also have a separate unconsolidated refund check. For returns only, including consolidated ones, the shared absolute cap refuses an excess of absolute paid plus absolute write-off over the absolute invoice total strictly greater than ten to the power of minus the sum of grand total precision and one. Equality at the tolerance passes ([E-ACC-SINV-114](/kb/rules/e-acc-sinv-1/#e-acc-sinv-114), [E-ACC-SINV-196](/kb/rules/e-acc-sinv-2/#e-acc-sinv-196), [E-ACC-SINV-242](/kb/rules/e-acc-sinv-2/#e-acc-sinv-242), [E-ACC-SINV-310](/kb/rules/e-acc-sinv-3/#e-acc-sinv-310)).
* **Debt age.** Choose the rounded or grand total according to rounding policy and choose base when party and invoice currencies differ. Outstanding must be positive after rounding. For POS or no schedule the due date must precede today. Otherwise compare the rounded settled amount with the rounded sum of installments due before today. A term due today contributes nothing to that sum. The reminder mapper allocates surplus unapplied settlement to the oldest eligible terms first and removes cleared rows ([E-ACC-SINV-321](/kb/rules/e-acc-sinv-3/#e-acc-sinv-321)–[E-ACC-SINV-322](/kb/rules/e-acc-sinv-3/#e-acc-sinv-322), [E-ACC-SINV-361](/kb/rules/e-acc-sinv-3/#e-acc-sinv-361)–[E-ACC-SINV-364](/kb/rules/e-acc-sinv-3/#e-acc-sinv-364)).

### Approval, exposure and due dates

With a customer and no due date, try payment terms from the invoice, customer, customer group and company in order. Every term starts from the latest running date, initially the posting date. Add days from that date or its month end, or advance by months and use the new month end. Keep the later date after each term. With no terms use the posting date ([E-ACC-SINV-663](/kb/rules/e-acc-sinv-6/#e-acc-sinv-663)–[E-ACC-SINV-664](/kb/rules/e-acc-sinv-6/#e-acc-sinv-664)).

The selling rate check rounds the difference at row rate precision before comparing its magnitude with 0.01. At or above that threshold, the Stop action accumulates violations unless the user has the override role. Other actions warn. Source document permission controls disclosure of the two prices ([E-ACC-SINV-672](/kb/rules/e-acc-sinv-6/#e-acc-sinv-672)).

Approval can depend on base grand total, average discount, customer, item or item group. Compare the charged base amount after header discount with the quantity-weighted base list value, using base rate for missing list prices. For item checks use the greater of explicit and rate-implied percentage. Try user, then role, then general rules. Item and group checks can apply at more than one scope. A threshold equal to the amount already qualifies. Resolve company-specific matches before blank-company matches ([E-ACC-SINV-674](/kb/rules/e-acc-sinv-6/#e-acc-sinv-674)–[E-ACC-SINV-678](/kb/rules/e-acc-sinv-6/#e-acc-sinv-678)).

Distinguish two exposure measures for nonopening ordinary sales.

* For the **credit limit**, try the customer’s company row, then its group only for a falsy limit. Keep any order bypass encountered. Use the company limit if still unset, including without a customer. Check the invoice if the bypass is set or any line lacks both an order and a delivery. Exposure uses active ledger debit less credit plus unbilled orders and independent deliveries. Bypassing the sales order check includes only the excess delivered share on those orders. Round the result at credit limit precision in company currency. The controller role may exceed a positive limit. Other users get the controller contacts or an administrator referral ([E-ACC-SINV-679](/kb/rules/e-acc-sinv-6/#e-acc-sinv-679), [E-ACC-SINV-679](/kb/rules/e-acc-sinv-6/#e-acc-sinv-679)–[E-ACC-SINV-682](/kb/rules/e-acc-sinv-6/#e-acc-sinv-682)).
* The **overdue limit** uses positive payment ledger balances. For each invoice subtract amounts settled from past-due scheduled base amounts, bounded between zero and outstanding. Without a past-due schedule sum use all outstanding only if the invoice itself is past due. Sum in company currency. Check the customer threshold then the group fallback, subject to the configured bypass role ([E-ACC-SINV-683](/kb/rules/e-acc-sinv-6/#e-acc-sinv-683)–[E-ACC-SINV-684](/kb/rules/e-acc-sinv-6/#e-acc-sinv-684)).

### Time, rewards and recurring dates

Time billing sums signed hours and amounts, with missing values treated as zero. The project lookup restricts rows to permitted sheets and projects, unbilled submitted billable logs and a compatible customer. It orders by start time ([E-ACC-SINV-669](/kb/rules/e-acc-sinv-6/#e-acc-sinv-669)). On the server a foreign log amount uses a posting-date rate cached by source currency. The browser import requests undated rates and starts summation before foreign-rate lookups finish. On the first import of a currency pair this turns each foreign-currency billing amount into zero. Its currency-change callback leaves the old amount when the result is zero ([E-ACC-SINV-615](/kb/rules/e-acc-sinv-5/#e-acc-sinv-615)–[E-ACC-SINV-616](/kb/rules/e-acc-sinv-5/#e-acc-sinv-616), [E-ACC-SINV-764](/kb/rules/e-acc-sinv-7/#e-acc-sinv-764)–[E-ACC-SINV-767](/kb/rules/e-acc-sinv-7/#e-acc-sinv-767)). A linked credit makes nonzero hours and amounts negative. Auto Repeat also copies the write-off amount, purchase order number and payment terms template from the reference and clears the due date ([E-ACC-SINV-307](/kb/rules/e-acc-sinv-3/#e-acc-sinv-307)). For recurring invoices, match items by position. Shift by period start day difference or by calendar months according to the frequency. Preserve month ends, map the old end to the new end and repair an end earlier than its start ([E-ACC-SINV-179](/kb/rules/e-acc-sinv-2/#e-acc-sinv-179), [E-ACC-SINV-258](/kb/rules/e-acc-sinv-3/#e-acc-sinv-258)–[E-ACC-SINV-264](/kb/rules/e-acc-sinv-3/#e-acc-sinv-264), [E-ACC-SINV-307](/kb/rules/e-acc-sinv-3/#e-acc-sinv-307)–[E-ACC-SINV-308](/kb/rules/e-acc-sinv-3/#e-acc-sinv-308)).

Reward value is points times the program conversion factor. Verify the company, positive request, available balance and invoice value ceiling. The balance check uses today for a receipt and the posting date for a Sales Invoice ([E-ACC-SINV-665](/kb/rules/e-acc-sinv-6/#e-acc-sinv-665)–[E-ACC-SINV-666](/kb/rules/e-acc-sinv-6/#e-acc-sinv-666)). Before totals, an unconsolidated invoice redeeming points stores the points times the conversion factor without rounding. A program must cover the posting date. On a nonreturn Sales Invoice skip awards for consolidation or suppression. Earnings start with grand total less the integer loyalty amount, including current spend in tier selection alongside expired entries. Then deduct the absolute combined total of submitted same-type returns. Convert the quotient by the collection factor to an integer, with one as the fallback divisor. Spend from positive awards by earliest eligible expiry, excluding the same invoice. The lookup sums negative redemptions and the consumer subtracts that signed sum. Reproduce that sign carefully. With a program, cancelling an ordinary sale checks redemptions of the first unordered match by invoice name before deleting all matching rows and refreshing the customer tier. A linked return rebuilds the original award on submission and cancellation. Consolidated Sales Invoices skip point consumption and cleanup, although the redemption ledger rows are still posted for them when the invoice carries the redemption flag and points ([E-ACC-SINV-298](/kb/rules/e-acc-sinv-3/#e-acc-sinv-298), [E-ACC-SINV-268](/kb/rules/e-acc-sinv-3/#e-acc-sinv-268), [E-ACC-SINV-311](/kb/rules/e-acc-sinv-3/#e-acc-sinv-311)–[E-ACC-SINV-315](/kb/rules/e-acc-sinv-3/#e-acc-sinv-315), [E-ACC-SINV-747](/kb/rules/e-acc-sinv-6/#e-acc-sinv-747)).

## Ledger postings

The customer named against a credit identifies its counterparty. Create the principal debit separately only for a nonzero selected document total outside internal transfers. For a Sales Invoice, an internal transfer requires an internal customer representing the billing company. A taxable transfer uses the unrealized profit or loss offset below. The regional extension and merge run before redemption, payment, write-off and rounding. Set transaction currency and rate on every row. For POS, a write-off account or redemption, delay outstanding refresh until the batch is posted ([E-ACC-SINV-276](/kb/rules/e-acc-sinv-3/#e-acc-sinv-276)–[E-ACC-SINV-279](/kb/rules/e-acc-sinv-3/#e-acc-sinv-279), [E-ACC-SINV-337](/kb/rules/e-acc-sinv-3/#e-acc-sinv-337), [E-ACC-SINV-786](/kb/rules/e-acc-sinv-7/#e-acc-sinv-786)).

| Event | Debit | Credit | Amount and reference | Rules |
|---|---|---|---|---|
| Sale principal | Customer receivable | Sales components below | Choose rounded total only with both adjustment and rounded value, independently in document and base. Link a credit to its original unless it updates itself. Skip zero document totals and internal transfers. | [E-ACC-SINV-280](/kb/rules/e-acc-sinv-3/#e-acc-sinv-280) |
| Tax | Separate principal if eligible, or internal tax offset below | Tax head | Skip zero base tax after discount. Restore original tax only with discount accounting, a discount and additional account on Grand Total. Round base, foreign-account and transaction credits at document post-discount tax precision. Company-account credit uses base post-discount precision. | [E-ACC-SINV-281](/kb/rules/e-acc-sinv-3/#e-acc-sinv-281) |
| Internal tax | Unrealized profit or loss | Tax head | Only nonzero base taxes qualify. Document taxes supply the base and transaction debits and base taxes supply the account amount. | [E-ACC-SINV-282](/kb/rules/e-acc-sinv-3/#e-acc-sinv-282) |
| Item | Separate principal if eligible | Income or deferred revenue | Exclude internal transfers. Round each document and base component at its own net precision. For deferral to the deferred account with a restored base difference, credit net to deferral and the difference to income unless reversing a historical deferred discount. | [E-ACC-SINV-283](/kb/rules/e-acc-sinv-3/#e-acc-sinv-283)–[E-ACC-SINV-290](/kb/rules/e-acc-sinv-3/#e-acc-sinv-290) |
| Asset sold | Accumulated depreciation and any loss | Gross asset and any gain | Use stored book values only with nonzero stored gross. Require the company disposal account and depreciation center even if the asset has a center. Compare base net proceeds with depreciated value. On return restore gross asset, credit depreciation even at zero and compare absolute values. | [E-ACC-SINV-291](/kb/rules/e-acc-sinv-3/#e-acc-sinv-291)–[E-ACC-SINV-293](/kb/rules/e-acc-sinv-3/#e-acc-sinv-293) |
| Perpetual inventory | Inventory for a positive value change, otherwise expense or target | Expense or target for a positive change, otherwise inventory | For stock updates round each signed movement at ledger account debit precision. Internal residuals strictly over one precision unit in magnitude go to default expense against target inventory. | [E-ACC-SINV-192](/kb/rules/e-acc-sinv-2/#e-acc-sinv-192), [E-ACC-SINV-286](/kb/rules/e-acc-sinv-3/#e-acc-sinv-286), [E-ACC-SINV-801](/kb/rules/e-acc-sinv-7/#e-acc-sinv-801)–[E-ACC-SINV-803](/kb/rules/e-acc-sinv-7/#e-acc-sinv-803) |
| Conversion discrepancy | Round-off account | Residual across components | Difference between base net and converted net at the specified precision. This lookup uses the purchase voucher type. | [E-ACC-SINV-295](/kb/rules/e-acc-sinv-3/#e-acc-sinv-295) |
| Line discount | Line discount account | Item income or historical deferred account | With discount accounting and a discount and account, round unit discount times quantity and its independently converted product at unit discount precision. | [E-ACC-SINV-920](/kb/rules/e-acc-sinv-8/#e-acc-sinv-920), [E-ACC-SINV-296](/kb/rules/e-acc-sinv-3/#e-acc-sinv-296) |
| Additional discount | Additional discount account | No credit at this step | Require amount and account plus discount accounting or cash or nontrade treatment. Debit base discount. Only discount accounting restores item credits. Tax restoration also requires Grand Total. | [E-ACC-SINV-297](/kb/rules/e-acc-sinv-3/#e-acc-sinv-297) |
| Rewards | Redemption expense | Customer | Same loyalty amount in base and transaction fields. | [E-ACC-SINV-298](/kb/rules/e-acc-sinv-3/#e-acc-sinv-298) |
| Tender | Payment mode account | Customer | Net base change from the first matching account unless separate posting applies. Keep original tender for transaction and foreign account amounts. | [E-ACC-SINV-299](/kb/rules/e-acc-sinv-3/#e-acc-sinv-299)–[E-ACC-SINV-300](/kb/rules/e-acc-sinv-3/#e-acc-sinv-300) |
| Separate change | Customer | Change account | Post nonzero change separately when no tender absorbs it. | [E-ACC-SINV-301](/kb/rules/e-acc-sinv-3/#e-acc-sinv-301) |
| POS write-off | Write-off account | Customer | Require an account and nonzero amount at field precision. Use document amount for a foreign account. | [E-ACC-SINV-302](/kb/rules/e-acc-sinv-3/#e-acc-sinv-302) |
| Final rounding | Separate principal if eligible | Ordinary or opening round-off account | Require a nonzero rounded document adjustment, truthy base adjustment and no internal transfer. Resolve ordinary account or expense fallback and center before requiring the special opening account. A forced company center overrides the invoice center. | [E-ACC-SINV-303](/kb/rules/e-acc-sinv-3/#e-acc-sinv-303)–[E-ACC-SINV-304](/kb/rules/e-acc-sinv-3/#e-acc-sinv-304) |
| Common party | Primary party | Secondary customer | A separate system journal reconciles absolute outstanding for a linked party. Use posting-date rates for each account currency and reverse directions on returns. Only ordinary sales mark the primary side as an advance. | [E-ACC-SINV-685](/kb/rules/e-acc-sinv-6/#e-acc-sinv-685)–[E-ACC-SINV-686](/kb/rules/e-acc-sinv-6/#e-acc-sinv-686) |

The row merger groups by account, cost center, party and type, voucher detail, counterpart and type, project, finance book, voucher, advance reference and dimensions. Sum each currency and side separately. Drop sales rows whose two base sides both round to zero at ledger precision ([E-ACC-SINV-687](/kb/rules/e-acc-sinv-6/#e-acc-sinv-687)–[E-ACC-SINV-688](/kb/rules/e-acc-sinv-6/#e-acc-sinv-688)). The direct exchange journal call has booking branches for journals and payments. Non-POS sales also send positive advance allocations to reconciliation, including currency and difference data ([E-ACC-SINV-689](/kb/rules/e-acc-sinv-6/#e-acc-sinv-689)–[E-ACC-SINV-690](/kb/rules/e-acc-sinv-6/#e-acc-sinv-690)).

Reversal locks active rows and processes payment ledger cancellation. Check the original accounting period and any role exemption. Use today in immutable mode and the first original date otherwise for freeze and period closing checks. An opening row is blocked by any submitted company close. The reversal swaps debit and credit in the base, account and transaction currencies. Mutable books mark named originals (or all voucher originals when names are missing) and reversals cancelled on the original date. Immutable books retain the originals and create active opposite entries today. Stock-updating cancellations also refresh reservations and future postings. After reversal, a POS invoice, or one with a write-off account or redemption, recalculates outstanding, on the original for a linked return. A common-party journal is cancelled with its invoice ([E-ACC-SINV-685](/kb/rules/e-acc-sinv-6/#e-acc-sinv-685)). Empty accounting batches still have a cancellation path for perpetual inventory ([E-ACC-SINV-202](/kb/rules/e-acc-sinv-2/#e-acc-sinv-202), [E-ACC-SINV-276](/kb/rules/e-acc-sinv-3/#e-acc-sinv-276)–[E-ACC-SINV-278](/kb/rules/e-acc-sinv-3/#e-acc-sinv-278)). Post-submission changes to specified account fields, the opening indicator or dimensions including cost center and project on header, item or tax rows trigger eligibility checks and reposting. The type must be allowed and submitted lines cannot have deferred revenue enabled ([E-ACC-SINV-183](/kb/rules/e-acc-sinv-2/#e-acc-sinv-183), [E-ACC-SINV-217](/kb/rules/e-acc-sinv-2/#e-acc-sinv-217), [E-ACC-SINV-667](/kb/rules/e-acc-sinv-6/#e-acc-sinv-667)–[E-ACC-SINV-668](/kb/rules/e-acc-sinv-6/#e-acc-sinv-668)).

## Validations by document

| Document | Conditions to check | Rules |
|---|---|---|
| POS Settings | Protect mode transitions. Reject duplicate fields, invalid invoice metadata and duplicate or invalid search keys. | [E-ACC-SINV-001](/kb/rules/e-acc-sinv-1/#e-acc-sinv-001)–[E-ACC-SINV-009](/kb/rules/e-acc-sinv-1/#e-acc-sinv-009) |
| POS Profile | Protect live profiles. Check default users, payment mode accounts, write-off destinations, group duplicates, mandatory dimensions and selling terms. | [E-ACC-SINV-010](/kb/rules/e-acc-sinv-1/#e-acc-sinv-010)–[E-ACC-SINV-018](/kb/rules/e-acc-sinv-1/#e-acc-sinv-018) |
| POS Opening Entry | Require an enabled profile and user, correct company, allowed cashier, exclusive session, unique nonnegative floats and company accounts. | [E-ACC-SINV-024](/kb/rules/e-acc-sinv-1/#e-acc-sinv-024)–[E-ACC-SINV-030](/kb/rules/e-acc-sinv-1/#e-acc-sinv-030) |
| POS Closing Entry | Require an open source. Check duplicates within each applicable table, ownership, profile, submission and processing links. Direct sales require both checkout origin and payment inclusion. Check completeness again at submission and eligible retry. | [E-ACC-SINV-031](/kb/rules/e-acc-sinv-1/#e-acc-sinv-031)–[E-ACC-SINV-042](/kb/rules/e-acc-sinv-1/#e-acc-sinv-042) |
| POS Invoice Merge Log | Check customer or group eligibility, submitted status, consolidation status, original before return and duplicates. | [E-ACC-SINV-053](/kb/rules/e-acc-sinv-1/#e-acc-sinv-053)–[E-ACC-SINV-057](/kb/rules/e-acc-sinv-1/#e-acc-sinv-057) |
| POS Invoice | Checks run in a fixed order after the profile is applied again ([E-ACC-SINV-090](/kb/rules/e-acc-sinv-1/#e-acc-sinv-090), [E-ACC-SINV-907](/kb/rules/e-acc-sinv-8/#e-acc-sinv-907)). Require customer and payment inclusion, a valid opening, mode, tender rows, accounts, warehouse, tracking, aggregate stock and return provenance. Positive return quantity fails. With separate serial and batch inputs the final row controls the delayed error. | [E-ACC-SINV-089](/kb/rules/e-acc-sinv-1/#e-acc-sinv-089)–[E-ACC-SINV-091](/kb/rules/e-acc-sinv-1/#e-acc-sinv-091), [E-ACC-SINV-102](/kb/rules/e-acc-sinv-1/#e-acc-sinv-102)–[E-ACC-SINV-117](/kb/rules/e-acc-sinv-1/#e-acc-sinv-117) |
| Sales Invoice | Check customer and project, previous records, whole units, closed notes, receivable classification and currency, cost centers, source rates, warehouse, picking, supplier delivery, time and subcontract limits. Asset sale forbids simultaneous stock movement and requires the right item, company, status and date. Require a usable exchange rate, item cost centers of the invoice company, and on POS invoices nonnegative sale tenders and nonpositive return tenders. Payment accounts are overwritten from the mode on save, and fixed asset rows take the disposal account and, if empty, the depreciation center. | [E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176)–[E-ACC-SINV-180](/kb/rules/e-acc-sinv-2/#e-acc-sinv-180), [E-ACC-SINV-182](/kb/rules/e-acc-sinv-2/#e-acc-sinv-182)–[E-ACC-SINV-187](/kb/rules/e-acc-sinv-2/#e-acc-sinv-187), [E-ACC-SINV-189](/kb/rules/e-acc-sinv-2/#e-acc-sinv-189), [E-ACC-SINV-221](/kb/rules/e-acc-sinv-2/#e-acc-sinv-221)–[E-ACC-SINV-222](/kb/rules/e-acc-sinv-2/#e-acc-sinv-222), [E-ACC-SINV-228](/kb/rules/e-acc-sinv-2/#e-acc-sinv-228)–[E-ACC-SINV-231](/kb/rules/e-acc-sinv-2/#e-acc-sinv-231), [E-ACC-SINV-233](/kb/rules/e-acc-sinv-2/#e-acc-sinv-233)–[E-ACC-SINV-255](/kb/rules/e-acc-sinv-3/#e-acc-sinv-255), [E-ACC-SINV-259](/kb/rules/e-acc-sinv-3/#e-acc-sinv-259)–[E-ACC-SINV-266](/kb/rules/e-acc-sinv-3/#e-acc-sinv-266), [E-ACC-SINV-268](/kb/rules/e-acc-sinv-3/#e-acc-sinv-268), [E-ACC-SINV-269](/kb/rules/e-acc-sinv-3/#e-acc-sinv-269), [E-ACC-SINV-912](/kb/rules/e-acc-sinv-8/#e-acc-sinv-912), [E-ACC-SINV-914](/kb/rules/e-acc-sinv-8/#e-acc-sinv-914), [E-ACC-SINV-310](/kb/rules/e-acc-sinv-3/#e-acc-sinv-310), [E-ACC-SINV-927](/kb/rules/e-acc-sinv-8/#e-acc-sinv-927) |
| Both checkout paths | Enforce tender signs, change account and refund bounds. Resolve one open session for the profile. Explicit posting must be on the opening day and no earlier than opening. A valid past timestamp can bypass the current-day check. Before submission check required fields for the configured type, skipping runtime-consolidated Sales Invoices, checkboxes and missing metadata. Accept rich text containing an image. Otherwise strip markup and whitespace before testing for emptiness. | [E-ACC-SINV-111](/kb/rules/e-acc-sinv-1/#e-acc-sinv-111)–[E-ACC-SINV-115](/kb/rules/e-acc-sinv-1/#e-acc-sinv-115), [E-ACC-SINV-242](/kb/rules/e-acc-sinv-2/#e-acc-sinv-242)–[E-ACC-SINV-247](/kb/rules/e-acc-sinv-2/#e-acc-sinv-247), [E-ACC-SINV-254](/kb/rules/e-acc-sinv-2/#e-acc-sinv-254), [E-ACC-SINV-310](/kb/rules/e-acc-sinv-3/#e-acc-sinv-310) |
| Sales Invoice cancellation | Inspect direct and consolidated closings. Automatic payment unlinking defaults on. Look up the original name for a linked return and the current name otherwise. Negative allocations on a submitted payment spanning multiple references block cancellation regardless of reference type. Repeated matches repeat the payment link. Check spent awards before removing earnings. | [E-ACC-SINV-198](/kb/rules/e-acc-sinv-2/#e-acc-sinv-198)–[E-ACC-SINV-204](/kb/rules/e-acc-sinv-2/#e-acc-sinv-204), [E-ACC-SINV-313](/kb/rules/e-acc-sinv-3/#e-acc-sinv-313), [E-ACC-SINV-365](/kb/rules/e-acc-sinv-3/#e-acc-sinv-365), [E-ACC-SINV-735](/kb/rules/e-acc-sinv-6/#e-acc-sinv-735) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| POS Settings · `invoice_type` | Chooses the checkout document, shifts the consolidation boundary and controls receipt selection and mandatory inputs. | [E-ACC-SINV-001](/kb/rules/e-acc-sinv-1/#e-acc-sinv-001)–[E-ACC-SINV-003](/kb/rules/e-acc-sinv-1/#e-acc-sinv-003), [E-ACC-SINV-033](/kb/rules/e-acc-sinv-1/#e-acc-sinv-033), [E-ACC-SINV-046](/kb/rules/e-acc-sinv-1/#e-acc-sinv-046), [E-ACC-SINV-106](/kb/rules/e-acc-sinv-1/#e-acc-sinv-106), [E-ACC-SINV-243](/kb/rules/e-acc-sinv-2/#e-acc-sinv-243)–[E-ACC-SINV-244](/kb/rules/e-acc-sinv-2/#e-acc-sinv-244), [E-ACC-SINV-473](/kb/rules/e-acc-sinv-4/#e-acc-sinv-473), [E-ACC-SINV-930](/kb/rules/e-acc-sinv-8/#e-acc-sinv-930) |
| POS Settings · `invoice_fields`, `pos_search_fields` | Defines extra checkout controls and searchable Item fields. | [E-ACC-SINV-004](/kb/rules/e-acc-sinv-1/#e-acc-sinv-004)–[E-ACC-SINV-009](/kb/rules/e-acc-sinv-1/#e-acc-sinv-009), [E-ACC-SINV-162](/kb/rules/e-acc-sinv-2/#e-acc-sinv-162), [E-ACC-SINV-243](/kb/rules/e-acc-sinv-2/#e-acc-sinv-243), [E-ACC-SINV-591](/kb/rules/e-acc-sinv-5/#e-acc-sinv-591)–[E-ACC-SINV-592](/kb/rules/e-acc-sinv-5/#e-acc-sinv-592), [E-ACC-SINV-654](/kb/rules/e-acc-sinv-6/#e-acc-sinv-654) |
| POS Settings · `post_change_gl_entries` | Forces separate change postings when enabled. Default is off. | [E-ACC-SINV-299](/kb/rules/e-acc-sinv-3/#e-acc-sinv-299)–[E-ACC-SINV-301](/kb/rules/e-acc-sinv-3/#e-acc-sinv-301), [E-ACC-SINV-473](/kb/rules/e-acc-sinv-4/#e-acc-sinv-473) |
| POS Profile · `update_stock`, `ignore_pricing_rule`, `disable_rounded_total` | Supplies invoice defaults and the consolidated rounding choice. | [E-ACC-SINV-071](/kb/rules/e-acc-sinv-1/#e-acc-sinv-071), [E-ACC-SINV-122](/kb/rules/e-acc-sinv-2/#e-acc-sinv-122), [E-ACC-SINV-224](/kb/rules/e-acc-sinv-2/#e-acc-sinv-224)–[E-ACC-SINV-226](/kb/rules/e-acc-sinv-2/#e-acc-sinv-226) |
| POS Profile · `write_off_limit` | During outstanding calculation, enables automatic write-off on a consolidated POS sale with profile when the absolute residual is within a nonzero limit. Internal transfers exit first. | [E-ACC-SINV-070](/kb/rules/e-acc-sinv-1/#e-acc-sinv-070), [E-ACC-SINV-720](/kb/rules/e-acc-sinv-6/#e-acc-sinv-720) |
| POS Profile · `validate_stock_on_save`, Stock Settings and Item · `allow_negative_stock` | Determines draft validation, global bypass and individual item exemptions. | [E-ACC-SINV-103](/kb/rules/e-acc-sinv-1/#e-acc-sinv-103), [E-ACC-SINV-139](/kb/rules/e-acc-sinv-2/#e-acc-sinv-139)–[E-ACC-SINV-144](/kb/rules/e-acc-sinv-2/#e-acc-sinv-144) |
| POS Profile · `allow_partial_payment`, `set_grand_total_to_default_mop` | Partial payments default off. The default-tender preference starts on and also schedules a click on each marked mode in checkout. | [E-ACC-SINV-126](/kb/rules/e-acc-sinv-2/#e-acc-sinv-126), [E-ACC-SINV-245](/kb/rules/e-acc-sinv-2/#e-acc-sinv-245), [E-ACC-SINV-656](/kb/rules/e-acc-sinv-6/#e-acc-sinv-656)–[E-ACC-SINV-657](/kb/rules/e-acc-sinv-6/#e-acc-sinv-657), [E-ACC-SINV-758](/kb/rules/e-acc-sinv-7/#e-acc-sinv-758) |
| POS Profile · `allow_rate_change`, `allow_discount_change` | Independently gates editing in the browser. | [E-ACC-SINV-633](/kb/rules/e-acc-sinv-6/#e-acc-sinv-633), [E-ACC-SINV-636](/kb/rules/e-acc-sinv-6/#e-acc-sinv-636), [E-ACC-SINV-640](/kb/rules/e-acc-sinv-6/#e-acc-sinv-640), [E-ACC-SINV-897](/kb/rules/e-acc-sinv-8/#e-acc-sinv-897) |
| POS Profile · `hide_unavailable_items`, `hide_images`, `auto_add_item_to_cart` | Filters physical stock, selects list presentation and allows automatic selection. | [E-ACC-SINV-158](/kb/rules/e-acc-sinv-2/#e-acc-sinv-158), [E-ACC-SINV-645](/kb/rules/e-acc-sinv-6/#e-acc-sinv-645), [E-ACC-SINV-648](/kb/rules/e-acc-sinv-6/#e-acc-sinv-648), [E-ACC-SINV-905](/kb/rules/e-acc-sinv-8/#e-acc-sinv-905) |
| POS Profile · `action_on_new_invoice`, `print_receipt_on_order_complete` | Controls handling of an unsaved cart and printing on completion. | [E-ACC-SINV-620](/kb/rules/e-acc-sinv-5/#e-acc-sinv-620), [E-ACC-SINV-623](/kb/rules/e-acc-sinv-5/#e-acc-sinv-623) |
| Selling Settings · `so_required`, `dn_required`, `maintain_same_sales_rate` | Requires source records subject to customer and row exceptions, and invokes rate comparison. | [E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176), [E-ACC-SINV-672](/kb/rules/e-acc-sinv-6/#e-acc-sinv-672), [E-ACC-SINV-240](/kb/rules/e-acc-sinv-2/#e-acc-sinv-240) |
| Selling Settings · `sales_update_frequency`, `enable_discount_accounting` | Controls immediate company and project refresh and gross discount posting. | [E-ACC-SINV-194](/kb/rules/e-acc-sinv-2/#e-acc-sinv-194), [E-ACC-SINV-203](/kb/rules/e-acc-sinv-2/#e-acc-sinv-203), [E-ACC-SINV-281](/kb/rules/e-acc-sinv-3/#e-acc-sinv-281)–[E-ACC-SINV-285](/kb/rules/e-acc-sinv-3/#e-acc-sinv-285), [E-ACC-SINV-920](/kb/rules/e-acc-sinv-8/#e-acc-sinv-920), [E-ACC-SINV-295](/kb/rules/e-acc-sinv-3/#e-acc-sinv-295)–[E-ACC-SINV-297](/kb/rules/e-acc-sinv-3/#e-acc-sinv-297) |
| Accounts Settings · `unlink_payment_on_cancellation_of_invoice` | Defaults on and activates the multi-reference payment guard. | [E-ACC-SINV-365](/kb/rules/e-acc-sinv-3/#e-acc-sinv-365) |
| Company · rounding and write-off accounts, cost center and perpetual inventory | Supplies fallback destinations and enables stock accounting with stock updates. | [E-ACC-SINV-253](/kb/rules/e-acc-sinv-2/#e-acc-sinv-253), [E-ACC-SINV-286](/kb/rules/e-acc-sinv-3/#e-acc-sinv-286), [E-ACC-SINV-303](/kb/rules/e-acc-sinv-3/#e-acc-sinv-303)–[E-ACC-SINV-304](/kb/rules/e-acc-sinv-3/#e-acc-sinv-304) |
| Projects Settings · `fetch_timesheet_in_sales_invoice` | Enables automatic project time loading. | [E-ACC-SINV-261](/kb/rules/e-acc-sinv-3/#e-acc-sinv-261)–[E-ACC-SINV-262](/kb/rules/e-acc-sinv-3/#e-acc-sinv-262) |
| Loyalty Program · conversion, collection and expiry | Determines point value, earning rate and award expiry. | [E-ACC-SINV-268](/kb/rules/e-acc-sinv-3/#e-acc-sinv-268), [E-ACC-SINV-311](/kb/rules/e-acc-sinv-3/#e-acc-sinv-311)–[E-ACC-SINV-312](/kb/rules/e-acc-sinv-3/#e-acc-sinv-312) |
| Invoice · order and delivery billing update flags | Allows a return to leave either source's billing unchanged. | [E-ACC-SINV-173](/kb/rules/e-acc-sinv-2/#e-acc-sinv-173), [E-ACC-SINV-191](/kb/rules/e-acc-sinv-2/#e-acc-sinv-191), [E-ACC-SINV-201](/kb/rules/e-acc-sinv-2/#e-acc-sinv-201), [E-ACC-SINV-305](/kb/rules/e-acc-sinv-3/#e-acc-sinv-305)–[E-ACC-SINV-306](/kb/rules/e-acc-sinv-3/#e-acc-sinv-306) |
| System · rounding, currency precision and developer mode | Selects the browser total and keypad scale. Developer mode requests immediate merge work. | [E-ACC-SINV-087](/kb/rules/e-acc-sinv-1/#e-acc-sinv-087), [E-ACC-SINV-634](/kb/rules/e-acc-sinv-6/#e-acc-sinv-634), [E-ACC-SINV-655](/kb/rules/e-acc-sinv-6/#e-acc-sinv-655), [E-ACC-SINV-662](/kb/rules/e-acc-sinv-6/#e-acc-sinv-662) |
| Selling Settings · `maintain_same_rate_action`, `role_to_override_stop_action` | Chooses warning or blocking and the override role. | [E-ACC-SINV-672](/kb/rules/e-acc-sinv-6/#e-acc-sinv-672) |
| Accounts Settings · allowed repost types and `enable_common_party_accounting` | Controls repost eligibility and generation of linked party journals. | [E-ACC-SINV-667](/kb/rules/e-acc-sinv-6/#e-acc-sinv-667)–[E-ACC-SINV-668](/kb/rules/e-acc-sinv-6/#e-acc-sinv-668), [E-ACC-SINV-685](/kb/rules/e-acc-sinv-6/#e-acc-sinv-685)–[E-ACC-SINV-686](/kb/rules/e-acc-sinv-6/#e-acc-sinv-686) |
| Accounts Settings · `credit_controller`, `enable_overdue_billing_threshold`, `role_allowed_to_bypass_overdue_billing` | Separates the credit override from the overdue check and its exception. | [E-ACC-SINV-682](/kb/rules/e-acc-sinv-6/#e-acc-sinv-682)–[E-ACC-SINV-684](/kb/rules/e-acc-sinv-6/#e-acc-sinv-684) |
| Company · `default_warehouse_for_sales_return` | Redirects ordinary and packed credit lines. | [E-ACC-SINV-695](/kb/rules/e-acc-sinv-6/#e-acc-sinv-695) |
| Accounts Settings · `enable_immutable_ledger` | Defaults off. When enabled retain active originals and date the reversal today. | [E-ACC-SINV-278](/kb/rules/e-acc-sinv-3/#e-acc-sinv-278) |
| Company · `enable_item_wise_inventory_account` | Defaults off. When enabled use item, group and brand inventory defaults in order. | [E-ACC-SINV-801](/kb/rules/e-acc-sinv-7/#e-acc-sinv-801) |
| Stock Settings · `enable_stock_reservation` | Defaults off. Enables reserved batch and produced serial checks. | [E-ACC-SINV-799](/kb/rules/e-acc-sinv-7/#e-acc-sinv-799)–[E-ACC-SINV-800](/kb/rules/e-acc-sinv-7/#e-acc-sinv-800) |
| Selling Settings · `editable_bundle_item_rates` | Defaults off. Allows component pricing to reset a nonzero bundle line when no original is linked. | [E-ACC-SINV-785](/kb/rules/e-acc-sinv-7/#e-acc-sinv-785) |

## Scheduled and background work

The application hook inventory contains no scheduled job or dotted event or override target inside these package modules. The document controllers supply lifecycle callbacks. The checkout form and page supply their own client events. Application wiring for Sales Invoice also refers outward to regional validation, Italian processing, deletion checks and portal permissions. Both invoice types have a shared validation hook for selling terms. The portal lists Sales Invoices through the shared contact lookup ([E-ACC-SINV-918](/kb/rules/e-acc-sinv-8/#e-acc-sinv-918)), and the invoice form links related documents ([E-ACC-SINV-899](/kb/rules/e-acc-sinv-8/#e-acc-sinv-899)). Debit notes relabel the source field ([E-ACC-SINV-891](/kb/rules/e-acc-sinv-8/#e-acc-sinv-891)). New invoices without text or a template can inherit an enabled, applicable and readable company default. A change to a readable template clears old text only when the text itself was unchanged ([E-ACC-SINV-699](/kb/rules/e-acc-sinv-6/#e-acc-sinv-699)).

On Sales Invoice deletion the regional hook rejects nondrafts for Nepal ([E-ACC-SINV-700](/kb/rules/e-acc-sinv-6/#e-acc-sinv-700)). The Italian validation override refreshes payment bank identifiers before exempting openings. It checks issuer, customer, addresses, taxes and payment codes. Submission validates each schedule mode against its master and attaches a private electronic invoice. Manual generation on a submitted form checks invoice access, reloads on a successful callback and requests download only with a returned URL. Regeneration can reuse a number. Cancellation removes matching tax-identifier-prefixed XML attachments ([E-ACC-SINV-593](/kb/rules/e-acc-sinv-5/#e-acc-sinv-593), [E-ACC-SINV-701](/kb/rules/e-acc-sinv-6/#e-acc-sinv-701)–[E-ACC-SINV-708](/kb/rules/e-acc-sinv-6/#e-acc-sinv-708)). The electronic file has separate customer transmission codes, amendment naming and a tax summary by rate. Charges calculated on previous rows can add electronic invoice items ([E-ACC-SINV-722](/kb/rules/e-acc-sinv-6/#e-acc-sinv-722)–[E-ACC-SINV-724](/kb/rules/e-acc-sinv-6/#e-acc-sinv-724)). Keep this workflow separate from the local regional ledger extension ([E-ACC-SINV-337](/kb/rules/e-acc-sinv-3/#e-acc-sinv-337)).

With a closing and at least ten **receipt references**, both merge and reversal use the long queue. Direct sale count does not enter the threshold. Write Queued (for a reversal the stored status becomes Cancelled instead, [E-ACC-SINV-910](/kb/rules/e-acc-sinv-8/#e-acc-sinv-910)), require an active scheduler outside tests, and deduplicate both directions by closing name. Enqueue after commit with a 10,000-second timeout. Developer and test flags request immediate execution. Smaller batches run directly ([E-ACC-SINV-079](/kb/rules/e-acc-sinv-1/#e-acc-sinv-079)–[E-ACC-SINV-088](/kb/rules/e-acc-sinv-1/#e-acc-sinv-088)).

Cancellation looks up log names before entering the recovery block. If that lookup fails, the worker bypasses recovery, final commit and notification. Inside the protected work, a production failure rolls back, removes the latest logged diagnostic if available and uses its message or text, falling back to the exception. Creation requests Failed and reversal requests Submitted. Missing and draft closings skip recovery, cancelled closings force Failed and list diagnostics are JSON encoded. Errors propagate. The production finalizer commits and publishes completion to the session user even after protected work fails ([E-ACC-SINV-083](/kb/rules/e-acc-sinv-1/#e-acc-sinv-083), [E-ACC-SINV-085](/kb/rules/e-acc-sinv-1/#e-acc-sinv-085), [E-ACC-SINV-086](/kb/rules/e-acc-sinv-1/#e-acc-sinv-086)). A completion event alone therefore cannot establish success. Retry requires a failed job or a queued one that is no longer running, a fresh status check, and permissions matching the document state ([E-ACC-SINV-040](/kb/rules/e-acc-sinv-1/#e-acc-sinv-040)–[E-ACC-SINV-042](/kb/rules/e-acc-sinv-1/#e-acc-sinv-042), [E-ACC-SINV-083](/kb/rules/e-acc-sinv-1/#e-acc-sinv-083)–[E-ACC-SINV-087](/kb/rules/e-acc-sinv-1/#e-acc-sinv-087), [E-ACC-SINV-571](/kb/rules/e-acc-sinv-5/#e-acc-sinv-571)).

## Callable methods

The module prefix stands for the module of the same name in its accounts document directory. The checkout page uses the selling page directory. The full dotted paths appear in the rules. Qualified class names identify document methods.

| Method | Purpose | Rules |
|---|---|---|
| `pos_settings.get_pos_search_field_options` | List permitted Item search fields with labels and internal names. | [E-ACC-SINV-009](/kb/rules/e-acc-sinv-1/#e-acc-sinv-009) |
| `pos_profile.pos_profile_query` | Find permitted enabled profiles for a company and user, with a shared-profile fallback. | [E-ACC-SINV-022](/kb/rules/e-acc-sinv-1/#e-acc-sinv-022) |
| `pos_closing_entry.POSClosingEntry.retry` | Retry a failed or abandoned closing or reversal with fresh permission checks. | [E-ACC-SINV-042](/kb/rules/e-acc-sinv-1/#e-acc-sinv-042) |
| `pos_closing_entry.get_cashiers` | Read eligible cashier rows for a profile. | [E-ACC-SINV-044](/kb/rules/e-acc-sinv-1/#e-acc-sinv-044) |
| `pos_closing_entry.get_invoices` | Fetch the shift's sales, net tender amounts and taxes. | [E-ACC-SINV-045](/kb/rules/e-acc-sinv-1/#e-acc-sinv-045) |
| `pos_invoice.POSInvoice.set_missing_values` | Fill receipt profile, receivable, due date and display defaults. | [E-ACC-SINV-125](/kb/rules/e-acc-sinv-2/#e-acc-sinv-125), [E-ACC-SINV-126](/kb/rules/e-acc-sinv-2/#e-acc-sinv-126) |
| `pos_invoice.POSInvoice.reset_mode_of_payments` | Rebuild the profile's receipt payment rows. | [E-ACC-SINV-127](/kb/rules/e-acc-sinv-2/#e-acc-sinv-127) |
| `pos_invoice.POSInvoice.create_payment_request` | Create or resend a phone collection request. | [E-ACC-SINV-128](/kb/rules/e-acc-sinv-2/#e-acc-sinv-128) |
| `pos_invoice.POSInvoice.update_payments` | Append later payments to a receipt and refresh its status. | [E-ACC-SINV-132](/kb/rules/e-acc-sinv-2/#e-acc-sinv-132), [E-ACC-SINV-133](/kb/rules/e-acc-sinv-2/#e-acc-sinv-133), [E-ACC-SINV-134](/kb/rules/e-acc-sinv-2/#e-acc-sinv-134) |
| `pos_invoice.get_stock_availability` | Read available quantity and the negative-stock decision. | [E-ACC-SINV-135](/kb/rules/e-acc-sinv-2/#e-acc-sinv-135), [E-ACC-SINV-136](/kb/rules/e-acc-sinv-2/#e-acc-sinv-136) |
| `pos_invoice.make_sales_return` | Prepare a return against a receipt. | [E-ACC-SINV-145](/kb/rules/e-acc-sinv-2/#e-acc-sinv-145) |
| `pos_invoice.make_merge_log` | Normalize each supplied name in place before checking read access. Build an unsaved log using the last receipt’s customer. | [E-ACC-SINV-146](/kb/rules/e-acc-sinv-2/#e-acc-sinv-146), [E-ACC-SINV-730](/kb/rules/e-acc-sinv-6/#e-acc-sinv-730) |
| `pos_invoice.item_query` | Restrict item search to permitted profile groups and descendants. | [E-ACC-SINV-148](/kb/rules/e-acc-sinv-2/#e-acc-sinv-148), [E-ACC-SINV-734](/kb/rules/e-acc-sinv-6/#e-acc-sinv-734) |
| `point_of_sale.get_items` | Find priced products through scanning or paginated catalog search. | [E-ACC-SINV-154](/kb/rules/e-acc-sinv-2/#e-acc-sinv-154), [E-ACC-SINV-157](/kb/rules/e-acc-sinv-2/#e-acc-sinv-157), [E-ACC-SINV-158](/kb/rules/e-acc-sinv-2/#e-acc-sinv-158), [E-ACC-SINV-159](/kb/rules/e-acc-sinv-2/#e-acc-sinv-159), [E-ACC-SINV-160](/kb/rules/e-acc-sinv-2/#e-acc-sinv-160), [E-ACC-SINV-152](/kb/rules/e-acc-sinv-2/#e-acc-sinv-152), [E-ACC-SINV-733](/kb/rules/e-acc-sinv-6/#e-acc-sinv-733) |
| `point_of_sale.get_parent_item_group` | Choose the deepest common group enclosing the profile scope. | [E-ACC-SINV-156](/kb/rules/e-acc-sinv-2/#e-acc-sinv-156) |
| `point_of_sale.search_for_serial_or_batch_or_barcode_number` | Resolve a scan after the profile permission check. | [E-ACC-SINV-161](/kb/rules/e-acc-sinv-2/#e-acc-sinv-161) |
| `point_of_sale.item_group_query` | Find permitted item groups matching search text. | [E-ACC-SINV-929](/kb/rules/e-acc-sinv-8/#e-acc-sinv-929) |
| `point_of_sale.check_opening_entry` | List the requested user's unclosed submitted sessions. | [E-ACC-SINV-930](/kb/rules/e-acc-sinv-8/#e-acc-sinv-930) |
| `point_of_sale.create_opening_voucher` | Open a shift for the current user with supplied balances. | [E-ACC-SINV-931](/kb/rules/e-acc-sinv-8/#e-acc-sinv-931) |
| `point_of_sale.get_past_order_list` | Search both document types by order, party and status. | [E-ACC-SINV-166](/kb/rules/e-acc-sinv-2/#e-acc-sinv-166), [E-ACC-SINV-731](/kb/rules/e-acc-sinv-6/#e-acc-sinv-731)–[E-ACC-SINV-732](/kb/rules/e-acc-sinv-6/#e-acc-sinv-732) |
| `point_of_sale.set_customer_info` | Update enrollment or contact details while retaining alternatives. | [E-ACC-SINV-169](/kb/rules/e-acc-sinv-2/#e-acc-sinv-169), [E-ACC-SINV-170](/kb/rules/e-acc-sinv-2/#e-acc-sinv-170) |
| `point_of_sale.get_pos_profile_data` | Load profile data and expand customer group subtrees. | [E-ACC-SINV-932](/kb/rules/e-acc-sinv-8/#e-acc-sinv-932) |
| `point_of_sale.get_customer_recent_transactions` | Combine recent submitted transactions for a customer. | [E-ACC-SINV-933](/kb/rules/e-acc-sinv-8/#e-acc-sinv-933) |
| `sales_invoice.SalesInvoice.set_missing_values` | Populate sales, receivable, payment and display defaults. | [E-ACC-SINV-211](/kb/rules/e-acc-sinv-2/#e-acc-sinv-211), [E-ACC-SINV-911](/kb/rules/e-acc-sinv-8/#e-acc-sinv-911) |
| `sales_invoice.SalesInvoice.reset_mode_of_payments` | Reload profile tenders and clear the paid amount. | [E-ACC-SINV-913](/kb/rules/e-acc-sinv-8/#e-acc-sinv-913) |
| `sales_invoice.SalesInvoice.set_account_for_mode_of_payment` | Resolve every tender account in the invoice company. | [E-ACC-SINV-914](/kb/rules/e-acc-sinv-8/#e-acc-sinv-914) |
| `sales_invoice.SalesInvoice.is_auto_fetch_timesheet_enabled` | Read the project time auto-fetch preference. | [E-ACC-SINV-261](/kb/rules/e-acc-sinv-3/#e-acc-sinv-261) |
| `sales_invoice.SalesInvoice.add_timesheet_data` | Replace project time rows and recalculate billing. | [E-ACC-SINV-262](/kb/rules/e-acc-sinv-3/#e-acc-sinv-262) |
| `sales_invoice.SalesInvoice.is_subcontracted` | Detect subcontract orders and suppress stock movement if applicable. | [E-ACC-SINV-915](/kb/rules/e-acc-sinv-8/#e-acc-sinv-915) |
| `sales_invoice.get_bank_cash_account` | Check company selection and mode visibility. Require a company default for the mode, then check account selection. | [E-ACC-SINV-327](/kb/rules/e-acc-sinv-3/#e-acc-sinv-327) |
| `sales_invoice.make_maintenance_schedule` | Map a submitted sale to a maintenance schedule. | [E-ACC-SINV-919](/kb/rules/e-acc-sinv-8/#e-acc-sinv-919) |
| `sales_invoice.make_delivery_note` | Map undelivered eligible quantities to a delivery note. | [E-ACC-SINV-330](/kb/rules/e-acc-sinv-3/#e-acc-sinv-330) |
| `sales_invoice.make_sales_return` | Prepare a sales credit through the shared return mapper. | [E-ACC-SINV-921](/kb/rules/e-acc-sinv-8/#e-acc-sinv-921) |
| `sales_invoice.make_inter_company_purchase_invoice` | Construct the intercompany purchase proposal. | [E-ACC-SINV-336](/kb/rules/e-acc-sinv-3/#e-acc-sinv-336), [E-ACC-SINV-922](/kb/rules/e-acc-sinv-8/#e-acc-sinv-922) |
| `sales_invoice.get_received_items` | Sum signed received stock by allowed source line key. | [E-ACC-SINV-347](/kb/rules/e-acc-sinv-3/#e-acc-sinv-347), [E-ACC-SINV-348](/kb/rules/e-acc-sinv-3/#e-acc-sinv-348) |
| `sales_invoice.get_loyalty_programs` | Return the existing enrollment or eligible programs. | [E-ACC-SINV-923](/kb/rules/e-acc-sinv-8/#e-acc-sinv-923) |
| `sales_invoice.set_loyalty_program` | Save customer enrollment if write access exists; otherwise do nothing silently. The program is not rechecked for eligibility. | [E-ACC-SINV-924](/kb/rules/e-acc-sinv-8/#e-acc-sinv-924) |
| `sales_invoice.create_invoice_discounting` | Prepare a financing document for the outstanding balance. | [E-ACC-SINV-925](/kb/rules/e-acc-sinv-8/#e-acc-sinv-925) |
| `sales_invoice.create_dunning` | Prepare overdue installments and a reminder using available company defaults. | [E-ACC-SINV-361](/kb/rules/e-acc-sinv-3/#e-acc-sinv-361), [E-ACC-SINV-362](/kb/rules/e-acc-sinv-3/#e-acc-sinv-362), [E-ACC-SINV-363](/kb/rules/e-acc-sinv-3/#e-acc-sinv-363), [E-ACC-SINV-364](/kb/rules/e-acc-sinv-3/#e-acc-sinv-364) |

## India-specific behaviour

No package rule branches on India. The sales form can initialize tax withholding from customer information, and validation, submission and cancellation call withholding services ([E-ACC-SINV-175](/kb/rules/e-acc-sinv-2/#e-acc-sinv-175)–[E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176), [E-ACC-SINV-191](/kb/rules/e-acc-sinv-2/#e-acc-sinv-191), [E-ACC-SINV-201](/kb/rules/e-acc-sinv-2/#e-acc-sinv-201), [E-ACC-SINV-612](/kb/rules/e-acc-sinv-5/#e-acc-sinv-612)). The local checks do not establish any India-only rate, threshold or filing rule. The explicit country-specific form action here generates an Italian electronic invoice ([E-ACC-SINV-593](/kb/rules/e-acc-sinv-5/#e-acc-sinv-593)).

## Reports

There is no standalone report definition on this checklist. The following operational views implement the package's reporting queries.

| View and question | Filters and order | Columns and derivation | Rules |
|---|---|---|---|
| Shift reconciliation · what should the cashier have? | Owner, profile, inclusive posting interval, submitted checkout and unprocessed links. Order by timestamp. | Invoice type, name, party, date, return and source, signed quantity, net, tax, grand total and change. Sum post-discount tax by account. Deduct change once, preferring cash on the change account, then any matching account, then any cash. Sum by mode. Counted less expected gives variance. | [E-ACC-SINV-045](/kb/rules/e-acc-sinv-1/#e-acc-sinv-045)–[E-ACC-SINV-052](/kb/rules/e-acc-sinv-1/#e-acc-sinv-052), [E-ACC-SINV-572](/kb/rules/e-acc-sinv-5/#e-acc-sinv-572)–[E-ACC-SINV-574](/kb/rules/e-acc-sinv-5/#e-acc-sinv-574) |
| Catalog · what can be sold at this till? | Group subtree, profile groups, search and optional positive warehouse stock. Order by item code for paging. | Code, name, image, description, units, stock status, availability, selling price, currency and batch. Use valid list prices newest start first, preferring sales unit, then stock, then the first price. Convert quantities and prices separately. Scans have a separate path. | [E-ACC-SINV-151](/kb/rules/e-acc-sinv-2/#e-acc-sinv-151)–[E-ACC-SINV-162](/kb/rules/e-acc-sinv-2/#e-acc-sinv-162), [E-ACC-SINV-929](/kb/rules/e-acc-sinv-8/#e-acc-sinv-929) |
| Past orders · which order should be reopened or returned? | Search customer or invoice and select status. Apply each type’s filters to both searches before limiting each query separately to twenty by default. Combine both types newest first without deduplication. | Document type, number, customer key and name, date, time, currency and grand total. A status is required, and with a search term a row matching both searches appears twice. Partly Paid includes overdue and unpaid. Receipts otherwise match status exactly. Direct invoices require checkout origin and a false consolidation flag. Only Consolidated requires a closing link. Partly Paid has no separate document-state test. Paid on that path uses submitted nonreturns without a closing link. | [E-ACC-SINV-166](/kb/rules/e-acc-sinv-2/#e-acc-sinv-166), [E-ACC-SINV-649](/kb/rules/e-acc-sinv-6/#e-acc-sinv-649)–[E-ACC-SINV-653](/kb/rules/e-acc-sinv-6/#e-acc-sinv-653), [E-ACC-SINV-731](/kb/rules/e-acc-sinv-6/#e-acc-sinv-731), [E-ACC-SINV-732](/kb/rules/e-acc-sinv-6/#e-acc-sinv-732) |
| Customer history · what has this customer bought recently? | Up to twenty permitted submitted rows per type before the joint sort, without an explicit per-query order, with direct sales restricted to unconsolidated checkout-origin payment invoices. | Name, status, posting clock, currency and grand total sorted newest first across both sources. | [E-ACC-SINV-933](/kb/rules/e-acc-sinv-8/#e-acc-sinv-933) |

## Porting notes

* Preserve record identity at three levels. Invoice type and name identify a voucher, the child key identifies a line across mapping, and the parent and mode identify payment context. A merge can combine several receipts, and a credit can belong to a different output from the sale on the log ([E-ACC-SINV-047](/kb/rules/e-acc-sinv-1/#e-acc-sinv-047), [E-ACC-SINV-061](/kb/rules/e-acc-sinv-1/#e-acc-sinv-061)–[E-ACC-SINV-069](/kb/rules/e-acc-sinv-1/#e-acc-sinv-069), [E-ACC-SINV-074](/kb/rules/e-acc-sinv-1/#e-acc-sinv-074)).
* Keep normal document saves, direct database writes and permission-bypassed internal saves distinguishable. Later collections persist children before a direct balance update. Opening and closing links, loyalty tier updates and intercompany callbacks have distinct refresh behavior ([E-ACC-SINV-043](/kb/rules/e-acc-sinv-1/#e-acc-sinv-043), [E-ACC-SINV-074](/kb/rules/e-acc-sinv-1/#e-acc-sinv-074), [E-ACC-SINV-134](/kb/rules/e-acc-sinv-2/#e-acc-sinv-134), [E-ACC-SINV-214](/kb/rules/e-acc-sinv-2/#e-acc-sinv-214), [E-ACC-SINV-314](/kb/rules/e-acc-sinv-3/#e-acc-sinv-314), [E-ACC-SINV-325](/kb/rules/e-acc-sinv-3/#e-acc-sinv-325)–[E-ACC-SINV-326](/kb/rules/e-acc-sinv-3/#e-acc-sinv-326)).
* Protect the interval between querying and changing data. Two openings can contend for a user or a profile. A new invoice can arrive during a closing. Concurrent payments can read the same prior amount, and reservations can change after an availability read. The explicit locking reread for retry, original-sale lock for deferred returns and active-ledger locks do not cover every one of those windows ([E-ACC-SINV-026](/kb/rules/e-acc-sinv-1/#e-acc-sinv-026)–[E-ACC-SINV-027](/kb/rules/e-acc-sinv-1/#e-acc-sinv-027), [E-ACC-SINV-038](/kb/rules/e-acc-sinv-1/#e-acc-sinv-038)–[E-ACC-SINV-040](/kb/rules/e-acc-sinv-1/#e-acc-sinv-040), [E-ACC-SINV-132](/kb/rules/e-acc-sinv-2/#e-acc-sinv-132)–[E-ACC-SINV-134](/kb/rules/e-acc-sinv-2/#e-acc-sinv-134), [E-ACC-SINV-140](/kb/rules/e-acc-sinv-2/#e-acc-sinv-140), [E-ACC-SINV-278](/kb/rules/e-acc-sinv-3/#e-acc-sinv-278), [E-ACC-SINV-289](/kb/rules/e-acc-sinv-3/#e-acc-sinv-289)).
* Preserve transaction boundaries around enqueue, rollback, status repair and event delivery. Treat a completion event as a reason to reload. Consolidation and reversal share one job key per closing, so a queued or running job silently suppresses a second request of either direction; a different key would change deduplication. Direct execution in tests skips production recovery paths ([E-ACC-SINV-083](/kb/rules/e-acc-sinv-1/#e-acc-sinv-083)–[E-ACC-SINV-088](/kb/rules/e-acc-sinv-1/#e-acc-sinv-088)).
* Cache by the correct key. Profile and company settings use cached documents. Time conversions reuse a rate by currency within one invoice. Catalog pricing and availability can require work per result. Customer subtrees can overlap, and invoice and asset validation can make repeated per-row reads. Bulk stock totals and grouped tax and payment reads avoid many round trips ([E-ACC-SINV-123](/kb/rules/e-acc-sinv-2/#e-acc-sinv-123), [E-ACC-SINV-140](/kb/rules/e-acc-sinv-2/#e-acc-sinv-140)–[E-ACC-SINV-144](/kb/rules/e-acc-sinv-2/#e-acc-sinv-144), [E-ACC-SINV-159](/kb/rules/e-acc-sinv-2/#e-acc-sinv-159)–[E-ACC-SINV-160](/kb/rules/e-acc-sinv-2/#e-acc-sinv-160), [E-ACC-SINV-932](/kb/rules/e-acc-sinv-8/#e-acc-sinv-932), [E-ACC-SINV-184](/kb/rules/e-acc-sinv-2/#e-acc-sinv-184)–[E-ACC-SINV-187](/kb/rules/e-acc-sinv-2/#e-acc-sinv-187), [E-ACC-SINV-927](/kb/rules/e-acc-sinv-8/#e-acc-sinv-927), [E-ACC-SINV-189](/kb/rules/e-acc-sinv-2/#e-acc-sinv-189), [E-ACC-SINV-263](/kb/rules/e-acc-sinv-3/#e-acc-sinv-263)).
* Retain document, account and company currency separately. Preserve the precision attached to each field and the order of operations. Changing the zero fallback for rounded totals, netting change in all currencies, or using the closing's cash preference to choose the general ledger tender changes outcomes ([E-ACC-SINV-048](/kb/rules/e-acc-sinv-1/#e-acc-sinv-048), [E-ACC-SINV-112](/kb/rules/e-acc-sinv-1/#e-acc-sinv-112), [E-ACC-SINV-219](/kb/rules/e-acc-sinv-2/#e-acc-sinv-219), [E-ACC-SINV-280](/kb/rules/e-acc-sinv-3/#e-acc-sinv-280)–[E-ACC-SINV-282](/kb/rules/e-acc-sinv-3/#e-acc-sinv-282), [E-ACC-SINV-299](/kb/rules/e-acc-sinv-3/#e-acc-sinv-299)–[E-ACC-SINV-301](/kb/rules/e-acc-sinv-3/#e-acc-sinv-301), [E-ACC-SINV-321](/kb/rules/e-acc-sinv-3/#e-acc-sinv-321)).
* Support both tracking bundles and the older serial and batch inputs. Bundle restoration during cancellation and the last-row tracking check need explicit regression cases ([E-ACC-SINV-076](/kb/rules/e-acc-sinv-1/#e-acc-sinv-076), [E-ACC-SINV-093](/kb/rules/e-acc-sinv-1/#e-acc-sinv-093), [E-ACC-SINV-100](/kb/rules/e-acc-sinv-1/#e-acc-sinv-100)–[E-ACC-SINV-109](/kb/rules/e-acc-sinv-1/#e-acc-sinv-109), [E-ACC-SINV-192](/kb/rules/e-acc-sinv-2/#e-acc-sinv-192)). No independent delete workflow is established by a role's delete permission. Preserve the external deletion checks separately from the cancellation sequence.

* Treat these observed behaviours as probable defects and decide deliberately whether to reproduce them: the checkout preference rebuild on profile deletion excludes nothing ([E-ACC-SINV-019](/kb/rules/e-acc-sinv-1/#e-acc-sinv-019)), a missing or disabled refund mode fails with an unhandled error ([E-ACC-SINV-147](/kb/rules/e-acc-sinv-2/#e-acc-sinv-147)), a second delete handler on the order summary passes wrong arguments ([E-ACC-SINV-651](/kb/rules/e-acc-sinv-6/#e-acc-sinv-651)), repeated visits to checkout stack dialogs ([E-ACC-SINV-654](/kb/rules/e-acc-sinv-6/#e-acc-sinv-654)), quick switching between summaries can mix rows ([E-ACC-SINV-650](/kb/rules/e-acc-sinv-6/#e-acc-sinv-650)), the cart edit shortcut ignores visibility ([E-ACC-SINV-892](/kb/rules/e-acc-sinv-8/#e-acc-sinv-892)) and Italian regeneration fails without a company tax identifier ([E-ACC-SINV-707](/kb/rules/e-acc-sinv-6/#e-acc-sinv-707)). The cached discount accounting property and the warehouse fallback have no caller ([E-ACC-SINV-265](/kb/rules/e-acc-sinv-3/#e-acc-sinv-265), [E-ACC-SINV-920](/kb/rules/e-acc-sinv-8/#e-acc-sinv-920)).
* Keep form visibility, collapse, hidden, read-only and submitted-update flags independent. A collapse expression keeps a collapsible section expanded while it is truthy and collapses it while it is falsy; a missing mandatory value or the user expanding it also keeps it open, and the expression does nothing on a section that is not collapsible. For example, the receipt Write Off section depends on grand total for visibility and on the write-off amount for staying open. The Sales Invoice payments section is visible only for numeric POS one, and its expression (not POS) is then always false, so it starts collapsed whenever visible. Profile printing fields have submitted-update flags even though the profile has no submitted lifecycle ([E-ACC-SINV-385](/kb/rules/e-acc-sinv-4/#e-acc-sinv-385), [E-ACC-SINV-403](/kb/rules/e-acc-sinv-4/#e-acc-sinv-403), [E-ACC-SINV-467](/kb/rules/e-acc-sinv-4/#e-acc-sinv-467), [E-ACC-SINV-506](/kb/rules/e-acc-sinv-5/#e-acc-sinv-506), [E-ACC-SINV-513](/kb/rules/e-acc-sinv-5/#e-acc-sinv-513)).
* A checkout catalog cache hit uses selling list and search text without group. A stale remote result can render even when no longer cacheable. Preserve the distinction between the selector and the cart’s stock check. A positive shortage raises an error without removing the row, yet for a newly added row the comparison cannot fail because the conversion factor is not yet loaded, so only a nonpositive balance is caught then ([E-ACC-SINV-629](/kb/rules/e-acc-sinv-6/#e-acc-sinv-629)–[E-ACC-SINV-630](/kb/rules/e-acc-sinv-6/#e-acc-sinv-630), [E-ACC-SINV-647](/kb/rules/e-acc-sinv-6/#e-acc-sinv-647)–[E-ACC-SINV-648](/kb/rules/e-acc-sinv-6/#e-acc-sinv-648)).

## Open questions

These questions identify boundaries of the evidence. Each linked rule states the local behavior that can be implemented independently.

- [E-ACC-SINV-066](/kb/rules/e-acc-sinv-1/#e-acc-sinv-066) — Which original row should win when several consolidated invoices, including cancelled ones, reference the same receipt row?
- [E-ACC-SINV-132](/kb/rules/e-acc-sinv-2/#e-acc-sinv-132) — Does the framework restrict the later-payment method to submitted documents? The method itself does not check.
- [E-ACC-SINV-933](/kb/rules/e-acc-sinv-8/#e-acc-sinv-933) — Which rows fall inside the recent-transaction limit depends on the framework default ordering.
- [E-ACC-SINV-315](/kb/rules/e-acc-sinv-3/#e-acc-sinv-315) — Subtracting a negative redemption sum raises availability; confirm the intended behaviour before reproducing it.
- [E-ACC-SINV-615](/kb/rules/e-acc-sinv-5/#e-acc-sinv-615) and [E-ACC-SINV-629](/kb/rules/e-acc-sinv-6/#e-acc-sinv-629) — The zero billing amount on a rate cache miss and the ineffective shortage check on a new cart row are inferred from the code and were not run.
- [E-ACC-SINV-720](/kb/rules/e-acc-sinv-6/#e-acc-sinv-720) and [E-ACC-SINV-910](/kb/rules/e-acc-sinv-8/#e-acc-sinv-910) — The write-off convergence and the stored status of a queued reversal are derived by reading the code; no test demonstrates either.

- [E-ACC-SINV-076](/kb/rules/e-acc-sinv-1/#e-acc-sinv-076) — Does the query builder evaluate the cancellation predicate as intended on every supported database?
- [E-ACC-SINV-176](/kb/rules/e-acc-sinv-2/#e-acc-sinv-176) — Which additional checks, tax rounding rules and withholding computations are applied within the inherited selling and tax services beyond [E-ACC-SINV-709](/kb/rules/e-acc-sinv-6/#e-acc-sinv-709) through [E-ACC-SINV-721](/kb/rules/e-acc-sinv-6/#e-acc-sinv-721)?
- [E-ACC-SINV-192](/kb/rules/e-acc-sinv-2/#e-acc-sinv-192) — How does subsequent stock reposting revalue inventory layers after a backdated movement?
- [E-ACC-SINV-734](/kb/rules/e-acc-sinv-6/#e-acc-sinv-734) — Which candidate index and party-specific restrictions are available on the installation?

## Field dictionary

Fields follow schema order. A dash indicates no entry in that column. Required means the schema sets the field unconditionally. The last column records additional display, mandatory, section and locking conditions. A bare field tests its truth value. Static layout separators without business conditions are omitted. A post-submit flag only affects submittable records and does not override read-only or hidden fields. A visibility dependency can pass while the field stays hidden. The entity table links to naming, role and schema rules.

### POS Closing Entry

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `period_start_date` | Datetime | — | required, read only, fetch `pos_opening_entry.period_start_date` | — |
| `period_end_date` | Datetime | — | required, default `Today` | — |
| `posting_date` | Date | — | required, default `Today` | — |
| `posting_time` | Time | — | required, omit on copy, default `Now` | — |
| `pos_opening_entry` | Link | `POS Opening Entry` | required | — |
| `status` | Select | `Draft`, `Submitted`, `Queued`, `Failed`, `Cancelled` | read only, hidden, post-submit flag, default `Draft` | — |
| `company` | Link | `Company` | required, read only, fetch `pos_opening_entry.company` if empty | — |
| `pos_profile` | Link | `POS Profile` | required, read only, fetch `pos_opening_entry.pos_profile` if empty | — |
| `user` | Link | `User` | required, read only, fetch `pos_opening_entry.user` | — |
| `pos_invoices` | Table | `POS Invoice Reference` | read only | — |
| `sales_invoices` | Table | `Sales Invoice Reference` | read only | — |
| `taxes` | Table | `POS Closing Entry Taxes` | read only | — |
| `section_break_13` | Section Break | — | — | Collapse expression (`docstatus` equals 0) has no effect: the section is not collapsible |
| `total_quantity` | Float | — | read only | — |
| `net_total` | Currency | — | read only, default `0` | — |
| `total_taxes_and_charges` | Currency | — | read only | — |
| `grand_total` | Currency | — | read only, default `0` | — |
| `payment_reconciliation` | Table | `POS Closing Entry Detail` | — | — |
| `failure_description_section` | Section Break | — | — | Show when `error_message`. Collapsible: stays expanded when `error_message`, otherwise starts collapsed |
| `error_message` | Small Text | — | read only | Show when `error_message` |
| `amended_from` | Link | `POS Closing Entry` | read only, omit on copy | — |

### POS Closing Entry Detail

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `mode_of_payment` | Link | `Mode of Payment` | required | — |
| `opening_amount` | Currency | `company:company_currency` | required, read only | — |
| `expected_amount` | Currency | `company:company_currency` | read only | — |
| `closing_amount` | Currency | `company:company_currency` | required, default `0` | — |
| `difference` | Currency | `company:company_currency` | read only | — |

### POS Closing Entry Taxes

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `account_head` | Link | `Account` | read only | — |
| `amount` | Currency | — | read only | — |

### POS Customer Group

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `customer_group` | Link | `Customer Group` | required | — |

### POS Field

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `fieldname` | Select | — | — | — |
| `label` | Data | — | read only | — |
| `fieldtype` | Data | — | read only | — |
| `options` | Text | — | read only | — |
| `default_value` | Data | — | — | — |
| `reqd` | Check | — | default `0` | — |
| `read_only` | Check | — | default `0` | — |

### POS Invoice

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `naming_series` | Select | `ACC-PSINV-.YYYY.-` | required, omit on copy, set once | — |
| `customer` | Link | `Customer` | — | — |
| `customer_name` | Data | — | read only, fetch `customer.customer_name` | Show when `customer` |
| `tax_id` | Data | — | read only | — |
| `pos_profile` | Link | `POS Profile` | — | Show when `is_pos` |
| `consolidated_invoice` | Link | `Sales Invoice` | read only, post-submit flag, omit on copy | — |
| `is_pos` | Check | — | required, read only, default `1` | — |
| `is_return` | Check | — | omit on copy, default `0` | — |
| `update_billed_amount_in_sales_order` | Check | — | default `0` | Show when `is_return` and `return_against` |
| `update_billed_amount_in_delivery_note` | Check | — | default `1` | Show when `is_return` and `return_against` |
| `company` | Link | `Company` | required, remember last | — |
| `posting_date` | Date | — | required, omit on copy, default `Today` | — |
| `posting_time` | Time | — | omit on copy, default `Now` | — |
| `set_posting_time` | Check | — | default `0` | Show when `docstatus` equals 0 |
| `due_date` | Date | — | omit on copy | — |
| `amended_from` | Link | `POS Invoice` | read only, omit on copy, ignore user permissions | — |
| `return_against` | Link | `POS Invoice` | read only, omit on copy | Show when `return_against` |
| `project` | Link | `Project` | — | — |
| `cost_center` | Link | `Cost Center` | — | — |
| `currency_and_price_list` | Section Break | — | collapsible | Show when `customer`. Collapsible: stays expanded when currency is set and differs from the company currency, otherwise starts collapsed |
| `currency` | Link | `Currency` | required | — |
| `conversion_rate` | Float | — | required, precision 9 | — |
| `selling_price_list` | Link | `Price List` | required | — |
| `price_list_currency` | Link | `Currency` | required, read only | — |
| `plc_conversion_rate` | Float | — | required, precision 9 | — |
| `ignore_pricing_rule` | Check | — | omit on copy, access level 1, default `0` | — |
| `set_warehouse` | Link | `Warehouse` | — | Show when `update_stock` |
| `update_stock` | Check | — | default `0` | — |
| `scan_barcode` | Data | `Barcode` | — | — |
| `last_scanned_warehouse` | Data | — | virtual | Show when `last_scanned_warehouse` |
| `items` | Table | `POS Invoice Item` | required | — |
| `pricing_rules` | Table | `Pricing Rule Detail` | read only | — |
| `packing_list` | Section Break | — | — | Show when `packed_items` |
| `packed_items` | Table | `Packed Item` | — | Show when `packed_items` |
| `product_bundle_help` | HTML | — | — | — |
| `time_sheet_list` | Section Break | — | — | Collapsible: stays expanded when `total_billing_amount` exceeds 0, otherwise starts collapsed |
| `timesheets` | Table | `Sales Invoice Timesheet` | — | — |
| `total_billing_amount` | Currency | `currency` | read only, default `0` | — |
| `total_qty` | Float | — | read only | — |
| `base_total` | Currency | `Company:company:default_currency` | read only | — |
| `base_net_total` | Currency | `Company:company:default_currency` | required, read only | — |
| `total` | Currency | `currency` | read only | — |
| `net_total` | Currency | `currency` | read only | — |
| `total_net_weight` | Float | — | read only | — |
| `taxes_and_charges` | Link | `Sales Taxes and Charges Template` | — | — |
| `shipping_rule` | Link | `Shipping Rule` | — | — |
| `tax_category` | Link | `Tax Category` | — | — |
| `taxes` | Table | `Sales Taxes and Charges` | — | — |
| `other_charges_calculation` | Text Editor | — | read only, omit on copy | — |
| `item_wise_tax_details` | Table | `Item Wise Tax Detail` | hidden, omit on copy | — |
| `base_total_taxes_and_charges` | Currency | `Company:company:default_currency` | read only | — |
| `total_taxes_and_charges` | Currency | `currency` | read only | — |
| `section_break_49` | Section Break | — | — | Collapsible: stays expanded when `discount_amount`, otherwise starts collapsed |
| `coupon_code` | Link | `Coupon Code` | — | Show when `coupon_code` |
| `apply_discount_on` | Select | blank, `Grand Total`, `Net Total` | default `Grand Total` | — |
| `base_discount_amount` | Currency | `Company:company:default_currency` | read only | — |
| `additional_discount_percentage` | Float | — | — | — |
| `discount_amount` | Currency | `currency` | — | — |
| `base_grand_total` | Currency | `Company:company:default_currency` | required, read only | — |
| `base_rounding_adjustment` | Currency | `Company:company:default_currency` | read only, omit on copy | — |
| `base_rounded_total` | Currency | `Company:company:default_currency` | read only | — |
| `base_in_words` | Data | — | read only | — |
| `grand_total` | Currency | `currency` | required, read only | — |
| `rounding_adjustment` | Currency | `currency` | read only, omit on copy | — |
| `rounded_total` | Currency | `currency` | read only | — |
| `in_words` | Data | — | read only | — |
| `total_advance` | Currency | `party_account_currency` | read only | — |
| `outstanding_amount` | Currency | `party_account_currency` | read only, omit on copy | — |
| `payments_section` | Section Break | — | — | Show when `is_pos` strictly equals 1 or `advances` and `advances.length` exceeds 0 |
| `cash_bank_account` | Link | `Account` | hidden | Visibility dependency passes when `is_pos` |
| `payments` | Table | `Sales Invoice Payment` | — | Show when `is_pos` strictly equals 1 |
| `base_paid_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | — |
| `paid_amount` | Currency | `currency` | read only, omit on copy | Show when `is_pos` or `redeem_loyalty_points` |
| `base_change_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | Show when `is_pos` |
| `change_amount` | Currency | `currency` | omit on copy | Show when `is_pos` |
| `account_for_change_amount` | Link | `Account` | — | Show when `is_pos` |
| `advances_section` | Section Break | — | — | Collapsible: stays expanded when `advances`, otherwise starts collapsed |
| `allocate_advances_automatically` | Check | — | default `0` | — |
| `get_advances` | Button | `set_advances` | — | Show when not `allocate_advances_automatically` |
| `advances` | Table | `Sales Invoice Advance` | — | — |
| `column_break4` | Section Break | — | collapsible | Show when `grand_total`. Collapsible: stays expanded when `write_off_amount`, otherwise starts collapsed |
| `write_off_amount` | Currency | `currency` | omit on copy | Lock when `write_off_outstanding_amount_automatically` |
| `base_write_off_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | — |
| `write_off_outstanding_amount_automatically` | Check | — | default `0` | Show when `is_pos` |
| `write_off_account` | Link | `Account` | — | — |
| `write_off_cost_center` | Link | `Cost Center` | — | — |
| `loyalty_points` | Int | — | omit on copy | Show when `redeem_loyalty_points` |
| `loyalty_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | Show when `redeem_loyalty_points` |
| `redeem_loyalty_points` | Check | — | omit on copy, default `0` | — |
| `loyalty_program` | Link | `Loyalty Program` | read only, omit on copy, fetch `customer.loyalty_program` | — |
| `loyalty_redemption_account` | Link | `Account` | omit on copy | Show when `redeem_loyalty_points` |
| `loyalty_redemption_cost_center` | Link | `Cost Center` | omit on copy | Show when `redeem_loyalty_points` |
| `customer_address` | Link | `Address` | — | — |
| `address_display` | Text Editor | — | read only | — |
| `contact_person` | Link | `Contact` | — | — |
| `contact_display` | Small Text | — | read only | — |
| `contact_mobile` | Data | `Phone` | read only, hidden | — |
| `contact_email` | Data | `Email` | read only, hidden | — |
| `territory` | Link | `Territory` | — | — |
| `shipping_address_name` | Link | `Address` | — | — |
| `shipping_address` | Text Editor | — | read only | — |
| `company_address` | Link | `Address` | — | — |
| `company_address_display` | Text Editor | — | read only, hidden | — |
| `company_contact_person` | Link | `Contact` | — | — |
| `payment_schedule_section` | Section Break | — | — | Collapse expression (not `is_pos` and not `is_return`) has no effect: the section is not collapsible |
| `payment_terms_template` | Link | `Payment Terms Template` | omit on copy | Show when not `is_pos` and not `is_return` |
| `payment_schedule` | Table | `Payment Schedule` | omit on copy | Show when not `is_pos` and not `is_return` |
| `terms_section_break` | Section Break | — | — | Collapse expression (`terms`) has no effect: the section is not collapsible |
| `tc_name` | Link | `Terms and Conditions` | — | — |
| `terms` | Text Editor | — | — | — |
| `customer_po_details` | Section Break | — | — | Collapsible: stays expanded when `po_no`, otherwise starts collapsed |
| `po_no` | Data | — | post-submit flag, omit on copy | — |
| `po_date` | Date | — | post-submit flag | — |
| `letter_head` | Link | `Letter Head` | post-submit flag | — |
| `group_same_items` | Check | — | post-submit flag, default `0` | — |
| `language` | Data | — | read only | — |
| `select_print_heading` | Link | `Print Heading` | post-submit flag, omit on copy | — |
| `utm_source` | Link | `UTM Source` | — | — |
| `utm_medium` | Link | `UTM Medium` | — | — |
| `utm_campaign` | Link | `UTM Campaign` | — | — |
| `more_information` | Section Break | — | collapsible | Show when `customer` |
| `inter_company_invoice_reference` | Link | `Purchase Invoice` | read only | — |
| `customer_group` | Link | `Customer Group` | hidden | — |
| `is_discounted` | Check | — | read only, omit on copy, default `0` | — |
| `status` | Select | blank, `Draft`, `Return`, `Credit Note Issued`, `Consolidated`, `Submitted`, `Paid`, `Partly Paid`, `Unpaid`, `Partly Paid and Discounted`, `Unpaid and Discounted`, `Overdue and Discounted`, `Overdue`, `Cancelled` | read only, omit on copy, default `Draft` | — |
| `title` | Data | — | post-submit flag, omit on copy | — |
| `debit_to` | Link | `Account` | required | — |
| `party_account_currency` | Link | `Currency` | read only, hidden, omit on copy | — |
| `is_opening` | Select | `No`, `Yes` | default `No` | — |
| `remarks` | Small Text | — | omit on copy | — |
| `sales_team_section_break` | Section Break | — | — | Collapsible: stays expanded when `sales_partner`, otherwise starts collapsed |
| `sales_partner` | Link | `Sales Partner` | — | — |
| `amount_eligible_for_commission` | Currency | `Company:company:default_currency` | read only | — |
| `commission_rate` | Float | — | — | — |
| `total_commission` | Currency | `Company:company:default_currency` | — | — |
| `section_break2` | Section Break | — | — | Collapsible: stays expanded when `sales_team`, otherwise starts collapsed |
| `sales_team` | Table | `Sales Team` | post-submit flag | — |
| `from_date` | Date | — | post-submit flag, omit on copy | — |
| `to_date` | Date | — | post-submit flag, omit on copy | — |
| `auto_repeat` | Link | `Auto Repeat` | read only, post-submit flag, omit on copy | — |
| `update_auto_repeat_reference` | Button | — | post-submit flag | Show when `auto_repeat` |
| `against_income_account` | Small Text | — | hidden, omit on copy | — |

### POS Invoice Item

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `barcode` | Data | — | — | — |
| `has_item_scanned` | Check | — | read only, default `0` | Show when `barcode` |
| `item_code` | Link | `Item` | — | — |
| `item_name` | Data | — | required | — |
| `customer_item_code` | Data | — | read only, hidden | — |
| `description` | Text Editor | — | — | — |
| `item_group` | Link | `Item Group` | read only, hidden | — |
| `brand` | Data | — | hidden | — |
| `image` | Attach | — | hidden, fetch `item_code.image` | — |
| `image_view` | Image | `image` | — | — |
| `qty` | Float | — | — | — |
| `stock_uom` | Link | `UOM` | read only | — |
| `uom` | Link | `UOM` | required | — |
| `conversion_factor` | Float | — | required, precision 9 | — |
| `stock_qty` | Float | — | read only, omit on copy | — |
| `price_list_rate` | Currency | `currency` | read only | — |
| `base_price_list_rate` | Currency | `Company:company:default_currency` | read only | — |
| `margin_type` | Select | blank, `Percentage`, `Amount` | — | Show when `price_list_rate` |
| `margin_rate_or_amount` | Float | — | — | Show when `margin_type` and `price_list_rate` |
| `rate_with_margin` | Currency | `currency` | read only | Show when `margin_type` and `price_list_rate` and `margin_rate_or_amount` |
| `discount_percentage` | Percent | — | precision 2 | Show when `price_list_rate` |
| `discount_amount` | Currency | `currency` | — | Show when `price_list_rate` |
| `distributed_discount_amount` | Currency | `currency` | — | — |
| `mapped_additional_discount_amount` | Currency | `currency` | read only, precision 9, default `0` | — |
| `base_rate_with_margin` | Currency | `Company:company:default_currency` | read only | Show when `margin_type` and `price_list_rate` and `margin_rate_or_amount` |
| `rate` | Currency | `currency` | required | — |
| `amount` | Currency | `currency` | required, read only | — |
| `item_tax_template` | Link | `Item Tax Template` | — | — |
| `base_rate` | Currency | `Company:company:default_currency` | required, read only | — |
| `base_amount` | Currency | `Company:company:default_currency` | required, read only | — |
| `pricing_rules` | Small Text | — | read only, hidden | — |
| `is_free_item` | Check | — | read only, default `0` | — |
| `grant_commission` | Check | — | read only, default `0`, fetch `item_code.grant_commission` | — |
| `net_rate` | Currency | `currency` | read only | — |
| `net_amount` | Currency | `currency` | read only | — |
| `base_net_rate` | Currency | `Company:company:default_currency` | read only | — |
| `base_net_amount` | Currency | `Company:company:default_currency` | read only | — |
| `drop_ship` | Section Break | — | — | Collapsible: stays expanded when `delivered_by_supplier` equals 1, otherwise starts collapsed |
| `delivered_by_supplier` | Check | — | read only, default `0` | — |
| `income_account` | Link | `Account` | required | — |
| `is_fixed_asset` | Check | — | read only, hidden, omit on copy, default `0` | — |
| `asset` | Link | `Asset` | omit on copy | — |
| `finance_book` | Link | `Finance Book` | — | Show when `asset` |
| `expense_account` | Link | `Account` | — | — |
| `deferred_revenue_account` | Link | `Account` | — | Show when `enable_deferred_revenue` |
| `service_stop_date` | Date | — | post-submit flag, omit on copy | Show when `enable_deferred_revenue` |
| `enable_deferred_revenue` | Check | — | default `0` | — |
| `service_start_date` | Date | — | omit on copy | Show when `enable_deferred_revenue` |
| `service_end_date` | Date | — | omit on copy | Show when `enable_deferred_revenue` |
| `weight_per_unit` | Float | — | read only | — |
| `total_weight` | Float | — | read only | — |
| `weight_uom` | Link | `UOM` | read only | — |
| `warehouse_and_reference` | Section Break | — | collapsible | Collapsible: stays expanded when `serial_no` or `batch_no`, otherwise starts collapsed |
| `warehouse` | Link | `Warehouse` | — | — |
| `target_warehouse` | Link | `Warehouse` | hidden, omit on copy, ignore user permissions | — |
| `quality_inspection` | Link | `Quality Inspection` | — | Show when not `__islocal` |
| `serial_and_batch_bundle` | Link | `Serial and Batch Bundle` | omit on copy | Show when `use_serial_batch_fields` strictly equals 0 or `serial_and_batch_bundle` |
| `use_serial_batch_fields` | Check | — | default `0` | — |
| `incoming_rate` | Currency | `Company:company:default_currency` | nonnegative, omit on copy | Show when parent `is_return` and parent `update_stock` and not parent `return_against` |
| `allow_zero_valuation_rate` | Check | — | omit on copy, default `0` | — |
| `item_tax_rate` | Small Text | — | read only, hidden | — |
| `actual_batch_qty` | Float | — | read only, post-submit flag, omit on copy | — |
| `actual_qty` | Float | — | read only, post-submit flag | — |
| `section_break_tlhi` | Section Break | — | — | Show when `use_serial_batch_fields` strictly equals 1 |
| `serial_no` | Text | — | — | Show when `use_serial_batch_fields` strictly equals 1 |
| `batch_no` | Link | `Batch` | — | Show when `use_serial_batch_fields` strictly equals 1 |
| `sales_order` | Link | `Sales Order` | read only, omit on copy | — |
| `so_detail` | Data | — | read only, hidden, omit on copy | — |
| `pos_invoice_item` | Data | — | read only, omit on copy, ignore user permissions | — |
| `delivery_note` | Link | `Delivery Note` | read only, omit on copy | — |
| `dn_detail` | Data | — | read only, hidden, omit on copy | — |
| `delivered_qty` | Float | — | read only | — |
| `cost_center` | Link | `Cost Center` | required, default `:Company` | — |
| `project` | Link | `Project` | — | — |
| `page_break` | Check | — | post-submit flag, omit on copy, default `0` | — |

### POS Invoice Merge Log

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `company` | Link | `Company` | required, remember last | — |
| `posting_date` | Date | — | required | — |
| `posting_time` | Time | — | required, omit on copy | — |
| `merge_invoices_based_on` | Select | `Customer`, `Customer Group` | required | — |
| `pos_closing_entry` | Link | `POS Closing Entry` | — | — |
| `customer` | Link | `Customer` | required | — |
| `customer_group` | Link | `Customer Group` | — | Show when `merge_invoices_based_on` equals 'Customer Group'. Require when `merge_invoices_based_on` equals 'Customer Group' |
| `pos_invoices` | Table | `POS Invoice Reference` | required | — |
| `consolidated_invoice` | Link | `Sales Invoice` | read only, post-submit flag | — |
| `consolidated_credit_note` | Link | `Sales Invoice` | read only, post-submit flag | — |
| `amended_from` | Link | `POS Invoice Merge Log` | read only, omit on copy | — |

### POS Invoice Reference

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `pos_invoice` | Link | `POS Invoice` | required | — |
| `posting_date` | Date | — | required, fetch `pos_invoice.posting_date` | — |
| `customer` | Link | `Customer` | required, read only, fetch `pos_invoice.customer` | — |
| `grand_total` | Currency | — | required, fetch `pos_invoice.grand_total` | — |
| `is_return` | Check | — | read only, default `0`, fetch `pos_invoice.is_return` | — |
| `return_against` | Link | `POS Invoice` | read only, fetch `pos_invoice.return_against` | — |

### POS Item Group

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `item_group` | Link | `Item Group` | required | — |

### POS Opening Entry

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `period_start_date` | Datetime | — | required | — |
| `period_end_date` | Date | — | read only | — |
| `status` | Select | `Draft`, `Open`, `Closed`, `Cancelled` | read only, hidden, post-submit flag, default `Draft` | — |
| `posting_date` | Date | — | required, default `Today` | — |
| `set_posting_date` | Check | — | default `0` | — |
| `company` | Link | `Company` | required | — |
| `pos_profile` | Link | `POS Profile` | required | — |
| `pos_closing_entry` | Data | — | read only, post-submit flag | — |
| `user` | Link | `User` | required | — |
| `balance_details` | Table | `POS Opening Entry Detail` | required | — |
| `amended_from` | Link | `POS Opening Entry` | read only, omit on copy | — |

### POS Opening Entry Detail

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `mode_of_payment` | Link | `Mode of Payment` | required | — |
| `opening_amount` | Currency | `company:company_currency` | required, default `0` | — |

### POS Payment Method

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `default` | Check | — | default `0` | Show when parent `doctype` equals `POS Profile` |
| `allow_in_returns` | Check | — | default `0` | — |
| `mode_of_payment` | Link | `Mode of Payment` | required | — |

### POS Profile

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `company` | Link | `Company` | required, remember last | — |
| `customer` | Link | `Customer` | — | — |
| `country` | Read Only | — | fetch `company.country` | — |
| `disabled` | Check | — | default `0` | — |
| `warehouse` | Link | `Warehouse` | required | Show when `update_stock` |
| `company_address` | Link | `Address` | — | — |
| `payments` | Table | `POS Payment Method` | required | — |
| `set_grand_total_to_default_mop` | Check | — | default `1` | — |
| `currency` | Link | `Currency` | required | — |
| `selling_price_list` | Link | `Price List` | — | — |
| `write_off_account` | Link | `Account` | required | — |
| `write_off_cost_center` | Link | `Cost Center` | required | — |
| `write_off_limit` | Currency | — | required, default `1` | — |
| `income_account` | Link | `Account` | — | — |
| `expense_account` | Link | `Account` | — | — |
| `taxes_and_charges` | Link | `Sales Taxes and Charges Template` | — | — |
| `tax_category` | Link | `Tax Category` | — | — |
| `account_for_change_amount` | Link | `Account` | — | — |
| `disable_rounded_total` | Check | — | default `0` | — |
| `apply_discount_on` | Select | `Grand Total`, `Net Total` | default `Grand Total` | — |
| `allow_partial_payment` | Check | — | default `0` | — |
| `cost_center` | Link | `Cost Center` | — | — |
| `project` | Link | `Project` | — | — |
| `action_on_new_invoice` | Select | `Always Ask`, `Save Changes and Load New Invoice`, `Discard Changes and Load New Invoice` | default `Always Ask` | — |
| `validate_stock_on_save` | Check | — | default `0` | — |
| `update_stock` | Check | — | read only, hidden, default `1` | — |
| `ignore_pricing_rule` | Check | — | default `0` | — |
| `print_receipt_on_order_complete` | Check | — | default `0` | — |
| `hide_images` | Check | — | default `0` | — |
| `hide_unavailable_items` | Check | — | default `0` | — |
| `auto_add_item_to_cart` | Check | — | default `0` | — |
| `allow_rate_change` | Check | — | default `0` | — |
| `allow_discount_change` | Check | — | default `0` | — |
| `applicable_for_users` | Table | `POS Profile User` | — | — |
| `item_groups` | Table | `POS Item Group` | — | — |
| `customer_groups` | Table | `POS Customer Group` | — | — |
| `print_format` | Link | `Print Format` | — | — |
| `letter_head` | Link | `Letter Head` | post-submit flag | — |
| `tc_name` | Link | `Terms and Conditions` | — | — |
| `select_print_heading` | Link | `Print Heading` | post-submit flag | — |
| `utm_source` | Link | `UTM Source` | — | — |
| `utm_campaign` | Link | `UTM Campaign` | — | — |
| `utm_medium` | Link | `UTM Campaign` | — | — |

### POS Profile User

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `default` | Check | — | default `0` | — |
| `user` | Link | `User` | — | — |

### POS Search Fields

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `field` | Select | — | required | — |
| `fieldname` | Data | — | read only | — |

### POS Settings

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `invoice_type` | Select | `Sales Invoice`, `POS Invoice` | default `Sales Invoice` | — |
| `post_change_gl_entries` | Check | `1` | default `0` | — |
| `invoice_fields` | Table | `POS Field` | — | — |
| `pos_search_fields` | Table | `POS Search Fields` | — | — |

### Sales Invoice

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `company` | Link | `Company` | required, remember last | — |
| `company_tax_id` | Data | — | read only, fetch `company.tax_id` | — |
| `naming_series` | Select | `ACC-SINV-.YYYY.-`, `ACC-SINV-RET-.YYYY.-` | required, omit on copy, set once | — |
| `customer` | Link | `Customer` | required | — |
| `customer_name` | Small Text | — | read only, fetch `customer.customer_name` | Show when `customer` |
| `tax_id` | Data | — | read only, fetch `customer.tax_id` | — |
| `posting_date` | Date | — | required, omit on copy, default `Today` | — |
| `posting_time` | Time | — | omit on copy, default `Now` | — |
| `set_posting_time` | Check | — | default `0` | Show when `docstatus` equals 0 |
| `due_date` | Date | — | omit on copy | — |
| `is_pos` | Check | — | default `0` | — |
| `pos_profile` | Link | `POS Profile` | — | Show when `is_pos` |
| `is_consolidated` | Check | — | read only, default `0` | Show when `is_pos` and `is_consolidated` |
| `is_return` | Check | — | omit on copy, default `0` | Show when not `is_debit_note` |
| `return_against` | Link | `Sales Invoice` | omit on copy | Show when `return_against` or `is_debit_note`. Lock when `is_return` |
| `update_outstanding_for_self` | Check | — | omit on copy, default `1` | Show when `is_return` and `return_against` |
| `update_billed_amount_in_sales_order` | Check | — | default `0` | Show when `is_return` |
| `update_billed_amount_in_delivery_note` | Check | — | default `1` | Show when `is_return` |
| `is_debit_note` | Check | — | default `0` | Show when not `is_return` |
| `apply_tds` | Check | — | default `0` | — |
| `amended_from` | Link | `Sales Invoice` | read only, omit on copy, ignore user permissions | — |
| `is_created_using_pos` | Check | — | hidden, default `0` | — |
| `pos_closing_entry` | Link | `POS Closing Entry` | hidden | Visibility dependency passes when `is_created_using_pos` |
| `has_subcontracted` | Check | — | read only, hidden, default `0` | — |
| `cost_center` | Link | `Cost Center` | post-submit flag | — |
| `project` | Link | `Project` | post-submit flag | — |
| `currency_and_price_list` | Section Break | — | collapsible | Show when `customer`. Collapsible: stays expanded when currency is set and differs from the company currency, otherwise starts collapsed |
| `currency` | Link | `Currency` | required | Lock when `inter_company_invoice_reference` |
| `conversion_rate` | Float | — | required, precision 9 | — |
| `selling_price_list` | Link | `Price List` | required | — |
| `price_list_currency` | Link | `Currency` | required, read only | — |
| `plc_conversion_rate` | Float | — | required, precision 9 | — |
| `ignore_pricing_rule` | Check | — | default `0` | — |
| `scan_barcode` | Data | `Barcode` | — | — |
| `last_scanned_warehouse` | Data | — | virtual | Show when `last_scanned_warehouse` |
| `update_stock` | Check | — | default `0` | Show when no item has `dn_detail` |
| `set_warehouse` | Link | `Warehouse` | — | Show when `update_stock` |
| `set_target_warehouse` | Link | `Warehouse` | ignore user permissions | Show when `is_internal_customer` and `update_stock` |
| `items` | Table | `Sales Invoice Item` | required | — |
| `total_qty` | Float | — | read only | — |
| `total_net_weight` | Float | — | read only | Show when `total_net_weight` |
| `base_total` | Currency | `Company:company:default_currency` | read only | — |
| `base_net_total` | Currency | `Company:company:default_currency` | required, read only | — |
| `total` | Currency | `currency` | read only | — |
| `net_total` | Currency | `currency` | read only | — |
| `tax_category` | Link | `Tax Category` | — | — |
| `taxes_and_charges` | Link | `Sales Taxes and Charges Template` | — | — |
| `shipping_rule` | Link | `Shipping Rule` | — | — |
| `incoterm` | Link | `Incoterm` | — | — |
| `named_place` | Data | — | — | Show when `incoterm` |
| `taxes` | Table | `Sales Taxes and Charges` | — | — |
| `base_total_taxes_and_charges` | Currency | `Company:company:default_currency` | read only | — |
| `total_taxes_and_charges` | Currency | `currency` | read only | — |
| `use_company_roundoff_cost_center` | Check | — | default `0` | — |
| `grand_total` | Currency | `currency` | required, read only | — |
| `in_words` | Small Text | — | read only | — |
| `disable_rounded_total` | Check | — | default `0` | Show when `grand_total` |
| `rounding_adjustment` | Currency | `currency` | read only, omit on copy | Show when not `disable_rounded_total` |
| `rounded_total` | Currency | `currency` | read only | Show when not `disable_rounded_total` |
| `base_grand_total` | Currency | `Company:company:default_currency` | required, read only | — |
| `base_in_words` | Small Text | — | read only | — |
| `base_rounding_adjustment` | Currency | `Company:company:default_currency` | read only, omit on copy | Show when not `disable_rounded_total` |
| `base_rounded_total` | Currency | `Company:company:default_currency` | read only | Show when not `disable_rounded_total` |
| `total_advance` | Currency | `party_account_currency` | read only | — |
| `outstanding_amount` | Currency | `party_account_currency` | read only, omit on copy | — |
| `section_tax_withholding_entry` | Section Break | — | — | Show when `apply_tds`. Collapsible: stays expanded when `apply_tds` and `docstatus` equals 0, otherwise starts collapsed |
| `tax_withholding_group` | Link | `Tax Withholding Group` | — | — |
| `ignore_tax_withholding_threshold` | Check | — | default `0` | — |
| `override_tax_withholding_entries` | Check | — | default `0` | — |
| `tax_withholding_entries` | Table | `Tax Withholding Entry` | — | Lock when not `override_tax_withholding_entries` |
| `apply_discount_on` | Select | blank, `Grand Total`, `Net Total` | default `Grand Total` | — |
| `base_discount_amount` | Currency | `Company:company:default_currency` | read only | — |
| `coupon_code` | Link | `Coupon Code` | — | — |
| `additional_discount_percentage` | Float | — | — | — |
| `discount_amount` | Currency | `currency` | — | — |
| `is_cash_or_non_trade_discount` | Check | — | default `0` | Show when `apply_discount_on` equals "Grand Total" |
| `additional_discount_account` | Link | `Account` | post-submit flag | — |
| `other_charges_calculation` | Text Editor | — | read only, omit on copy | — |
| `item_wise_tax_details` | Table | `Item Wise Tax Detail` | hidden, omit on copy | — |
| `pricing_rules` | Table | `Pricing Rule Detail` | read only | — |
| `packing_list` | Section Break | — | — | Show when `packed_items` |
| `packed_items` | Table | `Packed Item` | — | Show when `packed_items` |
| `product_bundle_help` | HTML | — | — | — |
| `time_sheet_list` | Section Break | — | — | Collapsible: stays expanded when `total_billing_amount` exceeds 0 or `total_billing_hours` exceeds 0, otherwise starts collapsed |
| `timesheets` | Table | `Sales Invoice Timesheet` | — | — |
| `section_break_104` | Section Break | — | — | Show when `total_billing_amount` exceeds 0 or `total_billing_hours` exceeds 0 |
| `total_billing_hours` | Float | — | read only | — |
| `total_billing_amount` | Currency | `currency` | read only, default `0` | — |
| `payments_section` | Section Break | — | collapsible | Show when `is_pos` strictly equals 1. Collapsible: stays expanded when not `is_pos`, otherwise starts collapsed |
| `cash_bank_account` | Link | `Account` | hidden, post-submit flag | Visibility dependency passes when `is_pos` |
| `payments` | Table | `Sales Invoice Payment` | — | Show when `is_pos` strictly equals 1 |
| `base_paid_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | Show when `is_pos` or `redeem_loyalty_points` |
| `paid_amount` | Currency | `currency` | read only, omit on copy | Show when `is_pos` or `redeem_loyalty_points` |
| `section_break_88` | Section Break | — | — | Show when `is_pos` |
| `base_change_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | Show when `is_pos` |
| `change_amount` | Currency | `currency` | omit on copy | Show when `is_pos` |
| `account_for_change_amount` | Link | `Account` | post-submit flag | Show when `is_pos` |
| `advances_section` | Section Break | — | — | Collapse expression (`advances`) has no effect: the section is not collapsible |
| `allocate_advances_automatically` | Check | — | default `0` | — |
| `only_include_allocated_payments` | Check | — | default `0` | Show when `allocate_advances_automatically` |
| `get_advances` | Button | `set_advances` | — | Show when not `allocate_advances_automatically` |
| `advances` | Table | `Sales Invoice Advance` | — | — |
| `write_off_section` | Section Break | — | collapsible | Show when `is_pos`. Collapsible: stays expanded when `write_off_amount`, otherwise starts collapsed |
| `write_off_amount` | Currency | `currency` | omit on copy | Lock when `write_off_outstanding_amount_automatically` |
| `base_write_off_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | — |
| `write_off_outstanding_amount_automatically` | Check | — | default `0` | Show when `is_pos` |
| `write_off_account` | Link | `Account` | post-submit flag | — |
| `write_off_cost_center` | Link | `Cost Center` | — | — |
| `redeem_loyalty_points` | Check | — | omit on copy, default `0` | — |
| `loyalty_points` | Int | — | omit on copy | Show when `redeem_loyalty_points` |
| `loyalty_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | Show when `redeem_loyalty_points` |
| `loyalty_program` | Link | `Loyalty Program` | omit on copy, fetch `customer.loyalty_program` | — |
| `dont_create_loyalty_points` | Check | — | omit on copy, default `0` | Show when `loyalty_program` |
| `loyalty_redemption_account` | Link | `Account` | post-submit flag, omit on copy | Show when `redeem_loyalty_points` |
| `loyalty_redemption_cost_center` | Link | `Cost Center` | omit on copy | Show when `redeem_loyalty_points` |
| `customer_address` | Link | `Address` | — | — |
| `address_display` | Text Editor | — | read only | — |
| `contact_person` | Link | `Contact` | — | — |
| `contact_display` | Small Text | — | read only | — |
| `contact_mobile` | Small Text | `Phone` | read only, hidden | — |
| `contact_email` | Data | `Email` | read only, hidden | — |
| `territory` | Link | `Territory` | — | — |
| `shipping_address_name` | Link | `Address` | — | — |
| `shipping_address` | Text Editor | — | read only | — |
| `dispatch_address_name` | Link | `Address` | post-submit flag | — |
| `dispatch_address` | Text Editor | — | read only, post-submit flag | — |
| `company_address` | Link | `Address` | — | — |
| `company_address_display` | Text Editor | — | read only | — |
| `company_contact_person` | Link | `Contact` | — | — |
| `ignore_default_payment_terms_template` | Check | — | read only, hidden, default `0` | — |
| `payment_terms_template` | Link | `Payment Terms Template` | omit on copy | Show when not `is_pos` and not `is_return` |
| `payment_schedule` | Table | `Payment Schedule` | omit on copy | Show when not `is_pos` and not `is_return` |
| `tc_name` | Link | `Terms and Conditions` | — | — |
| `terms` | Text Editor | — | — | — |
| `customer_po_details` | Section Break | — | — | Collapsible: stays expanded when `po_no`, otherwise starts collapsed |
| `po_no` | Data | — | post-submit flag, omit on copy | — |
| `po_date` | Date | — | post-submit flag | — |
| `debit_to` | Link | `Account` | required | — |
| `party_account_currency` | Link | `Currency` | read only, hidden, omit on copy | — |
| `is_opening` | Select | `No`, `Yes` | hidden, default `No` | — |
| `unrealized_profit_loss_account` | Link | `Account` | post-submit flag, ignore user permissions | Show when `is_internal_customer` |
| `against_income_account` | Small Text | — | hidden, omit on copy | — |
| `commission_section` | Section Break | — | — | Collapsible: stays expanded when `sales_partner`, otherwise starts collapsed |
| `sales_partner` | Link | `Sales Partner` | — | — |
| `amount_eligible_for_commission` | Currency | `Company:company:default_currency` | read only | — |
| `commission_rate` | Float | — | — | — |
| `total_commission` | Currency | `Company:company:default_currency` | — | — |
| `sales_team_section` | Section Break | — | — | Collapsible: stays expanded when `sales_team`, otherwise starts collapsed |
| `sales_team` | Table | `Sales Team` | post-submit flag | — |
| `letter_head` | Link | `Letter Head` | post-submit flag | — |
| `group_same_items` | Check | — | post-submit flag, default `0` | — |
| `select_print_heading` | Link | `Print Heading` | post-submit flag, omit on copy | — |
| `language` | Link | `Language` | read only, fetch `customer.language` if empty | — |
| `subscription` | Link | `Subscription` | — | — |
| `from_date` | Date | — | post-submit flag, omit on copy | — |
| `to_date` | Date | — | post-submit flag, omit on copy | — |
| `auto_repeat` | Link | `Auto Repeat` | read only, post-submit flag, omit on copy | — |
| `update_auto_repeat_reference` | Button | — | post-submit flag | Show when `auto_repeat` |
| `utm_source` | Link | `UTM Source` | — | — |
| `utm_medium` | Link | `UTM Medium` | — | — |
| `utm_campaign` | Link | `UTM Campaign` | — | — |
| `utm_content` | Data | — | — | — |
| `more_information` | Section Break | — | collapsible | Show when `customer` |
| `status` | Select | blank, `Draft`, `Return`, `Credit Note Issued`, `Submitted`, `Paid`, `Partly Paid`, `Unpaid`, `Unpaid and Discounted`, `Partly Paid and Discounted`, `Overdue and Discounted`, `Overdue`, `Cancelled`, `Internal Transfer` | read only, omit on copy, default `Draft` | — |
| `remarks` | Small Text | — | omit on copy | — |
| `customer_group` | Link | `Customer Group` | hidden | — |
| `title` | Data | — | post-submit flag, omit on copy | — |
| `is_internal_customer` | Check | — | read only, default `0`, fetch `customer.is_internal_customer` | — |
| `represents_company` | Link | `Company` | read only, ignore user permissions, fetch `customer.represents_company` | Show when `is_internal_customer` |
| `inter_company_invoice_reference` | Link | `Purchase Invoice` | read only, omit on copy | — |
| `is_discounted` | Check | — | read only, omit on copy, default `0` | — |

### Sales Invoice Advance

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `reference_type` | Link | `DocType` | read only, omit on copy | — |
| `reference_name` | Dynamic Link | `reference_type` | read only, omit on copy | — |
| `remarks` | Text | — | read only, omit on copy | — |
| `reference_row` | Data | — | read only, hidden, omit on copy | — |
| `advance_amount` | Currency | `party_account_currency` | read only, omit on copy | — |
| `allocated_amount` | Currency | `party_account_currency` | omit on copy | — |
| `exchange_gain_loss` | Currency | `Company:company:default_currency` | read only | Show when `exchange_gain_loss` |
| `ref_exchange_rate` | Float | — | read only, nonnegative | Show when `exchange_gain_loss` |
| `difference_posting_date` | Date | — | — | — |

### Sales Invoice Item

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `barcode` | Data | — | — | — |
| `has_item_scanned` | Check | — | read only, default `0` | Show when `barcode` |
| `item_code` | Link | `Item` | — | — |
| `item_name` | Data | — | required | — |
| `customer_item_code` | Data | — | read only, hidden | — |
| `description` | Text Editor | — | — | — |
| `item_group` | Link | `Item Group` | read only, hidden | — |
| `brand` | Data | — | hidden | — |
| `image` | Attach | — | hidden, fetch `item_code.image` | — |
| `image_view` | Image | `image` | — | — |
| `qty` | Float | — | — | — |
| `stock_uom` | Link | `UOM` | read only | Show when `uom` differs from `stock_uom` |
| `uom` | Link | `UOM` | required | — |
| `conversion_factor` | Float | — | required, precision 9 | Show when `uom` differs from `stock_uom` |
| `stock_qty` | Float | — | read only, omit on copy | Show when `uom` differs from `stock_uom` |
| `price_list_rate` | Currency | `currency` | read only | — |
| `base_price_list_rate` | Currency | `Company:company:default_currency` | read only | — |
| `discount_and_margin` | Section Break | — | — | Collapsible: stays expanded when `margin_type` or `discount_amount` or `distributed_discount_amount`, otherwise starts collapsed |
| `margin_type` | Select | blank, `Percentage`, `Amount` | — | Show when `price_list_rate` |
| `margin_rate_or_amount` | Float | — | — | Show when `margin_type` and `price_list_rate` |
| `rate_with_margin` | Currency | `currency` | read only | Show when `margin_type` and `price_list_rate` and `margin_rate_or_amount` |
| `discount_percentage` | Percent | — | — | Show when `price_list_rate` |
| `discount_amount` | Currency | `currency` | — | Show when `price_list_rate` |
| `distributed_discount_amount` | Currency | `currency` | read only | — |
| `mapped_additional_discount_amount` | Currency | `currency` | read only, precision 9, default `0` | — |
| `base_rate_with_margin` | Currency | `Company:company:default_currency` | read only | Show when `margin_type` and `price_list_rate` and `margin_rate_or_amount` |
| `rate` | Currency | `currency` | required | — |
| `amount` | Currency | `currency` | required, read only | — |
| `item_tax_template` | Link | `Item Tax Template` | — | — |
| `tax_withholding_category` | Link | `Tax Withholding Category` | — | — |
| `base_rate` | Currency | `Company:company:default_currency` | required, read only | — |
| `base_amount` | Currency | `Company:company:default_currency` | required, read only | — |
| `pricing_rules` | Small Text | — | read only, hidden | — |
| `stock_uom_rate` | Currency | `currency` | read only, omit on copy | Show when `uom` differs from `stock_uom` |
| `is_free_item` | Check | — | read only, default `0` | — |
| `apply_tds` | Check | — | read only, default `1` | — |
| `grant_commission` | Check | — | read only, default `0`, fetch `item_code.grant_commission` | — |
| `allow_zero_valuation_rate` | Check | — | omit on copy, default `0` | Show when parent `update_stock` |
| `net_rate` | Currency | `currency` | read only | — |
| `net_amount` | Currency | `currency` | read only | — |
| `base_net_rate` | Currency | `Company:company:default_currency` | read only | — |
| `base_net_amount` | Currency | `Company:company:default_currency` | read only | — |
| `drop_ship` | Section Break | — | — | Collapsible: stays expanded when `delivered_by_supplier` equals 1, otherwise starts collapsed |
| `delivered_by_supplier` | Check | — | read only, default `0` | — |
| `income_account` | Link | `Account` | required, post-submit flag | — |
| `is_fixed_asset` | Check | — | read only, hidden, omit on copy, default `0` | — |
| `asset` | Link | `Asset` | — | — |
| `finance_book` | Link | `Finance Book` | — | Show when `asset` |
| `asset_gross_value` | Currency | `Company:company:default_currency` | read only, hidden, omit on copy | — |
| `asset_value_after_depreciation` | Currency | `Company:company:default_currency` | read only, hidden, omit on copy | — |
| `expense_account` | Link | `Account` | post-submit flag | — |
| `discount_account` | Link | `Account` | post-submit flag | — |
| `deferred_revenue` | Section Break | — | — | Collapsible: stays expanded when `enable_deferred_revenue`, otherwise starts collapsed |
| `deferred_revenue_account` | Link | `Account` | — | Show when `enable_deferred_revenue` |
| `service_stop_date` | Date | — | post-submit flag, omit on copy | Show when `enable_deferred_revenue` |
| `enable_deferred_revenue` | Check | — | default `0` | — |
| `service_start_date` | Date | — | omit on copy | Show when `enable_deferred_revenue` |
| `service_end_date` | Date | — | omit on copy | Show when `enable_deferred_revenue` |
| `weight_per_unit` | Float | — | read only | — |
| `total_weight` | Float | — | read only | — |
| `weight_uom` | Link | `UOM` | read only | — |
| `warehouse_and_reference` | Section Break | — | collapsible | Show when parent `update_stock`. Collapsible: stays expanded when `serial_no` or `batch_no`, otherwise starts collapsed |
| `warehouse` | Link | `Warehouse` | — | — |
| `target_warehouse` | Link | `Warehouse` | hidden, omit on copy, ignore user permissions | Visibility dependency passes when parent `is_internal_customer` |
| `quality_inspection` | Link | `Quality Inspection` | omit on copy | Show when not `__islocal` |
| `pick_serial_and_batch` | Button | — | — | Show when `use_serial_batch_fields` strictly equals 0 and `docstatus` strictly equals 0 |
| `serial_and_batch_bundle` | Link | `Serial and Batch Bundle` | omit on copy | Show when `use_serial_batch_fields` strictly equals 0 or `docstatus` strictly equals 1 |
| `use_serial_batch_fields` | Check | — | default `0` | — |
| `incoming_rate` | Currency | `Company:company:default_currency` | nonnegative, omit on copy | Show when parent `is_return` and parent `update_stock` and not parent `return_against` |
| `item_tax_rate` | Small Text | — | read only, hidden | — |
| `actual_batch_qty` | Float | — | read only, post-submit flag, omit on copy | — |
| `section_break_eoec` | Section Break | — | — | Show when `use_serial_batch_fields` strictly equals 1 and parent `update_stock` strictly equals 1 |
| `serial_no` | Text | — | omit on copy | — |
| `batch_no` | Link | `Batch` | — | — |
| `actual_qty` | Float | — | read only, post-submit flag, omit on copy | — |
| `company_total_stock` | Float | — | read only, post-submit flag, omit on copy | — |
| `sales_order` | Link | `Sales Order` | read only, omit on copy | — |
| `so_detail` | Data | — | read only, hidden, omit on copy | — |
| `sales_invoice_item` | Data | — | read only, omit on copy, ignore user permissions | Show when parent `update_stock` equals 1 |
| `pick_list_item` | Data | — | read only, hidden, omit on copy | — |
| `delivery_note` | Link | `Delivery Note` | read only, omit on copy | — |
| `dn_detail` | Data | — | read only, hidden, omit on copy | — |
| `delivered_qty` | Float | — | read only | — |
| `pos_invoice` | Link | `POS Invoice` | omit on copy | — |
| `pos_invoice_item` | Data | — | read only, omit on copy, ignore user permissions | — |
| `scio_detail` | Data | — | read only, hidden | — |
| `against_pick_list` | Link | `Pick List` | read only, hidden, omit on copy | — |
| `internal_transfer_section` | Section Break | — | — | Show when parent `is_internal_customer` equals 1 |
| `purchase_order` | Link | `Purchase Order` | read only | — |
| `purchase_order_item` | Data | — | read only | — |
| `cost_center` | Link | `Cost Center` | required, post-submit flag, default `:Company` | — |
| `project` | Link | `Project` | post-submit flag | — |
| `page_break` | Check | — | post-submit flag, omit on copy, default `0` | — |

### Sales Invoice Payment

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `default` | Check | — | read only, hidden, default `0` | — |
| `mode_of_payment` | Link | `Mode of Payment` | required | — |
| `amount` | Currency | `currency` | required, default `0` | Show when the parent is a POS Invoice or Sales Invoice |
| `reference_no` | Data | — | — | — |
| `account` | Link | `Account` | read only | — |
| `type` | Read Only | — | fetch `mode_of_payment.type` | — |
| `base_amount` | Currency | `Company:company:default_currency` | read only, omit on copy | — |
| `clearance_date` | Date | — | read only, omit on copy | — |

### Sales Invoice Reference

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `sales_invoice` | Link | `Sales Invoice` | required | — |
| `posting_date` | Date | — | required | — |
| `customer` | Link | `Customer` | required, read only, fetch `sales_invoice.customer` | — |
| `grand_total` | Currency | — | required, fetch `sales_invoice.grand_total` | — |
| `is_return` | Check | — | read only, default `0`, fetch `sales_invoice.is_return` | — |
| `return_against` | Link | `Sales Invoice` | read only, fetch `sales_invoice.return_against` | — |

### Sales Invoice Timesheet

| Field | Type | Target or choices | Constraints and initial value | Form conditions |
|---|---|---|---|---|
| `activity_type` | Link | `Activity Type` | read only | — |
| `description` | Small Text | — | read only | — |
| `from_time` | Datetime | — | — | — |
| `to_time` | Datetime | — | — | — |
| `billing_hours` | Float | — | read only | — |
| `billing_amount` | Currency | `currency` | read only | — |
| `time_sheet` | Link | `Timesheet` | read only | — |
| `timesheet_detail` | Data | — | read only, hidden, post-submit flag | — |
| `project_name` | Data | — | read only | — |

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-sinv-1/) | E-ACC-SINV-001 to E-ACC-SINV-120 |
| [Part 2](/kb/rules/e-acc-sinv-2/) | E-ACC-SINV-121 to E-ACC-SINV-254 |
| [Part 3](/kb/rules/e-acc-sinv-3/) | E-ACC-SINV-255 to E-ACC-SINV-382 |
| [Part 4](/kb/rules/e-acc-sinv-4/) | E-ACC-SINV-383 to E-ACC-SINV-503 |
| [Part 5](/kb/rules/e-acc-sinv-5/) | E-ACC-SINV-504 to E-ACC-SINV-624 |
| [Part 6](/kb/rules/e-acc-sinv-6/) | E-ACC-SINV-625 to E-ACC-SINV-747 |
| [Part 7](/kb/rules/e-acc-sinv-7/) | E-ACC-SINV-748 to E-ACC-SINV-867 |
| [Part 8](/kb/rules/e-acc-sinv-8/) | E-ACC-SINV-868 to E-ACC-SINV-933 |
