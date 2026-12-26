---
title: "Loans, products, applications, disbursement and partners"
description: "What the frappe/lending code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 2
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/lending` at commit `f81a4491e1cb` (6,709 lines of logic in 41 files). **348 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Package L-LOAN. Source: the lending application. Rule ids refer to `research/kb/rules/L-LOAN.jsonl`.

## Purpose and scope

This package covers the front half of a loan's life: the settings and product set-up, the application, the loan record, payouts (disbursements), refunds, branch transfers, co-lending partners, delinquency status and non performing asset (NPA) handling, collections follow-up, margin calls and bank clearance of loan vouchers. Interest accrual, demands, repayments, schedules, write-off and security records are used here but are owned by other packages.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle |
|---|---|---|---|---|
| Lending Settings | Single settings record for portal, margin calls and integrations ([L-LOAN-001](/kb/rules/l-loan-1/#l-loan-001) to [L-LOAN-005](/kb/rules/l-loan-1/#l-loan-005)) | Portal switches, approval mode, margin settings | Drives portal pages ([L-LOAN-123](/kb/rules/l-loan-2/#l-loan-123)) | No submit; renamable |
| Loan Category | Classification master for products ([L-LOAN-038](/kb/rules/l-loan-1/#l-loan-038), [L-LOAN-039](/kb/rules/l-loan-1/#l-loan-039)) | Unique name and code | Used by Loan Product and Loan | Can be disabled |
| Loan Charges | Child table: charge rows of a product ([L-LOAN-040](/kb/rules/l-loan-1/#l-loan-040)) | Charge item, basis, amount or percentage, accounts | Child of Loan Product | Follows parent |
| Loan Disbursement Charge | Child table: charges on a loan or payout ([L-LOAN-041](/kb/rules/l-loan-1/#l-loan-041)) | Charge, amount, account, treatment | Child of Loan and Loan Disbursement | Follows parent |
| Loan Product | Terms and accounts template ([L-LOAN-042](/kb/rules/l-loan-1/#l-loan-042) to [L-LOAN-053](/kb/rules/l-loan-1/#l-loan-053)) | Rate, schedule type, thresholds, accounts | Referenced by applications and loans | No submit; can be disabled |
| Loan Product Loan Partner | Child table: partners offered on a product ([L-LOAN-062](/kb/rules/l-loan-1/#l-loan-062)) | Partner link | Child of Loan Product | Follows parent |
| Loan Partner | Co-lending partner ([L-LOAN-054](/kb/rules/l-loan-1/#l-loan-054) to [L-LOAN-058](/kb/rules/l-loan-1/#l-loan-058)) | Share, base rate, guarantee type, accounts | Linked from Loan and products | No submit |
| Loan Partner Address | Child table: partner addresses ([L-LOAN-059](/kb/rules/l-loan-1/#l-loan-059)) | Address, primary flag | Child of Loan Partner | Follows parent |
| Loan Partner Adhoc Charges Shared | Child table: how adhoc charges are split ([L-LOAN-060](/kb/rules/l-loan-1/#l-loan-060)) | Charge item, ratio or percentage | Child of a partner record | Follows parent |
| Loan Partner Shareable | Child table: how collections or loan amount are split ([L-LOAN-061](/kb/rules/l-loan-1/#l-loan-061)) | Shareable item, parameter, percentages | Child of Loan Partner | Follows parent |
| Loan Application | A request for credit and its decision ([L-LOAN-022](/kb/rules/l-loan-1/#l-loan-022) to [L-LOAN-030](/kb/rules/l-loan-1/#l-loan-030)) | Applicant, product, amount, status, pledges | Becomes a Loan ([L-LOAN-244](/kb/rules/l-loan-3/#l-loan-244), [L-LOAN-245](/kb/rules/l-loan-3/#l-loan-245)) | Submittable; status Open, Approved, Rejected |
| Loan | The credit contract ([L-LOAN-009](/kb/rules/l-loan-1/#l-loan-009) to [L-LOAN-021](/kb/rules/l-loan-1/#l-loan-021)) | Applicant, product, amount, rate, status, running totals | Parent of disbursements, schedules, demands | Submittable |
| Loan Disbursement | One payout ([L-LOAN-031](/kb/rules/l-loan-1/#l-loan-031) to [L-LOAN-037](/kb/rules/l-loan-1/#l-loan-037)) | Loan, date, amount, tranche | Belongs to a Loan; owns a schedule for term loans | Submittable |
| Loan Refund | Money returned to the borrower ([L-LOAN-063](/kb/rules/l-loan-1/#l-loan-063) to [L-LOAN-065](/kb/rules/l-loan-1/#l-loan-065)) | Loan, amount, refund account, kind | Belongs to a Loan | Submittable |
| Loan Transfer | Move of loans between branches ([L-LOAN-066](/kb/rules/l-loan-1/#l-loan-066), [L-LOAN-067](/kb/rules/l-loan-1/#l-loan-067)) | From and to branch, date, loans | Lists loans; creates journal entries | Submittable |
| Loan Transfer Detail | Child table: one loan in a transfer ([L-LOAN-068](/kb/rules/l-loan-1/#l-loan-068)) | Loan link | Child of Loan Transfer | Follows parent |

## Lifecycle and states

### Loan status

Values are listed in rule [L-LOAN-011](/kb/rules/l-loan-1/#l-loan-011).

| Status | How it is reached | Ids |
|---|---|---|
| Draft, Sanctioned, Cancelled | Follow the document state; an imported Closed loan keeps its status | [L-LOAN-151](/kb/rules/l-loan-2/#l-loan-151) |
| Partially Disbursed, Disbursed | Set by disbursement totals against the loan amount | [L-LOAN-282](/kb/rules/l-loan-3/#l-loan-282), [L-LOAN-279](/kb/rules/l-loan-3/#l-loan-279) |
| Active | A line of credit after any disbursement or cancellation | [L-LOAN-282](/kb/rules/l-loan-3/#l-loan-282), [L-LOAN-279](/kb/rules/l-loan-3/#l-loan-279) |
| Loan Closure Requested | Closure request without auto close | [L-LOAN-174](/kb/rules/l-loan-2/#l-loan-174) |
| Closed | Closure with auto close, unsecured term loan closure, full excess refund, expired unused line of credit | [L-LOAN-174](/kb/rules/l-loan-2/#l-loan-174), [L-LOAN-176](/kb/rules/l-loan-2/#l-loan-176), [L-LOAN-318](/kb/rules/l-loan-3/#l-loan-318), [L-LOAN-224](/kb/rules/l-loan-2/#l-loan-224) |
| Written Off, Settled | Set by processes outside this package; they change classification, closure and NPA handling | [L-LOAN-203](/kb/rules/l-loan-2/#l-loan-203), [L-LOAN-205](/kb/rules/l-loan-2/#l-loan-205), [L-LOAN-173](/kb/rules/l-loan-2/#l-loan-173) |

### Loan Application
Status is Open, Approved or Rejected, held at a higher permission level ([L-LOAN-024](/kb/rules/l-loan-1/#l-loan-024), [L-LOAN-030](/kb/rules/l-loan-1/#l-loan-030)). It cannot change after submission once a live loan exists ([L-LOAN-227](/kb/rules/l-loan-2/#l-loan-227)). Only a submitted Approved application can become a loan or, if secured, carry a security assignment ([L-LOAN-088](/kb/rules/l-loan-1/#l-loan-088), [L-LOAN-244](/kb/rules/l-loan-3/#l-loan-244), [L-LOAN-161](/kb/rules/l-loan-2/#l-loan-161)).

### Disbursement
Draft, Submitted, Cancelled or Closed ([L-LOAN-032](/kb/rules/l-loan-1/#l-loan-032), [L-LOAN-258](/kb/rules/l-loan-3/#l-loan-258)). The latest tranche's schedule is Active and earlier ones Outdated ([L-LOAN-262](/kb/rules/l-loan-3/#l-loan-262), [L-LOAN-263](/kb/rules/l-loan-3/#l-loan-263)).

### NPA and classification
Days past due drive the NPA flag, the watch period and the classification code ([L-LOAN-192](/kb/rules/l-loan-2/#l-loan-192) to [L-LOAN-204](/kb/rules/l-loan-2/#l-loan-204)). NPA is applied to all open loans of the applicant ([L-LOAN-208](/kb/rules/l-loan-2/#l-loan-208) to [L-LOAN-214](/kb/rules/l-loan-2/#l-loan-214)). See Calculations.

## Main flows

### 1. Set up
1. Configure Lending Settings; publishing flags control the portal pages ([L-LOAN-121](/kb/rules/l-loan-2/#l-loan-121) to [L-LOAN-125](/kb/rules/l-loan-2/#l-loan-125), [L-LOAN-069](/kb/rules/l-loan-1/#l-loan-069) to [L-LOAN-074](/kb/rules/l-loan-1/#l-loan-074)).
2. Create categories, products and partners ([L-LOAN-042](/kb/rules/l-loan-1/#l-loan-042) to [L-LOAN-062](/kb/rules/l-loan-1/#l-loan-062), [L-LOAN-096](/kb/rules/l-loan-1/#l-loan-096), [L-LOAN-097](/kb/rules/l-loan-1/#l-loan-097), [L-LOAN-304](/kb/rules/l-loan-3/#l-loan-304) to [L-LOAN-311](/kb/rules/l-loan-3/#l-loan-311), [L-LOAN-298](/kb/rules/l-loan-3/#l-loan-298) to [L-LOAN-301](/kb/rules/l-loan-3/#l-loan-301)).

### 2. Application to loan
1. Validation values the pledges, derives and checks the amount, repayment method, company, repayment figures and sanctioned limit ([L-LOAN-226](/kb/rules/l-loan-2/#l-loan-226) to [L-LOAN-243](/kb/rules/l-loan-3/#l-loan-243)).
2. Before save, a Customer applicant is matched by e-mail or created with contact and address ([L-LOAN-228](/kb/rules/l-loan-2/#l-loan-228), [L-LOAN-229](/kb/rules/l-loan-2/#l-loan-229)). The form also offers duplicates ([L-LOAN-090](/kb/rules/l-loan-1/#l-loan-090), [L-LOAN-249](/kb/rules/l-loan-3/#l-loan-249)).
3. After approval, a security assignment is created and submitted if secured ([L-LOAN-246](/kb/rules/l-loan-3/#l-loan-246), [L-LOAN-247](/kb/rules/l-loan-3/#l-loan-247), [L-LOAN-088](/kb/rules/l-loan-1/#l-loan-088)).
4. The loan is mapped from the application ([L-LOAN-244](/kb/rules/l-loan-3/#l-loan-244), [L-LOAN-245](/kb/rules/l-loan-3/#l-loan-245), [L-LOAN-084](/kb/rules/l-loan-1/#l-loan-084), [L-LOAN-175](/kb/rules/l-loan-2/#l-loan-175)).

### 3. Loan validation and submission
1. Validation runs in the order of rule [L-LOAN-126](/kb/rules/l-loan-2/#l-loan-126): status, application, amount, defaults, company checks, sanctioned limit, cycle date, import checks, charge accounts, available limit, repayment terms ([L-LOAN-127](/kb/rules/l-loan-2/#l-loan-127) to [L-LOAN-137](/kb/rules/l-loan-2/#l-loan-137), [L-LOAN-158](/kb/rules/l-loan-2/#l-loan-158) to [L-LOAN-163](/kb/rules/l-loan-2/#l-loan-163)).
2. Submission links the pledge, logs the limit, processes migrated history, books opening entries, and can create the first disbursement ([L-LOAN-144](/kb/rules/l-loan-2/#l-loan-144) to [L-LOAN-146](/kb/rules/l-loan-2/#l-loan-146), [L-LOAN-177](/kb/rules/l-loan-2/#l-loan-177)).

### 4. Changes on a submitted loan
NPA marks ([L-LOAN-152](/kb/rules/l-loan-2/#l-loan-152), [L-LOAN-153](/kb/rules/l-loan-2/#l-loan-153)), freeze and unfreeze ([L-LOAN-154](/kb/rules/l-loan-2/#l-loan-154), [L-LOAN-155](/kb/rules/l-loan-2/#l-loan-155)), limit changes ([L-LOAN-156](/kb/rules/l-loan-2/#l-loan-156), [L-LOAN-157](/kb/rules/l-loan-2/#l-loan-157)).

### 5. Disbursement
1. Draft creation from the loan ([L-LOAN-082](/kb/rules/l-loan-1/#l-loan-082), [L-LOAN-177](/kb/rules/l-loan-2/#l-loan-177) to [L-LOAN-179](/kb/rules/l-loan-2/#l-loan-179)). The builder swaps the two date arguments ([L-LOAN-178](/kb/rules/l-loan-2/#l-loan-178)).
2. Validation: status, defaults, amount limits, cycle date, start date, instalment charges, tranche number ([L-LOAN-251](/kb/rules/l-loan-3/#l-loan-251), [L-LOAN-265](/kb/rules/l-loan-3/#l-loan-265) to [L-LOAN-275](/kb/rules/l-loan-3/#l-loan-275)).
3. Every save keeps a draft schedule for term loans ([L-LOAN-252](/kb/rules/l-loan-3/#l-loan-252) to [L-LOAN-255](/kb/rules/l-loan-3/#l-loan-255)).
4. Submission: accrue interest where needed, submit the schedule, update loan figures, security use, limit log, deposit, charges and ledger ([L-LOAN-256](/kb/rules/l-loan-3/#l-loan-256), [L-LOAN-257](/kb/rules/l-loan-3/#l-loan-257), [L-LOAN-276](/kb/rules/l-loan-3/#l-loan-276), [L-LOAN-280](/kb/rules/l-loan-3/#l-loan-280) to [L-LOAN-290](/kb/rules/l-loan-3/#l-loan-290)).
5. Cancellation reverses in the order of rule [L-LOAN-264](/kb/rules/l-loan-3/#l-loan-264) ([L-LOAN-260](/kb/rules/l-loan-3/#l-loan-260), [L-LOAN-261](/kb/rules/l-loan-3/#l-loan-261), [L-LOAN-278](/kb/rules/l-loan-3/#l-loan-278), [L-LOAN-279](/kb/rules/l-loan-3/#l-loan-279)).

### 6. Closure
Closure request with automatic small-balance write-off ([L-LOAN-172](/kb/rules/l-loan-2/#l-loan-172) to [L-LOAN-174](/kb/rules/l-loan-2/#l-loan-174)), unsecured closure ([L-LOAN-176](/kb/rules/l-loan-2/#l-loan-176)), write-off draft ([L-LOAN-181](/kb/rules/l-loan-2/#l-loan-181)), security release ([L-LOAN-182](/kb/rules/l-loan-2/#l-loan-182) to [L-LOAN-185](/kb/rules/l-loan-2/#l-loan-185)).

### 7. Refunds
Excess amount, security deposit or other refunds ([L-LOAN-312](/kb/rules/l-loan-3/#l-loan-312) to [L-LOAN-319](/kb/rules/l-loan-3/#l-loan-319)); the older journal entry route ([L-LOAN-187](/kb/rules/l-loan-2/#l-loan-187), [L-LOAN-188](/kb/rules/l-loan-2/#l-loan-188)).

### 8. Branch transfer
Select loans, change their branch, then move balances by journal entries in the background ([L-LOAN-320](/kb/rules/l-loan-3/#l-loan-320) to [L-LOAN-325](/kb/rules/l-loan-3/#l-loan-325)).

### 9. Migration of existing loans
An imported loan needs a migration date ([L-LOAN-137](/kb/rules/l-loan-2/#l-loan-137), [L-LOAN-138](/kb/rules/l-loan-2/#l-loan-138)). Submission creates disbursements, marks past instalments, raises opening demands and accruals ([L-LOAN-139](/kb/rules/l-loan-2/#l-loan-139) to [L-LOAN-143](/kb/rules/l-loan-2/#l-loan-143)) and posts opening entries ([L-LOAN-164](/kb/rules/l-loan-2/#l-loan-164) to [L-LOAN-169](/kb/rules/l-loan-2/#l-loan-169)). Imported disbursements keep their given names ([L-LOAN-250](/kb/rules/l-loan-3/#l-loan-250)).

### 10. Delinquency, collections and margin calls
1. Days past due are recalculated or reposted ([L-LOAN-189](/kb/rules/l-loan-2/#l-loan-189) to [L-LOAN-201](/kb/rules/l-loan-2/#l-loan-201)).
2. Each days-past-due log drives collection cases ([L-LOAN-102](/kb/rules/l-loan-1/#l-loan-102) to [L-LOAN-115](/kb/rules/l-loan-1/#l-loan-115)), dunning ([L-LOAN-116](/kb/rules/l-loan-1/#l-loan-116) to [L-LOAN-119](/kb/rules/l-loan-1/#l-loan-119)) and hardship restructure ([L-LOAN-120](/kb/rules/l-loan-1/#l-loan-120)).
3. Security shortfalls get notices, reminders, escalation and sale drafts ([L-LOAN-326](/kb/rules/l-loan-3/#l-loan-326) to [L-LOAN-333](/kb/rules/l-loan-3/#l-loan-333)).

### 11. Bank clearance
Disbursements and repayments are offered for matching and clearance ([L-LOAN-334](/kb/rules/l-loan-3/#l-loan-334) to [L-LOAN-342](/kb/rules/l-loan-3/#l-loan-342)).

## Calculations

| Calculation | Rule in short | Ids |
|---|---|---|
| Instalment | Annuity formula on the periodic rate; with zero rate amount divided by periods; method from product | [L-LOAN-236](/kb/rules/l-loan-2/#l-loan-236), [L-LOAN-237](/kb/rules/l-loan-2/#l-loan-237) |
| Periods from a fixed instalment | Logarithmic formula, rounded up; instalment must exceed first interest | [L-LOAN-238](/kb/rules/l-loan-2/#l-loan-238) |
| Total interest and payable | Period by period, rounded to currency precision; non-term payable equals amount | [L-LOAN-239](/kb/rules/l-loan-2/#l-loan-239) to [L-LOAN-241](/kb/rules/l-loan-3/#l-loan-241) |
| Months to instalments | Months times periods per year over 12, half up, minimum 1 | [L-LOAN-243](/kb/rules/l-loan-3/#l-loan-243) |
| Pledge values | Quantity times price, less haircut, truncated | [L-LOAN-089](/kb/rules/l-loan-1/#l-loan-089), [L-LOAN-235](/kb/rules/l-loan-2/#l-loan-235), [L-LOAN-242](/kb/rules/l-loan-3/#l-loan-242), [L-LOAN-248](/kb/rules/l-loan-3/#l-loan-248) |
| Sanctioned ceiling | Amount plus exposure within limit plus tolerance percentage | [L-LOAN-159](/kb/rules/l-loan-2/#l-loan-159), [L-LOAN-234](/kb/rules/l-loan-2/#l-loan-234) |
| Exposure | Principal at risk plus accrued interest less interest paid | [L-LOAN-170](/kb/rules/l-loan-2/#l-loan-170), [L-LOAN-171](/kb/rules/l-loan-2/#l-loan-171) |
| Pending principal | Depends on status and whether a line of credit | [L-LOAN-295](/kb/rules/l-loan-3/#l-loan-295), [L-LOAN-080](/kb/rules/l-loan-1/#l-loan-080), [L-LOAN-127](/kb/rules/l-loan-2/#l-loan-127) |
| Drawable amount | Security value less pending principal, with term and line of credit variants | [L-LOAN-291](/kb/rules/l-loan-3/#l-loan-291) to [L-LOAN-294](/kb/rules/l-loan-3/#l-loan-294), [L-LOAN-296](/kb/rules/l-loan-3/#l-loan-296), [L-LOAN-297](/kb/rules/l-loan-3/#l-loan-297) |
| Loan totals after payout or cancel | From schedule rows; limits move by the amount | [L-LOAN-281](/kb/rules/l-loan-3/#l-loan-281), [L-LOAN-282](/kb/rules/l-loan-3/#l-loan-282), [L-LOAN-278](/kb/rules/l-loan-3/#l-loan-278) |
| Cycle date | Month end plus cycle day, pushed a month if the gap is too short | [L-LOAN-132](/kb/rules/l-loan-2/#l-loan-132), [L-LOAN-223](/kb/rules/l-loan-2/#l-loan-223), [L-LOAN-269](/kb/rules/l-loan-3/#l-loan-269), [L-LOAN-254](/kb/rules/l-loan-3/#l-loan-254) |
| Charges in first instalment | Sum of rows treated that way | [L-LOAN-271](/kb/rules/l-loan-3/#l-loan-271) |
| Partner share | Amount times partner share percentage over 100 | [L-LOAN-289](/kb/rules/l-loan-3/#l-loan-289) |
| Refund of excess | Principal paid less total payment | [L-LOAN-187](/kb/rules/l-loan-2/#l-loan-187), [L-LOAN-316](/kb/rules/l-loan-3/#l-loan-316) |
| Days past due | Days from oldest unpaid EMI demand plus 1; NPA above product threshold; frozen loans zeroed | [L-LOAN-191](/kb/rules/l-loan-2/#l-loan-191), [L-LOAN-192](/kb/rules/l-loan-2/#l-loan-192) |
| Repost of days past due | Apply payments to demands by date, then log each day | [L-LOAN-197](/kb/rules/l-loan-2/#l-loan-197) to [L-LOAN-199](/kb/rules/l-loan-2/#l-loan-199) |
| Line of credit days past due | Highest across its disbursements | [L-LOAN-104](/kb/rules/l-loan-1/#l-loan-104), [L-LOAN-202](/kb/rules/l-loan-2/#l-loan-202) |
| Watch period | Start date plus company watch days | [L-LOAN-194](/kb/rules/l-loan-2/#l-loan-194), [L-LOAN-214](/kb/rules/l-loan-2/#l-loan-214) |
| Classification | Range by days past due and written-off flag, held during the watch period | [L-LOAN-203](/kb/rules/l-loan-2/#l-loan-203), [L-LOAN-204](/kb/rules/l-loan-2/#l-loan-204), [L-LOAN-215](/kb/rules/l-loan-2/#l-loan-215) |
| NPA suspense amounts | Receivable balances plus unbooked interest; charges net of tax | [L-LOAN-216](/kb/rules/l-loan-2/#l-loan-216) to [L-LOAN-221](/kb/rules/l-loan-2/#l-loan-221) |
| Case outstanding | Pending principal plus interest | [L-LOAN-111](/kb/rules/l-loan-1/#l-loan-111) |
| Working days | Skip holiday list dates only | [L-LOAN-332](/kb/rules/l-loan-3/#l-loan-332), [L-LOAN-333](/kb/rules/l-loan-3/#l-loan-333) |

## Ledger postings

All loan vouchers post only when company accounting is on ([L-LOAN-165](/kb/rules/l-loan-2/#l-loan-165), [L-LOAN-343](/kb/rules/l-loan-3/#l-loan-343)). Ledger rows come in debit and negative-debit pairs ([L-LOAN-169](/kb/rules/l-loan-2/#l-loan-169), [L-LOAN-284](/kb/rules/l-loan-3/#l-loan-284)).

| Event | Debit | Credit | Reversal | Ids |
|---|---|---|---|---|
| Principal payout | loan_account | disbursement or refund account (bank) | Reversed on cancel | [L-LOAN-286](/kb/rules/l-loan-3/#l-loan-286) |
| Security deposit withheld | bank | security_deposit_account | With the disbursement | [L-LOAN-287](/kb/rules/l-loan-3/#l-loan-287), [L-LOAN-268](/kb/rules/l-loan-3/#l-loan-268) |
| Broken period interest deducted | bank | broken period recovery account | With the disbursement | [L-LOAN-287](/kb/rules/l-loan-3/#l-loan-287) |
| Broken period interest difference | disbursement account | recovery account | With the disbursement | [L-LOAN-259](/kb/rules/l-loan-3/#l-loan-259) |
| Charges netted from payout | bank | invoice receivable account | From return invoices | [L-LOAN-288](/kb/rules/l-loan-3/#l-loan-288), [L-LOAN-261](/kb/rules/l-loan-3/#l-loan-261) |
| Partner share | partner receivable_account | partner credit_account | With the disbursement | [L-LOAN-289](/kb/rules/l-loan-3/#l-loan-289) |
| Charge invoice | receivable | charge income account | Credit note | [L-LOAN-290](/kb/rules/l-loan-3/#l-loan-290) |
| Opening balances (import) | loan or interest receivable accounts | payment_account | Reversed on cancel | [L-LOAN-164](/kb/rules/l-loan-2/#l-loan-164) to [L-LOAN-169](/kb/rules/l-loan-2/#l-loan-169) |
| Refund | deposit or customer refund account | refund_account | Reversed on cancel | [L-LOAN-319](/kb/rules/l-loan-3/#l-loan-319) |
| Excess refund journal | loan_account | payment_account | Cancel the journal entry | [L-LOAN-188](/kb/rules/l-loan-2/#l-loan-188) |
| NPA normal interest | interest income | suspense_interest_income | See NPA removal | [L-LOAN-217](/kb/rules/l-loan-2/#l-loan-217) |
| NPA penalty and additional interest | penalty or additional income | matching suspense account | See NPA removal | [L-LOAN-218](/kb/rules/l-loan-2/#l-loan-218), [L-LOAN-219](/kb/rules/l-loan-2/#l-loan-219) |
| NPA charges | charge income_account | charge suspense_account | See NPA removal | [L-LOAN-220](/kb/rules/l-loan-2/#l-loan-220) |
| Branch transfer | same account under to_branch | same account under from_branch | Journal entries cancelled | [L-LOAN-323](/kb/rules/l-loan-3/#l-loan-323) to [L-LOAN-325](/kb/rules/l-loan-3/#l-loan-325) |

General journal helper: [L-LOAN-222](/kb/rules/l-loan-2/#l-loan-222). Deferred posting and reversal switches: [L-LOAN-344](/kb/rules/l-loan-3/#l-loan-344), [L-LOAN-345](/kb/rules/l-loan-3/#l-loan-345), [L-LOAN-348](/kb/rules/l-loan-3/#l-loan-348). Deleting a loan can remove its ledger rows ([L-LOAN-150](/kb/rules/l-loan-2/#l-loan-150)); cancelling a loan reverses only imported opening entries itself ([L-LOAN-149](/kb/rules/l-loan-2/#l-loan-149)).

## Validations by document

| Document | Checks | Ids |
|---|---|---|
| Lending Settings | Cure days with margin calls; one product per collateral | [L-LOAN-121](/kb/rules/l-loan-2/#l-loan-121), [L-LOAN-122](/kb/rules/l-loan-2/#l-loan-122) |
| Loan Product | Company accounts, distinct loan and payment accounts, non-negative rates, offset sequences, mandatory accounts | [L-LOAN-305](/kb/rules/l-loan-3/#l-loan-305) to [L-LOAN-308](/kb/rules/l-loan-3/#l-loan-308), [L-LOAN-311](/kb/rules/l-loan-3/#l-loan-311) |
| Loan Partner | Share and rate from 1 to 99; guarantee and shareable percentages | [L-LOAN-298](/kb/rules/l-loan-3/#l-loan-298) to [L-LOAN-301](/kb/rules/l-loan-3/#l-loan-301) |
| Loan Application | Order; product and employee company; repayment method; amount limits; sanctioned ceiling; pledges; low instalment; status lock | [L-LOAN-226](/kb/rules/l-loan-2/#l-loan-226), [L-LOAN-227](/kb/rules/l-loan-2/#l-loan-227), [L-LOAN-230](/kb/rules/l-loan-2/#l-loan-230) to [L-LOAN-235](/kb/rules/l-loan-2/#l-loan-235), [L-LOAN-241](/kb/rules/l-loan-3/#l-loan-241), [L-LOAN-242](/kb/rules/l-loan-3/#l-loan-242) |
| Loan | Product and employee company; accounts; cost center; terms; flat rate; import dates; application state; amount; ceiling; limit; unmark NPA; pledge | [L-LOAN-128](/kb/rules/l-loan-2/#l-loan-128) to [L-LOAN-131](/kb/rules/l-loan-2/#l-loan-131), [L-LOAN-135](/kb/rules/l-loan-2/#l-loan-135) to [L-LOAN-138](/kb/rules/l-loan-2/#l-loan-138), [L-LOAN-143](/kb/rules/l-loan-2/#l-loan-143), [L-LOAN-144](/kb/rules/l-loan-2/#l-loan-144), [L-LOAN-152](/kb/rules/l-loan-2/#l-loan-152), [L-LOAN-156](/kb/rules/l-loan-2/#l-loan-156), [L-LOAN-159](/kb/rules/l-loan-2/#l-loan-159), [L-LOAN-161](/kb/rules/l-loan-2/#l-loan-161), [L-LOAN-163](/kb/rules/l-loan-2/#l-loan-163) |
| Loan Disbursement | No open shortfall; amount and date limits; start date not before payout; BPI accounts | [L-LOAN-274](/kb/rules/l-loan-3/#l-loan-274), [L-LOAN-275](/kb/rules/l-loan-3/#l-loan-275), [L-LOAN-270](/kb/rules/l-loan-3/#l-loan-270), [L-LOAN-259](/kb/rules/l-loan-3/#l-loan-259), [L-LOAN-287](/kb/rules/l-loan-3/#l-loan-287) |
| Loan Refund | Excess and deposit amounts; refund account on product. The net-paid check is never called | [L-LOAN-313](/kb/rules/l-loan-3/#l-loan-313), [L-LOAN-316](/kb/rules/l-loan-3/#l-loan-316), [L-LOAN-317](/kb/rules/l-loan-3/#l-loan-317), [L-LOAN-319](/kb/rules/l-loan-3/#l-loan-319) |
| Loan Transfer | Branch accounting dimension; at least one loan | [L-LOAN-320](/kb/rules/l-loan-3/#l-loan-320) |
| Actions | Closure with dues; unsecured closure; write-off above pending; negative refund; drafting and approval permissions | [L-LOAN-173](/kb/rules/l-loan-2/#l-loan-173), [L-LOAN-176](/kb/rules/l-loan-2/#l-loan-176), [L-LOAN-181](/kb/rules/l-loan-2/#l-loan-181), [L-LOAN-184](/kb/rules/l-loan-2/#l-loan-184), [L-LOAN-187](/kb/rules/l-loan-2/#l-loan-187) |

Form-level filters and field behaviour: [L-LOAN-075](/kb/rules/l-loan-1/#l-loan-075) to [L-LOAN-101](/kb/rules/l-loan-1/#l-loan-101). Permissions: [L-LOAN-021](/kb/rules/l-loan-1/#l-loan-021), [L-LOAN-029](/kb/rules/l-loan-1/#l-loan-029), [L-LOAN-030](/kb/rules/l-loan-1/#l-loan-030), [L-LOAN-037](/kb/rules/l-loan-1/#l-loan-037), [L-LOAN-039](/kb/rules/l-loan-1/#l-loan-039), [L-LOAN-053](/kb/rules/l-loan-1/#l-loan-053), [L-LOAN-058](/kb/rules/l-loan-1/#l-loan-058), [L-LOAN-065](/kb/rules/l-loan-1/#l-loan-065), [L-LOAN-067](/kb/rules/l-loan-1/#l-loan-067).

## Configuration switches

| Setting | Effect | Ids |
|---|---|---|
| enable_borrower_portal, enable_public_apply | Portal and public application pages | [L-LOAN-002](/kb/rules/l-loan-1/#l-loan-002), [L-LOAN-006](/kb/rules/l-loan-1/#l-loan-006), [L-LOAN-123](/kb/rules/l-loan-2/#l-loan-123) |
| auto_create_customer | Duplicate check and customer creation from leads | [L-LOAN-002](/kb/rules/l-loan-1/#l-loan-002) |
| portal theme and footer fields | Portal appearance | [L-LOAN-003](/kb/rules/l-loan-1/#l-loan-003), [L-LOAN-070](/kb/rules/l-loan-1/#l-loan-070) to [L-LOAN-073](/kb/rules/l-loan-1/#l-loan-073) |
| portal_loan_approval, portal_secured_loans | Automatic or staff approval; online collateral | [L-LOAN-004](/kb/rules/l-loan-1/#l-loan-004) |
| enable_margin_call, margin_cure_days | Margin notices and cure period | [L-LOAN-005](/kb/rules/l-loan-1/#l-loan-005), [L-LOAN-121](/kb/rules/l-loan-2/#l-loan-121), [L-LOAN-326](/kb/rules/l-loan-3/#l-loan-326) |
| Adapter settings, sale_charge | Mutual fund integrations and sale fee | [L-LOAN-005](/kb/rules/l-loan-1/#l-loan-005), [L-LOAN-074](/kb/rules/l-loan-1/#l-loan-074) |
| Loan Origination Settings employee_loans | Shows the applicant type | [L-LOAN-087](/kb/rules/l-loan-1/#l-loan-087) |
| Company enable_loan_accounting | Accounts checks and all postings | [L-LOAN-130](/kb/rules/l-loan-2/#l-loan-130), [L-LOAN-165](/kb/rules/l-loan-2/#l-loan-165), [L-LOAN-285](/kb/rules/l-loan-3/#l-loan-285), [L-LOAN-308](/kb/rules/l-loan-3/#l-loan-308), [L-LOAN-343](/kb/rules/l-loan-3/#l-loan-343) |
| repayment_schedule_type | Schedule method and line of credit behaviour | [L-LOAN-046](/kb/rules/l-loan-1/#l-loan-046) |
| advance_payment_handling, emi_rounding_method | Prepayment effect and instalment rounding | [L-LOAN-047](/kb/rules/l-loan-1/#l-loan-047), [L-LOAN-236](/kb/rules/l-loan-2/#l-loan-236) |
| bpi_recovery_method, bpi_treatment | Broken period interest handling | [L-LOAN-048](/kb/rules/l-loan-1/#l-loan-048), [L-LOAN-287](/kb/rules/l-loan-3/#l-loan-287) |
| days_past_due_threshold_for_npa | NPA threshold | [L-LOAN-049](/kb/rules/l-loan-1/#l-loan-049), [L-LOAN-192](/kb/rules/l-loan-2/#l-loan-192) |
| write_off_amount, excess_amount_acceptance_limit | Small balance handling at closure | [L-LOAN-049](/kb/rules/l-loan-1/#l-loan-049), [L-LOAN-173](/kb/rules/l-loan-2/#l-loan-173) |
| sanctioned_amount_tolerance_percentage | Headroom above the sanctioned limit | [L-LOAN-049](/kb/rules/l-loan-1/#l-loan-049), [L-LOAN-159](/kb/rules/l-loan-2/#l-loan-159) |
| min_days_bw_disbursement_first_repayment | Minimum first gap; company default | [L-LOAN-223](/kb/rules/l-loan-2/#l-loan-223), [L-LOAN-304](/kb/rules/l-loan-3/#l-loan-304) |
| same_as_regular_interest_accounts | Additional interest uses regular accounts | [L-LOAN-008](/kb/rules/l-loan-1/#l-loan-008), [L-LOAN-310](/kb/rules/l-loan-3/#l-loan-310) |
| auto_create_disbursement_on_loan_booking | Disburse on submit | [L-LOAN-145](/kb/rules/l-loan-2/#l-loan-145) |
| freeze_account, manual_npa, unmark_npa | Manual controls on a loan | [L-LOAN-152](/kb/rules/l-loan-2/#l-loan-152) to [L-LOAN-155](/kb/rules/l-loan-2/#l-loan-155) |
| force_update_dpd_in_loan | Updates the loan outside yesterday and avoids reposting | [L-LOAN-190](/kb/rules/l-loan-2/#l-loan-190), [L-LOAN-193](/kb/rules/l-loan-2/#l-loan-193) |
| watch_period_post_loan_restructure_in_days | Watch period length | [L-LOAN-194](/kb/rules/l-loan-2/#l-loan-194) |
| days_past_due_threshold_for_auto_write_off | Automatic write-off | [L-LOAN-195](/kb/rules/l-loan-2/#l-loan-195), [L-LOAN-200](/kb/rules/l-loan-2/#l-loan-200) |
| enable_async_gl_reversal, loan_gl_consolidation | Queued reversal, consolidated posting | [L-LOAN-344](/kb/rules/l-loan-3/#l-loan-344), [L-LOAN-345](/kb/rules/l-loan-3/#l-loan-345) |
| delete_linked_ledger_entries | Ledger rows removed on delete | [L-LOAN-150](/kb/rules/l-loan-2/#l-loan-150) |

## Scheduled and background work

| When | Work | Ids |
|---|---|---|
| Daily (long) | Close expired, unused lines of credit | [L-LOAN-224](/kb/rules/l-loan-2/#l-loan-224) |
| Hourly (long) | Reverse ledger entries of cancelled demands and accruals | [L-LOAN-348](/kb/rules/l-loan-3/#l-loan-348) |
| After shortfall process submit | Margin call run | [L-LOAN-326](/kb/rules/l-loan-3/#l-loan-326) to [L-LOAN-331](/kb/rules/l-loan-3/#l-loan-331) |
| Long queue after commit | Back-dated days-past-due repost; branch transfer entries and their cancel | [L-LOAN-190](/kb/rules/l-loan-2/#l-loan-190), [L-LOAN-322](/kb/rules/l-loan-3/#l-loan-322), [L-LOAN-325](/kb/rules/l-loan-3/#l-loan-325) |
| On each days-past-due log save | Collection case update | [L-LOAN-102](/kb/rules/l-loan-1/#l-loan-102) |
| Dunning run | Reminders per case | [L-LOAN-117](/kb/rules/l-loan-1/#l-loan-117) to [L-LOAN-119](/kb/rules/l-loan-1/#l-loan-119) |
| After settings save and migrate | Publish or unpublish portal pages | [L-LOAN-123](/kb/rules/l-loan-2/#l-loan-123) |

## Callable methods

Names are under `lending.loan_management`.

| Method | Purpose | Ids |
|---|---|---|
| collections.launch_hardship | Start a restructure from a case | [L-LOAN-120](/kb/rules/l-loan-1/#l-loan-120) |
| lending_settings.get_theme_swatches, get_theme_preview | Portal theme preview | [L-LOAN-124](/kb/rules/l-loan-2/#l-loan-124), [L-LOAN-125](/kb/rules/l-loan-2/#l-loan-125) |
| loan.request_loan_closure | Request or auto close | [L-LOAN-172](/kb/rules/l-loan-2/#l-loan-172) to [L-LOAN-174](/kb/rules/l-loan-2/#l-loan-174) |
| loan.get_loan_application | Application data for the form | [L-LOAN-175](/kb/rules/l-loan-2/#l-loan-175) |
| loan.close_unsecured_term_loan | Close a loan | [L-LOAN-176](/kb/rules/l-loan-2/#l-loan-176) |
| loan.make_loan_disbursement, make_repayment_entry | Draft vouchers | [L-LOAN-177](/kb/rules/l-loan-2/#l-loan-177), [L-LOAN-180](/kb/rules/l-loan-2/#l-loan-180) |
| loan.make_loan_write_off | Draft write-off | [L-LOAN-181](/kb/rules/l-loan-2/#l-loan-181) |
| loan.unpledge_security | Release securities | [L-LOAN-182](/kb/rules/l-loan-2/#l-loan-182) to [L-LOAN-185](/kb/rules/l-loan-2/#l-loan-185) |
| loan.get_shortfall_applicants | Count loans with shortfall | [L-LOAN-186](/kb/rules/l-loan-2/#l-loan-186) |
| loan.make_refund_jv | Refund journal entry | [L-LOAN-187](/kb/rules/l-loan-2/#l-loan-187), [L-LOAN-188](/kb/rules/l-loan-2/#l-loan-188) |
| loan.update_days_past_due_in_loans | Recalculate days past due | [L-LOAN-189](/kb/rules/l-loan-2/#l-loan-189) |
| loan.get_cyclic_date | First cycle date | [L-LOAN-223](/kb/rules/l-loan-2/#l-loan-223) |
| loan_application.create_loan, create_loan_security_assignment | Convert an application | [L-LOAN-244](/kb/rules/l-loan-3/#l-loan-244) to [L-LOAN-247](/kb/rules/l-loan-3/#l-loan-247) |
| loan_application.get_proposed_pledge | Trial valuation, no permission check | [L-LOAN-248](/kb/rules/l-loan-3/#l-loan-248) |
| loan_application.check_duplicate_customers | Duplicate borrowers | [L-LOAN-249](/kb/rules/l-loan-3/#l-loan-249) |
| loan_disbursement.get_disbursal_amount | Drawable amount | [L-LOAN-292](/kb/rules/l-loan-3/#l-loan-292) to [L-LOAN-294](/kb/rules/l-loan-3/#l-loan-294) |
| loan_partner.get_colender_payout_details | Partner payout figures, no permission check | [L-LOAN-302](/kb/rules/l-loan-3/#l-loan-302), [L-LOAN-303](/kb/rules/l-loan-3/#l-loan-303) |
| loan_product.get_default_charge_accounts | Charge account defaults, no permission check | [L-LOAN-309](/kb/rules/l-loan-3/#l-loan-309) |
| loan_transfer.get_loans | Loans of a branch | [L-LOAN-321](/kb/rules/l-loan-3/#l-loan-321) |

## India-specific behaviour

No rule in this package is marked India-specific.

## Reports

The package defines no report documents. Related views: the general ledger button on loan vouchers ([L-LOAN-100](/kb/rules/l-loan-1/#l-loan-100)) with voucher subtypes ([L-LOAN-225](/kb/rules/l-loan-2/#l-loan-225)), the security ledger link ([L-LOAN-079](/kb/rules/l-loan-1/#l-loan-079)), the shortfall number card ([L-LOAN-186](/kb/rules/l-loan-2/#l-loan-186)), dashboard figures ([L-LOAN-127](/kb/rules/l-loan-2/#l-loan-127)), partner payout figures ([L-LOAN-302](/kb/rules/l-loan-3/#l-loan-302), [L-LOAN-303](/kb/rules/l-loan-3/#l-loan-303): per loan, dues, guarantee movements and partner payable principal, interest and EMI from the ledger) and bank clearance lists ([L-LOAN-338](/kb/rules/l-loan-3/#l-loan-338) to [L-LOAN-340](/kb/rules/l-loan-3/#l-loan-340): clearance summary, uncleared entries at a date and amounts cleared but posted later). List colours: [L-LOAN-075](/kb/rules/l-loan-1/#l-loan-075), [L-LOAN-092](/kb/rules/l-loan-1/#l-loan-092), [L-LOAN-093](/kb/rules/l-loan-1/#l-loan-093).

## Porting notes

- Loan totals, status and limits are written directly to the database, bypassing validation ([L-LOAN-277](/kb/rules/l-loan-3/#l-loan-277)). Lock the loan row when computing drawable amounts ([L-LOAN-293](/kb/rules/l-loan-3/#l-loan-293)).
- Items are processed under savepoints or per-item commits so one failure does not stop a batch ([L-LOAN-117](/kb/rules/l-loan-1/#l-loan-117), [L-LOAN-326](/kb/rules/l-loan-3/#l-loan-326), [L-LOAN-348](/kb/rules/l-loan-3/#l-loan-348)).
- Apparent defects that a port should decide on deliberately:
  - Partner guarantee percentage mandatory expressions compare with differently cased values ([L-LOAN-056](/kb/rules/l-loan-1/#l-loan-056)).
  - Loan form and product form allow different account root types ([L-LOAN-077](/kb/rules/l-loan-1/#l-loan-077), [L-LOAN-096](/kb/rules/l-loan-1/#l-loan-096)); a Customer gets no applicant name from the form handler ([L-LOAN-101](/kb/rules/l-loan-1/#l-loan-101)).
  - The two dates are crossed when building a disbursement ([L-LOAN-178](/kb/rules/l-loan-2/#l-loan-178)).
  - The back-dated days-past-due run returns after the first disbursement ([L-LOAN-190](/kb/rules/l-loan-2/#l-loan-190)); repost writes day by day ([L-LOAN-199](/kb/rules/l-loan-2/#l-loan-199)) and stores logs under one disbursement.
  - The sanctioned limit check runs before a new customer is linked ([L-LOAN-228](/kb/rules/l-loan-2/#l-loan-228)).
  - Disbursement cancel builds payout reversal from all return invoices of the loan ([L-LOAN-288](/kb/rules/l-loan-3/#l-loan-288)).
  - The invoice receivable account is not applied for disbursements, and the charge apply endpoint passes too many arguments ([L-LOAN-290](/kb/rules/l-loan-3/#l-loan-290)).
  - The refund net-paid check is never called ([L-LOAN-313](/kb/rules/l-loan-3/#l-loan-313)).
  - Availability is reset to the maximum at validation ([L-LOAN-134](/kb/rules/l-loan-2/#l-loan-134)) and the limit log records 0 when unchanged ([L-LOAN-157](/kb/rules/l-loan-2/#l-loan-157)).
- Notification text and recipients live in configuration records ([L-LOAN-119](/kb/rules/l-loan-1/#l-loan-119)). A full invoice validation is used only to strip taxes ([L-LOAN-221](/kb/rules/l-loan-2/#l-loan-221)).

## Open questions

- Releasing securities with neither loan nor assignment appears to fail on an undefined value ([L-LOAN-183](/kb/rules/l-loan-2/#l-loan-183)).
- The refund journal entry is built by an ERP helper that was not examined ([L-LOAN-188](/kb/rules/l-loan-2/#l-loan-188)).
- Trial valuation of a security with no current price would fail ([L-LOAN-248](/kb/rules/l-loan-3/#l-loan-248)).
- Whether applying a charge with accounting on works at all ([L-LOAN-290](/kb/rules/l-loan-3/#l-loan-290)).
- Default charge accounts fail without an item default row for the company ([L-LOAN-309](/kb/rules/l-loan-3/#l-loan-309)).
- Child tables and documents owned by other packages (for example Loan Import Details, Proposed Pledge) are not described here.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/l-loan-1/) | L-LOAN-001 to L-LOAN-120 |
| [Part 2](/kb/rules/l-loan-2/) | L-LOAN-121 to L-LOAN-240 |
| [Part 3](/kb/rules/l-loan-3/) | L-LOAN-241 to L-LOAN-348 |
