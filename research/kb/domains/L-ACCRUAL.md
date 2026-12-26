# Interest accrual, demands, restructuring, write-off and classification

Package L-ACCRUAL. Source: the lending application. Rule ids refer to `research/kb/rules/L-ACCRUAL.jsonl`.

## Purpose and scope

This package covers what happens to a running loan between disbursement and closure:
- interest and penal interest are accrued;
- amounts that fall due are raised as demands;
- terms are restructured;
- balances are adjusted or written off;
- suspense accounting is kept for non-performing loans;
- entries are optionally consolidated monthly;
- batch runs do classification, dunning, security shortfall checks, restructure limits and statement e-mails.

Repayment allocation and repayment schedule building belong to L-REPAY. Loan set-up and disbursement belong to L-LOAN.

## Entities

### Master and configuration records
| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Loan Classification | Asset classification category | Unique code, name | Named by range rows | No submit | L-ACCRUAL-018-L-ACCRUAL-020 |
| Loan Classification Range | Child table: days-past-due band | Code, min and max days, written-off flag | Child of a parent record | Follows parent | L-ACCRUAL-021, L-ACCRUAL-022 |
| Loan Demand Offset Order | Appropriation sequence | Unique title, components | Used by repayment allocation | No submit; two default components | L-ACCRUAL-030-L-ACCRUAL-032, L-ACCRUAL-159 |
| Loan Demand Offset Detail | Child table: one component | Component kind | Child of offset order | Follows parent | L-ACCRUAL-028, L-ACCRUAL-029 |

### Transactions
| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Loan Interest Accrual | Normal or penal interest for a period | Period, base, rate, amounts, NPA flags | Loan, schedule, demand, journal entries | Submittable | L-ACCRUAL-033-L-ACCRUAL-037, L-ACCRUAL-160-L-ACCRUAL-169 |
| Loan Demand | An amount that has fallen due | Type, subtype, amounts, outstanding | Loan, disbursement, schedule row, invoice | Submittable, system created | L-ACCRUAL-023-L-ACCRUAL-027, L-ACCRUAL-133-L-ACCRUAL-143 |
| Loan Restructure | Change of loan terms | Type, overdue snapshot, new terms, status | Loan, schedule, repayments | Submittable plus approval status | L-ACCRUAL-041-L-ACCRUAL-049, L-ACCRUAL-210-L-ACCRUAL-272 |
| Loan Restructure Charges | Child table: overdue or new charge | Overdue, capitalise, waive | Child of restructure | Follows parent | L-ACCRUAL-050, L-ACCRUAL-051, L-ACCRUAL-219-L-ACCRUAL-222 |
| Loan Adjustment | Set of repayment-type amounts applied together | Date, foreclosure type, rows | Creates repayments | Submittable | L-ACCRUAL-009-L-ACCRUAL-011, L-ACCRUAL-123-L-ACCRUAL-126 |
| Loan Adjustment Detail | Child table: type and amount | Repayment type, amount | Child of adjustment | Follows parent | L-ACCRUAL-012, L-ACCRUAL-013 |
| Loan Balance Adjustment | Credit or debit adjustment of a loan | Direction, amount, accounts | Loan, optional restructure | Submittable, cancellable | L-ACCRUAL-014-L-ACCRUAL-017, L-ACCRUAL-127-L-ACCRUAL-132 |
| Loan Write Off | Write-off of principal | Amount, account, settlement flag | Loan, disbursement | Submittable, submit queued | L-ACCRUAL-056-L-ACCRUAL-059, L-ACCRUAL-274-L-ACCRUAL-293 |

### Logs
| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Days Past Due Log | One days-past-due reading | Loan, date, days, run | Classification run | System written | L-ACCRUAL-001-L-ACCRUAL-003 |
| Loan NPA Log | One change of NPA state | Loan, NPA, manual, event, delinked | Loan | Delinked, not deleted | L-ACCRUAL-038-L-ACCRUAL-040, L-ACCRUAL-209 |
| Loan Restructure Limit Log | Branch limit position | Normal and delinquent limits | Branch, company | One per month | L-ACCRUAL-052-L-ACCRUAL-055, L-ACCRUAL-365 |

### Runs and batch documents
| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Loan Accrual Repost | Repost of accrual ledger entries | Date range, loans | Accruals | Submittable | L-ACCRUAL-004-L-ACCRUAL-006, L-ACCRUAL-118-L-ACCRUAL-122 |
| Loan Accrual Repost Detail | Child table: one loan | Loan | Child of repost | Follows parent | L-ACCRUAL-007, L-ACCRUAL-008 |
| Process Loan Interest Accrual | One accrual run | Date, filters | Accruals | Submittable | L-ACCRUAL-075-L-ACCRUAL-077, L-ACCRUAL-352-L-ACCRUAL-356 |
| Process Loan Demand | One demand run | Date, filters | Demands | Submittable | L-ACCRUAL-072-L-ACCRUAL-074, L-ACCRUAL-349-L-ACCRUAL-351 |
| Process Loan Classification | One classification run | Date, filters, flags | Days past due logs | Submittable | L-ACCRUAL-069-L-ACCRUAL-071, L-ACCRUAL-342-L-ACCRUAL-348 |
| Process Collection Dunning | One dunning run | Date, filters | Collection cases | Submittable | L-ACCRUAL-060-L-ACCRUAL-062, L-ACCRUAL-311-L-ACCRUAL-316 |
| Process Loan Accounting | Monthly consolidated voucher of a loan | Month, period, detail | Accruals, demands, journal entries | Submittable, cancellable in code | L-ACCRUAL-063-L-ACCRUAL-066, L-ACCRUAL-317-L-ACCRUAL-333 |
| Process Loan Accounting Detail | Child table: consolidated line | Account, debit, credit, count | Child of voucher | Read-only | L-ACCRUAL-067, L-ACCRUAL-068 |
| Process Loan Restructure Limit | One limit computation | Date | Limit logs | Flagged submittable, no role may submit | L-ACCRUAL-078-L-ACCRUAL-080 |
| Process Loan Security Shortfall | One shortfall check | Time | Shortfalls | Submittable | L-ACCRUAL-081-L-ACCRUAL-083, L-ACCRUAL-366-L-ACCRUAL-370 |
| Process Loan Statement of Accounts | Saved statement e-mail configuration | Filters, applicants, schedule | Report Loan Statement of Account | Not submittable | L-ACCRUAL-084-L-ACCRUAL-089, L-ACCRUAL-377-L-ACCRUAL-396 |
| Process Loan Statement of Accounts Applicant | Child table: recipient | Type, applicant, e-mail | Child of the above | Follows parent | L-ACCRUAL-090, L-ACCRUAL-091 |

Permissions are given per record in L-ACCRUAL-002, L-ACCRUAL-005, L-ACCRUAL-010, L-ACCRUAL-015, L-ACCRUAL-019, L-ACCRUAL-024, L-ACCRUAL-031, L-ACCRUAL-034, L-ACCRUAL-039, L-ACCRUAL-042, L-ACCRUAL-053, L-ACCRUAL-057, L-ACCRUAL-061, L-ACCRUAL-064, L-ACCRUAL-070, L-ACCRUAL-073, L-ACCRUAL-076, L-ACCRUAL-079, L-ACCRUAL-082 and L-ACCRUAL-085. Notable points:
- Loan Restructure, Loan Adjustment, Loan Accrual Repost and Process Loan Demand grant cancel to no role.
- Process Loan Restructure Limit grants submit to no role.
- Loan Restructure Limit Log is read-only for Loan Reporter (L-ACCRUAL-053).

## Lifecycle and states

### Restructure
- Approval status is separate from document state: Initiated, Approved, Rejected (L-ACCRUAL-044, L-ACCRUAL-233).
- A Pre Payment restructure is Approved at submit; others become Initiated (L-ACCRUAL-233, L-ACCRUAL-234).
- A decided status cannot be changed (L-ACCRUAL-236). The workflow runs only when the previous status was Initiated (L-ACCRUAL-237).
- Only one Initiated restructure per loan (L-ACCRUAL-211). While it exists, unrelated balance adjustments are refused (L-ACCRUAL-129).

### Schedule under restructure
- A draft is created or refreshed, then submitted as Initiated (L-ACCRUAL-230-L-ACCRUAL-235).
- On approval it becomes Active and the old one Restructured or Rescheduled (L-ACCRUAL-238, L-ACCRUAL-241). On rejection it becomes Rejected (L-ACCRUAL-240).

### Demand and accrual
- Submit posts entries; cancel reverses them now or later (L-ACCRUAL-135, L-ACCRUAL-137, L-ACCRUAL-162, L-ACCRUAL-164).

### Write-off
- Loan status becomes Written Off, except after a first settlement write-off (L-ACCRUAL-286). Cancel gives Written Off or Disbursed (L-ACCRUAL-287).

## Main flows

### 1. Accrual run
1. The daily job creates a run per non-group company when yesterday is an accrual day (L-ACCRUAL-354-L-ACCRUAL-356, L-ACCRUAL-175).
2. Loans are selected and batched (L-ACCRUAL-187, L-ACCRUAL-188).
3. Per loan: penal interest first (unless triggered by a demand), then normal interest; a freeze date replaces the run date (L-ACCRUAL-189, L-ACCRUAL-190).
4. Term loans: build period ends per schedule and book each positive period (L-ACCRUAL-170, L-ACCRUAL-173, L-ACCRUAL-174, L-ACCRUAL-178, L-ACCRUAL-206-L-ACCRUAL-208).
5. Demand loans: one accrual from the last accrual date (L-ACCRUAL-171).

### 2. Demand run
1. A run generates term loan demands, then demand loan demands (L-ACCRUAL-349, L-ACCRUAL-351).
2. Term loans: due schedule rows raise Interest and Principal demands (L-ACCRUAL-144-L-ACCRUAL-149).
3. Demand loans: undemanded accrued interest raises a Normal demand (L-ACCRUAL-151-L-ACCRUAL-153).
4. Demands are created by one routine and counters are refreshed (L-ACCRUAL-154, L-ACCRUAL-150).
5. A demand from a run for interest also triggers accrual to the previous day (L-ACCRUAL-136).

### 3. Restructure
1. Validate in the order of L-ACCRUAL-210: pending restructure, date, tenure, overdue figures, deposit, waivers, charges, balances, skip, defaults, start date, new amount and terms (L-ACCRUAL-211-L-ACCRUAL-229).
2. Create the draft schedule (L-ACCRUAL-230-L-ACCRUAL-232).
3. Submit; on approval run waivers, capitalisations and adjustments, retire the old schedule, update the loan and activate the new one (L-ACCRUAL-238-L-ACCRUAL-245).
4. Waivers, capitalisations and adjustments run only for a Normal Restructure with non-zero unaccrued interest (L-ACCRUAL-251). Their order: L-ACCRUAL-252-L-ACCRUAL-258, L-ACCRUAL-262.
5. Post-restructure charges are invoiced and capitalised (L-ACCRUAL-259-L-ACCRUAL-261). System repayments are built as in L-ACCRUAL-265, L-ACCRUAL-266.
6. Cancel: L-ACCRUAL-246-L-ACCRUAL-249, L-ACCRUAL-264.

### 4. Part prepayment restructure
A draft restructure per repayment is built from the Active schedule; Advance Payment may reduce the instalment or the tenure (L-ACCRUAL-267-L-ACCRUAL-273).

### 5. Loan adjustment and foreclosure
1. A foreclosure type adds a security deposit row and checks the shortfall (L-ACCRUAL-123, L-ACCRUAL-124).
2. Submit creates one repayment per non-zero row (L-ACCRUAL-125). Picker filters are browser only (L-ACCRUAL-093, L-ACCRUAL-126).

### 6. Balance adjustment
Validate, default, block while a restructure is pending, accrue first for running demand loans, update the loan total and post (L-ACCRUAL-127-L-ACCRUAL-132).

### 7. Write-off
1. Default and validate the amount (L-ACCRUAL-274-L-ACCRUAL-276).
2. Unless a settlement: process demands (L-ACCRUAL-278).
3. Book unbooked interest as a demand (L-ACCRUAL-279-L-ACCRUAL-281).
4. Post the write-off entry (L-ACCRUAL-288).
5. In the background: waive penalty, interest and charges, release suspense and classify (L-ACCRUAL-282, L-ACCRUAL-283, L-ACCRUAL-291-L-ACCRUAL-293).
6. Release charge suspense, close a salary-repaid employee loan if clear, update the loan (L-ACCRUAL-277, L-ACCRUAL-286, L-ACCRUAL-289).
7. Cancel: L-ACCRUAL-284, L-ACCRUAL-285, L-ACCRUAL-287, L-ACCRUAL-290.

### 8. Monthly ledger consolidation
1. Enabled by company settings and start date (L-ACCRUAL-317, L-ACCRUAL-334).
2. The daily job queues every completed month (L-ACCRUAL-339, L-ACCRUAL-340); company runs are batched (L-ACCRUAL-111, L-ACCRUAL-336-L-ACCRUAL-338); a repost triggers its own (L-ACCRUAL-341).
3. Per loan and month: create a voucher if there is pending work (L-ACCRUAL-333, L-ACCRUAL-335).
4. Net the source entries, post, record details, mark sources and rebuild NPA suspense (L-ACCRUAL-318-L-ACCRUAL-327, L-ACCRUAL-330-L-ACCRUAL-332).
5. Cancel reverses and returns sources to pending (L-ACCRUAL-328, L-ACCRUAL-329).

### 9. Classification, dunning, shortfall
- Classification: L-ACCRUAL-342-L-ACCRUAL-348. The days-past-due computation itself belongs to L-LOAN.
- Dunning: open cases, one reminder per cadence (L-ACCRUAL-311-L-ACCRUAL-316).
- Shortfall: serialised run, then margin calls (L-ACCRUAL-113, L-ACCRUAL-367-L-ACCRUAL-372).

### 10. Accrual repost
Written-off and settled loans are rebuilt before, and reversed after, the write-off date, and unbalanced cancelled accruals repaired. Disbursed and Active loans get missing entries (L-ACCRUAL-118-L-ACCRUAL-122).

### 11. Statements
Defaults and validation, per-applicant report, PDF, e-mail or download, schedule advance (L-ACCRUAL-377-L-ACCRUAL-396).

## Calculations

| Topic | Summary | Rules |
|---|---|---|
| Day count | Actual or 30-day months; divisor 365, 360 or actual; 31st-start allowance | L-ACCRUAL-108, L-ACCRUAL-196, L-ACCRUAL-198-L-ACCRUAL-201 |
| Interest for a span | principal x rate / (divisor x 100) x days, unrounded; Actual/Actual across years weighted | L-ACCRUAL-176, L-ACCRUAL-197, L-ACCRUAL-202, L-ACCRUAL-203 |
| Period ends | Daily, weekly or month end; installment and maturity dates; freeze date | L-ACCRUAL-173, L-ACCRUAL-178, L-ACCRUAL-207, L-ACCRUAL-208 |
| Period principal | Schedule row balance, else current principal | L-ACCRUAL-179 |
| Start of accrual | Last accrual, moratorium, disbursement, migration date | L-ACCRUAL-191-L-ACCRUAL-195 |
| Accrual rounding | Booked only if the rounded amount is above 0 | L-ACCRUAL-174, L-ACCRUAL-177 |
| Penal rate and grace | Loan rate else product rate; charged once past grace | L-ACCRUAL-180 |
| Penal base | Unpaid EMI demands per installment with principal outstanding | L-ACCRUAL-181, L-ACCRUAL-182 |
| Penal split | One day at penal rate, split into regular (additional) and penalty | L-ACCRUAL-183, L-ACCRUAL-184, L-ACCRUAL-186 |
| Demand loan demand | Accruals since the last demand, capped at undemanded interest | L-ACCRUAL-153 |
| Demand outstanding | Demand less paid | L-ACCRUAL-133 |
| Restructure overdue and balances | Snapshot, deposit set-off, waivers, capitalisation | L-ACCRUAL-215-L-ACCRUAL-223 |
| New loan amount and instalment | L-ACCRUAL-226-L-ACCRUAL-229, L-ACCRUAL-243 |
| Pending principal for write-off | L-ACCRUAL-276 |
| Recovery totals after write-off | L-ACCRUAL-308-L-ACCRUAL-310 |
| Restructure limits | Outstanding x percentage less used and in process | L-ACCRUAL-112, L-ACCRUAL-359-L-ACCRUAL-365 |
| Foreclosure shortfall | Net payable less adjustments, against product tolerance | L-ACCRUAL-124 |

Projecting interest writes nothing for term loans, but books a real accrual for demand loans (L-ACCRUAL-172).

## Ledger postings

| Event | Debit | Credit | Reversal | Rules |
|---|---|---|---|---|
| Normal interest accrual | Interest accrued | Interest income | On cancel, now or later | L-ACCRUAL-167, L-ACCRUAL-168 |
| Penal accrual | Penalty accrued | Penalty income | Same | L-ACCRUAL-167 |
| Additional interest | Additional interest accrued | Additional interest income | Same | L-ACCRUAL-169 |
| Interest, penalty, additional demand | Receivable | Accrued | On cancel | L-ACCRUAL-141, L-ACCRUAL-143 |
| Broken period interest demand | Recovery account, then interest receivable | Interest receivable, then accrued | On cancel | L-ACCRUAL-142 |
| NPA suspense on accrual | Income | Suspense | Journal cancelled | L-ACCRUAL-162, L-ACCRUAL-163 |
| Balance adjustment, credit | Adjustment account | Receivable | On cancel | L-ACCRUAL-132 |
| Balance adjustment, debit | Receivable | Adjustment account | On cancel | L-ACCRUAL-132 |
| Write-off | Write-off account | Loan account | On cancel | L-ACCRUAL-288 |
| Suspense release | Suspense | Income, or waiver account in write-off mode | Sides swapped | L-ACCRUAL-294-L-ACCRUAL-302 |
| Charge suspense release | Charge suspense | Charge income or write-off | Sides swapped | L-ACCRUAL-303-L-ACCRUAL-307 |
| Consolidated voucher | Net of merged buckets | Net of merged buckets | Reverse entries | L-ACCRUAL-110, L-ACCRUAL-324, L-ACCRUAL-325, L-ACCRUAL-328 |
| Monthly NPA suspense | Income accounts | Suspense accounts | Rebuilt each run | L-ACCRUAL-330-L-ACCRUAL-332 |

No entries are made for:
- principal demands, charge demands and any demand of a written-off loan (L-ACCRUAL-140);
- accounting disabled, consolidation or imported records (L-ACCRUAL-139, L-ACCRUAL-165);
- accruals dated on or after a write-off (L-ACCRUAL-166);
- restructure Principal Capitalization repayments (L-ACCRUAL-263).

Credit notes and charge invoices: L-ACCRUAL-137, L-ACCRUAL-138, L-ACCRUAL-158, L-ACCRUAL-260, L-ACCRUAL-261.

## Validations by document

| Document | Refused when | Rules |
|---|---|---|
| Loan Balance Adjustment | Amount zero or negative; restructure pending | L-ACCRUAL-127, L-ACCRUAL-129 |
| Loan Adjustment | Foreclosure shortfall above tolerance | L-ACCRUAL-124 |
| Loan Interest Accrual | No amount; overlapping normal accrual; missing suspense or posting account | L-ACCRUAL-160, L-ACCRUAL-161, L-ACCRUAL-163, L-ACCRUAL-167 |
| Loan Demand | Account pair missing | L-ACCRUAL-141 |
| Accrual processing | Company frequency unset or unknown | L-ACCRUAL-173, L-ACCRUAL-190 |
| Penal and repost dates | Inside a migrated combined penalty entry | L-ACCRUAL-185 |
| Loan Restructure | Another initiated; date before last accrual; waiver above overdue; charges not reconciled; capitalise out of range; start before restructure date; decided status changed; skip checks; not the latest skip on cancel | L-ACCRUAL-211-L-ACCRUAL-213, L-ACCRUAL-218, L-ACCRUAL-221, L-ACCRUAL-222, L-ACCRUAL-225, L-ACCRUAL-236, L-ACCRUAL-246 |
| Loan Write Off | Amount differs from pending principal | L-ACCRUAL-275 |
| Process Loan Classification | Backdated without a loan; no write access | L-ACCRUAL-342, L-ACCRUAL-346 |
| Process Loan Statement of Accounts | No applicants; no permission | L-ACCRUAL-378, L-ACCRUAL-390-L-ACCRUAL-393 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `loan_accrual_frequency` | Accrual days and period ends; mandatory | L-ACCRUAL-175, L-ACCRUAL-190, L-ACCRUAL-355 |
| Company `interest_day_count_convention` | Days and divisor | L-ACCRUAL-108, L-ACCRUAL-198, L-ACCRUAL-201 |
| Company `enable_loan_accounting` | All loan postings and journals, buttons | L-ACCRUAL-092, L-ACCRUAL-165, L-ACCRUAL-301, L-ACCRUAL-321 |
| Company `loan_gl_consolidation`, `loan_gl_consolidation_start_date` | Deferred posting and monthly vouchers | L-ACCRUAL-139, L-ACCRUAL-317, L-ACCRUAL-334, L-ACCRUAL-339 |
| Company asynchronous reversal setting | Reversal deferred to a job | L-ACCRUAL-137, L-ACCRUAL-164 |
| Company `watch_period_post_loan_restructure_in_days` | Watch period after NPA restructure | L-ACCRUAL-242 |
| Company and Branch `loan_restructure_limit`, `delinquent_limit` | Limit percentages | L-ACCRUAL-360 |
| Loan Product `penalty_interest_rate`, `grace_period_in_days` | Penal interest | L-ACCRUAL-180 |
| Loan Product same-as-regular-accounts switch | Additional interest accounts replaced | L-ACCRUAL-296 |
| Loan Product `write_off_amount`, `write_off_account` | Foreclosure tolerance, default account | L-ACCRUAL-124, L-ACCRUAL-274 |
| Loan Product `advance_payment_handling` | Reduce EMI or tenure | L-ACCRUAL-269, L-ACCRUAL-270 |
| Loan Product `emi_rounding_method` | Instalment rounding | L-ACCRUAL-227, L-ACCRUAL-228 |
| Loan `freeze_date` | Caps accrual and demands | L-ACCRUAL-147, L-ACCRUAL-180, L-ACCRUAL-189, L-ACCRUAL-206 |
| Loan `penalty_charges_rate`, `no_interest_till_month_end` | Rate override, start shift | L-ACCRUAL-180, L-ACCRUAL-192 |
| Lending Settings `enable_margin_call`, `margin_cure_days` | Margin calls | L-ACCRUAL-372 |
| Global `migrated_penalty_booked_till` | Migrated penalty guard | L-ACCRUAL-185 |
| System `currency_precision` | Rounding, 2 if unset | L-ACCRUAL-124, L-ACCRUAL-154, L-ACCRUAL-275 |

## Scheduled and background work

| Work | Frequency or trigger | Rules |
|---|---|---|
| Accrual run | Daily | L-ACCRUAL-354 |
| Demand run | Daily long | L-ACCRUAL-351 |
| Classification run | Daily long | L-ACCRUAL-348 |
| Dunning run | Daily long | L-ACCRUAL-316 |
| Consolidation per month | Daily | L-ACCRUAL-339 |
| Shortfall check and margin calls | Daily, and after a security price update | L-ACCRUAL-113, L-ACCRUAL-369, L-ACCRUAL-370 |
| Automatic statements | Daily | L-ACCRUAL-396 |
| Restructure limits | Monthly | L-ACCRUAL-358 |
| Batches: demands 5000, accrual 3000, classification 5000, dunning 5000, consolidation 3000 | Long queue after commit | L-ACCRUAL-144, L-ACCRUAL-151, L-ACCRUAL-188, L-ACCRUAL-312, L-ACCRUAL-337, L-ACCRUAL-344 |
| Accrual repost over 10 loans | Long queue | L-ACCRUAL-118 |
| Write-off follow-up | Long queue after commit | L-ACCRUAL-282 |
| Deferred ledger reversal | Background job | L-ACCRUAL-137, L-ACCRUAL-164 |
| Bulk interest rate change | Controller of a record with no definition | L-ACCRUAL-357 |

Demand, accrual, classification and dunning cancellations do not undo what the run created (L-ACCRUAL-315, L-ACCRUAL-347, L-ACCRUAL-350, L-ACCRUAL-353, L-ACCRUAL-368).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `calculate_amounts` (preview from restructure form) | Position of a loan on a date | L-ACCRUAL-096, L-ACCRUAL-250 |
| `set_completed_tenure` | Demanded installment count | L-ACCRUAL-214 |
| `send_emails` | E-mail statements | L-ACCRUAL-104, L-ACCRUAL-393, L-ACCRUAL-394 |
| `download_statements` | Consolidated PDF | L-ACCRUAL-104, L-ACCRUAL-392 |
| `fetch_applicants` | Applicant list | L-ACCRUAL-106, L-ACCRUAL-391 |
| `get_applicant_details` | Name and e-mail | L-ACCRUAL-107, L-ACCRUAL-390 |

## Client-side behaviour

- Ledger buttons: L-ACCRUAL-092, L-ACCRUAL-094, L-ACCRUAL-100.
- Picker filters: L-ACCRUAL-093, L-ACCRUAL-098, L-ACCRUAL-101, L-ACCRUAL-102, L-ACCRUAL-105.
- Form previews and enabling: L-ACCRUAL-095, L-ACCRUAL-096, L-ACCRUAL-099, L-ACCRUAL-103.
- List indicator and connections panels: L-ACCRUAL-097, L-ACCRUAL-373-L-ACCRUAL-376.

## India-specific behaviour

Balance adjustments, interest accruals and write-offs are registered for a mandatory audit trail, with Indian company law given as the reason (L-ACCRUAL-117). Demands are not in that list. No other rule is specific to India.

## Reports

This package defines no report of its own. The statement run prints the Loan Statement of Account report, which is owned elsewhere, for one applicant at a time:
- Filters: company, applicant type and applicant, loan product, date range and grouping (L-ACCRUAL-380).
- Empty statements and unreadable applicants are skipped (L-ACCRUAL-381, L-ACCRUAL-382).
- Layout: letter head, terms, orientation and page breaks (L-ACCRUAL-114, L-ACCRUAL-383-L-ACCRUAL-385).

Columns and figures belong to the report's own package.

## Other registrations

Logs do not block deletion of linked documents (L-ACCRUAL-115). Accrual and demand records carry accounting dimensions (L-ACCRUAL-116).

## Porting notes

### Framework assumptions
- Submit, cancel and update-after-submit drive the effects; restructure approval happens in the same or a later update (L-ACCRUAL-234, L-ACCRUAL-237).
- Some writes bypass document events (L-ACCRUAL-322, L-ACCRUAL-357, L-ACCRUAL-395).
- Submission of a write-off is asynchronous and its waivers follow after commit (L-ACCRUAL-056, L-ACCRUAL-277, L-ACCRUAL-282).
- Posting dates are overwritten with today on demands and write-offs, and accrual date on accruals (L-ACCRUAL-133, L-ACCRUAL-160, L-ACCRUAL-274).

### Concurrency and transactions
- Row locks protect demand generation and consolidation (L-ACCRUAL-146, L-ACCRUAL-333).
- Loan adjustment totals are updated without a lock (L-ACCRUAL-130). The accrual overlap check is not concurrency safe (L-ACCRUAL-161).
- The shortfall job uses a file lock, which works only on a shared file system (L-ACCRUAL-113).
- Batches commit per loan or case (L-ACCRUAL-149, L-ACCRUAL-189, L-ACCRUAL-313, L-ACCRUAL-345). The consolidation batch commits partial work of a failed loan (L-ACCRUAL-338).
- Demand loan demand errors are swallowed without rollback (L-ACCRUAL-152).

### Performance
- Large runs are split into queued batches; an asynchronous reversal job handles cancelled entries (L-ACCRUAL-137, L-ACCRUAL-188).
- Statement download builds the PDFs twice (L-ACCRUAL-104).

### Behaviour that looks defective (decide before reproducing)
| Issue | Rules |
|---|---|
| Demand loan projection books a real accrual | L-ACCRUAL-172 |
| Waivers and adjustments skipped when unaccrued interest is zero | L-ACCRUAL-238, L-ACCRUAL-251 |
| Penalty part of deposit stored in a field that does not exist | L-ACCRUAL-216 |
| Restructure cancel does not restore loan totals, NPA state or watch period | L-ACCRUAL-243, L-ACCRUAL-247 |
| No ledger reversal for demands cancelled after write-off | L-ACCRUAL-140 |
| No penal interest where principal is fully paid | L-ACCRUAL-181 |
| Product-limited demand run still serves all demand loans | L-ACCRUAL-151, L-ACCRUAL-349 |
| Settlement write-off cannot be partial; a Disbursed branch is unreachable | L-ACCRUAL-275, L-ACCRUAL-286 |
| Salary-loan cancel path targets the wrong record; Closed may be overwritten | L-ACCRUAL-289, L-ACCRUAL-290 |
| Consolidation detection and gathering use different start dates and import filters | L-ACCRUAL-320, L-ACCRUAL-335 |
| NPA rebuild ignores suspense released by repayments | L-ACCRUAL-331 |
| Cancelled voucher's earlier suspense journals are not recreated | L-ACCRUAL-328 |
| Shortfall run ignores its loan and borrower fields | L-ACCRUAL-367 |
| Write-off form hint differs from the enforced figure | L-ACCRUAL-099 |
| Restructure preview ignores disbursement and writes a missing field | L-ACCRUAL-096 |
| One company without a frequency stops the scheduled accrual | L-ACCRUAL-190 |

## Open questions

- Is the unaccrued interest gate on restructure bookings intended (L-ACCRUAL-238, L-ACCRUAL-251)?
- Should the deposit reduce the penalty balance (L-ACCRUAL-216)?
- Does the overlap check ever match demand loan accruals without a disbursement (L-ACCRUAL-161)?
- Is a Rejected schedule meant to be restorable after cancel (L-ACCRUAL-249)?
- Is Process Loan Interest Change reachable without a definition (L-ACCRUAL-357)?
- Is skipping reversal for written-off demands intended (L-ACCRUAL-140)?
- Several definitions set no naming rule, and two fetch paths name no linked field; the framework defaults were not established (L-ACCRUAL-001, L-ACCRUAL-026, L-ACCRUAL-036).

## Rule index by area

| Area | Rules |
|---|---|
| Record definitions and permissions | L-ACCRUAL-001-L-ACCRUAL-091 |
| Form behaviour | L-ACCRUAL-092-L-ACCRUAL-107 |
| Constants, registrations, accrual repost | L-ACCRUAL-108-L-ACCRUAL-122 |
| Adjustments | L-ACCRUAL-123-L-ACCRUAL-132 |
| Demands | L-ACCRUAL-133-L-ACCRUAL-159 |
| Accrual and penal interest | L-ACCRUAL-160-L-ACCRUAL-209 |
| Restructure | L-ACCRUAL-210-L-ACCRUAL-273 |
| Write-off and suspense | L-ACCRUAL-274-L-ACCRUAL-310 |
| Dunning | L-ACCRUAL-311-L-ACCRUAL-316 |
| Consolidation | L-ACCRUAL-317-L-ACCRUAL-341 |
| Classification, demand and accrual runs | L-ACCRUAL-342-L-ACCRUAL-357 |
| Restructure limits and shortfall | L-ACCRUAL-358-L-ACCRUAL-372 |
| Connections and statements | L-ACCRUAL-373-L-ACCRUAL-396 |
