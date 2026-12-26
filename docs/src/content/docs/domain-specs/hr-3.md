---
title: "HR: expense claims, advances, lifecycle and settlement (part 3)"
description: "Employee advances, expense claims, onboarding to separation, employee changes and full and final settlement."
sidebar:
  order: 62
---

## Scope

This part covers employee advances, expense claims, travel and vehicle records, equipment and bank-detail requests, onboarding, separation, promotion, transfer, exit interview, employee reminders and full and final settlement.

The finance core owns the general ledger, open items, payments and tax. This part states what these HR documents post into it. Payroll calculation belongs to the page payroll; this part states what HR hands over: advance recovery, salary revisions and settlement items.

Terms used here:

- **Advance**: money paid to an employee before spending.
- **Claim**: a request to be repaid for spending.
- **Sanctioned amount**: what the approver accepts of a claimed amount.
- **Settlement**: the reconciliation of what is owed both ways when an employee leaves.

## Concepts and records

| Record | Represents | Key data | ERPNext name |
|---|---|---|---|
| Expense type | Class of spend with company account | company, default account | Expense Claim Type ([H-CLAIMS-LIFECYCLE-201](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-201)) |
| Claim | Reimbursement voucher | lines, taxes, advances, payable account, approver, decision | Expense Claim ([H-CLAIMS-LIFECYCLE-145](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-145), [H-CLAIMS-LIFECYCLE-172](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-172)) |
| Claim line | One expense | date, claimed, sanctioned, account, project | Expense Claim Detail ([H-CLAIMS-LIFECYCLE-156](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-156)) |
| Claim tax | Tax or charge | rate or amount, account | Expense Taxes and Charges ([H-CLAIMS-LIFECYCLE-170](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-170)) |
| Claim advance line | Use of one advance payment | paid, unclaimed, returned, allocated | Expense Claim Advance ([H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197)) |
| Advance | Money to be spent | requested, paid, claimed, returned, currency | Employee Advance ([H-CLAIMS-LIFECYCLE-032](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-032), [H-CLAIMS-LIFECYCLE-037](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-037)) |
| Travel request | Trip funding request | purpose, funding, itinerary | Travel Request ([H-CLAIMS-LIFECYCLE-544](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-544)) |
| Vehicle log | Odometer and spending | readings, fuel, service | Vehicle Log ([H-CLAIMS-LIFECYCLE-248](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-248), [H-CLAIMS-LIFECYCLE-250](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-250)) |
| Equipment request | Issue or return an asset | type, asset, decision | Asset Request ([H-CLAIMS-LIFECYCLE-018](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-018), [H-CLAIMS-LIFECYCLE-027](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-027)) |
| Bank change request | New salary account | bank, account, decision | Bank Details Change Request ([H-CLAIMS-LIFECYCLE-029](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-029)) |
| Onboarding and separation | Activity plan with project and tasks | activities, start, status | Employee Onboarding, Employee Separation ([H-CLAIMS-LIFECYCLE-002](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-002)) |
| Plan template | Reusable activities | scope, activities | Onboarding and Separation Templates ([H-CLAIMS-LIFECYCLE-421](/kb/rules/h-claims-lifecycle-4/#h-claims-lifecycle-421)) |
| Promotion | Change of role and pay on a date | property changes, revised pay | Employee Promotion ([H-CLAIMS-LIFECYCLE-116](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-116)) |
| Transfer | Reassignment, possibly across companies | date, new company, new record option | Employee Transfer ([H-CLAIMS-LIFECYCLE-133](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-133)) |
| Exit interview | Departure discussion | date, outcome, questionnaire | Exit Interview ([H-CLAIMS-LIFECYCLE-138](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-138)) |
| Settlement | Exit reconciliation | payables, receivables, assets, status | Full and Final Statement ([H-CLAIMS-LIFECYCLE-221](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-221)) |
| Skill map | One per employee | skills, proficiency | Employee Skill Map ([H-CLAIMS-LIFECYCLE-427](/kb/rules/h-claims-lifecycle-4/#h-claims-lifecycle-427)) |

~~~mermaid
erDiagram
  ADVANCE ||--o{ CLAIM_ADVANCE_LINE : used_by
  CLAIM ||--o{ CLAIM_ADVANCE_LINE : has
  CLAIM ||--o{ CLAIM_LINE : has
  CLAIM ||--o{ JOURNAL_LINE : posts
  SETTLEMENT ||--o{ SETTLEMENT_ITEM : lists
  SETTLEMENT ||--o{ ASSET_LINE : lists
  ONBOARDING ||--|| PROJECT : creates
~~~

## Lifecycles

### Advance status

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Unpaid: submit
  Unpaid --> PartiallyPaid: part payment
  Unpaid --> Paid: full payment
  PartiallyPaid --> Paid: full payment
  Paid --> Claimed: all claimed
  Paid --> Returned: all returned
  Paid --> PartlyClaimedAndReturned: both
  Draft --> Cancelled: discard
  Unpaid --> Cancelled: cancel
~~~

The first matching case wins: Claimed (claimed is positive and equals paid); Returned; Partly Claimed and Returned; Paid (paid equals requested); Partially Paid; Unpaid ([H-CLAIMS-LIFECYCLE-037](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-037)).

### Claim

The approval decision (Draft, Approved, Rejected) is separate from document state. Status is Draft, Submitted, Rejected, Paid, Partially Paid, Unpaid or Cancelled ([H-CLAIMS-LIFECYCLE-172](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-172)).

| Condition on a submitted claim | Status |
|---|---|
| Rejected | Rejected |
| Approved, marked paid immediately, or positive sanction with grand total zero or fully reimbursed | Paid |
| Approved, positive sanction, part reimbursed | Partially Paid |
| Approved, positive sanction, nothing reimbursed | Unpaid |
| Approved, sanction not positive | Submitted |

### Other records

| Record | Transitions and triggers | Effects |
|---|---|---|
| Equipment, bank request | Open to Approved or Rejected; only decided ones submit ([H-CLAIMS-LIFECYCLE-022](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-022)) | Approval allows an asset movement or writes the bank account ([H-CLAIMS-LIFECYCLE-027](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-027), [H-CLAIMS-LIFECYCLE-029](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-029)) |
| Onboarding, separation | Draft, submitted, cancelled; progress Pending, In Process, Completed ([H-CLAIMS-LIFECYCLE-009](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-009)) | Submit creates project and tasks; cancel deletes them ([H-CLAIMS-LIFECYCLE-002](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-002), [H-CLAIMS-LIFECYCLE-007](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-007)) |
| Promotion, transfer | Submit on or after the effective date; cancel ([H-CLAIMS-LIFECYCLE-116](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-116), [H-CLAIMS-LIFECYCLE-133](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-133)) | Writes the employee record and history ([H-CLAIMS-LIFECYCLE-117](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-117), [H-CLAIMS-LIFECYCLE-134](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-134), [H-CLAIMS-LIFECYCLE-135](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-135)) |
| Exit interview | Only Completed submits ([H-CLAIMS-LIFECYCLE-140](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-140)) | Sets and clears the interview date on the employee |
| Settlement | Unpaid, Paid; draft can be discarded to Cancelled ([H-CLAIMS-LIFECYCLE-221](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-221), [H-CLAIMS-LIFECYCLE-238](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-238), [H-CLAIMS-LIFECYCLE-240](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-240)) | Journal submission drives the status |

## Requirements

### Advances

### HR-R-201 Advance request
An advance must refuse an inactive employee, a zero or negative amount, an account in another currency and a non-receivable account. A blank account may default from the company only in company currency; submission is refused when the account is still blank. Design decision: validate the defaulted account too, because the source applies it after validation. ([H-CLAIMS-LIFECYCLE-032](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-032), [H-CLAIMS-LIFECYCLE-033](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-033), [H-CLAIMS-LIFECYCLE-034](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-034), [H-CLAIMS-LIFECYCLE-035](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-035), [H-CLAIMS-LIFECYCLE-036](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-036))

### HR-R-202 Funding and returns
Paid and returned totals must be rebuilt from the advance payment ledger. Paid must not exceed requested (equality allowed); returned must not exceed paid less claimed. Claimed is the sum of allocations on submitted, approved claims. ([H-CLAIMS-LIFECYCLE-040](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-040), [H-CLAIMS-LIFECYCLE-041](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-041), [H-CLAIMS-LIFECYCLE-042](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-042), [H-CLAIMS-LIFECYCLE-043](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-043), [H-CLAIMS-LIFECYCLE-044](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-044), [H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319), [H-CLAIMS-LIFECYCLE-321](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-321))

### HR-R-203 Status and pending amount
Status follows the table above, compared at money precision. The document must show the employee's unpaid advance amount over submitted advances posted on or before its posting date (itself included). ([H-CLAIMS-LIFECYCLE-037](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-037), [H-CLAIMS-LIFECYCLE-045](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-045))

### HR-R-204 Payment of an advance
The system must draft an outgoing payment from a permitted bank or cash account for the outstanding amount, converting with the applicable rates. It posts nothing until submitted by the payment document. ([H-CLAIMS-LIFECYCLE-302](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-302), [H-CLAIMS-LIFECYCLE-303](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-303), [H-CLAIMS-LIFECYCLE-304](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-304), [H-CLAIMS-LIFECYCLE-305](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-305), [H-CLAIMS-LIFECYCLE-306](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-306), [H-CLAIMS-LIFECYCLE-307](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-307))
- The draft is refused without read access to the advance and the funding account, or when no funding account resolves. ([H-CLAIMS-LIFECYCLE-302](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-302), [H-CLAIMS-LIFECYCLE-304](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-304))

### HR-R-205 Returning unused money
The system must support a bank or cash receipt that credits the advance account and debits the bank or cash account, and a salary deduction. The advance states whether unused money is recovered from salary: if so only the salary deduction is offered, otherwise only the bank or cash receipt, and both only while claimed is below paid less returned. Design decision: both must use paid less claimed less returned, because the salary draft ignores returns and takes caller-supplied figures. ([H-CLAIMS-LIFECYCLE-048](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-048), [H-CLAIMS-LIFECYCLE-049](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-049), [H-CLAIMS-LIFECYCLE-050](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-050), [H-CLAIMS-LIFECYCLE-051](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-051), [H-CLAIMS-LIFECYCLE-052](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-052), [H-CLAIMS-LIFECYCLE-053](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-053), [H-CLAIMS-LIFECYCLE-057](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-057), [H-CLAIMS-LIFECYCLE-058](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-058))
- Preparing a receipt needs read access to the advance and journal creation rights. A chosen account that the user may not select, or that is missing, a group, not Bank or Cash, or of another company or currency, is refused. ([H-CLAIMS-LIFECYCLE-049](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-049), [H-CLAIMS-LIFECYCLE-050](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-050))

### HR-R-206 Scheduled recovery
The form must show deductions still scheduled: submitted deductions less returns, not below zero. ([H-CLAIMS-LIFECYCLE-054](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-054))

### HR-R-207 Cancelling an advance
Cancellation must either refuse while payments are linked or, when the unlink setting is on, detach payment references and ledger links. ([H-CLAIMS-LIFECYCLE-046](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-046), [H-CLAIMS-LIFECYCLE-047](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-047))

### Claims

### HR-R-210 Claim checks
A claim must refuse: an inactive employee; a company different from the employee's or the department's; a missing approver when required; a sanction above the claimed amount; a user creating or changing another employee's claim without a role that allows it; and, when self-approval is prevented and no workflow applies, submission by the claimant. ([H-CLAIMS-LIFECYCLE-145](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-145), [H-CLAIMS-LIFECYCLE-146](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-146), [H-CLAIMS-LIFECYCLE-147](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-147), [H-CLAIMS-LIFECYCLE-148](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-148), [H-CLAIMS-LIFECYCLE-149](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-149), [H-CLAIMS-LIFECYCLE-150](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-150), [H-CLAIMS-LIFECYCLE-156](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-156))

### HR-R-211 Currency
Unless multi-currency claims are enabled, the claim and its advances are in company currency at rate 1. Base amounts are the rounded source amount times the rate, rounded again. ([H-CLAIMS-LIFECYCLE-155](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-155), [H-CLAIMS-LIFECYCLE-158](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-158))

### HR-R-212 Totals
Lines are rounded, rejected claims have sanction zero, claimed and sanctioned totals are summed. A tax with a rate is sanctioned total times rate over 100 rounded; otherwise the typed amount. Every rate uses the same sanctioned total (no compounding). Grand total = sanctioned + tax - advances, rounded, with no floor. ([H-CLAIMS-LIFECYCLE-157](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-157), [H-CLAIMS-LIFECYCLE-159](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-159), [H-CLAIMS-LIFECYCLE-170](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-170), [H-CLAIMS-LIFECYCLE-171](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-171))

### HR-R-213 Advance allocation
Allocation lines must be built per payment, oldest first, after claims already made. Each allocation must belong to the employee, be in the claim currency, have a receivable account, a real payment and full payment links, not exceed unclaimed less returned, and in total not exceed sanction plus tax. Only paid advances in the claim currency that still have an open balance are offered, and allocation is proposed up to sanction plus tax in row order ([H-CLAIMS-LIFECYCLE-203](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-203), [H-CLAIMS-LIFECYCLE-213](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-213)). Design decision: a return must be deducted once across an advance's payments, check balances at save time, and refuse negative allocations, because the source does not. ([H-CLAIMS-LIFECYCLE-160](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-160), [H-CLAIMS-LIFECYCLE-161](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-161), [H-CLAIMS-LIFECYCLE-162](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-162), [H-CLAIMS-LIFECYCLE-163](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-163), [H-CLAIMS-LIFECYCLE-164](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-164), [H-CLAIMS-LIFECYCLE-165](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-165), [H-CLAIMS-LIFECYCLE-166](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-166), [H-CLAIMS-LIFECYCLE-193](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-193), [H-CLAIMS-LIFECYCLE-194](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-194), [H-CLAIMS-LIFECYCLE-196](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-196), [H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197), [H-CLAIMS-LIFECYCLE-198](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-198), [H-CLAIMS-LIFECYCLE-203](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-203), [H-CLAIMS-LIFECYCLE-213](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-213))

### HR-R-214 Accounts and dimensions
Each line's account must come from its expense type for the company (refuse if missing), empty accounting dimensions take company defaults, and mandatory ones must be present. ([H-CLAIMS-LIFECYCLE-167](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-167), [H-CLAIMS-LIFECYCLE-169](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-169), [H-CLAIMS-LIFECYCLE-201](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-201), [H-CLAIMS-LIFECYCLE-202](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-202), [H-CLAIMS-LIFECYCLE-591](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-591))
- An expense type mapping is refused when the account belongs to another company or a company is listed twice. ([H-CLAIMS-LIFECYCLE-201](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-201), [H-CLAIMS-LIFECYCLE-202](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-202))
- A dimension value that the account's dimension filter does not allow is refused. ([H-CLAIMS-LIFECYCLE-591](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-591))

A sanctioned amount defaults to the claimed amount when a line is entered and can then be lowered. ([H-CLAIMS-LIFECYCLE-217](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-217))

### HR-R-215 Submission
An undecided claim must not be submitted. Submission updates task and project costs, posts, refreshes reimbursement and advance claimed totals, and creates any exchange journal, in one unit. ([H-CLAIMS-LIFECYCLE-173](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-173), [H-CLAIMS-LIFECYCLE-177](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-177))

### HR-R-216 Ledger posting
Only a positive sanctioned total posts. Every line needs a cost centre. Post:

| Entry | Debit | Credit | Rules |
|---|---|---|---|
| Expenses and taxes | each expense account and tax account, employee named | | [H-CLAIMS-LIFECYCLE-181](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-181), [H-CLAIMS-LIFECYCLE-183](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-183) |
| Residual | | payable account, party employee, for grand total if not zero | [H-CLAIMS-LIFECYCLE-180](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-180) |
| Advances used | | advance account per allocation | [H-CLAIMS-LIFECYCLE-182](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-182) |
| Immediate payment | payable account | account of the payment mode | [H-CLAIMS-LIFECYCLE-184](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-184) |

Rounding differences up to 0.5 in company currency go to a rounding account; larger ones refuse. Closed periods, disabled accounts and freeze dates refuse (users holding the configured exempt role are excepted for closed periods and freeze dates). ([H-CLAIMS-LIFECYCLE-178](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-178), [H-CLAIMS-LIFECYCLE-179](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-179), [H-CLAIMS-LIFECYCLE-580](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-580), [H-CLAIMS-LIFECYCLE-581](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-581), [H-CLAIMS-LIFECYCLE-582](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-582), [H-CLAIMS-LIFECYCLE-585](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-585), [H-CLAIMS-LIFECYCLE-587](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-587), [H-CLAIMS-LIFECYCLE-588](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-588), [H-CLAIMS-LIFECYCLE-590](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-590), [H-CLAIMS-LIFECYCLE-591](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-591))
- A claim marked paid immediately is refused without a payment mode, or without an account for that mode and company. ([H-CLAIMS-LIFECYCLE-178](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-178), [H-CLAIMS-LIFECYCLE-184](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-184))
- Dimensions set to balance automatically add offsetting entries when their values differ across rows. ([H-CLAIMS-LIFECYCLE-580](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-580))

### HR-R-217 Cancellation
Cancellation must reverse the entries, detach payment and journal references, rebuild project and advance totals. Design decision: reverse the stored entries and also reverse the exchange journal, because the source rebuilds rows and leaves the journal submitted. ([H-CLAIMS-LIFECYCLE-175](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-175), [H-CLAIMS-LIFECYCLE-176](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-176), [H-CLAIMS-LIFECYCLE-186](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-186), [H-CLAIMS-LIFECYCLE-593](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-593))
- Cancellation is refused on or before the company freeze date without the allowed role, and when a linked payment cannot be recalculated (it must be cancelled first). ([H-CLAIMS-LIFECYCLE-176](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-176), [H-CLAIMS-LIFECYCLE-186](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-186))

### HR-R-218 Reimbursement
Reimbursed must be recomputed when a Pay-type payment to a party, a journal or an unreconciliation touches the claim: immediate payments count the grand total, otherwise journal net debit plus payment allocations. Outstanding = sanctioned + tax - reimbursed - advances. A journal debit above outstanding must be refused; the limit must apply to all lines together (Design decision: the source checks each line alone). ([H-CLAIMS-LIFECYCLE-189](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-189), [H-CLAIMS-LIFECYCLE-190](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-190), [H-CLAIMS-LIFECYCLE-191](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-191), [H-CLAIMS-LIFECYCLE-192](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-192), [H-CLAIMS-LIFECYCLE-609](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-609), [H-CLAIMS-LIFECYCLE-610](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-610), [H-CLAIMS-LIFECYCLE-611](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-611))
- An allocated payment whose party account differs from the claim payable account is refused, unless advances are booked in a separate party account. ([H-CLAIMS-LIFECYCLE-610](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-610))

### HR-R-219 Exchange difference
When advances were paid at rates that differ from the claim, the system must post the difference between the two rates per advance to the exchange account, payable side opposite. Design decision: sum the differences once each, because the source sums running totals. ([H-CLAIMS-LIFECYCLE-187](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-187), [H-CLAIMS-LIFECYCLE-188](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-188))
- The posting is refused without a company exchange gain or loss account in company currency. ([H-CLAIMS-LIFECYCLE-188](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-188))

### HR-R-220 Approval notices and sharing
The approver is notified of a claim and the employee of the decision; the draft is shared with the current approver only. ([H-CLAIMS-LIFECYCLE-151](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-151), [H-CLAIMS-LIFECYCLE-152](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-152), [H-CLAIMS-LIFECYCLE-153](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-153), [H-CLAIMS-LIFECYCLE-273](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-273))

### Travel and vehicles

### HR-R-221 Travel request
A travel request must require an employee, a travel type and a purpose, record an optional funding type and an itinerary, and refuse an inactive employee. ([H-CLAIMS-LIFECYCLE-247](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-247), [H-CLAIMS-LIFECYCLE-546](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-546), [H-CLAIMS-LIFECYCLE-547](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-547), [H-CLAIMS-LIFECYCLE-549](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-549), [H-CLAIMS-LIFECYCLE-553](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-553))

### HR-R-222 Vehicle log
Readings must not go backwards. Submitting writes the vehicle's last reading; cancelling subtracts the log's distance. A claim drafted from a log is service expenses plus price times fuel quantity, refused at zero or when a claim already exists. Design decision: refuse negative totals and unsubmitted logs, because the source allows them. ([H-CLAIMS-LIFECYCLE-248](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-248), [H-CLAIMS-LIFECYCLE-249](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-249), [H-CLAIMS-LIFECYCLE-250](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-250), [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253))
- Cancelling a log deletes each linked draft claim, or, when the claim has other lines, removes the vehicle lines and the log link. ([H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253))

### HR-R-223 Delivery trip claim
A claim may be drafted from a submitted delivery trip with an employee. ([H-CLAIMS-LIFECYCLE-199](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-199), [H-CLAIMS-LIFECYCLE-641](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-641))
- Drafting is refused without read access to the trip or the right to create the claim. ([H-CLAIMS-LIFECYCLE-199](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-199))

### Requests by employees

### HR-R-230 Request decisions
Equipment and bank requests must refuse an inactive employee, a user-set Cancelled status and a rejection without reason, submit only when decided, and alert HR readers on creation. ([H-CLAIMS-LIFECYCLE-018](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-018), [H-CLAIMS-LIFECYCLE-019](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-019), [H-CLAIMS-LIFECYCLE-020](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-020), [H-CLAIMS-LIFECYCLE-022](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-022), [H-CLAIMS-LIFECYCLE-023](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-023))

### HR-R-231 Equipment movement
A return request requires the employee to hold the asset and no other draft return for it. Only an approved submitted request can produce a movement. Design decision: record the movement on the request and refuse a second one. ([H-CLAIMS-LIFECYCLE-024](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-024), [H-CLAIMS-LIFECYCLE-025](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-025), [H-CLAIMS-LIFECYCLE-026](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-026), [H-CLAIMS-LIFECYCLE-027](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-027))

### HR-R-232 Bank change
Only one draft per employee. Approval sets salary mode to bank and writes bank, account, IBAN (and IFSC where present). Design decision: keep the previous account for reversal and audit, because cancellation restores nothing and an empty IBAN clears the stored one. ([H-CLAIMS-LIFECYCLE-028](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-028), [H-CLAIMS-LIFECYCLE-029](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-029))

### Joining and leaving

### HR-R-240 Boarding plan
Submitting an onboarding or separation must create a project and one task per activity, with dates offset from the start and moved forward past full-day holidays, assigned to the named user and enabled holders of the named role. Only one live onboarding per job offer. Cancel removes them. Design decision: refuse cancellation when tasks have recorded work, because the source deletes all project tasks. ([H-CLAIMS-LIFECYCLE-001](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-001), [H-CLAIMS-LIFECYCLE-002](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-002), [H-CLAIMS-LIFECYCLE-003](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-003), [H-CLAIMS-LIFECYCLE-004](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-004), [H-CLAIMS-LIFECYCLE-005](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-005), [H-CLAIMS-LIFECYCLE-006](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-006), [H-CLAIMS-LIFECYCLE-007](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-007), [H-CLAIMS-LIFECYCLE-060](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-060), [H-CLAIMS-LIFECYCLE-064](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-064), [H-CLAIMS-LIFECYCLE-616](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-616), [H-CLAIMS-LIFECYCLE-617](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-617))
- Submission is refused when a project with the composed name already exists, when an employee lookup finds no holiday list (or an onboarding without employee names none), or when a task ends before it starts or falls outside the project dates (which start at the joining or resignation letter date). ([H-CLAIMS-LIFECYCLE-002](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-002), [H-CLAIMS-LIFECYCLE-005](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-005), [H-CLAIMS-LIFECYCLE-616](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-616))

### HR-R-241 Progress
Status must follow project completion: Pending at zero, In Process between zero and 100, Completed at 100. A direct completion action on an onboarding may mark its activity tasks and project Completed, without running task or project checks. ([H-CLAIMS-LIFECYCLE-009](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-009), [H-CLAIMS-LIFECYCLE-062](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-062), [H-CLAIMS-LIFECYCLE-324](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-324))

### HR-R-242 Creating the employee
An employee may be created from onboarding only when it is submitted and every mandatory activity is Completed or Cancelled. The same gate applies to later employee saves while onboarding is unfinished. On hire, the linked applicant and offer are marked Accepted, unless the offer is Rejected or Cancelled, which only warns. ([H-CLAIMS-LIFECYCLE-061](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-061), [H-CLAIMS-LIFECYCLE-063](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-063), [H-CLAIMS-LIFECYCLE-273](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-273), [H-CLAIMS-LIFECYCLE-275](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-275), [H-CLAIMS-LIFECYCLE-276](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-276))

### HR-R-243 Separation and exit interview
A separation plan drives the leaving checklist. An exit interview requires a relieving date, one live interview per employee, and must be Completed to submit. A questionnaire can be emailed once to selected employees. ([H-CLAIMS-LIFECYCLE-137](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-137), [H-CLAIMS-LIFECYCLE-138](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-138), [H-CLAIMS-LIFECYCLE-139](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-139), [H-CLAIMS-LIFECYCLE-140](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-140), [H-CLAIMS-LIFECYCLE-141](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-141), [H-CLAIMS-LIFECYCLE-142](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-142), [H-CLAIMS-LIFECYCLE-143](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-143))
- Sending is refused without write access to every selected interview, or without both the questionnaire web form and email template in HR settings. ([H-CLAIMS-LIFECYCLE-141](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-141))

### HR-R-244 Approver roles and employee links
Saving an employee with a leave or expense approver must grant that user the matching approver role. Deleting an employee record created by a submitted transfer must clear the transfer's link to it. ([H-CLAIMS-LIFECYCLE-277](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-277), [H-CLAIMS-LIFECYCLE-278](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-278), [H-CLAIMS-LIFECYCLE-279](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-279))

### HR-R-245 Retirement and reminders
Retirement date is birth date plus the configured age (60 when unset). The system must send holiday, birthday and work anniversary reminders under their settings, one failure not stopping others (Design decision: isolate, the source does not). ([H-CLAIMS-LIFECYCLE-282](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-282), [H-CLAIMS-LIFECYCLE-010](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-010), [H-CLAIMS-LIFECYCLE-011](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-011), [H-CLAIMS-LIFECYCLE-012](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-012), [H-CLAIMS-LIFECYCLE-013](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-013), [H-CLAIMS-LIFECYCLE-014](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-014), [H-CLAIMS-LIFECYCLE-015](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-015), [H-CLAIMS-LIFECYCLE-016](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-016), [H-CLAIMS-LIFECYCLE-017](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-017))

### Promotion and transfer

### HR-R-250 Salary preview
For a promotion the system must show the revised pay: a base solved to reach a target annual cost (to 0.01, linear interpolation, else bisection, with iteration limits), or the cost from a base, using the proposed employee attributes, without saving. A warning is raised when the target cannot be met. ([H-CLAIMS-LIFECYCLE-104](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-104), [H-CLAIMS-LIFECYCLE-107](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-107), [H-CLAIMS-LIFECYCLE-108](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-108), [H-CLAIMS-LIFECYCLE-109](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-109), [H-CLAIMS-LIFECYCLE-110](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-110), [H-CLAIMS-LIFECYCLE-111](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-111), [H-CLAIMS-LIFECYCLE-112](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-112), [H-CLAIMS-LIFECYCLE-114](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-114), [H-CLAIMS-LIFECYCLE-115](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-115))
- An inactive employee is refused; the target-salary preview also requires write permission on promotions. ([H-CLAIMS-LIFECYCLE-104](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-104), [H-CLAIMS-LIFECYCLE-115](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-115))

### HR-R-251 Promotion effect
A promotion must not be submitted before its date. Submission writes the property changes, appends history and replaces annual cost when given. A separate step drafts a salary assignment, refusing when the promotion is not submitted or lacks a structure or revised base, when one is already linked, or when a submitted assignment starts on or after the promotion date. Only active employees are offered, the change list clears when the employee changes, and system-controlled fields such as status, cost and marital status cannot be changed this way. Changing the designation on an employee skill map replaces its skills with those of the designation, at full proficiency. ([H-CLAIMS-LIFECYCLE-070](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-070), [H-CLAIMS-LIFECYCLE-105](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-105), [H-CLAIMS-LIFECYCLE-125](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-125), [H-CLAIMS-LIFECYCLE-126](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-126), [H-RECRUIT-PERF-262](/kb/rules/h-recruit-perf-3/#h-recruit-perf-262), [H-RECRUIT-PERF-263](/kb/rules/h-recruit-perf-3/#h-recruit-perf-263), [H-CLAIMS-LIFECYCLE-116](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-116), [H-CLAIMS-LIFECYCLE-117](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-117), [H-CLAIMS-LIFECYCLE-118](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-118), [H-CLAIMS-LIFECYCLE-119](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-119), [H-CLAIMS-LIFECYCLE-120](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-120), [H-CLAIMS-LIFECYCLE-121](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-121), [H-CLAIMS-LIFECYCLE-123](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-123), [H-CLAIMS-LIFECYCLE-597](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-597), [H-CLAIMS-LIFECYCLE-598](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-598))

### HR-R-252 Promotion reversal
Cancellation must restore the previous values and, when the promotion revised it, the cost, and cancel or delete the linked assignment. Design decision: restore from values captured at submission, limited to this employee's history, because the source deletes matching history rows of other employees. ([H-CLAIMS-LIFECYCLE-122](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-122), [H-CLAIMS-LIFECYCLE-123](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-123), [H-CLAIMS-LIFECYCLE-124](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-124))

### HR-R-253 Transfer
A transfer must not be submitted before its date. It either updates the record (resetting company and joining date on a company change) or creates a new record, moves the user (unless the transfer itself sets a different one), and marks the old one Left from the transfer date. A replacement cannot be cancelled while the new record exists. Design decision: preserve original joining date and reverse the user link on cancel, because the source does neither. ([H-CLAIMS-LIFECYCLE-133](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-133), [H-CLAIMS-LIFECYCLE-134](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-134), [H-CLAIMS-LIFECYCLE-135](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-135), [H-CLAIMS-LIFECYCLE-136](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-136))
- On cancellation the employee's company is set back to the transfer's company whenever the new company field differs from it, including when blank. ([H-CLAIMS-LIFECYCLE-136](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-136))

### Full and final settlement

### HR-R-260 Preparing a statement
A statement requires a relieving date and starts Unpaid. It must load withheld salary slips, one line per outstanding advance (paid less claimed less returned, positive only), expected placeholders (gratuity, expense claim, bonus, leave encashment; advance and loan) and assets held. The withheld slips and payable placeholders are added only when the payables table is empty; the Loan line only when lending is installed. Design decision: load the actual open claims, gratuity, encashments, bonuses and loans, because the placeholders are blank. ([H-CLAIMS-LIFECYCLE-221](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-221), [H-CLAIMS-LIFECYCLE-222](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-222), [H-CLAIMS-LIFECYCLE-223](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-223), [H-CLAIMS-LIFECYCLE-224](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-224), [H-CLAIMS-LIFECYCLE-225](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-225), [H-CLAIMS-LIFECYCLE-226](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-226), [H-CLAIMS-LIFECYCLE-227](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-227), [H-CLAIMS-LIFECYCLE-236](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-236), [H-CLAIMS-LIFECYCLE-237](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-237))

### HR-R-261 Totals and submission
Payable total is the sum of payables; receivable is the sum of receivables plus the cost of assets marked for recovery. Submission requires that no item is Unsettled and that every asset marked for return is returned. ([H-CLAIMS-LIFECYCLE-228](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-228), [H-CLAIMS-LIFECYCLE-229](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-229), [H-CLAIMS-LIFECYCLE-230](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-230), [H-CLAIMS-LIFECYCLE-231](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-231))

### HR-R-262 Settlement journal
From a submitted Unpaid statement the system must draft a bank journal: debit payables not paid through salary, credit receivables and recoveries, and one balancing line for the net. Design decision: compute the net from the lines included, attach each line to its source document, and set party only where the account allows, because the source does none of these. ([H-CLAIMS-LIFECYCLE-232](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-232), [H-CLAIMS-LIFECYCLE-233](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-233), [H-CLAIMS-LIFECYCLE-234](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-234), [H-CLAIMS-LIFECYCLE-235](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-235), [H-CLAIMS-LIFECYCLE-245](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-245))

### HR-R-263 Payment status
A submitted journal referencing the statement must mark it Paid and cancellation Unpaid, updating linked gratuity and encashment payment status. Design decision: require the journal to cover the net, because the source ignores amounts. ([H-CLAIMS-LIFECYCLE-238](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-238), [H-CLAIMS-LIFECYCLE-239](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-239))

### HR-R-264 Cancelling a statement
Cancellation must require the journal to be cancelled first. ([H-CLAIMS-LIFECYCLE-642](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-642))

### HR-R-265 Loan closure [with a lending module]
When loans are on the statement, the lending module must accrue interest and repay principal at the statement date, atomically with submission, and reverse on cancel. The source path fails on the first schedule line not yet accrued. ([H-CLAIMS-LIFECYCLE-241](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-241), [H-CLAIMS-LIFECYCLE-242](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-242), [H-CLAIMS-LIFECYCLE-243](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-243), [H-CLAIMS-LIFECYCLE-244](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-244))

## Calculations in full

### Claim with advance and tax

Line claimed 100, sanctioned 100. Tax rate 10%. Advance used 40. Currency is company currency.

1. Tax = 10.00 ([H-CLAIMS-LIFECYCLE-170](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-170)). Grand total = 100 + 10 - 40 = 70 ([H-CLAIMS-LIFECYCLE-171](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-171)).
2. Posting: debit expense 100, debit tax 10; credit payable 70, credit advance 40 ([H-CLAIMS-LIFECYCLE-180](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-180), [H-CLAIMS-LIFECYCLE-181](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-181), [H-CLAIMS-LIFECYCLE-182](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-182), [H-CLAIMS-LIFECYCLE-183](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-183)).
3. Payment of 20 leaves outstanding 100 + 10 - 20 - 40 = 50, status Partially Paid ([H-CLAIMS-LIFECYCLE-190](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-190), [H-CLAIMS-LIFECYCLE-172](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-172)).

The source's settlement lookup deducts reimbursement and advance from grand total, giving 10 instead of 50 ([H-CLAIMS-LIFECYCLE-237](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-237)).

### Advance with two payments

Payments 50 and 50, returned 10, no claims. The source proposes 40 and 40, total 80, though 90 remains ([H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197), [H-CLAIMS-LIFECYCLE-225](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-225)).

### Settlement

Payables: claim 8,000, encashment 6,000. Receivables: advance 3,000, laptop recovery 2,000. Payable total 14,000; receivable total 5,000 ([H-CLAIMS-LIFECYCLE-228](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-228), [H-CLAIMS-LIFECYCLE-229](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-229)). Journal: debit 14,000; credit 3,000 and 2,000; balancing credit 9,000 ([H-CLAIMS-LIFECYCLE-232](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-232), [H-CLAIMS-LIFECYCLE-233](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-233), [H-CLAIMS-LIFECYCLE-234](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-234), [H-CLAIMS-LIFECYCLE-235](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-235)).

## Settings

| Setting (ERPNext) | Effect | Default | Rules |
|---|---|---|---|
| default_employee_advance_account | Domestic advance account | none | [H-CLAIMS-LIFECYCLE-036](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-036) |
| unlink_payment_on_cancellation_of_employee_advance | Detach payments on cancel | off | [H-CLAIMS-LIFECYCLE-046](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-046), [H-RECRUIT-PERF-071](/kb/rules/h-recruit-perf-1/#h-recruit-perf-071) |
| expense_approver_mandatory_in_expense_claim | Approver required | off | [H-CLAIMS-LIFECYCLE-149](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-149), [H-RECRUIT-PERF-067](/kb/rules/h-recruit-perf-1/#h-recruit-perf-067) |
| prevent_self_expense_approval | Claimant cannot submit without a workflow | off | [H-CLAIMS-LIFECYCLE-150](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-150), [H-RECRUIT-PERF-071](/kb/rules/h-recruit-perf-1/#h-recruit-perf-071) |
| enable_multi_currency_expense_claim | Foreign-currency claims | off | [H-CLAIMS-LIFECYCLE-155](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-155), [H-RECRUIT-PERF-071](/kb/rules/h-recruit-perf-1/#h-recruit-perf-071) |
| exchange_gain_loss_account | Exchange differences; company currency | none | [H-CLAIMS-LIFECYCLE-188](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-188) |
| default_expense_claim_payable_account, default_payroll_payable_account | Claim payable, then payroll payable | none | [H-CLAIMS-LIFECYCLE-195](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-195) |
| use_legacy_budget_controller | Skips the new budget check | off | [H-CLAIMS-LIFECYCLE-185](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-185) |
| enable_immutable_ledger | Reversals dated today, originals stay | off | [H-CLAIMS-LIFECYCLE-186](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-186) |
| accounts_frozen_till_date | Blocks entries on or before it | none | [H-CLAIMS-LIFECYCLE-590](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-590) |
| exit_questionnaire_web_form and template | Required to send questionnaires | none | [H-CLAIMS-LIFECYCLE-141](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-141) |
| send_holiday_reminders, frequency | Holiday mail weekly or monthly | on, weekly | [H-CLAIMS-LIFECYCLE-010](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-010), [H-CLAIMS-LIFECYCLE-011](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-011), [H-RECRUIT-PERF-069](/kb/rules/h-recruit-perf-1/#h-recruit-perf-069) |
| send_birthday_reminders, send_work_anniversary_reminders | Daily mails | on | [H-CLAIMS-LIFECYCLE-015](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-015), [H-CLAIMS-LIFECYCLE-016](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-016), [H-RECRUIT-PERF-069](/kb/rules/h-recruit-perf-1/#h-recruit-perf-069) |
| retirement_age | Retirement date | 60 when empty | [H-CLAIMS-LIFECYCLE-282](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-282) |

Defaults cited to H-RECRUIT-PERF rules come from a single-pass package [single pass].

## Architecture-neutral requirements

- Architecture-neutral requirement: claim submission, ledger posting, advance totals and project costs must be atomic. ([H-CLAIMS-LIFECYCLE-173](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-173))
- Architecture-neutral requirement: advance balances and claimable amounts must hold under concurrent claims; the source reads them without a lock. ([H-CLAIMS-LIFECYCLE-165](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-165), [H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197))
- Architecture-neutral requirement: duplicate guards (one onboarding, exit interview, bank request, return request, vehicle claim) must be enforced atomically. ([H-CLAIMS-LIFECYCLE-025](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-025), [H-CLAIMS-LIFECYCLE-028](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-028), [H-CLAIMS-LIFECYCLE-060](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-060), [H-CLAIMS-LIFECYCLE-138](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-138), [H-CLAIMS-LIFECYCLE-250](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-250))
- Architecture-neutral requirement: advance funding figures must be derived from ledger entries, not typed. ([H-CLAIMS-LIFECYCLE-041](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-041))
- Architecture-neutral requirement: history reversal must be scoped to one employee and one change. ([H-CLAIMS-LIFECYCLE-124](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-124))
- Direct writes that bypass validation (discard, onboarding completion, interview date, transfer status, odometer) must be explicit audited transitions. ([H-CLAIMS-LIFECYCLE-062](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-062), [H-CLAIMS-LIFECYCLE-134](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-134), [H-CLAIMS-LIFECYCLE-140](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-140), [H-CLAIMS-LIFECYCLE-249](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-249))

## India

| Item | Source | Rules or claim |
|---|---|---|
| Employee bank and tax identifiers (IFSC, MICR, PAN) added by regional setup [India] | rules | [H-CLAIMS-LIFECYCLE-029](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-029), [H-CLAIMS-LIFECYCLE-259](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-259) |
| Gratuity preset: five-year minimum, 15/26 of pay [India] | rules | [H-CLAIMS-LIFECYCLE-260](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-260) |
| Gratuity needs five continuous years; monthly-rated: 15 days of last wages over 26 per completed year, part year over six months rounds up [India] | research | claim 03-031, claim 03-033 |
| Wages on removal, resignation, dismissal or retrenchment due within two working days, subject to government limits [India] | research | claim 03-027 |
| Leave pay on exit by the second working day; two months on superannuation or death [India] | research | claim 03-040 |
| Retrenchment after a year needs notice or pay in lieu and 15 days average pay per year [India] | research | claim 03-041 |

Gaps: the settlement has no due date, notice pay, retrenchment compensation or statutory time limit, and no tax calculation; gratuity is computed outside this part ([H-CLAIMS-LIFECYCLE-224](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-224), [H-CLAIMS-LIFECYCLE-229](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-229)). Design decision: the new system needs a settlement due date driven by exit reason and alerts, to meet claims 03-027 and 03-040.

## Competing products and user pain points

| Observation | Claim |
|---|---|
| For staff in notice, amounts owed to them use Payable and amounts due from them Receivable | claim 14-048 |
| A departure cancelled after approval has its own event | claim 14-009 |
| Previously exited employees can be rehired | claim 14-049 |
| Reimbursements can go in the current or an upcoming pay run | claim 14-067 |
| Probation periods can differ by employee category, with confirmation workflow | claim 14-029, claim 14-028 |
| Preboarding covers offer rollout, checks and documents | claim 14-007 |

The rules show no rehire flow, probation confirmation or reimbursement through payroll for claims.

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Full advance return deducted on every payment row | Under-allocates | [H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197) |
| Exchange difference sums running totals; zero rows keep old values | Overstated | [H-CLAIMS-LIFECYCLE-187](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-187) |
| Claim cancel leaves the exchange journal submitted | Unbalanced books | [H-CLAIMS-LIFECYCLE-593](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-593) |
| Reversal rows rebuilt, not the originals | Rows differ | [H-CLAIMS-LIFECYCLE-186](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-186) |
| Claim ledger legs carry claim currency as account currency | Wrong for foreign accounts | [H-CLAIMS-LIFECYCLE-179](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-179) |
| Project claim cost sums claim-currency amounts | Mixed currencies | [H-CLAIMS-LIFECYCLE-314](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-314), [H-CLAIMS-LIFECYCLE-315](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-315) |
| Payment draft reads another rate field for claims | No conversion | [H-CLAIMS-LIFECYCLE-303](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-303), [H-CLAIMS-LIFECYCLE-306](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-306) |
| Settlement claim lookup deducts advances twice | Wrong balance | [H-CLAIMS-LIFECYCLE-237](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-237) |
| Settlement journal skips salary-paid lines but balances on all | Unbalanced draft | [H-CLAIMS-LIFECYCLE-232](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-232), [H-CLAIMS-LIFECYCLE-235](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-235) |
| Recovery lines always set a party | Journal fails to submit | [H-CLAIMS-LIFECYCLE-234](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-234) |
| Changing the statement's employee replaces only advance rows | Stale rows | [H-CLAIMS-LIFECYCLE-226](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-226) |
| Submitting a statement forces Recover Cost rows to Owned | Surprising | [H-CLAIMS-LIFECYCLE-231](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-231) |
| Asset scan can repeat rows for one asset | Double recovery | [H-CLAIMS-LIFECYCLE-227](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-227) |
| Loan accrual call fails; repayment value from the last row; cancel fails without a repayment | Does not work | [H-CLAIMS-LIFECYCLE-241](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-241), [H-CLAIMS-LIFECYCLE-243](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-243), [H-CLAIMS-LIFECYCLE-244](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-244) |
| History deletion has no employee filter | Deletes others' rows | [H-CLAIMS-LIFECYCLE-124](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-124) |
| Promotion reversal restores captured pay, not the prior employee value | Wrong pay | [H-CLAIMS-LIFECYCLE-122](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-122) |
| Questionnaire failure message raises an error | Defect | [H-CLAIMS-LIFECYCLE-143](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-143) |
| Drafting a claim from an advance ignores status | Invalid claims | [H-CLAIMS-LIFECYCLE-194](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-194) |
| Return and vehicle-claim drafts trust caller figures or omit fields | Invalid drafts | [H-CLAIMS-LIFECYCLE-048](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-048), [H-CLAIMS-LIFECYCLE-250](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-250) |
| Vehicle cleanup compares translated text | Language dependent | [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253) |
| Onboarding first-name mapping does nothing; notify flag ignored | Dead settings | [H-CLAIMS-LIFECYCLE-063](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-063), [H-CLAIMS-LIFECYCLE-617](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-617) |
| Holiday reminder loop without per-employee error handling | One failure stops all | [H-CLAIMS-LIFECYCLE-013](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-013) |

## Open questions

1. An onboarding checklist with dependencies, mandatory rows and actions exists in the source but cannot run ([H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071), [H-CLAIMS-LIFECYCLE-072](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-072), [H-CLAIMS-LIFECYCLE-073](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-073), [H-CLAIMS-LIFECYCLE-075](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-075), [H-CLAIMS-LIFECYCLE-076](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-076), [H-CLAIMS-LIFECYCLE-085](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-085), confidence medium). Is it wanted?
2. Which budget rules apply to claims? ([H-CLAIMS-LIFECYCLE-185](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-185), confidence medium)
3. Which lending release accepts the accrual call, and what are its journal rules? ([H-CLAIMS-LIFECYCLE-241](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-241), [H-CLAIMS-LIFECYCLE-243](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-243), confidence medium)
4. Which account does the separate party accounting setting pick for references? ([H-CLAIMS-LIFECYCLE-613](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-613), confidence medium)
5. Gratuity calculation, notice period and notice pay are not in these packages. Which page owns them?
6. Rehire, probation and confirmation have no rules.
7. How is a settlement for an employee with negative net (owes money) collected? The journal debits the bank only as a balancing line. ([H-CLAIMS-LIFECYCLE-235](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-235))
8. Expense policy limits per type, grade or day are not in the rules.

## Not covered in this part

The unconnected checklist class ([H-CLAIMS-LIFECYCLE-072](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-072) to [H-CLAIMS-LIFECYCLE-103](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-103)); promotion letter print layouts ([H-CLAIMS-LIFECYCLE-599](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-599), [H-CLAIMS-LIFECYCLE-600](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-600)); company setup, deletion and dashboard extensions ([H-CLAIMS-LIFECYCLE-255](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-255) to [H-CLAIMS-LIFECYCLE-270](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-270), [H-CLAIMS-LIFECYCLE-300](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-300), [H-CLAIMS-LIFECYCLE-301](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-301)); the employee overview dashboard ([H-CLAIMS-LIFECYCLE-280](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-280), [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) to [H-CLAIMS-LIFECYCLE-298](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-298), [H-CLAIMS-LIFECYCLE-322](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-322), [H-CLAIMS-LIFECYCLE-323](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-323)); timesheet and project costing details beyond claim effects ([H-CLAIMS-LIFECYCLE-299](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-299), [H-CLAIMS-LIFECYCLE-314](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-314) to [H-CLAIMS-LIFECYCLE-318](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-318), [H-CLAIMS-LIFECYCLE-614](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-614)); generic payment reference and ledger mechanics beyond those listed ([H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) to [H-CLAIMS-LIFECYCLE-579](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-579), [H-CLAIMS-LIFECYCLE-583](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-583), [H-CLAIMS-LIFECYCLE-584](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-584), [H-CLAIMS-LIFECYCLE-592](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-592), [H-CLAIMS-LIFECYCLE-594](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-594) to [H-CLAIMS-LIFECYCLE-596](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-596), [H-CLAIMS-LIFECYCLE-608](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-608), [H-CLAIMS-LIFECYCLE-612](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-612)); naming, permission grants, and the field filters, currency display and default filling done only by the forms ([H-CLAIMS-LIFECYCLE-204](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-204) to [H-CLAIMS-LIFECYCLE-220](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-220) except where cited). The promotion, transfer and recruitment-adjacent form rules of the single-pass package carry the tag [single pass]. Finance, projects and accounting pages own these.

## Traceability
| Requirement | Rules | Test hint |
|---|---|---|
| HR-R-201 | [H-CLAIMS-LIFECYCLE-032](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-032), [H-CLAIMS-LIFECYCLE-033](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-033), [H-CLAIMS-LIFECYCLE-034](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-034), [H-CLAIMS-LIFECYCLE-035](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-035), [H-CLAIMS-LIFECYCLE-036](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-036) | Foreign-currency advance with no account is refused. Source test: test advance amount must be greater than zero. |
| HR-R-202 | [H-CLAIMS-LIFECYCLE-040](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-040), [H-CLAIMS-LIFECYCLE-041](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-041), [H-CLAIMS-LIFECYCLE-042](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-042), [H-CLAIMS-LIFECYCLE-043](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-043), [H-CLAIMS-LIFECYCLE-044](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-044), [H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319), [H-CLAIMS-LIFECYCLE-321](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-321) | Over-payment refused; return of the whole unclaimed amount accepted. Source test: test paid amount and status. |
| HR-R-203 | [H-CLAIMS-LIFECYCLE-037](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-037), [H-CLAIMS-LIFECYCLE-045](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-045) | Paid 1000, claimed 600, returned 400 gives Partly Claimed and Returned. Source test: test claimed status. |
| HR-R-204 | [H-CLAIMS-LIFECYCLE-302](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-302), [H-CLAIMS-LIFECYCLE-303](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-303), [H-CLAIMS-LIFECYCLE-304](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-304), [H-CLAIMS-LIFECYCLE-305](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-305), [H-CLAIMS-LIFECYCLE-306](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-306), [H-CLAIMS-LIFECYCLE-307](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-307) | Part-paid advance drafts the remainder. Source test: test payment entry against advance. |
| HR-R-205 | [H-CLAIMS-LIFECYCLE-048](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-048), [H-CLAIMS-LIFECYCLE-049](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-049), [H-CLAIMS-LIFECYCLE-050](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-050), [H-CLAIMS-LIFECYCLE-051](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-051), [H-CLAIMS-LIFECYCLE-052](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-052), [H-CLAIMS-LIFECYCLE-053](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-053), [H-CLAIMS-LIFECYCLE-057](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-057), [H-CLAIMS-LIFECYCLE-058](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-058) | Deduction after a part return does not recover twice. Source test: test additional salary based advance repayment flow. |
| HR-R-206 | [H-CLAIMS-LIFECYCLE-054](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-054) | Scheduled 500, returned 200 shows 300. |
| HR-R-207 | [H-CLAIMS-LIFECYCLE-046](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-046), [H-CLAIMS-LIFECYCLE-047](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-047) | With unlinking on, the payment becomes unallocated. Source test: test unlink payment entries. |
| HR-R-210 | [H-CLAIMS-LIFECYCLE-145](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-145), [H-CLAIMS-LIFECYCLE-146](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-146), [H-CLAIMS-LIFECYCLE-147](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-147), [H-CLAIMS-LIFECYCLE-148](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-148), [H-CLAIMS-LIFECYCLE-149](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-149), [H-CLAIMS-LIFECYCLE-150](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-150), [H-CLAIMS-LIFECYCLE-156](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-156) | Sanction above claim refused. Source test: test expense claim partially paid via advance. |
| HR-R-211 | [H-CLAIMS-LIFECYCLE-155](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-155), [H-CLAIMS-LIFECYCLE-158](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-158) | Setting off: a supplied foreign currency is overwritten. Source test: test multicurrency claim. |
| HR-R-212 | [H-CLAIMS-LIFECYCLE-157](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-157), [H-CLAIMS-LIFECYCLE-159](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-159), [H-CLAIMS-LIFECYCLE-170](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-170), [H-CLAIMS-LIFECYCLE-171](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-171) | 100 sanctioned, 10% tax, 40 advance gives 70. Source test: test rejected expense claim. |
| HR-R-213 | [H-CLAIMS-LIFECYCLE-203](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-203), [H-CLAIMS-LIFECYCLE-213](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-213), [H-CLAIMS-LIFECYCLE-160](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-160), [H-CLAIMS-LIFECYCLE-161](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-161), [H-CLAIMS-LIFECYCLE-162](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-162), [H-CLAIMS-LIFECYCLE-163](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-163), [H-CLAIMS-LIFECYCLE-164](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-164), [H-CLAIMS-LIFECYCLE-165](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-165), [H-CLAIMS-LIFECYCLE-166](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-166), [H-CLAIMS-LIFECYCLE-193](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-193), [H-CLAIMS-LIFECYCLE-194](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-194), [H-CLAIMS-LIFECYCLE-196](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-196), [H-CLAIMS-LIFECYCLE-197](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-197), [H-CLAIMS-LIFECYCLE-198](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-198) | Two 50 payments with 10 returned allow 90 in total. Source test: test other employee advances link with claim. |
| HR-R-214 | [H-CLAIMS-LIFECYCLE-167](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-167), [H-CLAIMS-LIFECYCLE-169](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-169), [H-CLAIMS-LIFECYCLE-201](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-201), [H-CLAIMS-LIFECYCLE-202](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-202), [H-CLAIMS-LIFECYCLE-591](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-591), [H-CLAIMS-LIFECYCLE-217](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-217) | Expense type without company account refused. Source test: test accounting dimension mapping. |
| HR-R-215 | [H-CLAIMS-LIFECYCLE-173](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-173), [H-CLAIMS-LIFECYCLE-177](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-177) | Draft decision refused. Source test: test expense claim gl entry. |
| HR-R-216 | [H-CLAIMS-LIFECYCLE-181](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-181), [H-CLAIMS-LIFECYCLE-183](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-183), [H-CLAIMS-LIFECYCLE-180](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-180), [H-CLAIMS-LIFECYCLE-182](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-182), [H-CLAIMS-LIFECYCLE-184](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-184), [H-CLAIMS-LIFECYCLE-178](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-178), [H-CLAIMS-LIFECYCLE-179](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-179), [H-CLAIMS-LIFECYCLE-580](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-580), [H-CLAIMS-LIFECYCLE-581](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-581), [H-CLAIMS-LIFECYCLE-582](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-582), [H-CLAIMS-LIFECYCLE-585](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-585), [H-CLAIMS-LIFECYCLE-587](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-587), [H-CLAIMS-LIFECYCLE-588](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-588), [H-CLAIMS-LIFECYCLE-590](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-590), [H-CLAIMS-LIFECYCLE-591](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-591) | Debits 110 equal credits 70 plus 40. Source test: test expense claim gl entry. |
| HR-R-217 | [H-CLAIMS-LIFECYCLE-175](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-175), [H-CLAIMS-LIFECYCLE-176](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-176), [H-CLAIMS-LIFECYCLE-186](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-186), [H-CLAIMS-LIFECYCLE-593](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-593) | Cancel a claim with exchange difference: net ledger zero. Source test: test claimed status. |
| HR-R-218 | [H-CLAIMS-LIFECYCLE-189](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-189), [H-CLAIMS-LIFECYCLE-190](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-190), [H-CLAIMS-LIFECYCLE-191](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-191), [H-CLAIMS-LIFECYCLE-192](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-192), [H-CLAIMS-LIFECYCLE-609](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-609), [H-CLAIMS-LIFECYCLE-610](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-610), [H-CLAIMS-LIFECYCLE-611](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-611) | Two lines of 40 against 50 outstanding refused. Source test: test expense claim status as payment from journal entry. |
| HR-R-219 | [H-CLAIMS-LIFECYCLE-187](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-187), [H-CLAIMS-LIFECYCLE-188](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-188) | Differences 2 and 3 post 5, not 7. Source test: test advance claim multicurrency gain loss. |
| HR-R-220 | [H-CLAIMS-LIFECYCLE-151](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-151), [H-CLAIMS-LIFECYCLE-152](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-152), [H-CLAIMS-LIFECYCLE-153](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-153), [H-CLAIMS-LIFECYCLE-273](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-273) | Changing the approver removes the old share. Source test: test expense approver perms. |
| HR-R-221 | [H-CLAIMS-LIFECYCLE-247](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-247), [H-CLAIMS-LIFECYCLE-546](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-546), [H-CLAIMS-LIFECYCLE-547](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-547) | Inactive traveller refused. |
| HR-R-222 | [H-CLAIMS-LIFECYCLE-248](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-248), [H-CLAIMS-LIFECYCLE-249](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-249), [H-CLAIMS-LIFECYCLE-250](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-250), [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253) | Second claim for one log refused. Source test: test make vehicle log and syncing of odometer value. |
| HR-R-223 | [H-CLAIMS-LIFECYCLE-199](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-199), [H-CLAIMS-LIFECYCLE-641](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-641) | Trip without employee offers no claim. Source test: test expense claim against delivery trip. |
| HR-R-230 | [H-CLAIMS-LIFECYCLE-018](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-018), [H-CLAIMS-LIFECYCLE-019](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-019), [H-CLAIMS-LIFECYCLE-020](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-020), [H-CLAIMS-LIFECYCLE-022](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-022), [H-CLAIMS-LIFECYCLE-023](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-023) | Rejection with blank reason refused. Source test: test discarded request is closed. |
| HR-R-231 | [H-CLAIMS-LIFECYCLE-024](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-024), [H-CLAIMS-LIFECYCLE-025](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-025), [H-CLAIMS-LIFECYCLE-026](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-026), [H-CLAIMS-LIFECYCLE-027](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-027) | Non-custodian return refused. Source test: test return needs the asset held. |
| HR-R-232 | [H-CLAIMS-LIFECYCLE-028](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-028), [H-CLAIMS-LIFECYCLE-029](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-029) | Approval updates the employee with version history. Source test: test one open request per employee. |
| HR-R-240 | [H-CLAIMS-LIFECYCLE-001](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-001), [H-CLAIMS-LIFECYCLE-002](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-002), [H-CLAIMS-LIFECYCLE-003](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-003), [H-CLAIMS-LIFECYCLE-004](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-004), [H-CLAIMS-LIFECYCLE-005](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-005), [H-CLAIMS-LIFECYCLE-006](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-006), [H-CLAIMS-LIFECYCLE-007](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-007), [H-CLAIMS-LIFECYCLE-060](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-060), [H-CLAIMS-LIFECYCLE-064](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-064), [H-CLAIMS-LIFECYCLE-616](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-616), [H-CLAIMS-LIFECYCLE-617](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-617) | Start on a holiday moves to the next working day. Source test: test employee onboarding incomplete task. |
| HR-R-241 | [H-CLAIMS-LIFECYCLE-009](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-009), [H-CLAIMS-LIFECYCLE-062](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-062), [H-CLAIMS-LIFECYCLE-324](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-324) | One task of two done gives In Process. Source test: test employee separation. |
| HR-R-242 | [H-CLAIMS-LIFECYCLE-061](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-061), [H-CLAIMS-LIFECYCLE-063](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-063), [H-CLAIMS-LIFECYCLE-273](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-273), [H-CLAIMS-LIFECYCLE-275](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-275), [H-CLAIMS-LIFECYCLE-276](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-276) | Open mandatory task blocks creation. Source test: test employee onboarding incomplete task. |
| HR-R-243 | [H-CLAIMS-LIFECYCLE-137](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-137), [H-CLAIMS-LIFECYCLE-138](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-138), [H-CLAIMS-LIFECYCLE-139](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-139), [H-CLAIMS-LIFECYCLE-140](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-140), [H-CLAIMS-LIFECYCLE-141](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-141), [H-CLAIMS-LIFECYCLE-142](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-142), [H-CLAIMS-LIFECYCLE-143](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-143) | Second live interview refused. Source test: test relieving date validation. |
| HR-R-244 | [H-CLAIMS-LIFECYCLE-277](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-277), [H-CLAIMS-LIFECYCLE-278](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-278), [H-CLAIMS-LIFECYCLE-279](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-279) | Named leave approver gains the role. Source test: test hr can set approvers. |
| HR-R-245 | [H-CLAIMS-LIFECYCLE-282](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-282), [H-CLAIMS-LIFECYCLE-010](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-010), [H-CLAIMS-LIFECYCLE-011](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-011), [H-CLAIMS-LIFECYCLE-012](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-012), [H-CLAIMS-LIFECYCLE-013](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-013), [H-CLAIMS-LIFECYCLE-014](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-014), [H-CLAIMS-LIFECYCLE-015](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-015), [H-CLAIMS-LIFECYCLE-016](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-016), [H-CLAIMS-LIFECYCLE-017](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-017) | Born 29 February gives a defined retirement date. |
| HR-R-250 | [H-CLAIMS-LIFECYCLE-104](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-104), [H-CLAIMS-LIFECYCLE-107](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-107), [H-CLAIMS-LIFECYCLE-108](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-108), [H-CLAIMS-LIFECYCLE-109](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-109), [H-CLAIMS-LIFECYCLE-110](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-110), [H-CLAIMS-LIFECYCLE-111](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-111), [H-CLAIMS-LIFECYCLE-112](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-112), [H-CLAIMS-LIFECYCLE-114](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-114), [H-CLAIMS-LIFECYCLE-115](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-115) | Target cost reached within 0.01. Source test: test employee email is fetched for the letter. |
| HR-R-251 | [H-CLAIMS-LIFECYCLE-070](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-070), [H-CLAIMS-LIFECYCLE-105](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-105), [H-CLAIMS-LIFECYCLE-125](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-125), [H-CLAIMS-LIFECYCLE-126](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-126), [H-RECRUIT-PERF-262](/kb/rules/h-recruit-perf-3/#h-recruit-perf-262), [H-RECRUIT-PERF-263](/kb/rules/h-recruit-perf-3/#h-recruit-perf-263), [H-CLAIMS-LIFECYCLE-116](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-116), [H-CLAIMS-LIFECYCLE-117](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-117), [H-CLAIMS-LIFECYCLE-118](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-118), [H-CLAIMS-LIFECYCLE-119](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-119), [H-CLAIMS-LIFECYCLE-120](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-120), [H-CLAIMS-LIFECYCLE-121](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-121), [H-CLAIMS-LIFECYCLE-123](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-123), [H-CLAIMS-LIFECYCLE-597](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-597), [H-CLAIMS-LIFECYCLE-598](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-598) | Future promotion refused; second assignment refused. Source test: test current salary comes from assignment. |
| HR-R-252 | [H-CLAIMS-LIFECYCLE-122](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-122), [H-CLAIMS-LIFECYCLE-123](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-123), [H-CLAIMS-LIFECYCLE-124](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-124) | Cancel leaves other employees' history intact. Source test: test button opens unsaved assignment and cancel cancels it. |
| HR-R-253 | [H-CLAIMS-LIFECYCLE-133](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-133), [H-CLAIMS-LIFECYCLE-134](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-134), [H-CLAIMS-LIFECYCLE-135](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-135), [H-CLAIMS-LIFECYCLE-136](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-136) | New-record transfer marks the old record Left. Source test: test submit before transfer date. |
| HR-R-260 | [H-CLAIMS-LIFECYCLE-221](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-221), [H-CLAIMS-LIFECYCLE-222](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-222), [H-CLAIMS-LIFECYCLE-223](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-223), [H-CLAIMS-LIFECYCLE-224](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-224), [H-CLAIMS-LIFECYCLE-225](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-225), [H-CLAIMS-LIFECYCLE-226](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-226), [H-CLAIMS-LIFECYCLE-227](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-227), [H-CLAIMS-LIFECYCLE-236](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-236), [H-CLAIMS-LIFECYCLE-237](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-237) | Advance with a return shows the remaining balance. Source test: test check bootstraped data asset movement and jv creation. |
| HR-R-261 | [H-CLAIMS-LIFECYCLE-228](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-228), [H-CLAIMS-LIFECYCLE-229](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-229), [H-CLAIMS-LIFECYCLE-230](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-230), [H-CLAIMS-LIFECYCLE-231](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-231) | One Unsettled item blocks submission. Source test: test asset cost. |
| HR-R-262 | [H-CLAIMS-LIFECYCLE-232](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-232), [H-CLAIMS-LIFECYCLE-233](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-233), [H-CLAIMS-LIFECYCLE-234](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-234), [H-CLAIMS-LIFECYCLE-235](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-235), [H-CLAIMS-LIFECYCLE-245](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-245) | Payables 10,000 and receivables 3,000 credit bank 7,000. Source test: test journal entry. |
| HR-R-263 | [H-CLAIMS-LIFECYCLE-238](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-238), [H-CLAIMS-LIFECYCLE-239](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-239) | Partial journal does not mark Paid. |
| HR-R-264 | [H-CLAIMS-LIFECYCLE-642](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-642) | Cancel with a submitted journal refused. |
| HR-R-265 | [H-CLAIMS-LIFECYCLE-241](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-241), [H-CLAIMS-LIFECYCLE-242](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-242), [H-CLAIMS-LIFECYCLE-243](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-243), [H-CLAIMS-LIFECYCLE-244](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-244) | Cancel restores the loan balance. |
