# Loan repayment, schedules and repayment reposting

Package L-REPAY. Source: the lending application. Rule ids refer to `research/kb/rules/L-REPAY.jsonl`.

## Purpose and scope

This package covers how money comes back on a loan and how the plan for getting it back is built. It includes the repayment document and its allocation to dues, the calculation of what is due on a date, the repayment (amortisation) schedule, early payments, installment skips, the reposting of back-dated repayments, bulk and bank-transaction intake, and the ledger entries of a repayment.

Loan origination, disbursement, interest accrual, demand generation, restructure, write-off and security records are owned by other packages. They appear here only where a repayment or a schedule drives them.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle |
|---|---|---|---|---|
| Loan Repayment | One receipt, waiver, capitalisation or adjustment against a loan (L-REPAY-001-L-REPAY-012) | Type, value date, posting date, amount, computed dues, paid split, flags | Belongs to a Loan, optionally a Loan Disbursement; has detail, charge and prepayment charge rows | Submittable; amendable; numbered `LM-REP-.####` (L-REPAY-001) |
| Loan Repayment Detail | Child row: how much of a repayment went to one demand (L-REPAY-025) | Demand, paid amount, demand type and subtype, invoice, partner share | Child of Loan Repayment | Rebuilt by allocation (L-REPAY-147) |
| Loan Repayment Charges | Child row: a charge selected for payment (L-REPAY-026) | Charge code, amount | Child of Loan Repayment | Follows parent |
| Loan Repayment Schedule | The installment plan of a loan or disbursement (L-REPAY-013-L-REPAY-023) | Terms, rate, frequency, rows, counters, co-lender rows | Belongs to a Loan; optionally a disbursement and a restructure | Submittable, no cancel or amend role (L-REPAY-022); statuses in L-REPAY-015 |
| Repayment Schedule | Child row: one installment (L-REPAY-024) | Date, principal, interest, total, balance, days, demand-generated flag | Child of the schedule | Regenerated on each validation (L-REPAY-245) |
| Loan Repayment Repost | Instruction to reverse and replay repayments from a date (L-REPAY-027-L-REPAY-034) | Loan, disbursement, repost date, five switches, two entry lists | Refers to repayments of a loan | Submittable; status Draft to Completed (L-REPAY-218) |
| Loan Repayment Repost Detail | Child row: a repayment to replay (L-REPAY-030) | Repayment, its date | Child of the repost | Rebuilt on each validation (L-REPAY-221) |
| Loan Repayment Repost Cancel Detail | Child row: a repayment to cancel during the repost (L-REPAY-031) | Repayment | Child of the repost | Filled by the user |
| Loan Installment Skip Request | Request to skip chosen upcoming installments (L-REPAY-035-L-REPAY-043) | Loan, dates, new method, approver, status | Creates a Loan Restructure when approved | Submittable; status Open, Approved, Rejected, Cancelled (L-REPAY-037) |

## Lifecycle and states

### Repayment
- A new repayment is validated, allocated and then submitted. Submission books the effects; cancellation reverses them (L-REPAY-095, L-REPAY-118).
- Two kinds skip the normal path. Imported rows are only reconciled and totalled (L-REPAY-091, L-REPAY-097). Bulk upload rows do nothing on submit and are processed by a later repost (L-REPAY-097, L-REPAY-215).

### Repayment types
The twenty types are listed in L-REPAY-007. Restrictions by loan state are in L-REPAY-129 and L-REPAY-130:
- A Closed loan accepts only the three waivers and Principal Adjustment.
- A Written Off loan accepts only Write Off Recovery and Write Off Settlement (or write-off waivers).
- The capitalisation types need a restructure.

### Loan status driven by repayments
- A payment can close or settle the loan and close the schedule and disbursement (L-REPAY-136, L-REPAY-140).
- Cancelling or reposting restores the earlier status (L-REPAY-143, L-REPAY-234).

### Schedule
- A draft without a status starts as Initiated (L-REPAY-245). The full status list is in L-REPAY-015.
- Cancellation is blocked while the restructure or disbursement is submitted (L-REPAY-256, L-REPAY-257), then cancels the broken period accrual and can reverse accruals and demands (L-REPAY-258, L-REPAY-259).

### Repost
- Draft, Queued, In Process, Completed, Cancelled (L-REPAY-028, L-REPAY-222, L-REPAY-226). The form is locked while queued or running (L-REPAY-033, L-REPAY-224).
- Cancelling a repost changes only its status; nothing is undone (L-REPAY-227).

### Skip request
- Open, then Approved or Rejected (then submitted), then possibly Cancelled (L-REPAY-055, L-REPAY-063, L-REPAY-065).

## Main flows

### 1. Validating a repayment
1. Default the payment account, and replace the loan account for write-off recovery types (L-REPAY-089, L-REPAY-090).
2. Set the posting date to now and default the value date (L-REPAY-093).
3. Check salary fields, payable charges, the disbursement link, moratorium, migrated penalty, restructure date, later entries and partner ratio (L-REPAY-094, L-REPAY-095, L-REPAY-122-L-REPAY-126, L-REPAY-171, L-REPAY-175, L-REPAY-154).
4. Compute dues as of the value date with row locks, and copy them to the document (L-REPAY-095, L-REPAY-121, L-REPAY-182).
5. Check state and amount limits (L-REPAY-127-L-REPAY-132).
6. Allocate the amount (L-REPAY-147-L-REPAY-161).
7. For a partial Advance or Pre Payment, prepare a reschedule (L-REPAY-096).

### 2. Submitting a repayment
1. Imported: update totals and stop. Bulk: stop (L-REPAY-097).
2. Raise the prepayment charge invoice; reverse future accruals and demands for prepayments (L-REPAY-098, L-REPAY-099, L-REPAY-112).
3. Partial principal prepayment: recalculate, reallocate, reschedule and approve the restructure (L-REPAY-100, L-REPAY-101).
4. Turn unbooked interest and penalty into paid demands and book principal paid ahead (L-REPAY-102, L-REPAY-111, L-REPAY-134).
5. Apply loan totals and status, write off a small principal remainder, settle demands and use the security deposit (L-REPAY-135, L-REPAY-136, L-REPAY-138, L-REPAY-144, L-REPAY-146).
6. Refresh installment counts; for a Full Settlement queue waivers and write-off (L-REPAY-103, L-REPAY-137, L-REPAY-139).
7. Update the shortfall, pledged securities, limit log and ledger (L-REPAY-103, L-REPAY-115, L-REPAY-145, L-REPAY-162).
8. Reverse NPA suspense; reverse penal (and for settlements, normal) accruals and penalty demands; reclassify and re-accrue (L-REPAY-104-L-REPAY-106, L-REPAY-109, L-REPAY-110).
9. If back-dated, queue a repost; otherwise run the automatic waiver (L-REPAY-107, L-REPAY-108, L-REPAY-141, L-REPAY-142, L-REPAY-223).

### 3. Cancelling a repayment
1. Refuse if the value date is on or before the last normal restructure, unless the restructure made the payment (L-REPAY-116).
2. For a Full Settlement, cancel later waivers and the settlement write-off in a queued job (L-REPAY-117, L-REPAY-174).
3. Restore totals, statuses, demand payments, demands booked by this payment, security deposit, days past due, restructure, securities and ledger (L-REPAY-118, L-REPAY-120, L-REPAY-143).
4. Back-dated: queue a repost. Otherwise re-run accrual, demands and classification (L-REPAY-119).

### 4. Installment skip
1. A user with access to the loan picks a loan and upcoming installments (L-REPAY-040, L-REPAY-041, L-REPAY-052, L-REPAY-066, L-REPAY-067).
2. Each save resets status to Open, sets the approver from the loan, checks eligibility and overlap (L-REPAY-054-L-REPAY-058, L-REPAY-071-L-REPAY-077).
3. The request is shared with the approver, or approved automatically when the product needs no approval (L-REPAY-060-L-REPAY-062).
4. The approver approves or rejects, which submits (L-REPAY-042, L-REPAY-059, L-REPAY-063).
5. An approved request generates demands up to the day before the skip date and submits and approves a Loan Restructure of type Installment Skip, inside a savepoint (L-REPAY-064, L-REPAY-068, L-REPAY-069).
6. The restructure prepares terms and tenure (L-REPAY-079-L-REPAY-083), and the loan takes the new instalment and period count (L-REPAY-084, L-REPAY-085).
7. The new schedule copies earlier rows and holds skipped interest for the next payable row (L-REPAY-086-L-REPAY-088, L-REPAY-246, L-REPAY-247, L-REPAY-268).
8. Only the latest skip can be cancelled (L-REPAY-065, L-REPAY-078).

### 5. Early payment (Advance Payment, Pre Payment)
1. Not allowed during a moratorium (L-REPAY-171, L-REPAY-175).
2. A partial payment creates a reschedule (L-REPAY-096, L-REPAY-100).
3. Submitting the new schedule raises paid demands and books interest up to the payment (L-REPAY-253-L-REPAY-255, L-REPAY-306).
4. The schedule inserts an interim row for the payment (L-REPAY-285, L-REPAY-286).

### 6. Repost
1. Validation rebuilds the list of repayments and checks the date (L-REPAY-219-L-REPAY-221, L-REPAY-124).
2. Submission locks, and queues ranges older than six months (L-REPAY-222, L-REPAY-225).
3. Execution: optionally clear demand allocation; reverse covered repayments newest first; rewind totals; cancel future demands and accruals (L-REPAY-226, L-REPAY-230-L-REPAY-236).
4. Replay oldest first: generate demands and accruals up to each repayment, recompute dues, reallocate, book and post (L-REPAY-237-L-REPAY-243).
5. Catch up to today, classify if closed, and reconsolidate the ledger by month (L-REPAY-228, L-REPAY-229, L-REPAY-244).

### 7. Bulk and bank intake
- Bulk rows are sorted, checked, grouped by loan and disbursement, run in the background with one log and commit per group, then each loan is accrued and reposted (L-REPAY-210-L-REPAY-216).
- A bank transaction can create a repayment for its whole unallocated amount and reconcile it (L-REPAY-045, L-REPAY-206-L-REPAY-209).

## Calculations

### Dues on a date
| Figure | How it is obtained | Rules |
|---|---|---|
| Unpaid demands | Submitted, dated up to the date, rounded outstanding above 0; fixed sort order | L-REPAY-177-L-REPAY-179 |
| Demands considered | Narrowed by repayment type | L-REPAY-181, L-REPAY-182 |
| Buckets and payable amount | Interest, principal, penalty (with additional interest), charges | L-REPAY-183 |
| Pending principal | Depends on loan status and Line of Credit | L-REPAY-180, L-REPAY-193 |
| Unbooked interest | Accruals since last interest demand less partial pre-paid interest; can be negative | L-REPAY-185, L-REPAY-200-L-REPAY-204 |
| Unaccrued interest, unbooked penalty | Estimated only for a later day without locks | L-REPAY-186, L-REPAY-187 |
| Closure and settlement totals | Restated from pending principal | L-REPAY-198 |
| Recovery amounts | Waived less recovered plus accrued | L-REPAY-150 |
| Waivable amount | By waiver type | L-REPAY-133 |

The bulk variant differs in several ways: no accrual estimates, no freeze date, unbooked interest is always 0 on non-consolidated Line of Credit rows and excess paid is always 0 (L-REPAY-188-L-REPAY-195). Other helpers are L-REPAY-184, L-REPAY-196, L-REPAY-197, L-REPAY-205.

### Allocation of a payment
1. Clear rows and totals (L-REPAY-147).
2. Choose the offset sequence: written off, settlement, sub-standard (NPA) or standard; product first, then company (L-REPAY-152, L-REPAY-173).
3. Pay demands component by component in that order (L-REPAY-153, L-REPAY-156-L-REPAY-158). Charge payments pay only the selected charges (L-REPAY-155).
4. Unallocated money goes to unbooked interest, unbooked penalty, charges (write-off types), then principal or, for waivers, to interest or penalty (L-REPAY-148, L-REPAY-149).
5. Surplus at closure becomes excess; small rounding differences go to the last row (L-REPAY-151).
6. Partner shares are computed per row and for the whole amount (L-REPAY-154, L-REPAY-159-L-REPAY-161). For a POS reduction partner the whole-amount figure does not divide the percentage by 100 (L-REPAY-161).

### Automatic closure and waiver
- The closure test compares the principal shortfall with product tolerances (L-REPAY-141).
- When it passes, one waiver is made for the last positive of interest, penalty, charges, then principal (L-REPAY-142).

### Installment and row mathematics
| Topic | Rules |
|---|---|
| Periods per year | L-REPAY-302 |
| Level installment, period count, flat rate | L-REPAY-263, L-REPAY-264, L-REPAY-299-L-REPAY-301 |
| Installment rounding (product method) | L-REPAY-248, L-REPAY-298 |
| Row interest, principal, carried interest, cap, balance | L-REPAY-267, L-REPAY-303-L-REPAY-305 |
| Day counts, monthly and non-monthly | L-REPAY-289-L-REPAY-293, L-REPAY-308, L-REPAY-309 |
| Company day-count convention | L-REPAY-294, L-REPAY-295 |
| Next payment date | L-REPAY-277, L-REPAY-297 |
| Tenure and broken period days | L-REPAY-265, L-REPAY-278, L-REPAY-279 |
| Moratorium end date and rows | L-REPAY-266, L-REPAY-269, L-REPAY-274, L-REPAY-313 |
| Broken period interest | L-REPAY-270, L-REPAY-273, L-REPAY-275, L-REPAY-276, L-REPAY-310-L-REPAY-312 |
| Residue on the last row | L-REPAY-271, L-REPAY-272 |
| Row storage, share scaling, counting | L-REPAY-296, L-REPAY-314, L-REPAY-315 |
| Skipped dates | L-REPAY-268 |

### Building a schedule
1. Validation normalises frequency, start date and method, then rebuilds the customer and co-lender rows, numbers them and sets maturity (L-REPAY-245, L-REPAY-249-L-REPAY-252).
2. Rows carried from a previous schedule are copied first, with three cases for how the dates moved (L-REPAY-260, L-REPAY-280-L-REPAY-288).
3. New rows are generated only if the balance rounded to a whole unit is above 0 (L-REPAY-261).
4. Co-lender rows follow one of three partner schedule types (L-REPAY-262, L-REPAY-307).

### Skip terms
- Skip date: the latest of the requested date, last accrual date and last demand date (L-REPAY-069).
- Keeping the instalment extends the tenure; keeping the tenure raises the instalment (L-REPAY-081, L-REPAY-082).

## Ledger postings

Amounts are in company currency. Rows are dated the posting date, or today during a repost and on cancellation (L-REPAY-162, L-REPAY-168). Remarks follow L-REPAY-169 and L-REPAY-172. Nothing is posted for Charges Waiver or restructure principal capitalisation (L-REPAY-162); waiver credit notes are handled separately (L-REPAY-113, L-REPAY-217).

| Event | Debit | Credit | Rules |
|---|---|---|---|
| Principal paid | Payment account | Loan account | L-REPAY-163, L-REPAY-170 |
| Interest and penalty paid | Payment account | Receivable accounts (loan account for write-off types) | L-REPAY-163 |
| Non-NPA interest or penalty waiver | Income account | Payment (waiver) account | L-REPAY-163 |
| Additional interest | Payment or waiver account | Additional interest receivable (loan account for write-off types) | L-REPAY-164 |
| Excess | Per L-REPAY-165 | Interest waiver or customer refund account | L-REPAY-165 |
| Charges | Payment account | Invoice debit account, or recovery account for write-off types | L-REPAY-165 |
| Round-off under 1 | Payment account difference | Company round-off account | L-REPAY-166 |
| Co-lender principal share | Partner credit account | Partner payable account | L-REPAY-167 |
| Co-lender interest share | Partner interest share account | Partner payable account | L-REPAY-167 |
| Cancellation or repost reversal | Reverse of the original | Reverse of the original | L-REPAY-162, L-REPAY-233 |
| Repost with delete switch | Original rows are removed, leaving no trace | | L-REPAY-233 |
| Changed settlement write-off on replay | Old entries reversed, new ones posted | | L-REPAY-243 |
| Monthly reconsolidation | Difference only | | L-REPAY-229 |

NPA suspense entries are reversed for paid interest, penalty and charges (L-REPAY-109, L-REPAY-110). Two charges sharing one suspense account keep only the last amount (L-REPAY-110).

## Validations by document

### Loan Repayment
| Check | Rules |
|---|---|
| Import total must reconcile | L-REPAY-092 |
| Payable charges only on charge-type repayments | L-REPAY-094 |
| Salary deduction needs a payroll payable account | L-REPAY-122 |
| Write-off recovery account required | L-REPAY-090 |
| Disbursement required and submitted for Line of Credit; not Closed | L-REPAY-123, L-REPAY-132 |
| Value date against migrated penalty, restructure, moratorium | L-REPAY-124, L-REPAY-125, L-REPAY-171, L-REPAY-175 |
| Loan state limits, Full Settlement ordering | L-REPAY-129, L-REPAY-130 |
| Non-zero amount, normal, closure and waiver limits | L-REPAY-131 |
| Security deposit limits | L-REPAY-127, L-REPAY-128 |
| Offset sequence configured | L-REPAY-173 |
| Ledger and waiver accounts present | L-REPAY-114, L-REPAY-163-L-REPAY-167, L-REPAY-170 |
| No cancellation of payments before a restructure | L-REPAY-116 |

### Loan Repayment Schedule
- Start date, periods or monthly amount present and not above the loan amount (L-REPAY-252).
- Installment must exceed periodic interest (L-REPAY-264, L-REPAY-300).
- Cancellation blocked by submitted restructure or disbursement (L-REPAY-256, L-REPAY-257).

### Loan Installment Skip Request
- Not partially disbursed, Line of Credit, partnered or one-time (L-REPAY-071); no overdue (L-REPAY-072).
- Selection is valid, unique, open and not before the skip date (L-REPAY-073-L-REPAY-076).
- No demand raised since the request; only the latest skip cancellable (L-REPAY-077, L-REPAY-078, L-REPAY-081).
- One live request per installment (L-REPAY-058); only an entitled user decides (L-REPAY-059, L-REPAY-063); an active schedule exists (L-REPAY-070).

### Loan Repayment Repost
- Date after the latest Normal Restructure and after migrated penalty (L-REPAY-219, L-REPAY-220).
- Not already queued or running (L-REPAY-222).

### Intake
- Bank transaction checks (L-REPAY-045, L-REPAY-206, L-REPAY-207). Bulk existence checks return a 404 status with a list rather than raising (L-REPAY-210).

## Permissions

| Document | Access | Rules |
|---|---|---|
| Loan Repayment | System Manager and Loan Manager full; Loan Reporter read and report | L-REPAY-012 |
| Loan Repayment Schedule | Same pattern without cancel or amend | L-REPAY-022 |
| Loan Repayment Repost | System Manager only | L-REPAY-032 |
| Loan Installment Skip Request | System Manager, Loan Manager (no delete), Employee on own drafts | L-REPAY-039, L-REPAY-043, L-REPAY-052, L-REPAY-053 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `enable_loan_accounting` | Ledger postings, prepayment invoice, ledger button | L-REPAY-050, L-REPAY-098, L-REPAY-163 |
| Company `interest_day_count_convention` | Interest days and year divisor | L-REPAY-294, L-REPAY-295, L-REPAY-310 |
| Company `loan_gl_consolidation_start_date` | Reconsolidation after a repost | L-REPAY-228, L-REPAY-229 |
| Company and Loan Product `collection_offset_sequence_for_*` | Order of allocation | L-REPAY-152, L-REPAY-173 |
| Loan Product `emi_rounding_method` | Installment rounding | L-REPAY-248, L-REPAY-298 |
| Loan Product `bpi_recovery_method` | How broken period interest is recovered | L-REPAY-275, L-REPAY-276, L-REPAY-311, L-REPAY-312 |
| Loan Product `validate_normal_repayment` | Caps a Normal Repayment | L-REPAY-131 |
| Loan Product `write_off_amount` | Closure tolerance | L-REPAY-131, L-REPAY-141, L-REPAY-176 |
| Loan Product `excess_amount_acceptance_limit` | Overpayment tolerance | L-REPAY-141 |
| Loan Product `installment_skip_needs_approval` | Approval or automatic approval | L-REPAY-060 |
| Loan Product accounts | Payment, waiver, recovery, suspense and receivable accounts | L-REPAY-089, L-REPAY-090, L-REPAY-114, L-REPAY-170 |
| Loan `installment_skip_approver` | Approver of skip requests | L-REPAY-056 |
| Loan `freeze_date` | Cut-off for unbooked figures | L-REPAY-185, L-REPAY-186 |
| Loan Partner `enable_partner_accounting` | Partner entries | L-REPAY-167, L-REPAY-307 |
| Mode of Payment, Bank Account | Default payment account | L-REPAY-089 |
| System default `currency_precision` | Rounding, 2 if unset | L-REPAY-092, L-REPAY-177, L-REPAY-298 |
| System default `migrated_penalty_booked_till` | Migrated penalty date check | L-REPAY-219 |
| Repost switches | Clear allocation, delete ledger entries, cancel future EMI demands, cancel future accruals and demands, ignore on-cancel amount update (no use found) | L-REPAY-029, L-REPAY-218, L-REPAY-230, L-REPAY-231, L-REPAY-233 |

## Scheduled and background work

| Work | Trigger | Rules |
|---|---|---|
| Credit notes for waived charges, up to 500 a run | Hourly | L-REPAY-217 |
| Repost for a back-dated repayment | Queued after commit | L-REPAY-108, L-REPAY-223, L-REPAY-225 |
| Long-range repost | Queued on submit when older than six months | L-REPAY-222 |
| Full Settlement waivers and write-off | Queued on submit; reversal queued on cancel | L-REPAY-103, L-REPAY-139, L-REPAY-174 |
| Installment counts and shortfall status | After commit | L-REPAY-137, L-REPAY-199 |
| Catch-up accrual, demands, classification | On submit or cancel | L-REPAY-105, L-REPAY-119 |
| Schedule accrual and demand reversal | Long queue on schedule cancel | L-REPAY-259 |
| Ledger reconsolidation | Long queue after repost | L-REPAY-228, L-REPAY-229 |
| Bulk repayment batch | Background job with trace id | L-REPAY-211, L-REPAY-213 |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `calculate_amounts` | Preview dues for a loan and date | L-REPAY-048, L-REPAY-049, L-REPAY-197, L-REPAY-198 |
| Bulk dues method | Dues for many loans | L-REPAY-188-L-REPAY-195 |
| Bulk repayment intake | Accept a list of repayments | L-REPAY-210-L-REPAY-216 |
| Bank transaction repayment (POST) | Create and reconcile from a deposit | L-REPAY-206-L-REPAY-209 |
| `search_skippable_loans` | Loan picker for skip requests | L-REPAY-067 |
| `get_upcoming_installments` | Installments that can be skipped | L-REPAY-041, L-REPAY-066 |

Framework registrations (audit trail, accounting dimensions, accounting repost, bank reconciliation) are in L-REPAY-051.

## Client-side behaviour

- The repayment form filters links and recalculates amounts when loan, value date or type changes (L-REPAY-046-L-REPAY-049).
- It tests a `payment_type` value that the form does not have, and writes charges to a table the definition lacks (L-REPAY-004, L-REPAY-049).
- The skip form's decision buttons do not exclude the requester, while the server does (L-REPAY-042, L-REPAY-059).
- The bank screen's loan status filter has no server counterpart (L-REPAY-209).
- List indicators: L-REPAY-023, L-REPAY-034.

## India-specific behaviour

No rule in this package is specific to India.

## Reports

This package defines no report. It offers only list indicators and a ledger button (L-REPAY-023, L-REPAY-034, L-REPAY-050).

## Porting notes

### Framework assumptions
- Document status (draft, submitted, cancelled) drives all effects. A repost flips it in memory and rewrites rows directly without running the submit handler (L-REPAY-232, L-REPAY-238, L-REPAY-241).
- Many writes go straight to the database, bypassing validation and events (L-REPAY-126, L-REPAY-231, L-REPAY-306).
- Schedule rows are regenerated on every validation, so manual edits are lost (L-REPAY-245).
- Month addition clamps to month end, and a series that reaches month end stays there (L-REPAY-297).
- Rounding: the installment "Round to Nearest" is half-up to whole units; only "No Rounding" follows the system rounding method (L-REPAY-298).

### Concurrency and atomicity
- Dues are read with row locks during validation so two payments cannot take the same demand (L-REPAY-095, L-REPAY-179).
- Full Settlement follow-up and its cancellation are queued and not atomic with the payment (L-REPAY-139, L-REPAY-174).
- Bulk intake commits per group, and a failed follow-up stops the remaining loans (L-REPAY-213, L-REPAY-216).
- Reconsolidation commits month by month (L-REPAY-229).
- The write limit is multiplied on each repost on the same connection (L-REPAY-226).

### Performance
- Demand updates are batched by 500 (L-REPAY-144). Waiver credit notes are capped at 500 and failures are retried first, so permanent failures can block newer ones (L-REPAY-217).
- The row loop has no iteration limit (L-REPAY-305).

### Behaviour that looks defective (decide before reproducing)
| Issue | Rules |
|---|---|
| Previewing dues of a demand loan books a real accrual | L-REPAY-187 |
| Small principal remainder may be counted twice | L-REPAY-138 |
| Settlement reversal of normal interest is not limited to the disbursement | L-REPAY-104 |
| Cancelling a Charges Waiver leaves loan totals unchanged | L-REPAY-143 |
| Charges sharing a suspense account keep only the last amount | L-REPAY-110 |
| Partner share of whole amount not divided by 100 for POS reduction | L-REPAY-161 |
| Balance test rounds to whole units | L-REPAY-261 |
| Early-payment submit sets a meaningless period count in memory | L-REPAY-255 |
| Bulk figures differ from single-loan figures | L-REPAY-190, L-REPAY-191, L-REPAY-193 |
| Bulk follow-up stops at the earliest of the groups' last dates | L-REPAY-214 |
| Bulk failure handler may record the wrong row or fail | L-REPAY-213 |
| Flat schedule with non-monthly frequency charges one day of interest per row | L-REPAY-303 |
| Broken period accrual found by amount on cancel | L-REPAY-258 |
| Advance payment schedule with no open row would fail | L-REPAY-253, L-REPAY-306 |
| Unused date helpers behave unlike the ones in use | L-REPAY-196 |

## Open questions

- Is losing the returned charge rows in the form intended (L-REPAY-049)?
- Is the principal remainder really double counted (L-REPAY-138)?
- Is the accrual written during a preview intended (L-REPAY-187)?
- Should bulk follow-up use the latest rather than the earliest last date (L-REPAY-214)?
- What, if anything, uses the ignore on-cancel amount update switch (L-REPAY-218)?
- Does anything save the period count set after an early-payment schedule submit (L-REPAY-255)?
- Is a flat-rate schedule with a non-monthly frequency a supported combination (L-REPAY-301)?

## Rule index by area

| Area | Rules |
|---|---|
| Data model, naming, permissions | L-REPAY-001-L-REPAY-044 |
| Bank repayment types and repayment form behaviour | L-REPAY-045-L-REPAY-051 |
| Skip requests and skip restructure | L-REPAY-052-L-REPAY-088 |
| Repayment validation and submission | L-REPAY-089-L-REPAY-132 |
| Allocation, closure, demands, ledger | L-REPAY-133-L-REPAY-176 |
| Dues calculation | L-REPAY-177-L-REPAY-205 |
| Bank and bulk intake, waiver job | L-REPAY-206-L-REPAY-217 |
| Repost | L-REPAY-218-L-REPAY-244 |
| Schedule building and row mathematics | L-REPAY-245-L-REPAY-315 |
