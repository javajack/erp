---
title: "A finance team's routine"
description: "What an SME finance team does every day, week, month, quarter and year, with the tax rule behind each step and where each is specified."
sidebar:
  order: 0
---

[core] Finance workflow. Operational inputs follow the [module contract](/modules/module-contract/) or the assigned feed.

A finance team's work is a rhythm, not a list of features. This page sets out what a typical Indian small or medium business does **every day, week, month, quarter and year**, who does it, what the platform and its agents take over, and which tax rule drives each step. It is the index into the detailed pages: every row links to where the process is specified.

Statutory dates below are taken from the audited research and carry claim identifiers; they are the ordinary dates for an ordinary filer on 26 December 2026. Extensions, state differences and special classes exist. In the product, dates come from the [compliance calendar](/compliance/calendar/) pack, never from this page.

## Who does the work

| Role | In a 5-person firm | In a 50-person firm | Mainly uses |
|---|---|---|---|
| Owner or director | Approves payments, watches cash | Approves above limits, reviews monthly numbers | Simple mode, chat, approvals |
| Accountant | Does everything | Leads the team, closes the books | Workbench |
| Billing or receivables executive | The accountant | Raises invoices, chases collections | Workbench, collections worklist |
| Payables executive | The accountant | Enters bills, prepares payment runs | Workbench, bill inbox |
| Cashier or counter staff | Owner or a clerk | Handles cash, deposits, counter billing | Counter |
| Payroll or HR | Outsourced or the accountant | Runs payroll in the payroll module or an outside system | [Payroll and HR module](/modules/payroll-and-hr/), or a feed into the platform |
| External chartered accountant (CA) | Files returns, finalises accounts, audits | Reviews, files, audits | Practice workspace |
| Agents | Do the reading, matching, chasing and preparing | Same, at volume | Review queue |

## The month at a glance

Example: work done in January 2027 for December 2026, for a monthly filer.

~~~mermaid
%%{init: {'gantt': {'leftPadding': 190}}}%%
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d
  title January 2027 for the December 2026 period
  section Every working day
  Bill, collect, enter bills, pay, match the bank :d1, 2027-01-01, 31d
  section People
  Pay December wages by the 7th :milestone, 2027-01-07, 0d
  Provident fund and state insurance by the 15th :milestone, 2027-01-15, 0d
  section Tax deducted and collected
  Deposit December deductions by the 7th :milestone, 2027-01-07, 0d
  Quarterly statements by the 31st :milestone, 2027-01-31, 0d
  section GST
  Outward statement GSTR-1 by the 11th :milestone, 2027-01-11, 0d
  Credit statement GSTR-2B appears on the 14th :milestone, 2027-01-14, 0d
  Match purchases and act on supplier invoices :g1, 2027-01-14, 5d
  Summary return GSTR-3B and payment by the 20th :milestone, 2027-01-20, 0d
  section Books
  Close December :c1, 2027-01-01, 10d
  Management report to the owner :milestone, 2027-01-12, 0d
~~~

| Day (month after the period) | Obligation | Evidence |
|---|---|---|
| 7th | Ordinary non-government deposit of income tax deducted or collected at source for the month, subject to special cases and approved exceptions [review S3-1] (March: by 30 April) | `02-096` `R-WF-004` [review S3-39] |
| 7th | Pay monthly wages | `03-026` |
| 10th | GST deducted or collected at source returns, for the few who must file them (GSTR-7, GSTR-8) | `01-199`, `01-191` |
| 11th | Outward supplies statement GSTR-1, monthly filers (13th after the quarter for quarterly filers) | `01-140` |
| 13th | Invoice furnishing facility for quarterly filers; input service distributor return GSTR-6 | `01-141`, `01-178` |
| 14th | Credit statement GSTR-2B is generated | `01-148` |
| 15th | Provident fund reporting and payment; employees' state insurance filing and payment | `03-070`, `03-089` |
| 20th | Summary return GSTR-3B with payment, monthly filers (22nd or 24th after the quarter by state for quarterly filers) | `01-144`, `01-145`, `01-146` |
| 25th | Monthly tax payment by quarterly filers in the first two months of a quarter | `01-143` |

Sources and full conditions: [GST rules](/evidence/gst-rules/), [direct tax and company law](/evidence/direct-tax-and-company-law/), [payroll and labour rules](/evidence/payroll-and-labour-rules/).

## Every day

For worked examples, see the [sales and receivables scenarios](/workflows/sales-scenarios/) and [purchases and payables scenarios](/workflows/purchase-scenarios/).

| Routine | What a person does today | What the platform and agents do | Tax and control points | Specified in |
|---|---|---|---|---|
| Raise invoices | Types the invoice, picks tax, prints or sends | Drafts from order, e-mail, timesheet or chat; determines tax; registers the invoice where required; sends with payment link | Place of supply, rate, e-invoice registration and its 30-day limit, movement document | [Sales and receivables](/workflows/sales-and-receivables/), [scenario catalogue](/workflows/sales-scenarios/) |
| Record money received | Checks the bank, marks invoices paid | Matches bank credits to open invoices; proposes allocations; records tax deducted by customers | Tax deducted by customer becomes a receivable; advances may carry tax | [Banking and cash](/workflows/banking-and-cash/), [open items](/core/open-items/) |
| Enter supplier bills | Types each bill | Reads bills from mailbox, chat and the tax portal; checks duplicates, registration and arithmetic; codes; decides credit eligibility, reverse charge and withholding | Input credit conditions, blocked credits, reverse charge, withholding rate and threshold | [Purchases and payables](/workflows/purchases-and-payables/), [scenario catalogue](/workflows/purchase-scenarios/) |
| Pay suppliers and expenses | Logs in to the bank, pays one by one | Proposes payments by due date and legal priority; a person approves and releases | Small-supplier payment deadline; withholding split; cash-payment limits | [Purchases and payables](/workflows/purchases-and-payables/#paying) |
| Cash and counter | Counts the till, writes the cash book | Day-close with tender counts, deposit slip, short or excess posting | Cash receipt and payment limits | [Banking and cash](/workflows/banking-and-cash/#cash) |
| Bank reconciliation | Ticks the statement weekly or monthly | Feed arrives daily; matches by rule; leaves only exceptions | Unexplained debits are parked with a task and by default are not booked to expenses while they wait for a bill; booking one earlier is a check at level warn [decision SWEEP-WF-10] | [Banking and cash](/workflows/banking-and-cash/) |
| Dispatch paperwork | Generates movement documents on the portal | Generates with the invoice; warns on distance, validity and vehicle details | Movement document thresholds and validity | [GST pack](/compliance/gst/) |
| Answer questions | Looks up a ledger when the owner calls | Owner asks in chat and gets the figure with proof | None | [Reporting](/workflows/reporting/) |
| Review queue | Not applicable | A person clears what agents proposed: one key per decision | Autonomy limits per agent | [Agent model](/ai/agent-model/) |

## Every week

| Routine | What happens | Tax and control points | Specified in |
|---|---|---|---|
| Collections | Review overdue list; reminders go out; promises and disputes logged | Interest on late payment where terms allow | [Sales and receivables](/workflows/sales-and-receivables/#credit-control-and-collections) |
| Payment run | One approved batch instead of ad-hoc payments | Legal due dates first; withholding computed per bill | [Purchases and payables](/workflows/purchases-and-payables/#paying) |
| Supplier follow-up | Chase suppliers whose invoices are missing from the tax portal | Credit at risk until the supplier reports | [GST pack](/compliance/gst/) |
| Expense claims | Staff submit; manager approves (the default); reimbursed with the run [decision SWEEP-WF-9] | Credit eligibility per receipt | [Expenses](/workflows/expenses-and-reimbursements/) |
| Cash position | Balance, dues in and out for the next two weeks | None | [Budgets and forecasts](/workflows/budgets-and-forecasts/) |
| Exceptions | Unmatched bank lines, unallocated receipts, bills without orders | Suspense must trend to zero | [Period close](/workflows/period-close/) |

## Every month

### Statutory cycle

| Step | When | What happens | Evidence |
|---|---|---|---|
| Deposit tax deducted and collected | Ordinary non-government cycle above, including its March exception [review S3-1] | Liability by section from the withholding ledger; challan created; payment approved by a person; challan reference stored | `02-096` |
| Payroll booking | After the payroll run | Register arrives from the payroll module or by feed; salary, deductions and employer contributions posted; statutory payables set up | [Payroll accounting](/workflows/payroll-accounting/) |
| Provident fund and state insurance | By the 15th | Payables matched to challans from the payroll module or external payroll system | `03-070`, `03-089` |
| Outward statement | By the 11th | Books, e-invoice records and the draft statement compared three ways; differences cleared; a person files | `01-140` |
| Purchase matching | From the 14th | Credit statement fetched; bills matched; accept or reject eligible invoices, or keep them pending where allowed and within the applicable window; ineligible and unmatched credit held back by default, and claiming it anyway is a check at level warn that shows the consequence [decision SWEEP-WF-22] | `01-148` `01-159` `01-259` `01-349` |
| Summary return and payment | By the 20th | Liability, eligible credit, reversals and set-off computed with a full trail; a person approves payment and filing; period locked for tax | `01-144` |
| Small-supplier check | Continuous | Bills nearing the legal payment limit are flagged before the payment run | [Company law pack](/compliance/company-law-and-entities/) |

### Month-end close

| Step | What happens | Specified in |
|---|---|---|
| Cut-off | Invoices and bills dated in the month are in; late arrivals accrued | [Period close](/workflows/period-close/) |
| Reconciliations | Bank, cash, cards and gateways, receivable and payable sub-ledgers to control accounts, tax ledgers to returns, feeds to their sources | [Period close](/workflows/period-close/) |
| Adjustments | Depreciation, prepaid release, deferred revenue release, accruals, provisions, foreign-currency revaluation, loan interest | [Journals](/workflows/journals-and-adjustments/), [fixed assets](/workflows/fixed-assets/) |
| Inter-branch and inter-company | Balances agreed and mismatches cleared | [Inter-branch and inter-company](/multi-entity/inter-branch-and-inter-company/) |
| Review | Variance to last month and budget; unusual entries; open exceptions | [Reporting](/workflows/reporting/) |
| Lock | Period soft-locked, then hard-locked after returns | [Period close](/workflows/period-close/) |
| Report | Profit and loss, balance sheet, cash flow, ageing, branch results to the owner | [Reporting](/workflows/reporting/) |

[review S3-120] At the Income-tax Act 2025 cutover keep trigger, tax year, provision, form and pack version together. For an earlier-of rule, a March 2026 credit followed by April payment remains on its original regime. Test a new April obligation separately. Route corrections back to the original statement and do not deduct again on payment (`02-001`, `02-003`, `02-005`, `R-WF-024`). Show separate queues for old-year filing and current-year deductions.

## Every quarter

| Routine | When | Evidence |
|---|---|---|
| Withholding statements (salary, non-salary, non-resident, collection at source) | 31 July, 31 October, 31 January, 31 May | `02-095`, `03-131` |
| Ordinary quarterly non-salary deduction and collection certificates, with special cases on their own calendar [review S3-1] | 15 August, 15 November, 15 February, 15 June | `02-102`, `02-308` |
| Advance income tax: cumulative 15%, 45%, 75%, 100% | 15 June, 15 September, 15 December, 15 March | `02-124` |
| Quarterly GST filers: outward statement and summary return | 13th; 22nd or 24th by state | `01-140`, `01-144` |
| Composition taxpayers: quarterly payment statement | 18th after the quarter | `01-169` |
| Reconcile tax deducted by customers with the tax-credit statement | After statements are processed | [Withholding pack](/compliance/withholding-tax/#the-receivable-side) |
| Lender statements, covenant checks, board or partner review | As agreed | [Loans and capital](/workflows/loans-and-capital/) |

## Twice a year and every year

| Routine | When | Evidence |
|---|---|---|
| Return for specified companies with micro or small supplier payments pending over 45 days from acceptance or deemed acceptance | 30 April and 31 October | `02-221` `02-223` |
| Central variable dearness allowance check. Track applicable State revisions separately `R-WF-003` [review S3-39] | Before 1 April and 1 October | `03-025` |
| New financial year: numbering series, opening balances, rate and threshold review, turnover tests for the coming year (e-invoicing, audit, filing frequency) | 1 April | [Change playbooks](/adaptability/change-playbooks/) |
| Salary certificates to employees | By 15 June | `03-126` |
| Annual composition return | 30 June | `01-170` |
| DPT-3 for covered non-government companies with deposits or reportable non-deposit transactions | 30 June | `02-185` |
| LLP annual return; LLP statement of account and solvency | 30 May; 30 October | `02-201`, `02-202` |
| Tax audit report where applicable | One month before the return is due (30 September for 31 October, 31 October for 30 November) | `02-132` `02-133` `02-135` |
| Income-tax return, by class of taxpayer | 31 July, 31 August, 31 October or 30 November | `02-135` |
| Company financial statements and annual return after the annual general meeting | Ordinarily within 30 and 60 days respectively. For unadopted statements track provisional filing and a fresh 30 days from the adjourned adoption meeting (`R-WF-005`). For a One Person Company use 180 days after year-end for statements (`R-WF-002`) [review S3-39] | `02-175`, `02-179` |
| GST annual return (exempt for a year with turnover up to ₹2 crore) and reconciliation statement (above ₹5 crore) | 31 December | `01-172`, `01-173` |
| Statutory bonus | Within eight months of year-end | `03-046` |
| Year-end close: stock value from the inventory module or external system, provisions, tax computation, statutory formats, audit support | March to September | [Period close](/workflows/period-close/), [entity packs](/compliance/company-law-and-entities/) |

Which of these apply depends on the entity's profile: a proprietor below the audit limit has a fraction of this list. The calendar is generated from the [entity profile](/compliance/company-law-and-entities/), so each business sees only its own.

## When something happens

Routines triggered by events, not dates.

| Event | What the finance team must do | Platform support |
|---|---|---|
| New customer or supplier | Collect and verify registration, PAN, small-enterprise status, bank details, tax declarations | Registration lookup, duplicate check, withholding profile, bank-detail verification with a cooling period on changes |
| New employee or contractor | Decide salary or contract; set withholding | Party type drives the tax engine |
| New branch, state or registration | Register, set up numbering, decide transfer pricing between registrations | Organisation model; guided setup |
| Turnover nears a threshold | Prepare for registration, e-invoicing, audit or a change of filing frequency | Threshold facts with early warning |
| Fixed asset bought or sold | Capitalise, tag, start book depreciation when available for use (`04-063`); tax on sale | Asset register with tax depreciation, in the [assets module](/modules/assets-and-projects/) or outside it [decision OPUS-13] |
| Loan drawn or repaid | Schedule, interest, lender reporting | Loan schedules |
| Customer disputes or returns | Credit note within the legal window; adjust tax | Lineage to the original invoice; time-limit warning |
| Supplier invoice wrong or missing on the portal | Chase missing invoices. For visible errors, reject or hold pending where allowed and within time (`01-158`, `01-159`, `01-349`); hold credit | Supplier-compliance agent |
| Tax notice or mismatch letter | Assemble documents, reply by the due date | Evidence pack by period and document; task with deadline |
| Law or rate change | Apply from the right date; fix open quotes and recurring invoices | Pack release with a notice of what changes for this business |
| Audit or due diligence | Give the auditor access and schedules | Read-only auditor workspace; audit trail; exports |
| Year-end | Everything in the annual table | Close checklist by entity type |

## How the platform turns routines into a worklist

~~~mermaid
flowchart LR
  P[Entity profile:<br/>type, registrations,<br/>turnover, employees] --> C[Calendar pack]
  C --> O[Obligations with dates]
  T[Checklist templates:<br/>daily, weekly, close] --> W
  O --> W[Today worklist<br/>per person and role]
  E[Events: bank line, bill,<br/>threshold, notice] --> W
  W --> A[Agents prepare]
  A --> R[Review queue]
  R --> D[Done with evidence]
  D --> S[Readiness score<br/>per obligation]
~~~

| Element | Behaviour |
|---|---|
| Today | Each person opens to their own list: what is due, what agents have prepared, what is waiting and on whom |
| Readiness | Each obligation shows how ready it is (for example "summary return: 3 unmatched suppliers, ₹42,000 credit held back, payment not yet approved"). By default open items do not stop a filing: filing with items open is a check at level ask for a reason, and the entity may raise it. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-WF-11] |
| Checklists | Templates for daily close, weekly run, month-end and year-end, tailored by entity profile and editable; each step links to the screen or operation that completes it and records who did it |
| Reminders | To the person responsible, then their backup, then the owner, on in-app and messaging channels |
| Cost of delay | Late fee and interest rules from the pack shown beside an overdue obligation |
| Practice view | A CA sees readiness only for clients and scopes with active grants. Recheck on drill, export and dispatch [review S3-119] |
| Agents | Run the preparatory steps on schedule and stop at the approval the policy requires; filing and payment release always wait for a person |

### Calendar changes

[review S3-2] Keep one obligation per entity, registration, form, period and event where applicable. On a pack change show the old and new due dates, coverage, source and affected reminders. Retain completed work and create linked amendment tasks. Distinguish expected data from fetched data and submitted from acknowledged. A portal outage leaves an ageing task with a retry time and manual evidence route. Warn on missing coverage, including local wage revisions. The chart is a planning example. Compare the close date to statement availability and refresh the provisional management pack after late return evidence. [review S3-119] A delayed statement never proves a nil period.

### Workflow contract

[review S3-3] Apply this contract to every workflow and scenario here, including imports, schedules and callbacks. The same server operation serves the screen, REST and MCP. Business checks default to warn, or ask for a reason when protecting outside interests. Use the stated level for a named exception. Support off, inform, warn, ask for a reason, ask for approval and stop. Only the entity selects stop. Show consequences and the more permissive choice on conflicts. Record actor, delegated principal, time, rule version, result, reason and evidence on each override and keep it open for review. Preserve work with a named provisional value, holding account or pending task when setup is missing.

| Step | Observable result |
|---|---|
| Preview | Return scope, source versions, journal and open-item deltas, tax basis, checks, approval route, next actions and expiring `preview_id`. No number, reservation, message, payment or portal call. Treat document text as data only. |
| Commit | Bind the preview and approvals to amounts, payee, destination, evidence and policy. Check tenant, entity, branch, registration, field and action access and delegated limits again. Preserve separation of duties. A changed basis returns `409 STALE_PREVIEW` and a permitted diff. |
| Replay | Bind `Idempotency-Key` to tenant, entity, operation and canonical input. Return the recorded result within current rights, conflict on changed input. Keep source system and event identity unique even after key expiry. A correction is a new linked event. |
| Race | In a stable key order serialize affected balances, identities and period versions. Recheck under lock and commit document, balanced journal, allocations, audit and outbox together. Never use a nonpositive exchange rate. Use bounded batches, stable cursors and per-item results. A resumed job skips successes. |
| Delivery | Deduplicate event IDs, compare aggregate versions and fetch missing history on gaps. For uncertain external outcomes retain the intent and reconcile by provider reference before retry. Never infer success from a timeout, a file or a screenshot. Only the issuer supplies an acknowledgement. |
| Error | Return [problem details](/ai/api-design/#errors) with `code`, `field`, `rule`, `fix_hints`, `retryable`, `retry_after` and `trace_id`. MCP carries the same structured result. Redact inaccessible objects even on replay. Test simultaneous UI and agent submission, a crash after commit, revoked access and out-of-order callbacks. Each event has one effect. |

A listed exception or override is assigned or closed with `task.review` (POST `exceptions/{id}:review` / `draft.review_task`). It needs the review grant, changes only the task, and emits `exception.reviewed`. A correction is a separate operation. An agent may assign a task or add evidence. A person records the final disposition of an override. Names are in the [operation catalogue](/ai/operation-catalogue/).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| RTN-01 | "Today" worklist per user, built from calendar obligations, checklist steps, events and agent proposals | P0 |
| RTN-02 | Checklist templates for daily, weekly, month-end, quarter-end and year-end, selected by entity profile, editable per tenant | P0 |
| RTN-03 | Each checklist step linked to an operation and completed with recorded evidence | P0 |
| RTN-04 | Readiness score and open items for every statutory obligation | P0 |
| RTN-05 | Escalating reminders with backup owners | P1 |
| RTN-06 | Event-triggered tasks for the cases in "When something happens" | P1 |
| RTN-07 | Practice-wide readiness view across client books | P1 |
| RTN-08 | Agents prepare scheduled work within grant. Default external communication to draft. A scoped standing grant may authorise a specified message under SWEEP-WF-27. Recheck operation, destination, template, expiry and usage limits at dispatch. Only authorised people release payments and filings [review S3-119] | P0 |
