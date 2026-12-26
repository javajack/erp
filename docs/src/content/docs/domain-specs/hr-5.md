---
title: "HR: expense claims, advances, lifecycle and settlement (part 5: further requirements for entry, payments, onboarding and the employee overview)"
description: "Additional requirements for claim entry, employee payments, onboarding checklists, promotion entry, company setup and the employee overview."
sidebar:
  order: 64
---

This part completes the earlier parts for expense claims, advances, full and final settlement and employee lifecycle. It adds only behaviour that hr.md to hr-4.md do not state completely, and it uses the terms of hr-3.md. Where the source performs a step only in a form, the step is marked "form". Design decision: any rule that protects stored data must also be enforced by the server, because a direct call bypasses a form.

## Requirements

### Numbers

### HR-R-401 Numeric conversion and rounding

Server conversion to a number must remove commas from text and give zero for null or a failed conversion. It rounds only when a precision is given ([H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030)). The method is the explicit one, else the system setting, else legacy banker; an unknown method is an error, not zero ([H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030)).

| Method | Steps | Rules |
|---|---|---|
| Legacy banker | scale by 10^precision, round to 8 decimals, round to nearest; an exact half goes to even at precision 0 and toward positive infinity otherwise; unscale | [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) |
| Banker | scale the magnitude, round to 12 places; tolerance = 2^(log2(scaled) - 52); when the tolerance is below half, a fraction strictly within it of one half is a tie and goes to even; else nearest with ties to even; restore scale and sign; zero stays zero | [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) |
| Commercial | move one binary spacing away from zero, then round to the precision; a finite value whose spacing is at least a quarter of the step is instead quantized exactly in decimal, ties away from zero; zero stays zero | [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) |

### HR-R-402 Field precision

For Currency, Float and Percent fields an explicit non-zero field precision applies. Otherwise a Currency field uses the configured currency precision when set, else the number format precision (the currency's own format when that setting is on). Other numeric fields use the float precision, else 3. A missing or unsupported field has no precision ([H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031)). Setting: use number format from currency ([H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031)).

### Advances

### HR-R-403 Discarding a draft advance

Discarding a draft advance must set the status to Cancelled and recompute no amount ([H-CLAIMS-LIFECYCLE-038](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-038)).

### HR-R-404 Advance choices (form)

Only Active employees are offered. The advance account must be a non-group receivable account under the asset root, of the selected company and currency ([H-CLAIMS-LIFECYCLE-056](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-056)).

### Claim entry

### HR-R-405 Defaults and self-approval on a claim (form)

- A draft asks whether an approver is mandatory and, if so, requires one ([H-CLAIMS-LIFECYCLE-206](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-206)).
- The paying mode is required exactly when "paid immediately" is chosen ([H-CLAIMS-LIFECYCLE-206](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-206)).
- On a new claim, a blank employee is filled from the signed-in user's employee, and a blank payable account from the company default (only with a company, and only if still blank when the answer arrives) ([H-CLAIMS-LIFECYCLE-206](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-206)).
- On a clean draft without a workflow, when self-approval is prevented and the claimant is the signed-in employee, the decision is read only and the main action is Save, not Submit ([H-CLAIMS-LIFECYCLE-206](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-206)).
- Settings: expense approver mandatory; multi-currency claims ([H-CLAIMS-LIFECYCLE-206](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-206)).

### HR-R-406 Claim currency and rate (form)

- With multi-currency off, hide currency fields; on drafts set the company currency (of the chosen or default company) and rate 1 ([H-CLAIMS-LIFECYCLE-208](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-208)). Base header totals are shown only when the currencies differ ([H-CLAIMS-LIFECYCLE-208](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-208)).
- On a new claim or a currency change with a currency set: company currency gives rate 1. Otherwise the rate from claim to company currency is looked up as of today and stored; no buying or selling side is used ([H-CLAIMS-LIFECYCLE-209](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-209)).
- Lookup order: the latest stored direct rate (by date, then name, newest first), else the reciprocal of a non-zero reverse rate. Unless stale rates are allowed, a stored rate must be dated strictly after today less the stale days (both directions). If none and retrieval is disabled the rate is 0, and pegged ratios are then not applied ([H-CLAIMS-LIFECYCLE-209](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-209)).
- Refusals: unknown currency; invalid date ([H-CLAIMS-LIFECYCLE-209](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-209)).

### HR-R-407 Fallback currency quotation

When no stored rate exists and retrieval is enabled ([H-CLAIMS-LIFECYCLE-210](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-210)):

1. With pegging enabled and both currencies pegged: rate = destination ratio / source ratio x the base-pair rate (1 when the bases are equal).
2. When one currency is pegged directly to the other, use the peg ratio for a pegged source and its reciprocal for a pegged destination.
3. Otherwise use the cache for date and pair, else call the configured provider (default timeout 10 seconds). Only a positive finite number that is not a boolean is accepted and cached for 21,600 seconds.
4. For pegged currencies the lookup of step 3 uses the underlying currencies; check the result is positive and finite again, then multiply by the destination ratio and divide by the source ratio where they apply.

A non-system user may not trigger the external call. Other failures are logged, ask for a manual rate and give 0 ([H-CLAIMS-LIFECYCLE-210](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-210)). Design decision: refuse to save a claim with rate 0.

### HR-R-408 Expense row defaults

- Changing the expense type: without a company, clear the type and ask for the company; fill a blank description from the type; replace account and cost centre from the company mapping ([H-CLAIMS-LIFECYCLE-216](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-216)).
- The defaults request needs read access to claim types and selection access to the company. It returns the mapped account and the company cost centre (empty for no company) ([H-CLAIMS-LIFECYCLE-168](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-168)).
- With no default account for the company the whole request is refused, asking for the account on the expense type; no cost centre is returned ([H-CLAIMS-LIFECYCLE-637](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-637)).
- Changing the company updates the accounting dimensions, retries the payable default on a new claim, resets the currency only when multi-currency is off, and overwrites account and cost centre on every typed row for which a result returns ([H-CLAIMS-LIFECYCLE-214](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-214)). Design decision: apply each reply to its own row; the source can write replies onto the last row ([H-CLAIMS-LIFECYCLE-214](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-214)).

### HR-R-409 Loading advances into a claim (form)

- Changing to a non-empty employee must clear the advance rows and copy every candidate returned: advance, date, account, paid, unclaimed, returned, allocated, rate and payment reference. Clearing the employee alone does not clear rows ([H-CLAIMS-LIFECYCLE-215](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-215)).
- Choosing one advance by hand: ask for the employee first; without one clear all rows. Use only the first payment returned for that advance. Convert paid and unclaimed at the returned rate and allocation at the claim rate. An empty result removes the row and reports that the advance belongs to another employee ([H-CLAIMS-LIFECYCLE-218](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-218)).
- Design decision: load every payment of the chosen advance, and clear rows when the employee is cleared.

### HR-R-410 Editing claim taxes (form)

A blank description is taken from the account name without its last " - " segment. Changing the rate overwrites the tax amount with sanctioned total x rate / 100, including a typed amount. Each tax row total = sanctioned total + tax, and the tax total is the sum of taxes; the form does not round ([H-CLAIMS-LIFECYCLE-219](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-219)). The server computation of HR-R-212 is authoritative and rounds ([H-CLAIMS-LIFECYCLE-219](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-219)).

### HR-R-411 Totals shown before saving (form)

On validation the form sums claimed and sanctioned amounts and rounds each total at its precision. It converts row amounts, sanctions and allocations at the claim rate and unclaimed amounts at the advance rate. Grand total = sanctioned + taxes - advances. base = round(round(amount, source precision) x rate, base precision); an undefined row rate uses the header rate ([H-CLAIMS-LIFECYCLE-211](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-211)). Browser rounding treats empty as zero and follows the system method (legacy banker when unset); its tie tests differ in detail from HR-R-401 ([H-CLAIMS-LIFECYCLE-212](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-212)). Design decision: compute all stored figures on the server and only display them on the client.

### HR-R-412 Discarding a draft claim

Discarding must set both status and approval status to Cancelled, whatever has been reimbursed ([H-CLAIMS-LIFECYCLE-154](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-154)).

### HR-R-413 Actions offered on a claim (form)

| Action | Condition |
|---|---|
| Create payment | Submitted, status not Paid, approval not Rejected, user may create payments |
| Show exchange journals | Claim has advance rows and a non-zero exchange total |
| Show general ledger | Not a draft and not rejected; cancelled entries only for a cancelled claim |
| Show employee payments | Saved, submitted, whole-number part of reimbursed above 0, user may read payments |

([H-CLAIMS-LIFECYCLE-207](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-207))

### HR-R-414 Reposting changed dimensions

After a submitted claim is edited, the system must compare accounting dimensions, cost centre and project on the header, then row by row (by position) on taxes (also the tax account) and expenses. On a difference, claims must be among the document types allowed for reposting, else refuse and ask to enable it; then create and submit a ledger repost for the company and claim ([H-CLAIMS-LIFECYCLE-174](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-174)). The source does not compare extra trailing rows and can fail when earlier rows were removed ([H-CLAIMS-LIFECYCLE-174](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-174)). Design decision: match rows by identity.

### HR-R-415 Cleaning references when a claim is deleted

On deletion, after repost cleanup, the system must remove the claim's allocations from unreconciliation records, cancel submitted unreconciliation records for the claim and delete all of them, and delete the non-submitted serial or batch bundles and all batches that reference it ([H-CLAIMS-LIFECYCLE-595](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-595)).

### HR-R-416 Signs of ledger amounts

For each pair of debit and credit (company, account and transaction currency separately) ([H-CLAIMS-LIFECYCLE-586](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-586)):

1. Two equal negative sides both become positive.
2. A negative debit is moved to credit (credit = credit - debit, debit = 0).
3. A still-negative credit is moved to debit.
4. Netting the two sides happens only when net posting is requested; claim rows never request it.

### HR-R-417 Dimensions on the rounding line

If accounting dimensions exist and all are defined on the voucher, copy the voucher's header values to the rounding line. Otherwise take only non-empty company defaults whose "required" setting matches the rounding account's report type (profit and loss, or balance sheet) ([H-CLAIMS-LIFECYCLE-589](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-589)).

### Paying employee documents

### HR-R-418 References on a payment to an employee

- Form: for an Employee party offer Expense Claim, Employee Advance, Leave Encashment and Journal Entry. Gratuity is accepted by the server but not offered ([H-CLAIMS-LIFECYCLE-653](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-653)).
- Only submitted documents of the payment company. Claims and encashments must belong to the party; claims not already paid immediately; encashments Unpaid; advances Unpaid or Partially Paid. The advance picker is not filtered by employee; the server party check refuses a mismatch ([H-CLAIMS-LIFECYCLE-653](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-653)).
- Reference details require read access to the document (refused otherwise). Claims, advances, gratuity and encashments use the employee-specific lookup (HR-R-419, HR-R-420). Other types re-check access and use the standard lookup: dunning uses its amount and rate 1, submitted journals the party balance, a reverse payment the party-side rate or 1, invoices and orders include the party account ([H-CLAIMS-LIFECYCLE-310](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-310)).

### HR-R-419 Outstanding balance of an employee document

The lookup returns due date, total, outstanding and exchange rate only, in the document's company currency (else the company default) ([H-CLAIMS-LIFECYCLE-311](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-311)):

| Document | Outstanding |
|---|---|
| Expense claim | sanctioned + taxes - reimbursed - advances, rounded at grand total precision |
| Employee advance | requested - paid, times the rate only when the party account currency differs from the advance currency |
| Gratuity | amount - paid |
| Leave encashment | encashment amount - paid |
| Other | total - advance paid |

Only the advance balance is converted ([H-CLAIMS-LIFECYCLE-311](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-311)).

### HR-R-420 Total and rate of an employee reference

([H-CLAIMS-LIFECYCLE-312](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-312))

- Total: claim sanctioned + taxes; encashment amount; gratuity amount; advance requested amount, multiplied by the advance rate when the party account currency differs.
- Rate: the document rate for advances; 1 when all three currencies agree.
- A zero or empty total falls back to the base grand total with rate 1 for a company-currency party account, else the grand total. A zero or empty rate falls back to the document conversion rate, else the party-to-company quote at the posting date.

### HR-R-421 Allocating a chosen reference (form)

When a reference is chosen, the system must fetch its details (using the paid-from currency for Receive, the paid-to currency otherwise), copy them to the row and set allocated = minimum(unallocated amount of the payment, outstanding of the row) ([H-CLAIMS-LIFECYCLE-650](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-650)).

### HR-R-422 Base amounts of allocations

For an outgoing payment ([H-CLAIMS-LIFECYCLE-308](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-308)):

1. Convert each non-zero allocation at the target rate, rounded at base paid precision.
2. For references other than the registered advance types (including Leave Encashment, Gratuity and Employee Advance) record the exchange difference against conversion at the reference rate (1 when empty), rounded the same way.
3. Sum transaction and converted allocations, take absolute values and round at each total's precision.
4. remainder = base received - non-exchange deductions - base allocation - included base taxes (Add taxes positive, other included taxes negative).
5. unallocated = round(max(remainder, 0) / target rate) in party currency.

### HR-R-423 Payment difference and exchange deduction

([H-CLAIMS-LIFECYCLE-309](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-309))

- exchange amount = round(base paid - base received) at the deduction precision. Remove extra exchange deduction rows, and the first one too when the amount is zero; else update the first or add one with the company exchange account and cost centre.
- difference = base paid - base allocation - unallocated x target rate - included taxes - all deductions + rounding correction, rounded at its precision.
- correction = unallocated x target rate - raw base remainder, rounded at difference precision; suppressed when positive before rounding and total allocation exceeds the rounded available payment.
- A missing exchange account or cost centre warns on a draft and refuses on submission.

### HR-R-424 Open-item (payment ledger) entries

For each general ledger row of an expense claim on a receivable or payable account of the company the system must write an open-item entry ([H-CLAIMS-LIFECYCLE-320](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-320)):

- amount (company and account currency) = debit - credit for receivable, credit - debit for payable;
- carry party, project, cost centre, finance book, posting and due dates, currency, dimensions, remarks and voucher detail;
- a missing "against" type or number falls back to the voucher's own;
- on cancellation negate the amounts; with a mutable ledger delink the originals, with an immutable one leave the new entries linked on the cancellation date.

### HR-R-425 Advance exchange rate write-back

The system may offer an operation that stores a payment's target rate on each referenced advance, requiring write permission on the advance, without changing its modification time. It does not check allocation size or party type ([H-CLAIMS-LIFECYCLE-313](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-313)). The source does not run it on payment submit or cancel, so the advance rate does not follow the payment rate by itself ([H-CLAIMS-LIFECYCLE-652](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-652)).

### HR-R-426 Drafts created from another document

For asset movement, employee and claim drafts ([H-CLAIMS-LIFECYCLE-577](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-577), [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578)):

- apply explicit source restrictions first and stop with the required field and value when one fails;
- copy same-name fields except excluded, table, system-default and child bookkeeping fields; ignore null and empty text but keep zero; explicit field pairs override with non-empty values;
- a blank link takes the source's name when it links to the source type (or the parent name for a matching parent type);
- fetch missing or read-only dependent fields of filled links;
- copy a child table only when the same field has the same child type on both sides and neither excludes copying, skipping unselected rows when a selection is given, with row numbers cleared.

### Project costing

### HR-R-427 Project amounts and margin

- purchase cost = base net of submitted project purchase invoice lines (non-stock or delivered directly by the supplier, and not subcontracting) - landed cost capitalized from submitted project rows of purchase receipts, purchase invoices, subcontracting receipts and stock entries ([H-CLAIMS-LIFECYCLE-316](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-316)).
- Order and sales invoice totals are summed separately, returns included, matching the item's project or an empty item project with a matching header ([H-CLAIMS-LIFECYCLE-316](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-316)).
- gross margin = billed - time cost - claim expense - purchase cost - consumed material cost. margin % = gross margin / billed x 100, only when billed is non-zero; otherwise the old percentage stays ([H-CLAIMS-LIFECYCLE-317](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-317)). Design decision: set it to 0 when nothing is billed.

### Vehicle logs

### HR-R-428 Cancelling a log with draft claims

Before cancelling, the user must be shown what will happen and confirm (form) ([H-CLAIMS-LIFECYCLE-252](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-252), [H-CLAIMS-LIFECYCLE-254](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-254)). For each draft claim linked to the log, oldest first: if any expense row is not a vehicle expense row, the vehicle rows are removed and the log link cleared; otherwise (including an empty table) the claim is deleted ([H-CLAIMS-LIFECYCLE-252](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-252), [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253)). The preview needs access to the log. A refusal while saving or deleting a claim aborts the cancellation ([H-CLAIMS-LIFECYCLE-252](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-252), [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253)). The form confirms using the first draft only ([H-CLAIMS-LIFECYCLE-254](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-254)). Design decision: list every draft, and mark vehicle rows with a flag, not by their translated text.

Only Active employees are offered on a log, and a claim can be created only from a submitted log (form) ([H-CLAIMS-LIFECYCLE-254](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-254)).

Submitted claims are not cleaned up, and a log that a submitted document still links to cannot be cancelled; the refusal names that document ([H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253)).

### Onboarding and separation entry

### HR-R-429 Onboarding choices

Only submitted, Accepted offers are offered. Changing the offer sets the employee from a matching record, or clears it. Only a submitted record without an employee offers employee creation, and only a submitted record in Pending or In Process offers completion (form) ([H-CLAIMS-LIFECYCLE-065](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-065)). The template department list is limited to the template's company ([H-CLAIMS-LIFECYCLE-068](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-068)).

### HR-R-430 Activities from a template

Changing the onboarding or separation template must clear the activities, also when the template is removed, then append the ordered activities of the chosen template. A separation also takes company, department, designation and grade from the employee ([H-CLAIMS-LIFECYCLE-066](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-066)).

### Onboarding checklist [not active in source]

The source contains these checklist behaviours in a class that is not connected to onboarding, so they cannot run there ([H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071)). Build them only if the checklist is wanted (open question 1 of hr-3.md). Defaults of rows and reconciliation are in the rules already named there ([H-CLAIMS-LIFECYCLE-073](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-073), [H-CLAIMS-LIFECYCLE-076](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-076)).

### HR-R-431 Checklist status and creation gate

- A cancelled onboarding keeps its status; a draft is Pending. A submitted one is Completed when every activity is completed or skipped (an empty list included). Else, with a user but no employee and an employee request existing, it is Details Submitted (request submitted) or Awaiting Employee Details; else In Process. The value is written directly ([H-CLAIMS-LIFECYCLE-081](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-081)).
- Employee creation must be refused while any activity marked required for creation is neither completed nor skipped, listing all of them. This check ignores document and task status, unlike HR-R-242 ([H-CLAIMS-LIFECYCLE-074](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-074)).
- A required-for-creation row that is itself Create Employee, or depends directly on it, is refused. No caller exists ([H-CLAIMS-LIFECYCLE-102](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-102)).

### HR-R-432 Checklist synchronization and assigned work

- A sync action (write permission, any document status) reconciles rows, stores changes, recalculates status, synchronizes to-dos and attaches lock reasons without changing the modification time ([H-CLAIMS-LIFECYCLE-080](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-080)).
- To-dos exist only for submitted onboardings: a finished row closes its to-do; a row without a user cancels it; both clear the link. An unfinished row with a user and no to-do gets one (assigner the session user, description the activity and employee name, the row's due date), and the record is shared with an assignee who cannot read it. Existing to-dos are not updated on a date or name change ([H-CLAIMS-LIFECYCLE-082](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-082)). Setting: notify users by email ([H-CLAIMS-LIFECYCLE-082](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-082)).
- Handing a row to the same user does nothing. Otherwise cancel and unlink the old to-do, set the new user (may be empty), remove the former user's read-only share when no row still names them and the actor may share, and resynchronize ([H-CLAIMS-LIFECYCLE-083](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-083)).
- Closing to-dos changes only open ones, and notifies on cancellation when emailing is on; the row link is cleared even for a to-do that was not open. No caller uses the bulk close ([H-CLAIMS-LIFECYCLE-084](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-084)).

### HR-R-433 Planning the checklist

Planning needs a draft ([H-CLAIMS-LIFECYCLE-086](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-086)), except assigning or releasing, which is also allowed after submission ([H-CLAIMS-LIFECYCLE-089](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-089)); no action is allowed on a cancelled onboarding ([H-CLAIMS-LIFECYCLE-088](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-088)).

| Action | Permission and state | Effect | Rules |
|---|---|---|---|
| Assign or release | Write; not cancelled | Draft: write the user only. After submission: refuse a finished row, require share permission for a user who cannot read, then hand over | [H-CLAIMS-LIFECYCLE-089](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-089) |
| Set due date | Write; draft | Store the date or empty; unknown activity refused | [H-CLAIMS-LIFECYCLE-090](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-090) |
| Add activity | Write; draft | Valid name; Manual row marked as added here, due on the begin date when set; resynchronize | [H-CLAIMS-LIFECYCLE-091](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-091) |
| Remove activity | Write; draft; only rows added on this onboarding (others must be skipped) | Delete at once, no onboarding validation; renumber; recalculate | [H-CLAIMS-LIFECYCLE-093](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-093) |
| Reorder | Write; draft; list must name every activity exactly once | New positions only; status and work not recalculated | [H-CLAIMS-LIFECYCLE-094](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-094) |

- Activity names: collapse whitespace and trim; refuse empty, longer than the field limit (else 140), or equal to another ignoring case ([H-CLAIMS-LIFECYCLE-092](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-092)).
- Assigning on a draft, setting a date and reordering update the modification time and notify listeners ([H-CLAIMS-LIFECYCLE-620](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-620)).

### HR-R-434 Working on activities

| Action | Condition | Effect | Rules |
|---|---|---|---|
| Complete | Submitted; assignee with read, others with write; Manual rows only | completed on, skipped and progress cleared | [H-CLAIMS-LIFECYCLE-095](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-095) |
| Reopen | Same permissions; Manual only | completed off only; a skipped row stays finished | [H-CLAIMS-LIFECYCLE-096](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-096) |
| Skip | Write; not cancelled; draft allowed | skipped on, completion and progress cleared | [H-CLAIMS-LIFECYCLE-097](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-097) |
| Unskip | Write; not cancelled; need not have been skipped | skipped off; synchronization may complete it again | [H-CLAIMS-LIFECYCLE-098](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-098) |
| Progress | Submitted; assignee with read, others with write; unfinished rows | In Progress, Stuck or cleared; other values refused | [H-CLAIMS-LIFECYCLE-099](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-099) |

Each action resynchronizes ([H-CLAIMS-LIFECYCLE-095](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-095), [H-CLAIMS-LIFECYCLE-096](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-096), [H-CLAIMS-LIFECYCLE-097](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-097), [H-CLAIMS-LIFECYCLE-098](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-098), [H-CLAIMS-LIFECYCLE-099](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-099)). An unknown activity is refused ([H-CLAIMS-LIFECYCLE-095](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-095)).

### HR-R-435 Activities completed by an assignment

- An assignment satisfies a row only for Holiday List, Leave Policy, Salary Structure, Shift or Shift Schedule Assignment and when the onboarding has an employee; submittable records must be submitted, others draft status 0. One record is taken without an effective-date filter; a separate lookup finds a draft ([H-CLAIMS-LIFECYCLE-078](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-078)).
- With a job offer, its holiday list, leave policy and salary structure are offered as defaults for the matching assignment types; shift types get none ([H-CLAIMS-LIFECYCLE-079](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-079)).

### HR-R-436 Activity constraints

- No two non-Manual rows may have the same action and target type (fixed target for Create User, Appointment Letter, Create Employee and Set Roles; the row's reference type otherwise). The first repeat is refused, naming row, activity and checklist. An empty action is not treated as Manual here ([H-CLAIMS-LIFECYCLE-100](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-100)).
- Actions other than Manual with no fixed target, such as Assign, keep the supplied reference type without validation ([H-CLAIMS-LIFECYCLE-633](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-633)).
- A non-disclosure print format is acceptable only if it exists, is for onboarding and is enabled; nothing calls this check ([H-CLAIMS-LIFECYCLE-101](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-101)). Design decision: validate it when the format is chosen.

### Promotion entry

### HR-R-437 Promotion choices (form)

The recipient field is the employee's email. Only submitted, active salary structures of the company, enabled promotion print formats and HR terms are offered; choosing a terms template fills the terms ([H-CLAIMS-LIFECYCLE-127](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-127)).

### HR-R-438 Current and revised pay values (form)

- If employee or date is missing, clear the current assignment and both structures and set base and cost to 0; else fetch the current salary, ignore answers for a changed employee or date, and fill the same fields; then recalculate revised pay ([H-CLAIMS-LIFECYCLE-128](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-128)).
- Adding or removing a property row recalculates. When the last added property is a non-empty grade, take its default structure (replacing a different one) and its default base only when the revised base is missing and the default is non-zero ([H-CLAIMS-LIFECYCLE-129](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-129)).

### HR-R-439 Which pay figure drives the other (form)

([H-CLAIMS-LIFECYCLE-130](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-130))

- On refresh, with structure and base present, cost counts as calculated. A structure change on a draft or a user's base change recalculates cost.
- Missing structure or base clears the breakdown and a previously calculated cost; a typed cost is kept and a solve of the base from it is attempted.
- A draft with structure and a typed non-zero cost solves base and cost together, marks the cost calculated and alerts when the target was adjusted.
- Late answers for changed inputs are ignored; a missing forward cost is 0; components are replaced by the returned rows or emptied.

This works with HR-R-250.

### HR-R-440 Offering the salary assignment (form)

The linked assignment is shown when present. Only a submitted promotion with structure and base, no assignment and a user with create rights offers creating one. A new promotion with those inputs and rights prompts, and a submitted promotion linked to a draft assignment warns ([H-CLAIMS-LIFECYCLE-131](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-131)).

### Settlement entry

### HR-R-450 Settlement totals while editing (form)

Changing a payable amount sums the amounts, each rounded at row precision, and rounds the sum at the total precision. Changing other amounts, asset costs or the recovery total recomputes: receivable = round(sum of rounded receivable amounts + sum of rounded Recover Cost costs, receivable precision), and the recovery total is the rounded sum of those costs. Changing an asset action or removing a row does not by itself recompute ([H-CLAIMS-LIFECYCLE-246](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-246)). HR-R-261 defines the totals.

### Company setup and data

### HR-R-441 Seeded pay components and gratuity rules

- Seed the common set (Income Tax as the income tax deduction; Basic, Arrear, Leave Encashment earnings) only when no component named Basic exists, then, in either case, the country's set. Duplicates are ignored and one failure is logged without stopping others; a malformed data file fails before that handling ([H-CLAIMS-LIFECYCLE-258](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-258)).
- [India] Professional Tax (deduction exempt from income tax), Provident Fund (deduction, flagged taxable), House Rent Allowance, Basic, Arrear and Leave Encashment (taxable earnings). Earlier common records prevail ([H-CLAIMS-LIFECYCLE-261](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-261)). [India]
- United Arab Emirates: three gratuity rules, exact completed years, minimum 1 year, fraction 0 for years 0 to 1 ([H-CLAIMS-LIFECYCLE-262](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-262)):

| Rule | Basis | Fractions |
|---|---|---|
| Limited contract | sum of bands | 21/30 for years 1 to 5; 1 from 5 |
| Unlimited, termination | current band | 21/30 for 1 to 5; 1 from 5 |
| Unlimited, resignation | current band | one third of 21/30 for 1 to 3; two thirds of it for 3 to 5; 21/30 from 5 |

### HR-R-442 Company accounts

- Unless the chart of accounts is ignored, fill a missing default payroll payable and employee advance account with a non-group company account of the expected name; an empty result is stored too ([H-CLAIMS-LIFECYCLE-263](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-263)).
- On every company update, unless the chart is ignored, add to each expense type without a mapping for the company one claim expense account, and stop entirely if none can be obtained. Saving a type runs its checks, so an invalid row on a type makes the company save fail ([H-CLAIMS-LIFECYCLE-264](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-264)).
- The account is the company's existing "Expense Claims" account; else one created as an expense account under the Indirect Expenses group, else under the first expense group; with no parent, none ([H-CLAIMS-LIFECYCLE-265](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-265)).
- A default payroll payable account must belong to the company and be in the company currency (the account currency, else the company's); refuse otherwise; an empty value is skipped ([H-CLAIMS-LIFECYCLE-266](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-266)).

### HR-R-443 Deleting a company

Deleting a company removes, by direct delete without events, permission or status checks, the company's records of: component accounts, expense type accounts, salary structures and assignments, payroll periods, tax slabs, leave periods and policy assignments, and onboarding and separation templates, submitted ones included; child rows are not named ([H-CLAIMS-LIFECYCLE-267](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-267)). The company field of HR and payroll single settings records is blanked where it equals the deleted company ([H-CLAIMS-LIFECYCLE-268](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-268)). Design decision: refuse deletion of a company that has submitted HR or payroll records, because this destroys them.

### HR-R-444 Retirement date on birth date change

When the birth date changes on the employee form, write the computed retirement date (HR-R-245) only if one is returned; clearing the birth date leaves the old one. A change through the profile page overwrites the date with the result ([H-CLAIMS-LIFECYCLE-649](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-649)). Design decision: always recompute, and clear it with the birth date.

### Employee overview

The overview shows one employee's own figures. It requires read permission on that employee ([H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283), [H-CLAIMS-LIFECYCLE-284](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-284)). It stores nothing.

### HR-R-445 Overview period

([H-CLAIMS-LIFECYCLE-284](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-284))

| Choice | From and to |
|---|---|
| Current Fiscal Year (also any invalid choice) | fiscal start to the earlier of today and fiscal end; without a current fiscal year, today less 12 months to today |
| Last 12 Months | first day of the month eleven months back to today |
| This Quarter | first day of the calendar quarter to today |
| Last Fiscal Year | the full company year covering the day before the current year start, if found; else as Current Fiscal Year |

The result carries employee, company, company currency, period, dates and payroll access.

### HR-R-446 Pay figures

- Needs read access to salary slips, else nothing. Sum base gross and base net of the accessible submitted slips of employee and company starting in the period, unrounded; compare with both dates moved back 12 months. change = round((current - previous) / |previous| x 100, 1), empty when previous is 0. One current slip count is reported for both figures ([H-CLAIMS-LIFECYCLE-286](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-286)).
- Monthly series: group by slip start month and emit every month from start to end in order, with 0 for gaps ([H-CLAIMS-LIFECYCLE-287](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-287)).

### HR-R-447 Attendance and leave figures

- Attendance needs read access. From visible submitted rows of the window, of any company, count Present, Work From Home, Half Day, On Leave, Absent. days worked = present + home + 0.5 x half days whose other half is not Absent. working days = all of these except On Leave. rate = round(worked / working x 100, 1), empty with no working days ([H-CLAIMS-LIFECYCLE-288](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-288)). The window ends at the earlier of period end and today ([H-CLAIMS-LIFECYCLE-285](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-285)).
- Leave needs read access to allocations. For current allocations, over the whole allocation period: taken = minus signed usage; pending requests; remaining = uncapped balance including manual expiry and excluding unused carried days past expiry. Round each type at float precision (2 if unset), sort by remaining descending, and total the rounded remaining and pending ([H-CLAIMS-LIFECYCLE-289](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-289)).
- Open requests: visible drafts with status Open, any period or company: total days, count, and count starting on or before today ([H-CLAIMS-LIFECYCLE-291](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-291)).

### HR-R-448 Claim and advance figures

- awaiting approval = sum over draft claims with approval Draft of claimed x rate; unpaid = sum over submitted Approved claims with status Unpaid or Partially Paid of (grand total - reimbursed) x rate. Both groups are also counted. Each total is rounded to 2 places ([H-CLAIMS-LIFECYCLE-292](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-292)).
- Advance rate: 1 in company currency; else base paid / paid when both are non-zero; else the quote on the posting date (stored direct, then inverse; 0 when none and retrieval is unavailable) ([H-CLAIMS-LIFECYCLE-293](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-293)).
- For submitted advances: to settle = sum of positive (paid - claimed - returned) x rate; to pay = sum over Unpaid or Partially Paid of (requested - paid) x rate, not floored. Count distinct advances that contribute; round the two totals to 2 places ([H-CLAIMS-LIFECYCLE-294](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-294)).
- A rate failure on any submitted advance, including refusal of the external call to a non-system user, empties the whole pipeline section ([H-CLAIMS-LIFECYCLE-293](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-293), [H-CLAIMS-LIFECYCLE-294](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-294)).

### HR-R-449 Transaction values

Amounts are in company currency except advances, which keep the advance currency. Slips show base net, leave no amount, claims total claimed x rate, advances the requested amount. Outstanding exists only for submitted claims, (grand total - reimbursed) x rate (rate 1 when empty), and for advances, paid - claimed - returned. No rounding or floor ([H-CLAIMS-LIFECYCLE-297](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-297)).

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Rate 0 when no rate is found | Silent zero values | [H-CLAIMS-LIFECYCLE-209](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-209), [H-CLAIMS-LIFECYCLE-210](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-210), [H-CLAIMS-LIFECYCLE-293](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-293) |
| Browser rounding differs from server rounding | Figures change on save | [H-CLAIMS-LIFECYCLE-212](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-212) |
| Tax rate change overwrites a typed tax amount (the guard field does not exist) | Lost input | [H-CLAIMS-LIFECYCLE-219](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-219) |
| Choosing one advance keeps only its first payment | Under-allocation | [H-CLAIMS-LIFECYCLE-218](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-218) |
| Row replies can overwrite the last row | Wrong accounts | [H-CLAIMS-LIFECYCLE-214](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-214) |
| Reposting compares rows by position | Missed or failing comparison | [H-CLAIMS-LIFECYCLE-174](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-174) |
| Reference balances other than advances are not converted | Wrong amounts for foreign party accounts | [H-CLAIMS-LIFECYCLE-311](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-311) |
| Vehicle cleanup compares translated text | Language dependent | [H-CLAIMS-LIFECYCLE-252](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-252), [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253) |
| Margin percentage keeps its old value with nothing billed | Stale | [H-CLAIMS-LIFECYCLE-317](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-317) |
| Company deletion removes submitted payroll records directly | Destroys history | [H-CLAIMS-LIFECYCLE-267](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-267) |
| Missing account lookup stores an empty default | Silent gap | [H-CLAIMS-LIFECYCLE-263](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-263) |
| Unskip and reopen are asymmetric | Surprising | [H-CLAIMS-LIFECYCLE-096](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-096), [H-CLAIMS-LIFECYCLE-098](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-098) |
| Lock reasons are not enforced on completion | Dependencies ignored | [H-CLAIMS-LIFECYCLE-075](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-075) |
| Overview attendance counts every company | Mixed scope | [H-CLAIMS-LIFECYCLE-288](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-288) |
| Settlement receivable edits do not recompute on an asset action change or row removal | Stale totals | [H-CLAIMS-LIFECYCLE-246](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-246) |

## Open questions

1. Is the onboarding checklist wanted? It is not connected in the source ([H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071)).
2. Should the advance rate follow the payment rate ([H-CLAIMS-LIFECYCLE-313](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-313), [H-CLAIMS-LIFECYCLE-652](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-652))?
3. Who calls the reference-type and bulk to-do operations that have no caller ([H-CLAIMS-LIFECYCLE-084](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-084), [H-CLAIMS-LIFECYCLE-101](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-101), [H-CLAIMS-LIFECYCLE-102](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-102))?
4. Should the form-only filters on payment references and advance accounts also be server checks ([H-CLAIMS-LIFECYCLE-653](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-653), [H-CLAIMS-LIFECYCLE-056](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-056))?

## Traceability

| Requirement | Rules | Test hint |
|---|---|---|
| HR-R-401 | [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) | Unknown method raises; "1,000" reads as 1000 |
| HR-R-402 | [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) | Currency field without precision uses currency precision |
| HR-R-403 | [H-CLAIMS-LIFECYCLE-038](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-038) | Discard sets Cancelled only |
| HR-R-404 | [H-CLAIMS-LIFECYCLE-056](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-056) | Payable account is not offered |
| HR-R-405 | [H-CLAIMS-LIFECYCLE-206](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-206) | Own draft shows Save, not Submit |
| HR-R-406 | [H-CLAIMS-LIFECYCLE-208](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-208), [H-CLAIMS-LIFECYCLE-209](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-209) | Company currency gives rate 1 |
| HR-R-407 | [H-CLAIMS-LIFECYCLE-210](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-210) | Disabled retrieval gives 0 |
| HR-R-408 | [H-CLAIMS-LIFECYCLE-216](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-216), [H-CLAIMS-LIFECYCLE-168](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-168), [H-CLAIMS-LIFECYCLE-637](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-637), [H-CLAIMS-LIFECYCLE-214](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-214) | Type without account is refused |
| HR-R-409 | [H-CLAIMS-LIFECYCLE-215](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-215), [H-CLAIMS-LIFECYCLE-218](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-218) | Unknown advance removes the row |
| HR-R-410 | [H-CLAIMS-LIFECYCLE-219](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-219) | Rate change replaces typed tax |
| HR-R-411 | [H-CLAIMS-LIFECYCLE-211](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-211), [H-CLAIMS-LIFECYCLE-212](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-212) | Server figures win on save |
| HR-R-412 | [H-CLAIMS-LIFECYCLE-154](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-154) | Both statuses Cancelled |
| HR-R-413 | [H-CLAIMS-LIFECYCLE-207](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-207) | Paid claim offers no payment |
| HR-R-414 | [H-CLAIMS-LIFECYCLE-174](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-174) | Changed cost centre without allow-list is refused |
| HR-R-415 | [H-CLAIMS-LIFECYCLE-595](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-595) | Deleting removes unreconciliation rows |
| HR-R-416 | [H-CLAIMS-LIFECYCLE-586](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-586) | Debit -5 becomes credit 5 |
| HR-R-417 | [H-CLAIMS-LIFECYCLE-589](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-589) | Voucher dimensions are copied |
| HR-R-418 | [H-CLAIMS-LIFECYCLE-653](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-653), [H-CLAIMS-LIFECYCLE-310](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-310) | Paid-immediately claim not offered |
| HR-R-419 | [H-CLAIMS-LIFECYCLE-311](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-311) | Claim outstanding deducts advances |
| HR-R-420 | [H-CLAIMS-LIFECYCLE-312](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-312) | All currencies equal gives rate 1 |
| HR-R-421 | [H-CLAIMS-LIFECYCLE-650](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-650) | Allocates the smaller figure |
| HR-R-422 | [H-CLAIMS-LIFECYCLE-308](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-308) | Negative remainder gives 0 unallocated |
| HR-R-423 | [H-CLAIMS-LIFECYCLE-309](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-309) | Zero exchange amount removes the row |
| HR-R-424 | [H-CLAIMS-LIFECYCLE-320](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-320) | Cancel writes negated amounts |
| HR-R-425 | [H-CLAIMS-LIFECYCLE-313](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-313), [H-CLAIMS-LIFECYCLE-652](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-652) | Submitting payment leaves advance rate |
| HR-R-426 | [H-CLAIMS-LIFECYCLE-577](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-577), [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578) | Zero values are copied |
| HR-R-427 | [H-CLAIMS-LIFECYCLE-316](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-316), [H-CLAIMS-LIFECYCLE-317](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-317) | Nothing billed keeps margin |
| HR-R-428 | [H-CLAIMS-LIFECYCLE-252](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-252), [H-CLAIMS-LIFECYCLE-254](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-254), [H-CLAIMS-LIFECYCLE-253](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-253) | Claim with only vehicle rows is deleted |
| HR-R-429 | [H-CLAIMS-LIFECYCLE-065](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-065), [H-CLAIMS-LIFECYCLE-068](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-068) | Draft offer is not listed |
| HR-R-430 | [H-CLAIMS-LIFECYCLE-066](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-066) | Removing template empties activities |
| HR-R-431 | [H-CLAIMS-LIFECYCLE-081](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-081), [H-CLAIMS-LIFECYCLE-074](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-074), [H-CLAIMS-LIFECYCLE-102](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-102) | Empty submitted checklist is Completed |
| HR-R-432 | [H-CLAIMS-LIFECYCLE-080](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-080), [H-CLAIMS-LIFECYCLE-082](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-082), [H-CLAIMS-LIFECYCLE-083](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-083), [H-CLAIMS-LIFECYCLE-084](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-084) | Finished row closes its to-do |
| HR-R-433 | [H-CLAIMS-LIFECYCLE-086](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-086), [H-CLAIMS-LIFECYCLE-088](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-088), [H-CLAIMS-LIFECYCLE-089](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-089), [H-CLAIMS-LIFECYCLE-090](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-090), [H-CLAIMS-LIFECYCLE-091](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-091), [H-CLAIMS-LIFECYCLE-092](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-092), [H-CLAIMS-LIFECYCLE-093](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-093), [H-CLAIMS-LIFECYCLE-094](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-094), [H-CLAIMS-LIFECYCLE-620](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-620) | Duplicate name ignoring case is refused |
| HR-R-434 | [H-CLAIMS-LIFECYCLE-095](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-095), [H-CLAIMS-LIFECYCLE-096](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-096), [H-CLAIMS-LIFECYCLE-097](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-097), [H-CLAIMS-LIFECYCLE-098](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-098), [H-CLAIMS-LIFECYCLE-099](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-099) | Reopening a skipped row stays finished |
| HR-R-435 | [H-CLAIMS-LIFECYCLE-078](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-078), [H-CLAIMS-LIFECYCLE-079](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-079) | Draft shift assignment does not complete |
| HR-R-436 | [H-CLAIMS-LIFECYCLE-100](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-100), [H-CLAIMS-LIFECYCLE-633](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-633), [H-CLAIMS-LIFECYCLE-101](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-101) | Two Create User rows refused |
| HR-R-437 | [H-CLAIMS-LIFECYCLE-127](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-127) | Other company structure not offered |
| HR-R-438 | [H-CLAIMS-LIFECYCLE-128](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-128), [H-CLAIMS-LIFECYCLE-129](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-129) | Missing date clears values |
| HR-R-439 | [H-CLAIMS-LIFECYCLE-130](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-130) | Typed cost solves base |
| HR-R-440 | [H-CLAIMS-LIFECYCLE-131](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-131) | Draft promotion offers nothing |
| HR-R-441 | [H-CLAIMS-LIFECYCLE-258](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-258), [H-CLAIMS-LIFECYCLE-261](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-261), [H-CLAIMS-LIFECYCLE-262](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-262) | Basic present: common set not reseeded |
| HR-R-442 | [H-CLAIMS-LIFECYCLE-263](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-263), [H-CLAIMS-LIFECYCLE-264](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-264), [H-CLAIMS-LIFECYCLE-265](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-265), [H-CLAIMS-LIFECYCLE-266](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-266) | Foreign-currency payable refused |
| HR-R-443 | [H-CLAIMS-LIFECYCLE-267](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-267), [H-CLAIMS-LIFECYCLE-268](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-268) | Submitted assignment is deleted |
| HR-R-444 | [H-CLAIMS-LIFECYCLE-649](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-649) | Cleared birth date keeps old date |
| HR-R-445 | [H-CLAIMS-LIFECYCLE-284](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-284) | Invalid choice means current fiscal year |
| HR-R-446 | [H-CLAIMS-LIFECYCLE-286](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-286), [H-CLAIMS-LIFECYCLE-287](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-287) | Previous 0 gives empty change |
| HR-R-447 | [H-CLAIMS-LIFECYCLE-288](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-288), [H-CLAIMS-LIFECYCLE-289](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-289), [H-CLAIMS-LIFECYCLE-291](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-291), [H-CLAIMS-LIFECYCLE-285](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-285) | Half day with absent half adds 0 |
| HR-R-448 | [H-CLAIMS-LIFECYCLE-292](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-292), [H-CLAIMS-LIFECYCLE-293](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-293), [H-CLAIMS-LIFECYCLE-294](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-294) | Negative to-settle is excluded |
| HR-R-449 | [H-CLAIMS-LIFECYCLE-297](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-297) | Slip shows base net |
| HR-R-450 | [H-CLAIMS-LIFECYCLE-246](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-246) | Removing a row leaves totals |
