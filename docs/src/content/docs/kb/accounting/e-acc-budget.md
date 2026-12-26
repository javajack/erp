---
title: "Budgets, subscriptions, dunning, statements and report templates"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 2
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (7,537 lines of logic in 52 files). **382 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **28 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package holds six loosely coupled features that sit beside the accounting core:

- **Budgets** limit spending per account and cost center or project, and can warn about or block purchasing documents and ledger postings.
- **Dunning** builds collection notices for overdue sales invoices, with interest and fees.
- **Subscriptions** generate recurring sales or purchase invoices.
- **Statements of accounts** produce and email customer statements.
- **Financial report templates** let users define the lines of financial statements.
- **Bisect Accounting Statements** is a diagnostic tool that narrows down the date at which two statements stop agreeing.

The package posts almost nothing to the ledger itself. It gates, prepares or reads postings made elsewhere. The one posting path it describes is the receipt that collects dunning charges [[E-ACC-BUDGET-190](/kb/rules/e-acc-budget-2/#e-acc-budget-190), [E-ACC-BUDGET-191](/kb/rules/e-acc-budget-2/#e-acc-budget-191)].

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Budget | A spending limit for one account against one dimension over fiscal years | company, account, budget_against, amount, fiscal years, distribution frequency, control switches and actions | Budget Distribution rows | submittable, amendable, revisable | [[E-ACC-BUDGET-007](/kb/rules/e-acc-budget-1/#e-acc-budget-007) to [E-ACC-BUDGET-012](/kb/rules/e-acc-budget-1/#e-acc-budget-012), [E-ACC-BUDGET-310](/kb/rules/e-acc-budget-3/#e-acc-budget-310)] |
| Budget Account | Legacy child row of account and amount | account, budget_amount | child table | none | [[E-ACC-BUDGET-013](/kb/rules/e-acc-budget-1/#e-acc-budget-013), [E-ACC-BUDGET-014](/kb/rules/e-acc-budget-1/#e-acc-budget-014)] |
| Budget Distribution | One dated share of a budget | start_date, end_date, amount, percent | child of Budget | none | [[E-ACC-BUDGET-015](/kb/rules/e-acc-budget-1/#e-acc-budget-015), [E-ACC-BUDGET-016](/kb/rules/e-acc-budget-1/#e-acc-budget-016)] |
| Monthly Distribution | Named percentages per month | distribution_id, fiscal_year | percentage rows; used by sales targets | none | [[E-ACC-BUDGET-035](/kb/rules/e-acc-budget-1/#e-acc-budget-035), [E-ACC-BUDGET-036](/kb/rules/e-acc-budget-1/#e-acc-budget-036)] |
| Monthly Distribution Percentage | One month and its share | month, percentage_allocation | child | none | [[E-ACC-BUDGET-037](/kb/rules/e-acc-budget-1/#e-acc-budget-037), [E-ACC-BUDGET-038](/kb/rules/e-acc-budget-1/#e-acc-budget-038)] |
| Dunning | A collection notice to a customer | posting_date, dunning_type, overdue rows, interest, fee, totals, status | Sales Invoices and payment schedules; Payment Entry deductions | submittable; status Draft, Unresolved, Resolved, Cancelled | [[E-ACC-BUDGET-017](/kb/rules/e-acc-budget-1/#e-acc-budget-017) to [E-ACC-BUDGET-023](/kb/rules/e-acc-budget-1/#e-acc-budget-023)] |
| Dunning Type | Collection policy per company | fee, rate, income account, cost center, default flag, letters | listed on Dunning | none | [[E-ACC-BUDGET-026](/kb/rules/e-acc-budget-1/#e-acc-budget-026) to [E-ACC-BUDGET-028](/kb/rules/e-acc-budget-1/#e-acc-budget-028), [E-ACC-BUDGET-311](/kb/rules/e-acc-budget-3/#e-acc-budget-311)] |
| Dunning Letter Text | Body and closing text per language | language, default flag | child of Dunning Type | none | [[E-ACC-BUDGET-024](/kb/rules/e-acc-budget-1/#e-acc-budget-024), [E-ACC-BUDGET-025](/kb/rules/e-acc-budget-1/#e-acc-budget-025)] |
| Subscription | Recurring billing agreement with a customer or supplier | plans, period dates, trial, timing mode, status, discounts, taxes | Subscription Invoice and generated invoices | not submittable | [[E-ACC-BUDGET-052](/kb/rules/e-acc-budget-1/#e-acc-budget-052) to [E-ACC-BUDGET-057](/kb/rules/e-acc-budget-1/#e-acc-budget-057)] |
| Subscription Plan | Price and billing cycle of one item | item, currency, price determination, interval and count | used by detail rows | none | [[E-ACC-BUDGET-060](/kb/rules/e-acc-budget-1/#e-acc-budget-060) to [E-ACC-BUDGET-062](/kb/rules/e-acc-budget-1/#e-acc-budget-062)] |
| Subscription Plan Detail | Plan and quantity on a subscription | plan, qty | child | none | [[E-ACC-BUDGET-063](/kb/rules/e-acc-budget-1/#e-acc-budget-063), [E-ACC-BUDGET-064](/kb/rules/e-acc-budget-1/#e-acc-budget-064)] |
| Subscription Invoice | Child table holding an invoice link | document_type, invoice | child | none | [[E-ACC-BUDGET-058](/kb/rules/e-acc-budget-1/#e-acc-budget-058), [E-ACC-BUDGET-059](/kb/rules/e-acc-budget-1/#e-acc-budget-059)] |
| Subscription Settings | Global billing behaviour | grace_period, cancel_after_grace, prorate | singleton | none | [[E-ACC-BUDGET-065](/kb/rules/e-acc-budget-1/#e-acc-budget-065), [E-ACC-BUDGET-066](/kb/rules/e-acc-budget-1/#e-acc-budget-066)] |
| Process Statement Of Accounts | A saved statement configuration | report, company, customers, dates, filters, mail schedule | customer and CC rows | not submittable | [[E-ACC-BUDGET-039](/kb/rules/e-acc-budget-1/#e-acc-budget-039) to [E-ACC-BUDGET-047](/kb/rules/e-acc-budget-1/#e-acc-budget-047)] |
| Process Statement Of Accounts Customer | One recipient customer | customer, primary and billing email | child | none | [[E-ACC-BUDGET-050](/kb/rules/e-acc-budget-1/#e-acc-budget-050), [E-ACC-BUDGET-051](/kb/rules/e-acc-budget-1/#e-acc-budget-051)] |
| Process Statement Of Accounts CC | One copied user | cc | child | none | [[E-ACC-BUDGET-048](/kb/rules/e-acc-budget-1/#e-acc-budget-048), [E-ACC-BUDGET-049](/kb/rules/e-acc-budget-1/#e-acc-budget-049)] |
| Financial Report Template | A user-defined statement layout | template_name, report_type, rows, module, disabled | Financial Report Row | not submittable; exported as files when tied to a module | [[E-ACC-BUDGET-033](/kb/rules/e-acc-budget-1/#e-acc-budget-033), [E-ACC-BUDGET-034](/kb/rules/e-acc-budget-1/#e-acc-budget-034)] |
| Financial Report Row | One line of a template | reference_code, data_source, balance_type, formula, presentation flags | child; refers to Account Category by name | none | [[E-ACC-BUDGET-029](/kb/rules/e-acc-budget-1/#e-acc-budget-029) to [E-ACC-BUDGET-032](/kb/rules/e-acc-budget-1/#e-acc-budget-032)] |
| Bisect Accounting Statements | The single investigation record | company, date range, algorithm, current node, summaries | Bisect Nodes | singleton | [[E-ACC-BUDGET-001](/kb/rules/e-acc-budget-1/#e-acc-budget-001) to [E-ACC-BUDGET-003](/kb/rules/e-acc-budget-1/#e-acc-budget-003)] |
| Bisect Nodes | One interval of the search tree | parent, children, period, summaries, generated | self-referencing tree | auto numbered | [[E-ACC-BUDGET-004](/kb/rules/e-acc-budget-1/#e-acc-budget-004) to [E-ACC-BUDGET-006](/kb/rules/e-acc-budget-1/#e-acc-budget-006)] |

## Lifecycle and states

### Budget

Draft, submitted, cancelled. The action fields for actual, order and request control can be edited after submission. Distribution rows are reallocated on save only, not at submission [[E-ACC-BUDGET-094](/kb/rules/e-acc-budget-1/#e-acc-budget-094)], and the spending check, skipped when a revision draft is first inserted, applies again when that draft is saved or submitted [[E-ACC-BUDGET-093](/kb/rules/e-acc-budget-1/#e-acc-budget-093), [E-ACC-BUDGET-315](/kb/rules/e-acc-budget-3/#e-acc-budget-315)]. Related rules: [[E-ACC-BUDGET-009](/kb/rules/e-acc-budget-1/#e-acc-budget-009), [E-ACC-BUDGET-010](/kb/rules/e-acc-budget-1/#e-acc-budget-010)]. A revision cancels a submitted budget and inserts a draft copy that names the old one in revision_of [[E-ACC-BUDGET-102](/kb/rules/e-acc-budget-1/#e-acc-budget-102), [E-ACC-BUDGET-105](/kb/rules/e-acc-budget-1/#e-acc-budget-105), [E-ACC-BUDGET-315](/kb/rules/e-acc-budget-3/#e-acc-budget-315)]. A hidden counter commitment_version survives edits from stale forms [[E-ACC-BUDGET-101](/kb/rules/e-acc-budget-1/#e-acc-budget-101)].

### Dunning

| From | Event | To |
|---|---|---|
| any draft | validate | Draft, successor cleared [[E-ACC-BUDGET-154](/kb/rules/e-acc-budget-2/#e-acc-budget-154)] |
| Draft | submit (charges need an income account) | Unresolved [[E-ACC-BUDGET-167](/kb/rules/e-acc-budget-2/#e-acc-budget-167)] |
| Unresolved | principal and charges settled, or covered by a later notice | Resolved [[E-ACC-BUDGET-173](/kb/rules/e-acc-budget-2/#e-acc-budget-173) to [E-ACC-BUDGET-175](/kb/rules/e-acc-budget-2/#e-acc-budget-175), [E-ACC-BUDGET-179](/kb/rules/e-acc-budget-2/#e-acc-budget-179)] |
| Resolved | principal reopens or charges become uncovered | Unresolved [[E-ACC-BUDGET-176](/kb/rules/e-acc-budget-2/#e-acc-budget-176), [E-ACC-BUDGET-179](/kb/rules/e-acc-budget-2/#e-acc-budget-179)] |
| Unresolved | user action on the form | Resolved [[E-ACC-BUDGET-193](/kb/rules/e-acc-budget-2/#e-acc-budget-193)] |
| submitted | cancel | Cancelled [[E-ACC-BUDGET-184](/kb/rules/e-acc-budget-2/#e-acc-budget-184)] |

A manually resolved notice without a successor and without unpaid principal is left alone when manual choices are respected [[E-ACC-BUDGET-179](/kb/rules/e-acc-budget-2/#e-acc-budget-179)].

### Subscription

The statuses are Trialing, Active, Grace Period, Unpaid, Cancelled and Completed, evaluated in this priority [[E-ACC-BUDGET-223](/kb/rules/e-acc-budget-2/#e-acc-budget-223)]:

1. Cancelled is never changed.
2. Trialing while the trial runs; the trial end day still counts as trial [[E-ACC-BUDGET-221](/kb/rules/e-acc-budget-2/#e-acc-budget-221)].
3. Completed when nothing is outstanding and the posting day is after end_date.
4. Past the grace period: Cancelled (if cancel_after_grace) or Unpaid [[E-ACC-BUDGET-222](/kb/rules/e-acc-budget-2/#e-acc-budget-222)].
5. Grace Period when the latest invoice is past due but within grace.
6. Active when nothing is outstanding. Otherwise the old status stays.

"Paid" means invoice status Paid; every other submitted invoice counts as outstanding [[E-ACC-BUDGET-220](/kb/rules/e-acc-budget-2/#e-acc-budget-220)]. Manual transitions are cancel [[E-ACC-BUDGET-382](/kb/rules/e-acc-budget-4/#e-acc-budget-382)] and restart [[E-ACC-BUDGET-229](/kb/rules/e-acc-budget-2/#e-acc-budget-229)]. Cancellation bills the open part only when the previous status was exactly Active, billing is not at the period beginning and today has reached the period start [[E-ACC-BUDGET-382](/kb/rules/e-acc-budget-4/#e-acc-budget-382)]. A restart does not look at `end_date`, so restarting after it gives a period that ends before it starts [[E-ACC-BUDGET-398](/kb/rules/e-acc-budget-4/#e-acc-budget-398)].

A new subscription evaluates its status with the current day [[E-ACC-BUDGET-207](/kb/rules/e-acc-budget-2/#e-acc-budget-207)]. A new or changed status is stored only when the caller saves [[E-ACC-BUDGET-223](/kb/rules/e-acc-budget-2/#e-acc-budget-223)].

## Main flows

### Budget control

1. A Purchase Order, a Purchase-type Material Request, a batch of ledger entries or a saved ledger entry triggers a check [[E-ACC-BUDGET-108](/kb/rules/e-acc-budget-1/#e-acc-budget-108) to [E-ACC-BUDGET-111](/kb/rules/e-acc-budget-1/#e-acc-budget-111)].
2. The controller check loads all submitted company budgets covering the date, copies a group-node budget to a separate key for each node under it, and groups transaction rows by dimension, value and account [[E-ACC-BUDGET-128](/kb/rules/e-acc-budget-2/#e-acc-budget-128), [E-ACC-BUDGET-130](/kb/rules/e-acc-budget-2/#e-acc-budget-130) to [E-ACC-BUDGET-133](/kb/rules/e-acc-budget-2/#e-acc-budget-133)]. Each node is compared with the full amount using only its own spend [[E-ACC-BUDGET-395](/kb/rules/e-acc-budget-4/#e-acc-budget-395)]. Spend is counted within the fiscal year of the document date, while the limit is the whole `budget_amount` even for a multi-year budget [[E-ACC-BUDGET-396](/kb/rules/e-acc-budget-4/#e-acc-budget-396)].
3. Budgets that could block are claimed for concurrency control [[E-ACC-BUDGET-134](/kb/rules/e-acc-budget-2/#e-acc-budget-134), [E-ACC-BUDGET-120](/kb/rules/e-acc-budget-1/#e-acc-budget-120)].
4. Each key is evaluated twice: with pending orders and requests before existing actuals are read, and again after [[E-ACC-BUDGET-135](/kb/rules/e-acc-budget-2/#e-acc-budget-135) to [E-ACC-BUDGET-138](/kb/rules/e-acc-budget-2/#e-acc-budget-138)].
5. Individual and cumulative limits are compared, and the configured action is applied [[E-ACC-BUDGET-139](/kb/rules/e-acc-budget-2/#e-acc-budget-139) to [E-ACC-BUDGET-144](/kb/rules/e-acc-budget-2/#e-acc-budget-144)].

The legacy path, used when use_legacy_budget_controller is set and also by the per-entry checks, resolves fiscal year, account and cost center per entry, matches dimensions up the tree, and compares one budget at a time [[E-ACC-BUDGET-112](/kb/rules/e-acc-budget-1/#e-acc-budget-112) to [E-ACC-BUDGET-127](/kb/rules/e-acc-budget-2/#e-acc-budget-127)].

### Dunning

1. A Dunning Type is named from its name and the company abbreviation [[E-ACC-BUDGET-145](/kb/rules/e-acc-budget-2/#e-acc-budget-145)]; stored letter templates are rendered in a sandbox [[E-ACC-BUDGET-153](/kb/rules/e-acc-budget-2/#e-acc-budget-153)]. Invoice schedules overdue before today are mapped into a notice, applying the company default type [[E-ACC-BUDGET-185](/kb/rules/e-acc-budget-2/#e-acc-budget-185), [E-ACC-BUDGET-186](/kb/rules/e-acc-budget-2/#e-acc-budget-186)].
2. Validation sets currency rate and fee, checks every referenced invoice and installment, computes interest, totals and level number [[E-ACC-BUDGET-154](/kb/rules/e-acc-budget-2/#e-acc-budget-154) to [E-ACC-BUDGET-166](/kb/rules/e-acc-budget-2/#e-acc-budget-166)].
3. Letter text is chosen by language; it overwrites both text fields, including hand edits, and a missing text only raises an alert [[E-ACC-BUDGET-180](/kb/rules/e-acc-budget-2/#e-acc-budget-180), [E-ACC-BUDGET-316](/kb/rules/e-acc-budget-3/#e-acc-budget-316)]. Customer address and contact are refreshed at every validation, always to the customer's default contact [[E-ACC-BUDGET-183](/kb/rules/e-acc-budget-2/#e-acc-budget-183)]. Invoices the user may not see are treated as missing [[E-ACC-BUDGET-157](/kb/rules/e-acc-budget-2/#e-acc-budget-157)].
4. Submit opens the notice [[E-ACC-BUDGET-167](/kb/rules/e-acc-budget-2/#e-acc-budget-167)].
5. A receipt is prepared from live balances, with charges as a negative deduction [[E-ACC-BUDGET-170](/kb/rules/e-acc-budget-2/#e-acc-budget-170) to [E-ACC-BUDGET-173](/kb/rules/e-acc-budget-2/#e-acc-budget-173), [E-ACC-BUDGET-187](/kb/rules/e-acc-budget-2/#e-acc-budget-187)].
6. Receipt validation and posting collect the charges [[E-ACC-BUDGET-188](/kb/rules/e-acc-budget-2/#e-acc-budget-188) to [E-ACC-BUDGET-190](/kb/rules/e-acc-budget-2/#e-acc-budget-190)].
7. Outstanding changes and receipt submission or cancellation re-evaluate status; a migration sweep repairs superseded notices [[E-ACC-BUDGET-175](/kb/rules/e-acc-budget-2/#e-acc-budget-175) to [E-ACC-BUDGET-179](/kb/rules/e-acc-budget-2/#e-acc-budget-179)].

### Subscription

1. Plan interval counts of one or more are accepted [[E-ACC-BUDGET-199](/kb/rules/e-acc-budget-2/#e-acc-budget-199)]; the current invoice is looked up including drafts [[E-ACC-BUDGET-219](/kb/rules/e-acc-budget-2/#e-acc-budget-219)]. Validation checks trial, cycles, end date, calendar mode, cost center and currency [[E-ACC-BUDGET-207](/kb/rules/e-acc-budget-2/#e-acc-budget-207) to [E-ACC-BUDGET-213](/kb/rules/e-acc-budget-2/#e-acc-budget-213)]; the first period is set before insert [[E-ACC-BUDGET-214](/kb/rules/e-acc-budget-2/#e-acc-budget-214) to [E-ACC-BUDGET-216](/kb/rules/e-acc-budget-2/#e-acc-budget-216)].
2. After insert, unless importing, migrating or starting after today, past periods are billed; without `generate_new_invoices_past_due_date` only one run is made [[E-ACC-BUDGET-217](/kb/rules/e-acc-budget-2/#e-acc-budget-217)].
3. A daily job creates a processing document that queues subscriptions in batches [[E-ACC-BUDGET-240](/kb/rules/e-acc-budget-2/#e-acc-budget-240), [E-ACC-BUDGET-241](/kb/rules/e-acc-budget-2/#e-acc-budget-241)].
4. Each run checks whether the period is unbilled and eligible, creates the invoice, rolls the period, handles cancellation at period end and updates status [[E-ACC-BUDGET-224](/kb/rules/e-acc-budget-2/#e-acc-budget-224) to [E-ACC-BUDGET-227](/kb/rules/e-acc-budget-2/#e-acc-budget-227)].
5. Invoices are built from plans, taxes, dimensions, discounts and due days, then saved and optionally submitted [[E-ACC-BUDGET-231](/kb/rules/e-acc-budget-2/#e-acc-budget-231) to [E-ACC-BUDGET-239](/kb/rules/e-acc-budget-2/#e-acc-budget-239)].
6. Submitting or cancelling a receipt refreshes the subscription status; an error for one invoice is logged and the rest continue [[E-ACC-BUDGET-242](/kb/rules/e-acc-budget-2/#e-acc-budget-242)].
7. Cancellation at period end can raise a further invoice for a period just billed or for part of the next one [[E-ACC-BUDGET-397](/kb/rules/e-acc-budget-4/#e-acc-budget-397)]. A forced run for period-end billing can bill before the period ends [[E-ACC-BUDGET-399](/kb/rules/e-acc-budget-4/#e-acc-budget-399)].

### Statements

1. Customers are fetched by group, territory, partner or sales person, or added by hand [[E-ACC-BUDGET-252](/kb/rules/e-acc-budget-3/#e-acc-budget-252) to [E-ACC-BUDGET-257](/kb/rules/e-acc-budget-3/#e-acc-budget-257), [E-ACC-BUDGET-279](/kb/rules/e-acc-budget-3/#e-acc-budget-279), [E-ACC-BUDGET-280](/kb/rules/e-acc-budget-3/#e-acc-budget-280)].
2. Validation fills mail text, checks filters and dates [[E-ACC-BUDGET-245](/kb/rules/e-acc-budget-2/#e-acc-budget-245) to [E-ACC-BUDGET-251](/kb/rules/e-acc-budget-3/#e-acc-budget-251)].
3. For each customer the ledger or receivables report runs, optionally with ageing [[E-ACC-BUDGET-258](/kb/rules/e-acc-budget-3/#e-acc-budget-258) to [E-ACC-BUDGET-261](/kb/rules/e-acc-budget-3/#e-acc-budget-261)].
4. The email context omits the customer table [[E-ACC-BUDGET-271](/kb/rules/e-acc-budget-3/#e-acc-budget-271)]. A layout is rendered to HTML, then to PDF [[E-ACC-BUDGET-262](/kb/rules/e-acc-budget-3/#e-acc-budget-262) to [E-ACC-BUDGET-264](/kb/rules/e-acc-budget-3/#e-acc-budget-264), [E-ACC-BUDGET-269](/kb/rules/e-acc-budget-3/#e-acc-budget-269)].
5. The user downloads [[E-ACC-BUDGET-379](/kb/rules/e-acc-budget-4/#e-acc-budget-379)] or mails them [[E-ACC-BUDGET-273](/kb/rules/e-acc-budget-3/#e-acc-budget-273)]; the form download builds the statements twice [[E-ACC-BUDGET-393](/kb/rules/e-acc-budget-4/#e-acc-budget-393)]. The daily job mails due configurations and advances their dates [[E-ACC-BUDGET-274](/kb/rules/e-acc-budget-3/#e-acc-budget-274), [E-ACC-BUDGET-380](/kb/rules/e-acc-budget-4/#e-acc-budget-380)]. Missed periods are not replayed: one statement is sent and the dates jump past today [[E-ACC-BUDGET-394](/kb/rules/e-acc-budget-4/#e-acc-budget-394)].

### Template report

0. When a template is saved, unused row inputs are cleared and codes and formulas trimmed [[E-ACC-BUDGET-281](/kb/rules/e-acc-budget-3/#e-acc-budget-281)].
1. Filters and template are validated [[E-ACC-BUDGET-321](/kb/rules/e-acc-budget-3/#e-acc-budget-321) to [E-ACC-BUDGET-323](/kb/rules/e-acc-budget-3/#e-acc-budget-323)].
2. Periods are built [[E-ACC-BUDGET-324](/kb/rules/e-acc-budget-3/#e-acc-budget-324)].
3. Account balances are fetched once for all account lines [[E-ACC-BUDGET-328](/kb/rules/e-acc-budget-3/#e-acc-budget-328) to [E-ACC-BUDGET-348](/kb/rules/e-acc-budget-3/#e-acc-budget-348)].
4. Lines are computed in dependency order: custom methods, account lines, formulas, others [[E-ACC-BUDGET-326](/kb/rules/e-acc-budget-3/#e-acc-budget-326), [E-ACC-BUDGET-353](/kb/rules/e-acc-budget-3/#e-acc-budget-353) to [E-ACC-BUDGET-360](/kb/rules/e-acc-budget-3/#e-acc-budget-360)].
Formatting comes first, then the growth view, then the chart [[E-ACC-BUDGET-327](/kb/rules/e-acc-budget-3/#e-acc-budget-327)].
5. Lines are hidden or shown, split into sections and columns, formatted, optionally turned into growth figures, then charted [[E-ACC-BUDGET-361](/kb/rules/e-acc-budget-3/#e-acc-budget-361) to [E-ACC-BUDGET-374](/kb/rules/e-acc-budget-4/#e-acc-budget-374)].

## Calculations

### Budgets

| Quantity | Definition | Rules |
|---|---|---|
| Period dates | From the first day of the month of the cursor, stepping 1, 3, 6 or 12 months, capped at budget end | [[E-ACC-BUDGET-097](/kb/rules/e-acc-budget-1/#e-acc-budget-097)] |
| Equal shares | percent = 100 / periods, amount = budget x percent / 100, each rounded to 3 places; no balancing of the last row | [[E-ACC-BUDGET-098](/kb/rules/e-acc-budget-1/#e-acc-budget-098)] |
| Manual rescale | Percentages and dates kept, amounts recomputed when only the amount changed; not done on a revision, whose copied rows are kept | [[E-ACC-BUDGET-095](/kb/rules/e-acc-budget-1/#e-acc-budget-095), [E-ACC-BUDGET-096](/kb/rules/e-acc-budget-1/#e-acc-budget-096)] |
| Stored total | Sum of row amounts | [[E-ACC-BUDGET-094](/kb/rules/e-acc-budget-1/#e-acc-budget-094)] |
| Tolerances | Manual distributions must match the amount and 100 percent within 0.10, checked only when no regeneration happens (never on the first save), and again at submission | [[E-ACC-BUDGET-099](/kb/rules/e-acc-budget-1/#e-acc-budget-099), [E-ACC-BUDGET-100](/kb/rules/e-acc-budget-1/#e-acc-budget-100)] |
| Actual use | Legacy path: debits minus credits of submitted, uncancelled ledger rows in the budget dates, on the transaction's own node and its subtree; can be negative. Controller path: the document's fiscal year, including entries dated after the document | [[E-ACC-BUDGET-126](/kb/rules/e-acc-budget-2/#e-acc-budget-126), [E-ACC-BUDGET-138](/kb/rules/e-acc-budget-2/#e-acc-budget-138)] |
| Accumulated allocation | Sum of rows starting on or before the posting day, not prorated | [[E-ACC-BUDGET-127](/kb/rules/e-acc-budget-2/#e-acc-budget-127)] |
| Pending requests (legacy) | (stock_qty - ordered_qty) x rate / conversion_factor, in request rate currency | [[E-ACC-BUDGET-124](/kb/rules/e-acc-budget-1/#e-acc-budget-124)] |
| Pending orders | Unbilled remainder converted at the order rate | [[E-ACC-BUDGET-125](/kb/rules/e-acc-budget-2/#e-acc-budget-125), [E-ACC-BUDGET-136](/kb/rules/e-acc-budget-2/#e-acc-budget-136)] |
| Excess | Rounded at Budget amount precision; only a positive difference acts | [[E-ACC-BUDGET-122](/kb/rules/e-acc-budget-1/#e-acc-budget-122), [E-ACC-BUDGET-129](/kb/rules/e-acc-budget-2/#e-acc-budget-129), [E-ACC-BUDGET-139](/kb/rules/e-acc-budget-2/#e-acc-budget-139) to [E-ACC-BUDGET-142](/kb/rules/e-acc-budget-2/#e-acc-budget-142)] |

In the legacy path the month-end cutoff set by a monthly check is not cleared, so later annual comparisons in the same run count actuals only up to that month end [[E-ACC-BUDGET-119](/kb/rules/e-acc-budget-1/#e-acc-budget-119)].

### Monthly Distribution

Percentages must sum to 100.0 after rounding the total to two places [[E-ACC-BUDGET-079](/kb/rules/e-acc-budget-1/#e-acc-budget-079)]. The amount for a period is the sum of the matching month rows [[E-ACC-BUDGET-080](/kb/rules/e-acc-budget-1/#e-acc-budget-080)]. New records get twelve rows of 100/12, unrounded, and repeating the call appends again [[E-ACC-BUDGET-377](/kb/rules/e-acc-budget-4/#e-acc-budget-377), [E-ACC-BUDGET-392](/kb/rules/e-acc-budget-4/#e-acc-budget-392)]. Coercion and rounding helpers are described in [[E-ACC-BUDGET-077](/kb/rules/e-acc-budget-1/#e-acc-budget-077), [E-ACC-BUDGET-078](/kb/rules/e-acc-budget-1/#e-acc-budget-078), [E-ACC-BUDGET-107](/kb/rules/e-acc-budget-1/#e-acc-budget-107)].

### Dunning

- Conversion rate: 1 for company currency, otherwise the selling rate at posting date [[E-ACC-BUDGET-155](/kb/rules/e-acc-budget-2/#e-acc-budget-155), [E-ACC-BUDGET-181](/kb/rules/e-acc-budget-2/#e-acc-budget-181), [E-ACC-BUDGET-182](/kb/rules/e-acc-budget-2/#e-acc-budget-182), [E-ACC-BUDGET-195](/kb/rules/e-acc-budget-2/#e-acc-budget-195)].
- Fee: type fee divided by the conversion rate unless the user overrode it [[E-ACC-BUDGET-156](/kb/rules/e-acc-budget-2/#e-acc-budget-156), [E-ACC-BUDGET-196](/kb/rules/e-acc-budget-2/#e-acc-budget-196)].
- Interest per row: outstanding x rate / 100 / 365 x days, days counted from the last notice date on which charges were paid, or the due date, never below zero [[E-ACC-BUDGET-163](/kb/rules/e-acc-budget-2/#e-acc-budget-163), [E-ACC-BUDGET-164](/kb/rules/e-acc-budget-2/#e-acc-budget-164), [E-ACC-BUDGET-197](/kb/rules/e-acc-budget-2/#e-acc-budget-197)].
- Totals: principal, interest, charges (interest + fee) and grand total; base charges are converted from rounded charges [[E-ACC-BUDGET-165](/kb/rules/e-acc-budget-2/#e-acc-budget-165), [E-ACC-BUDGET-198](/kb/rules/e-acc-budget-2/#e-acc-budget-198)].
- Level number: one plus the count of other submitted notice rows for the same invoice and schedule [[E-ACC-BUDGET-166](/kb/rules/e-acc-budget-2/#e-acc-budget-166)].
- Invoice balance in invoice currency and per-schedule balances: unassigned receipts are applied to the oldest schedules first [[E-ACC-BUDGET-168](/kb/rules/e-acc-budget-2/#e-acc-budget-168), [E-ACC-BUDGET-169](/kb/rules/e-acc-budget-2/#e-acc-budget-169)].
- Live claim: row amount capped by current schedule or invoice balance [[E-ACC-BUDGET-170](/kb/rules/e-acc-budget-2/#e-acc-budget-170), [E-ACC-BUDGET-171](/kb/rules/e-acc-budget-2/#e-acc-budget-171)].
- A notice that collected only a fee never moves the interest start date [[E-ACC-BUDGET-388](/kb/rules/e-acc-budget-4/#e-acc-budget-388)].
- Unpaid charges: base charges minus collected deductions, not clamped at zero [[E-ACC-BUDGET-172](/kb/rules/e-acc-budget-2/#e-acc-budget-172), [E-ACC-BUDGET-173](/kb/rules/e-acc-budget-2/#e-acc-budget-173)].

### Subscriptions

- Period end: trial end, or anchor plus the cycle offset, or month end when there are no plans; then calendar alignment and the end_date cap [[E-ACC-BUDGET-211](/kb/rules/e-acc-budget-2/#e-acc-budget-211), [E-ACC-BUDGET-215](/kb/rules/e-acc-budget-2/#e-acc-budget-215), [E-ACC-BUDGET-216](/kb/rules/e-acc-budget-2/#e-acc-budget-216)].
- Trigger date: period start, period end, or start minus number_of_days [[E-ACC-BUDGET-218](/kb/rules/e-acc-budget-2/#e-acc-budget-218)]. Upper bound of the billing window is period end plus one cycle [[E-ACC-BUDGET-225](/kb/rules/e-acc-budget-2/#e-acc-budget-225)].
- Proration factor: elapsed days to today / period days, only for billing at period end; it is not capped, so it can exceed one [[E-ACC-BUDGET-237](/kb/rules/e-acc-budget-2/#e-acc-budget-237)].
- Plan price: fixed cost times factor (quantity ignored), price list with pricing rules, or monthly rate by whole months less skipped fractions [[E-ACC-BUDGET-200](/kb/rules/e-acc-budget-2/#e-acc-budget-200) to [E-ACC-BUDGET-204](/kb/rules/e-acc-budget-2/#e-acc-budget-204)].
- Due date: posting date plus days_until_due, only when non-zero [[E-ACC-BUDGET-234](/kb/rules/e-acc-budget-2/#e-acc-budget-234)].
- Discount: 100 percent during trial, otherwise the configured percentage and amount [[E-ACC-BUDGET-235](/kb/rules/e-acc-budget-2/#e-acc-budget-235)].
- Invoices are saved with mandatory-field checks switched off and submitted only when `submit_invoice` is set [[E-ACC-BUDGET-236](/kb/rules/e-acc-budget-2/#e-acc-budget-236)]. The party is passed to price quoting in the customer position even for a Supplier [[E-ACC-BUDGET-238](/kb/rules/e-acc-budget-2/#e-acc-budget-238)].

### Template report

- Balances: opening from the latest Period Closing Voucher snapshot plus the gap movement, or from the whole ledger; then movement and closing rolled per period, without rounding [[E-ACC-BUDGET-333](/kb/rules/e-acc-budget-3/#e-acc-budget-333) to [E-ACC-BUDGET-339](/kb/rules/e-acc-budget-3/#e-acc-budget-339)].
- accumulated_values: true adds opening to movement; false subtracts opening from closing; absent changes nothing [[E-ACC-BUDGET-339](/kb/rules/e-acc-budget-3/#e-acc-budget-339), [E-ACC-BUDGET-339](/kb/rules/e-acc-budget-3/#e-acc-budget-339)].
- Balance type selects opening, closing or movement; reverse_sign negates a copy [[E-ACC-BUDGET-317](/kb/rules/e-acc-budget-3/#e-acc-budget-317), [E-ACC-BUDGET-329](/kb/rules/e-acc-budget-3/#e-acc-budget-329), [E-ACC-BUDGET-329](/kb/rules/e-acc-budget-3/#e-acc-budget-329)].
- Formula lines: evaluated per period with referenced codes, rounded to currency precision; errors and division by zero give 0.0 [[E-ACC-BUDGET-359](/kb/rules/e-acc-budget-3/#e-acc-budget-359), [E-ACC-BUDGET-360](/kb/rules/e-acc-budget-3/#e-acc-budget-360)].
- Total column: 0 unless accumulated_values is 0; percent lines are averaged [[E-ACC-BUDGET-367](/kb/rules/e-acc-budget-3/#e-acc-budget-367)].
- Growth: the first period keeps its value; later ones are (current - previous) / |previous| x 100, rounded to 2; from zero it is 100.0 for a positive value and 0.0 otherwise [[E-ACC-BUDGET-374](/kb/rules/e-acc-budget-4/#e-acc-budget-374)]. Totals are not recalculated [[E-ACC-BUDGET-373](/kb/rules/e-acc-budget-4/#e-acc-budget-373)].
- Only formula lines are rounded; account and custom lines are not [[E-ACC-BUDGET-357](/kb/rules/e-acc-budget-3/#e-acc-budget-357), [E-ACC-BUDGET-358](/kb/rules/e-acc-budget-3/#e-acc-budget-358), [E-ACC-BUDGET-360](/kb/rules/e-acc-budget-3/#e-acc-budget-360)].
- Buckets: fiscal-year or date-range bounds stepped by 12, 6, 3 or 1 months, the last capped at the range end [[E-ACC-BUDGET-324](/kb/rules/e-acc-budget-3/#e-acc-budget-324)].

### Statement receivables

Outstanding per voucher and ageing buckets 30, 60, 90, 120 and over are described in [[E-ACC-BUDGET-265](/kb/rules/e-acc-budget-3/#e-acc-budget-265) to [E-ACC-BUDGET-268](/kb/rules/e-acc-budget-3/#e-acc-budget-268)]. The limits the statement passes as `range1` to `range4` are not read by the reports, which use their own default of the same values [[E-ACC-BUDGET-260](/kb/rules/e-acc-budget-3/#e-acc-budget-260), [E-ACC-BUDGET-261](/kb/rules/e-acc-budget-3/#e-acc-budget-261)].

## Ledger postings

| Event | Debit | Credit | Amount | Reversal | Rules |
|---|---|---|---|---|---|
| Customer receipt against a notice: principal | Receiving (bank or cash) account | Receivable account, per invoice allocation (against the invoice; with advances in a separate party account, against the Payment Entry, followed by a second pair crediting the invoice receivable and debiting the party account) | Payment amounts; base rounded at base paid precision, rate differences stored | Cancel swaps sides, cancels exchange differences, refreshes notices | [[E-ACC-BUDGET-190](/kb/rules/e-acc-budget-2/#e-acc-budget-190), [E-ACC-BUDGET-191](/kb/rules/e-acc-budget-2/#e-acc-budget-191)] |
| Same receipt: notice charges | (every non-zero deduction is a debit of its signed amount; charges are negative, which the ledger shifts to credit) | Notice income account with notice cost center | Unpaid base charges | As above | [[E-ACC-BUDGET-187](/kb/rules/e-acc-budget-2/#e-acc-budget-187) to [E-ACC-BUDGET-191](/kb/rules/e-acc-budget-2/#e-acc-budget-191)] |
| Subscription invoice | posted by the invoice documents | | | | [[E-ACC-BUDGET-236](/kb/rules/e-acc-budget-2/#e-acc-budget-236)] |
| Dunning submit or cancel | none of its own | | | cancel only removes bank transaction links; no journals are cancelled or payments unlinked for a Dunning | [[E-ACC-BUDGET-184](/kb/rules/e-acc-budget-2/#e-acc-budget-184)] |

## Validations by document

| Document | Refused or checked | Rules |
|---|---|---|
| Budget | Missing dimension value; amount not positive; company not allowed on a fiscal year; start after end; overlapping budget; missing account, group account, wrong company or not a Profit and Loss account; request control without order and actual control, or order control without actual; spending already above the new amount; manual distribution out of tolerance | [[E-ACC-BUDGET-083](/kb/rules/e-acc-budget-1/#e-acc-budget-083) to [E-ACC-BUDGET-093](/kb/rules/e-acc-budget-1/#e-acc-budget-093), [E-ACC-BUDGET-099](/kb/rules/e-acc-budget-1/#e-acc-budget-099), [E-ACC-BUDGET-100](/kb/rules/e-acc-budget-1/#e-acc-budget-100)] |
| Budget checking | Stop action throws unless the user holds the exception role (the holder is warned whatever the action, even Ignore); once actual spending alone is over the limit every checked transaction is acted on; concurrent commitment gives a conflict error with HTTP status 508 | [[E-ACC-BUDGET-120](/kb/rules/e-acc-budget-1/#e-acc-budget-120), [E-ACC-BUDGET-122](/kb/rules/e-acc-budget-1/#e-acc-budget-122), [E-ACC-BUDGET-144](/kb/rules/e-acc-budget-2/#e-acc-budget-144), [E-ACC-BUDGET-386](/kb/rules/e-acc-budget-4/#e-acc-budget-386)] |
| Dunning Type | Duplicate letter languages; more than one default letter; invalid template syntax; income account or cost center of another company, disabled, group or wrong type | [[E-ACC-BUDGET-146](/kb/rules/e-acc-budget-2/#e-acc-budget-146) to [E-ACC-BUDGET-150](/kb/rules/e-acc-budget-2/#e-acc-budget-150)] |
| Dunning | Invoice not submitted, a return, or with another customer, company or currency; missing or foreign schedule; altered payment terms; due date mismatch or not before posting date; amount not positive or above the balance; charges without income account | [[E-ACC-BUDGET-158](/kb/rules/e-acc-budget-2/#e-acc-budget-158) to [E-ACC-BUDGET-162](/kb/rules/e-acc-budget-2/#e-acc-budget-162), [E-ACC-BUDGET-167](/kb/rules/e-acc-budget-2/#e-acc-budget-167)] |
| Dunning receipt | Notice not submitted or of another direction, party or company; wrong account or sign; already superseded | [[E-ACC-BUDGET-188](/kb/rules/e-acc-budget-2/#e-acc-budget-188), [E-ACC-BUDGET-189](/kb/rules/e-acc-budget-2/#e-acc-budget-189)] |
| Subscription | Trial dates inconsistent; mixed cycles; end date not after one cycle; calendar months without end date or with non-month cycle; currency mismatch; cancel when cancelled; restart when not cancelled | [[E-ACC-BUDGET-208](/kb/rules/e-acc-budget-2/#e-acc-budget-208) to [E-ACC-BUDGET-213](/kb/rules/e-acc-budget-2/#e-acc-budget-213), [E-ACC-BUDGET-382](/kb/rules/e-acc-budget-4/#e-acc-budget-382), [E-ACC-BUDGET-229](/kb/rules/e-acc-budget-2/#e-acc-budget-229)] |
| Process Statement Of Accounts | Account, cost center or project of another company; no customers; missing billing email on manual lookup; unsuitable print format; sales person fetch with no result; unsaved form on send or download | [[E-ACC-BUDGET-245](/kb/rules/e-acc-budget-2/#e-acc-budget-245) to [E-ACC-BUDGET-248](/kb/rules/e-acc-budget-3/#e-acc-budget-248), [E-ACC-BUDGET-251](/kb/rules/e-acc-budget-3/#e-acc-budget-251), [E-ACC-BUDGET-255](/kb/rules/e-acc-budget-3/#e-acc-budget-255), [E-ACC-BUDGET-257](/kb/rules/e-acc-budget-3/#e-acc-budget-257), [E-ACC-BUDGET-276](/kb/rules/e-acc-budget-3/#e-acc-budget-276)] |
| Financial Report Template | Reference code format or duplicates; missing source fields; circular references; formula syntax and trial evaluation; account filter structure; custom method not registered, not whitelisted or not GET | [[E-ACC-BUDGET-282](/kb/rules/e-acc-budget-3/#e-acc-budget-282), [E-ACC-BUDGET-290](/kb/rules/e-acc-budget-3/#e-acc-budget-290) to [E-ACC-BUDGET-303](/kb/rules/e-acc-budget-3/#e-acc-budget-303)] |
| Account preview | No company; every supplied row with a formula must be a valid account filter, whatever its data source | [[E-ACC-BUDGET-309](/kb/rules/e-acc-budget-3/#e-acc-budget-309), [E-ACC-BUDGET-390](/kb/rules/e-acc-budget-4/#e-acc-budget-390)] |
| Template report run | Missing filters; disabled template; conflicting finance books; invalid account preview row | [[E-ACC-BUDGET-322](/kb/rules/e-acc-budget-3/#e-acc-budget-322), [E-ACC-BUDGET-323](/kb/rules/e-acc-budget-3/#e-acc-budget-323), [E-ACC-BUDGET-331](/kb/rules/e-acc-budget-3/#e-acc-budget-331), [E-ACC-BUDGET-342](/kb/rules/e-acc-budget-3/#e-acc-budget-342)] |
| Bisect | Start date after end date (note: the rebuild runs before this check) | [[E-ACC-BUDGET-067](/kb/rules/e-acc-budget-1/#e-acc-budget-067), [E-ACC-BUDGET-313](/kb/rules/e-acc-budget-3/#e-acc-budget-313)] |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Accounts Settings use_legacy_budget_controller | Selects the legacy check path and hides the cumulative section | [[E-ACC-BUDGET-103](/kb/rules/e-acc-budget-1/#e-acc-budget-103), [E-ACC-BUDGET-108](/kb/rules/e-acc-budget-1/#e-acc-budget-108), [E-ACC-BUDGET-109](/kb/rules/e-acc-budget-1/#e-acc-budget-109)] |
| Budget applicable_on_material_request, applicable_on_purchase_order, applicable_on_booking_actual_expenses | Which commitments are controlled; actual booking is forced on if none | [[E-ACC-BUDGET-091](/kb/rules/e-acc-budget-1/#e-acc-budget-091), [E-ACC-BUDGET-092](/kb/rules/e-acc-budget-1/#e-acc-budget-092), [E-ACC-BUDGET-118](/kb/rules/e-acc-budget-1/#e-acc-budget-118)] |
| Budget action fields (Stop, Warn, Ignore), annual and monthly | Response to an excess | [[E-ACC-BUDGET-009](/kb/rules/e-acc-budget-1/#e-acc-budget-009), [E-ACC-BUDGET-010](/kb/rules/e-acc-budget-1/#e-acc-budget-010), [E-ACC-BUDGET-139](/kb/rules/e-acc-budget-2/#e-acc-budget-139), [E-ACC-BUDGET-140](/kb/rules/e-acc-budget-2/#e-acc-budget-140), [E-ACC-BUDGET-144](/kb/rules/e-acc-budget-2/#e-acc-budget-144)] |
| Budget applicable_on_cumulative_expense and its two actions | Combined orders, requests and actuals | [[E-ACC-BUDGET-141](/kb/rules/e-acc-budget-2/#e-acc-budget-141) to [E-ACC-BUDGET-143](/kb/rules/e-acc-budget-2/#e-acc-budget-143)] |
| Budget distribute_equally, distribution_frequency | How shares are built and edited | [[E-ACC-BUDGET-096](/kb/rules/e-acc-budget-1/#e-acc-budget-096) to [E-ACC-BUDGET-098](/kb/rules/e-acc-budget-1/#e-acc-budget-098), [E-ACC-BUDGET-104](/kb/rules/e-acc-budget-1/#e-acc-budget-104)] |
| Company budget exception role | Downgrades Stop (and any action) to a warning | [[E-ACC-BUDGET-122](/kb/rules/e-acc-budget-1/#e-acc-budget-122), [E-ACC-BUDGET-144](/kb/rules/e-acc-budget-2/#e-acc-budget-144)] |
| Currency and rounding settings | Precision of budget and notice figures | [[E-ACC-BUDGET-078](/kb/rules/e-acc-budget-1/#e-acc-budget-078), [E-ACC-BUDGET-129](/kb/rules/e-acc-budget-2/#e-acc-budget-129)] |
| Dunning Type is_default | Default policy for the company | [[E-ACC-BUDGET-151](/kb/rules/e-acc-budget-2/#e-acc-budget-151), [E-ACC-BUDGET-185](/kb/rules/e-acc-budget-2/#e-acc-budget-185)] |
| Currency exchange settings, stale rate and pegged currencies | Notice conversion rate | [[E-ACC-BUDGET-181](/kb/rules/e-acc-budget-2/#e-acc-budget-181), [E-ACC-BUDGET-182](/kb/rules/e-acc-budget-2/#e-acc-budget-182)] |
| Subscription Settings grace_period, cancel_after_grace, prorate | Delinquency and proration | [[E-ACC-BUDGET-222](/kb/rules/e-acc-budget-2/#e-acc-budget-222), [E-ACC-BUDGET-223](/kb/rules/e-acc-budget-2/#e-acc-budget-223), [E-ACC-BUDGET-237](/kb/rules/e-acc-budget-2/#e-acc-budget-237)] |
| Subscription submit_invoice, generate_invoice_at, follow_calendar_months, generate_new_invoices_past_due_date, cancel_at_period_end | Invoice timing and state | [[E-ACC-BUDGET-216](/kb/rules/e-acc-budget-2/#e-acc-budget-216) to [E-ACC-BUDGET-218](/kb/rules/e-acc-budget-2/#e-acc-budget-218), [E-ACC-BUDGET-225](/kb/rules/e-acc-budget-2/#e-acc-budget-225), [E-ACC-BUDGET-227](/kb/rules/e-acc-budget-2/#e-acc-budget-227), [E-ACC-BUDGET-236](/kb/rules/e-acc-budget-2/#e-acc-budget-236)] |
| Statement enable_auto_email, frequency, filter_duration, start_date | Mail schedule and window | [[E-ACC-BUDGET-249](/kb/rules/e-acc-budget-3/#e-acc-budget-249), [E-ACC-BUDGET-250](/kb/rules/e-acc-budget-3/#e-acc-budget-250), [E-ACC-BUDGET-274](/kb/rules/e-acc-budget-3/#e-acc-budget-274), [E-ACC-BUDGET-380](/kb/rules/e-acc-budget-4/#e-acc-budget-380)] |
| Statement include_ageing, orientation, include_break, print_format, letter_head | Output | [[E-ACC-BUDGET-261](/kb/rules/e-acc-budget-3/#e-acc-budget-261) to [E-ACC-BUDGET-263](/kb/rules/e-acc-budget-3/#e-acc-budget-263), [E-ACC-BUDGET-269](/kb/rules/e-acc-budget-3/#e-acc-budget-269)] |
| Statement ignore_exchange_rate_revaluation_journals, ignore_cr_dr_notes, primary_mandatory | Data and recipients | [[E-ACC-BUDGET-255](/kb/rules/e-acc-budget-3/#e-acc-budget-255), [E-ACC-BUDGET-258](/kb/rules/e-acc-budget-3/#e-acc-budget-258), [E-ACC-BUDGET-272](/kb/rules/e-acc-budget-3/#e-acc-budget-272)] |
| Accounts Settings ignore_account_closing_balance, ignore_is_opening_check_for_reporting | Source of opening balances and movement filter | [[E-ACC-BUDGET-333](/kb/rules/e-acc-budget-3/#e-acc-budget-333), [E-ACC-BUDGET-337](/kb/rules/e-acc-budget-3/#e-acc-budget-337)] |
| Template disabled, module; developer mode | Availability and file export | [[E-ACC-BUDGET-283](/kb/rules/e-acc-budget-3/#e-acc-budget-283) to [E-ACC-BUDGET-285](/kb/rules/e-acc-budget-3/#e-acc-budget-285), [E-ACC-BUDGET-323](/kb/rules/e-acc-budget-3/#e-acc-budget-323)] |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Subscription processing: creates and submits a processing document, batches of 500 on the long queue after commit, one commit per subscription | daily | [[E-ACC-BUDGET-240](/kb/rules/e-acc-budget-2/#e-acc-budget-240), [E-ACC-BUDGET-241](/kb/rules/e-acc-budget-2/#e-acc-budget-241)] |
| Automatic statements: General Ledger then Accounts Receivable configurations that are due | daily | [[E-ACC-BUDGET-380](/kb/rules/e-acc-budget-4/#e-acc-budget-380)] |
| Statement emails | sent directly within the request although a short queue is named | [[E-ACC-BUDGET-273](/kb/rules/e-acc-budget-3/#e-acc-budget-273)] |
| Template and category synchronisation | company creation and account category migration | [[E-ACC-BUDGET-287](/kb/rules/e-acc-budget-3/#e-acc-budget-287) to [E-ACC-BUDGET-289](/kb/rules/e-acc-budget-3/#e-acc-budget-289)] |
| Repair of superseded notices | migration | [[E-ACC-BUDGET-178](/kb/rules/e-acc-budget-2/#e-acc-budget-178)] |

Budget checks and notice status updates are not scheduled; they run from document events [[E-ACC-BUDGET-108](/kb/rules/e-acc-budget-1/#e-acc-budget-108) to [E-ACC-BUDGET-111](/kb/rules/e-acc-budget-1/#e-acc-budget-111), [E-ACC-BUDGET-176](/kb/rules/e-acc-budget-2/#e-acc-budget-176), [E-ACC-BUDGET-177](/kb/rules/e-acc-budget-2/#e-acc-budget-177)].

## Callable methods

| Method or action | Purpose | Rules |
|---|---|---|
| Bisect rebuild, bisect_left, bisect_right, move_up | Build and navigate the search tree (POST, saving) | [[E-ACC-BUDGET-068](/kb/rules/e-acc-budget-1/#e-acc-budget-068) to [E-ACC-BUDGET-071](/kb/rules/e-acc-budget-1/#e-acc-budget-071), [E-ACC-BUDGET-313](/kb/rules/e-acc-budget-3/#e-acc-budget-313), [E-ACC-BUDGET-387](/kb/rules/e-acc-budget-4/#e-acc-budget-387)] |
| revise_budget | Cancel and copy a budget | [[E-ACC-BUDGET-102](/kb/rules/e-acc-budget-1/#e-acc-budget-102), [E-ACC-BUDGET-315](/kb/rules/e-acc-budget-3/#e-acc-budget-315)] |
| get_months | Seed distribution rows | [[E-ACC-BUDGET-377](/kb/rules/e-acc-budget-4/#e-acc-budget-377), [E-ACC-BUDGET-392](/kb/rules/e-acc-budget-4/#e-acc-budget-392)] |
| Invoice to Dunning mapper | Create a notice from overdue schedules | [[E-ACC-BUDGET-185](/kb/rules/e-acc-budget-2/#e-acc-budget-185), [E-ACC-BUDGET-186](/kb/rules/e-acc-budget-2/#e-acc-budget-186)] |
| get_dunning_letter_text | Fill letter texts on the open notice, no own permission check | [[E-ACC-BUDGET-180](/kb/rules/e-acc-budget-2/#e-acc-budget-180), [E-ACC-BUDGET-316](/kb/rules/e-acc-budget-3/#e-acc-budget-316)] |
| Payment preparation for a notice | Receipt from live balances | [[E-ACC-BUDGET-187](/kb/rules/e-acc-budget-2/#e-acc-budget-187)] |
| get_plan_rate | Quote a plan after read permission check | [[E-ACC-BUDGET-200](/kb/rules/e-acc-budget-2/#e-acc-budget-200) to [E-ACC-BUDGET-204](/kb/rules/e-acc-budget-2/#e-acc-budget-204)] |
| Subscription cancel, restart, forced processing, ordinary processing | Lifecycle actions | [[E-ACC-BUDGET-226](/kb/rules/e-acc-budget-2/#e-acc-budget-226) to [E-ACC-BUDGET-230](/kb/rules/e-acc-budget-2/#e-acc-budget-230), [E-ACC-BUDGET-382](/kb/rules/e-acc-budget-4/#e-acc-budget-382)] |
| Plan dimension lookup | Proposed cost center and dimensions | [[E-ACC-BUDGET-239](/kb/rules/e-acc-budget-2/#e-acc-budget-239), [E-ACC-BUDGET-244](/kb/rules/e-acc-budget-2/#e-acc-budget-244)] (no permission check on plan or item [[E-ACC-BUDGET-239](/kb/rules/e-acc-budget-2/#e-acc-budget-239)]) |
| fetch_customers, get_customer_emails | Build the recipient list | [[E-ACC-BUDGET-254](/kb/rules/e-acc-budget-3/#e-acc-budget-254) to [E-ACC-BUDGET-257](/kb/rules/e-acc-budget-3/#e-acc-budget-257)] |
| Statement download, send, daily dispatcher | Output; download and send need read on the document, the dispatcher needs permission on the type and accepts only POST | [[E-ACC-BUDGET-379](/kb/rules/e-acc-budget-4/#e-acc-budget-379), [E-ACC-BUDGET-273](/kb/rules/e-acc-budget-3/#e-acc-budget-273), [E-ACC-BUDGET-380](/kb/rules/e-acc-budget-4/#e-acc-budget-380), [E-ACC-BUDGET-394](/kb/rules/e-acc-budget-4/#e-acc-budget-394)] |
| get_filtered_accounts and account tree children | Preview accounts of template lines | [[E-ACC-BUDGET-332](/kb/rules/e-acc-budget-3/#e-acc-budget-332), [E-ACC-BUDGET-351](/kb/rules/e-acc-budget-3/#e-acc-budget-351), [E-ACC-BUDGET-352](/kb/rules/e-acc-budget-3/#e-acc-budget-352)] |

## Browser behaviour

Rules that exist mainly in forms: budget pickers, mandatory dimensions, grid locking and live shares [[E-ACC-BUDGET-103](/kb/rules/e-acc-budget-1/#e-acc-budget-103) to [E-ACC-BUDGET-107](/kb/rules/e-acc-budget-1/#e-acc-budget-107)]; dunning filters, actions, currency, fee and total previews [[E-ACC-BUDGET-192](/kb/rules/e-acc-budget-2/#e-acc-budget-192) to [E-ACC-BUDGET-198](/kb/rules/e-acc-budget-2/#e-acc-budget-198)]; plan and subscription forms [[E-ACC-BUDGET-206](/kb/rules/e-acc-budget-2/#e-acc-budget-206), [E-ACC-BUDGET-243](/kb/rules/e-acc-budget-2/#e-acc-budget-243), [E-ACC-BUDGET-244](/kb/rules/e-acc-budget-2/#e-acc-budget-244)]; statement pickers, defaults and actions [[E-ACC-BUDGET-276](/kb/rules/e-acc-budget-3/#e-acc-budget-276) to [E-ACC-BUDGET-280](/kb/rules/e-acc-budget-3/#e-acc-budget-280)]; template editor guidance, filter editor and coverage tree [[E-ACC-BUDGET-304](/kb/rules/e-acc-budget-3/#e-acc-budget-304) to [E-ACC-BUDGET-309](/kb/rules/e-acc-budget-3/#e-acc-budget-309)]; bisect heatmap [[E-ACC-BUDGET-075](/kb/rules/e-acc-budget-1/#e-acc-budget-075)]; distribution form [[E-ACC-BUDGET-081](/kb/rules/e-acc-budget-1/#e-acc-budget-081)].

## India-specific behaviour

No rule in this package is India-specific. Cancelling a notice calls a regional electronic invoice hook that is empty in the base application [[E-ACC-BUDGET-184](/kb/rules/e-acc-budget-2/#e-acc-budget-184)].

## Reports

The package defines no report of its own. It feeds or drives these:

### Template-driven Profit and Loss Statement, Balance Sheet, Cash Flow and Custom Financial Statement

- **Answers:** the statement laid out as the chosen template defines it [[E-ACC-BUDGET-321](/kb/rules/e-acc-budget-3/#e-acc-budget-321)].
- **Filters:** report_template, filter_based_on with fiscal years or dates, periodicity, company, project, cost_center, finance_book, include_default_book_entries, accounting dimensions, accumulated_values, show_account_details, selected_view. Presentation currency and grouping are not applied [[E-ACC-BUDGET-322](/kb/rules/e-acc-budget-3/#e-acc-budget-322), [E-ACC-BUDGET-323](/kb/rules/e-acc-budget-3/#e-acc-budget-323), [E-ACC-BUDGET-341](/kb/rules/e-acc-budget-3/#e-acc-budget-341) to [E-ACC-BUDGET-343](/kb/rules/e-acc-budget-3/#e-acc-budget-343)].
- **Columns:** account column and one column per period, plus total; repeated per segment in side-by-side layouts [[E-ACC-BUDGET-362](/kb/rules/e-acc-budget-3/#e-acc-budget-362), [E-ACC-BUDGET-368](/kb/rules/e-acc-budget-3/#e-acc-budget-368) to [E-ACC-BUDGET-370](/kb/rules/e-acc-budget-3/#e-acc-budget-370)].
- **Figures:** account lines from ledger balances, formula lines from other lines, custom lines from registered methods (errors give 0.0), layout lines blank [[E-ACC-BUDGET-356](/kb/rules/e-acc-budget-3/#e-acc-budget-356) to [E-ACC-BUDGET-360](/kb/rules/e-acc-budget-3/#e-acc-budget-360)].
- **Presentation:** bold, italic, colour, negative warning, hide-when-empty (threshold 0.01), account breakdown, chart and spreadsheet styling [[E-ACC-BUDGET-363](/kb/rules/e-acc-budget-3/#e-acc-budget-363) to [E-ACC-BUDGET-366](/kb/rules/e-acc-budget-3/#e-acc-budget-366), [E-ACC-BUDGET-371](/kb/rules/e-acc-budget-3/#e-acc-budget-371), [E-ACC-BUDGET-372](/kb/rules/e-acc-budget-4/#e-acc-budget-372), [E-ACC-BUDGET-375](/kb/rules/e-acc-budget-4/#e-acc-budget-375), [E-ACC-BUDGET-376](/kb/rules/e-acc-budget-4/#e-acc-budget-376), [E-ACC-BUDGET-312](/kb/rules/e-acc-budget-3/#e-acc-budget-312), [E-ACC-BUDGET-320](/kb/rules/e-acc-budget-3/#e-acc-budget-320)].

### Statement of accounts

General Ledger statement with running balance [[E-ACC-BUDGET-259](/kb/rules/e-acc-budget-3/#e-acc-budget-259), [E-ACC-BUDGET-264](/kb/rules/e-acc-budget-3/#e-acc-budget-264)] or Accounts Receivable statement with ageing and future payments [[E-ACC-BUDGET-260](/kb/rules/e-acc-budget-3/#e-acc-budget-260), [E-ACC-BUDGET-265](/kb/rules/e-acc-budget-3/#e-acc-budget-265) to [E-ACC-BUDGET-268](/kb/rules/e-acc-budget-3/#e-acc-budget-268)].

### Dashboards and explanatory links

Budget overrun messages link to ledger, request and order reports [[E-ACC-BUDGET-123](/kb/rules/e-acc-budget-1/#e-acc-budget-123)]; plan and distribution dashboards list linked documents [[E-ACC-BUDGET-205](/kb/rules/e-acc-budget-2/#e-acc-budget-205), [E-ACC-BUDGET-082](/kb/rules/e-acc-budget-1/#e-acc-budget-082)].

## Template files and categories

Templates tied to a module are exported as JSON on update and removed on trash in developer mode [[E-ACC-BUDGET-283](/kb/rules/e-acc-budget-3/#e-acc-budget-283), [E-ACC-BUDGET-284](/kb/rules/e-acc-budget-3/#e-acc-budget-284)]. Account Category definitions used by account filters are exported alongside and merged by name [[E-ACC-BUDGET-285](/kb/rules/e-acc-budget-3/#e-acc-budget-285), [E-ACC-BUDGET-286](/kb/rules/e-acc-budget-3/#e-acc-budget-286)], imported before templates, and only missing templates are installed [[E-ACC-BUDGET-287](/kb/rules/e-acc-budget-3/#e-acc-budget-287) to [E-ACC-BUDGET-289](/kb/rules/e-acc-budget-3/#e-acc-budget-289)]. Renaming a category rewrites filter values in template rows [[E-ACC-BUDGET-349](/kb/rules/e-acc-budget-3/#e-acc-budget-349), [E-ACC-BUDGET-350](/kb/rules/e-acc-budget-3/#e-acc-budget-350)].

## Porting notes

- **Commitment locking:** budget versions are read without and then with row locks in name order; a mismatch raises HTTP 508. Keep the isolation level and lock order through the later writes [[E-ACC-BUDGET-120](/kb/rules/e-acc-budget-1/#e-acc-budget-120)].
- **Overlap check is not serialized**; concurrent inserts can create overlapping budgets [[E-ACC-BUDGET-087](/kb/rules/e-acc-budget-1/#e-acc-budget-087)].
- **Legacy and controller paths differ:** month cutoff leaking into annual checks [[E-ACC-BUDGET-119](/kb/rules/e-acc-budget-1/#e-acc-budget-119)]; warnings can run twice and an early refusal ignores later negative actuals [[E-ACC-BUDGET-135](/kb/rules/e-acc-budget-2/#e-acc-budget-135)]; a batch spanning companies or years uses the first row's context [[E-ACC-BUDGET-128](/kb/rules/e-acc-budget-2/#e-acc-budget-128)]; pending requests have no company filter or zero-divisor guard [[E-ACC-BUDGET-124](/kb/rules/e-acc-budget-1/#e-acc-budget-124), [E-ACC-BUDGET-125](/kb/rules/e-acc-budget-2/#e-acc-budget-125)].
- **Group budgets** do not add up spend across nodes, and multi-year budgets compare one year's spend with the whole amount [[E-ACC-BUDGET-395](/kb/rules/e-acc-budget-4/#e-acc-budget-395), [E-ACC-BUDGET-396](/kb/rules/e-acc-budget-4/#e-acc-budget-396)].
- **Revision** must run cancel and insert in one transaction [[E-ACC-BUDGET-315](/kb/rules/e-acc-budget-3/#e-acc-budget-315)].
- **Subscriptions:** period-end cancellation can double bill [[E-ACC-BUDGET-397](/kb/rules/e-acc-budget-4/#e-acc-budget-397)]; forced runs can bill early [[E-ACC-BUDGET-399](/kb/rules/e-acc-budget-4/#e-acc-budget-399)]; processing an already cancelled subscription with period-end cancellation can fail [[E-ACC-BUDGET-227](/kb/rules/e-acc-budget-2/#e-acc-budget-227)]; no lock or uniqueness between the duplicate check and invoice insert [[E-ACC-BUDGET-224](/kb/rules/e-acc-budget-2/#e-acc-budget-224), [E-ACC-BUDGET-226](/kb/rules/e-acc-budget-2/#e-acc-budget-226)]; trial end can override a requested restart date [[E-ACC-BUDGET-214](/kb/rules/e-acc-budget-2/#e-acc-budget-214)]; proration has no clamp or zero guard [[E-ACC-BUDGET-237](/kb/rules/e-acc-budget-2/#e-acc-budget-237)]; a worker may log against an unset record [[E-ACC-BUDGET-241](/kb/rules/e-acc-budget-2/#e-acc-budget-241)].
- **Dunning:** default flag changes are not serialized [[E-ACC-BUDGET-151](/kb/rules/e-acc-budget-2/#e-acc-budget-151)]; choice among several successors is unordered [[E-ACC-BUDGET-174](/kb/rules/e-acc-budget-2/#e-acc-budget-174)].
- **Statements:** a true result from sending does not mean anyone received mail, and dates advance even when every customer was skipped [[E-ACC-BUDGET-273](/kb/rules/e-acc-budget-3/#e-acc-budget-273), [E-ACC-BUDGET-274](/kb/rules/e-acc-budget-3/#e-acc-budget-274)]; one failing document stops the daily run [[E-ACC-BUDGET-380](/kb/rules/e-acc-budget-4/#e-acc-budget-380)]; a manual call with the scheduler flag also advances dates [[E-ACC-BUDGET-274](/kb/rules/e-acc-budget-3/#e-acc-budget-274)]; a late customer lookup can fill the wrong row [[E-ACC-BUDGET-280](/kb/rules/e-acc-budget-3/#e-acc-budget-280)].
- **Templates:** category file rewrite has no lock and a malformed existing file is overwritten [[E-ACC-BUDGET-286](/kb/rules/e-acc-budget-3/#e-acc-budget-286)]; a filter with JSON true, false or null passes validation but later fails to parse, and a category rename skips it [[E-ACC-BUDGET-299](/kb/rules/e-acc-budget-3/#e-acc-budget-299), [E-ACC-BUDGET-391](/kb/rules/e-acc-budget-4/#e-acc-budget-391)]; a detail line can break the spreadsheet export [[E-ACC-BUDGET-376](/kb/rules/e-acc-budget-4/#e-acc-budget-376)]; the import flag can stay set after an exception [[E-ACC-BUDGET-289](/kb/rules/e-acc-budget-3/#e-acc-budget-289)]; balance queries scale with the whole ledger history without a closing snapshot [[E-ACC-BUDGET-336](/kb/rules/e-acc-budget-3/#e-acc-budget-336)].
- **Bisect:** one shared tree for all users, built before date validation, no cache invalidation [[E-ACC-BUDGET-068](/kb/rules/e-acc-budget-1/#e-acc-budget-068), [E-ACC-BUDGET-071](/kb/rules/e-acc-budget-1/#e-acc-budget-071), [E-ACC-BUDGET-313](/kb/rules/e-acc-budget-3/#e-acc-budget-313)]. A reversed range may not terminate [[E-ACC-BUDGET-069](/kb/rules/e-acc-budget-1/#e-acc-budget-069)].
- **Framework assumptions:** document status lifecycle and submit hooks, request-level caching, permission-bypass flags, after-commit queues, sandboxed template and formula evaluation [[E-ACC-BUDGET-148](/kb/rules/e-acc-budget-2/#e-acc-budget-148), [E-ACC-BUDGET-152](/kb/rules/e-acc-budget-2/#e-acc-budget-152), [E-ACC-BUDGET-298](/kb/rules/e-acc-budget-3/#e-acc-budget-298)].

## Open questions

- Which report extensions keep a numeric sixth result for the bisect summaries [[E-ACC-BUDGET-070](/kb/rules/e-acc-budget-1/#e-acc-budget-070)].
- Which site-specific dimension restrictions the shared form helper installs [[E-ACC-BUDGET-103](/kb/rules/e-acc-budget-1/#e-acc-budget-103)].
- Which address and contact win when several defaults exist [[E-ACC-BUDGET-183](/kb/rules/e-acc-budget-2/#e-acc-budget-183)].
- Which regional overrides add electronic invoice requirements [[E-ACC-BUDGET-184](/kb/rules/e-acc-budget-2/#e-acc-budget-184)].
- Which pricing rule wins when several compete [[E-ACC-BUDGET-201](/kb/rules/e-acc-budget-2/#e-acc-budget-201)].
- Whether anything triggers the payments-app check on Subscription Plan [[E-ACC-BUDGET-206](/kb/rules/e-acc-budget-2/#e-acc-budget-206)].
- Which taxes, defaults, validations and ledger rows the downstream invoice controllers add [[E-ACC-BUDGET-233](/kb/rules/e-acc-budget-2/#e-acc-budget-233), [E-ACC-BUDGET-236](/kb/rules/e-acc-budget-2/#e-acc-budget-236)].
- How account-selection overrides choose the customer account [[E-ACC-BUDGET-258](/kb/rules/e-acc-budget-3/#e-acc-budget-258)].
- How the external reports allocate advances and payment terms [[E-ACC-BUDGET-265](/kb/rules/e-acc-budget-3/#e-acc-budget-265)].
- Which permission check the framework applies to methods called on a document [[E-ACC-BUDGET-316](/kb/rules/e-acc-budget-3/#e-acc-budget-316)].
- Whether comparing group budgets node by node, and one year's spend with a multi-year amount, is intended [[E-ACC-BUDGET-395](/kb/rules/e-acc-budget-4/#e-acc-budget-395), [E-ACC-BUDGET-396](/kb/rules/e-acc-budget-4/#e-acc-budget-396)].
- Whether another validation blocks saving a restarted subscription whose period ends before it starts [[E-ACC-BUDGET-398](/kb/rules/e-acc-budget-4/#e-acc-budget-398)].
- Whether the language literal parser rejects JSON true, false and null was not run [[E-ACC-BUDGET-391](/kb/rules/e-acc-budget-4/#e-acc-budget-391)].
- Whether the reversed-date rebuild really loops in a running system [[E-ACC-BUDGET-069](/kb/rules/e-acc-budget-1/#e-acc-budget-069)]; no test was found for the spreadsheet prefix handling of detail lines [[E-ACC-BUDGET-376](/kb/rules/e-acc-budget-4/#e-acc-budget-376)].

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-budget-1/) | E-ACC-BUDGET-001 to E-ACC-BUDGET-124 |
| [Part 2](/kb/rules/e-acc-budget-2/) | E-ACC-BUDGET-125 to E-ACC-BUDGET-245 |
| [Part 3](/kb/rules/e-acc-budget-3/) | E-ACC-BUDGET-246 to E-ACC-BUDGET-371 |
| [Part 4](/kb/rules/e-acc-budget-4/) | E-ACC-BUDGET-372 to E-ACC-BUDGET-399 |
