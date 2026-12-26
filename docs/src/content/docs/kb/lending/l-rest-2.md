---
title: "Loan security, collateral, origination, integrations and reports (part 2)"
description: "What the frappe/lending code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 5
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/lending` at commit `f81a4491e1cb` (5,451 lines of logic in 82 files). **236 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids below are written in full. They refer to research/kb/rules/L-REST-2.jsonl.

## Purpose and scope

This package covers the front of the lending process and a set of supporting pieces:

- Loan origination: leads, one-time password verification, bureau reports, decision strategies, scorecards, loan decisions and conversion of a lead into a loan application.
- The Lending Setup page, which shows the collateral kinds a lender can set up.
- Fourteen script reports over loans, repayments, collateral and shortfalls.
- Hooks into general documents (Company, Custom Field, GL Entry, Journal Entry, Sales Invoice) and browser helpers (bank reconciliation, Customer button, ledger button, usage telemetry).

The lifecycle of loans, disbursements, repayments, demands, security assignments and shortfalls belongs to other packages. Here they appear only as data that is read, or that an invoice hook changes.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Adverse Action Reason | A coded reason for declining or referring | `reason_code` (unique, names the record), `description` | Named by Decision Rule rows | Master, renameable | [L-REST-2-001](/kb/rules/l-rest-2-1/#l-rest-2-001), [L-REST-2-002](/kb/rules/l-rest-2-1/#l-rest-2-002) |
| Borrower KYC | What one borrower proved about themselves, kept once per customer | tax ID fields, KYC status and dates, name and address as verified | One per Customer | Not submittable, changes tracked | [L-REST-2-003](/kb/rules/l-rest-2-1/#l-rest-2-003) to [L-REST-2-005](/kb/rules/l-rest-2-1/#l-rest-2-005), [L-REST-2-167](/kb/rules/l-rest-2-2/#l-rest-2-167) |
| Credit Bureau Report | One bureau pull or manually keyed score | `bureau`, `report_date`, `score`, `total_emi`, `obligations_known`, `pan`, `loan_lead`, raw payload | Applicant (Customer or Employee), Loan Lead | Submittable | [L-REST-2-006](/kb/rules/l-rest-2-1/#l-rest-2-006) to [L-REST-2-009](/kb/rules/l-rest-2-1/#l-rest-2-009), [L-REST-2-168](/kb/rules/l-rest-2-2/#l-rest-2-168) |
| Decision Rule | One condition and its outcome | `sequence`, `variable`, `operator`, `value`, `outcome`, `reason_code`, term overrides | Child row of Decision Strategy | Child table | [L-REST-2-010](/kb/rules/l-rest-2-1/#l-rest-2-010), [L-REST-2-011](/kb/rules/l-rest-2-1/#l-rest-2-011) |
| Decision Strategy | An ordered rule set for one stage | `strategy_type`, `loan_product`, `priority`, `disabled`, `rules` | Optional Loan Product | Master | [L-REST-2-012](/kb/rules/l-rest-2-1/#l-rest-2-012), [L-REST-2-013](/kb/rules/l-rest-2-1/#l-rest-2-013) |
| Loan Application Document | An attached file of a stated type | `file`, `document_type` | Child row; links Loan Document Type | Child table | [L-REST-2-014](/kb/rules/l-rest-2-1/#l-rest-2-014) |
| Loan Co-Applicants | Another person on the application | name, email, mobile | Child row | Child table | [L-REST-2-015](/kb/rules/l-rest-2-1/#l-rest-2-015) |
| Loan Decision | The recorded result of underwriting an application | strategy, scorecard, bureau report, score, grade, decision, reason codes, recommended terms, variable snapshot, log | Loan Application | Submittable | [L-REST-2-016](/kb/rules/l-rest-2-1/#l-rest-2-016) to [L-REST-2-019](/kb/rules/l-rest-2-1/#l-rest-2-019) |
| Loan Document Type | Catalogue of document kinds | `loan_document_type` | Used by application documents | Master | [L-REST-2-020](/kb/rules/l-rest-2-1/#l-rest-2-020), [L-REST-2-021](/kb/rules/l-rest-2-1/#l-rest-2-021) |
| Loan Lead | A prospective borrower and request | identity, contact and verification status, product, amount, pre-qualification result, bureau consent and score, `rejected_on` | Customer, Loan Product, Credit Bureau Report | Submittable | [L-REST-2-022](/kb/rules/l-rest-2-1/#l-rest-2-022) to [L-REST-2-028](/kb/rules/l-rest-2-1/#l-rest-2-028) |
| Loan Origination Settings | Single record of origination switches and provider adapters | unique customer, OTP switches, adapters, consent text and version | Affects Customer, Loan Lead | Single | [L-REST-2-029](/kb/rules/l-rest-2-1/#l-rest-2-029) to [L-REST-2-032](/kb/rules/l-rest-2-1/#l-rest-2-032) |
| Loan Purpose | Catalogue of loan purposes | `loan_purpose` | Referenced by lending documents | Master | [L-REST-2-033](/kb/rules/l-rest-2-1/#l-rest-2-033), [L-REST-2-034](/kb/rules/l-rest-2-1/#l-rest-2-034) |
| Scorecard | Points-based score definition | `base_score`, `attributes`, `grade_bands`, `loan_product` | Optional Loan Product | Master | [L-REST-2-035](/kb/rules/l-rest-2-1/#l-rest-2-035), [L-REST-2-036](/kb/rules/l-rest-2-1/#l-rest-2-036) |
| Scorecard Attribute | Value band worth some points | `attribute`, `min_range`, `max_range`, `points` | Child row of Scorecard | Child table | [L-REST-2-037](/kb/rules/l-rest-2-1/#l-rest-2-037) |
| Scorecard Grade Band | Score range mapped to a grade | `grade`, `min_score`, `max_score` | Child row of Scorecard | Child table | [L-REST-2-038](/kb/rules/l-rest-2-1/#l-rest-2-038) |

Shared engine constants (verdicts, strategy types, operators, variables, identity fields, limits) are in [L-REST-2-042](/kb/rules/l-rest-2-1/#l-rest-2-042) to [L-REST-2-050](/kb/rules/l-rest-2-1/#l-rest-2-050); shortfall ageing bands are in [L-REST-2-051](/kb/rules/l-rest-2-1/#l-rest-2-051).

## Lifecycle and states

**Loan Lead.** Verification status per medium moves Pending, Initiated, Verified, and is reset to Pending when the recipient changes. Clients cannot set it ([L-REST-2-198](/kb/rules/l-rest-2-2/#l-rest-2-198), [L-REST-2-199](/kb/rules/l-rest-2-2/#l-rest-2-199) to [L-REST-2-201](/kb/rules/l-rest-2-2/#l-rest-2-201)). `rejected_on` is stamped on entering the workflow state Rejected and cleared in any other state, only when a workflow exists ([L-REST-2-197](/kb/rules/l-rest-2-2/#l-rest-2-197)). `prequalification_status` is blank, Pre-Qualified, Referred or Not Pre-Qualified ([L-REST-2-146](/kb/rules/l-rest-2-2/#l-rest-2-146)); it is indicative only ([L-REST-2-026](/kb/rules/l-rest-2-1/#l-rest-2-026)).

**Loan Decision.** While draft it is recomputed on every save ([L-REST-2-177](/kb/rules/l-rest-2-2/#l-rest-2-177)). Submit requires a reached decision and an unchanged draft application ([L-REST-2-183](/kb/rules/l-rest-2-2/#l-rest-2-183), [L-REST-2-184](/kb/rules/l-rest-2-2/#l-rest-2-184)), then writes the result onto the application ([L-REST-2-185](/kb/rules/l-rest-2-2/#l-rest-2-185), [L-REST-2-186](/kb/rules/l-rest-2-2/#l-rest-2-186)). Cancel withdraws it only if the application still points to this record and is still a draft ([L-REST-2-187](/kb/rules/l-rest-2-2/#l-rest-2-187)).

**Credit Bureau Report.** Only submitted reports feed decisions ([L-REST-2-138](/kb/rules/l-rest-2-2/#l-rest-2-138), [L-REST-2-139](/kb/rules/l-rest-2-2/#l-rest-2-139)).

**Borrower KYC.** Tax ID is verified once a verification time exists; KYC only when the status is Verified ([L-REST-2-167](/kb/rules/l-rest-2-2/#l-rest-2-167)).

## Main flows

### 1. Lead capture and verification

1. Each save computes age ([L-REST-2-194](/kb/rules/l-rest-2-2/#l-rest-2-194)), keeps or resets verification statuses ([L-REST-2-198](/kb/rules/l-rest-2-2/#l-rest-2-198)), stamps rejection time ([L-REST-2-197](/kb/rules/l-rest-2-2/#l-rest-2-197)), stamps bureau consent ([L-REST-2-195](/kb/rules/l-rest-2-2/#l-rest-2-195)) and copies the latest bureau score ([L-REST-2-196](/kb/rules/l-rest-2-2/#l-rest-2-196)). The sequence is [L-REST-2-193](/kb/rules/l-rest-2-2/#l-rest-2-193).
2. A user sends a code by email or SMS and then verifies it, singly or in bulk ([L-REST-2-199](/kb/rules/l-rest-2-2/#l-rest-2-199) to [L-REST-2-205](/kb/rules/l-rest-2-2/#l-rest-2-205)).

### 2. Screening a lead or application

1. Workflow tasks or server scripts may apply a cooling period after rejection ([L-REST-2-207](/kb/rules/l-rest-2-2/#l-rest-2-207) to [L-REST-2-212](/kb/rules/l-rest-2-2/#l-rest-2-212)) and a live loan limit ([L-REST-2-188](/kb/rules/l-rest-2-2/#l-rest-2-188) to [L-REST-2-192](/kb/rules/l-rest-2-2/#l-rest-2-192)).
2. Pre-qualification or knockout rules run on the record ([L-REST-2-143](/kb/rules/l-rest-2-2/#l-rest-2-143)). A comment records the run ([L-REST-2-145](/kb/rules/l-rest-2-2/#l-rest-2-145)). Knockout can refuse the action ([L-REST-2-144](/kb/rules/l-rest-2-2/#l-rest-2-144)); pre-qualification stores its result ([L-REST-2-146](/kb/rules/l-rest-2-2/#l-rest-2-146)).

### 3. Conversion to a Loan Application

Permissions and mandatory verification are checked, then a new application is created from the lead and saved with normal validation ([L-REST-2-206](/kb/rules/l-rest-2-2/#l-rest-2-206), [L-REST-2-213](/kb/rules/l-rest-2-2/#l-rest-2-213)).

### 4. Underwriting

1. A Loan Decision is created for an application. Bureau report, strategy and scorecard are resolved ([L-REST-2-178](/kb/rules/l-rest-2-2/#l-rest-2-178) to [L-REST-2-180](/kb/rules/l-rest-2-2/#l-rest-2-180)).
2. Variables are built (see Calculations), the scorecard is applied ([L-REST-2-181](/kb/rules/l-rest-2-2/#l-rest-2-181)), then the strategy ([L-REST-2-182](/kb/rules/l-rest-2-2/#l-rest-2-182)), with approval downgraded to Refer when data is missing ([L-REST-2-153](/kb/rules/l-rest-2-2/#l-rest-2-153), [L-REST-2-154](/kb/rules/l-rest-2-2/#l-rest-2-154)).
3. Before submitting, a user may compare all candidate underwriting strategies on the same facts without saving ([L-REST-2-068](/kb/rules/l-rest-2-1/#l-rest-2-068) to [L-REST-2-070](/kb/rules/l-rest-2-1/#l-rest-2-070), [L-REST-2-162](/kb/rules/l-rest-2-2/#l-rest-2-162) to [L-REST-2-166](/kb/rules/l-rest-2-2/#l-rest-2-166)).
4. Submit writes the decision and recommended terms to the application. The application's own rate, amount and tenure are not changed; a person must apply them ([L-REST-2-185](/kb/rules/l-rest-2-2/#l-rest-2-185), [L-REST-2-186](/kb/rules/l-rest-2-2/#l-rest-2-186)).

### 5. Invoicing charges to a loan

1. An invoice naming a loan posts against it ([L-REST-2-236](/kb/rules/l-rest-2-2/#l-rest-2-236)).
2. It raises one Charges demand per item ([L-REST-2-229](/kb/rules/l-rest-2-2/#l-rest-2-229)), posts the partner share ([L-REST-2-232](/kb/rules/l-rest-2-2/#l-rest-2-232), [L-REST-2-233](/kb/rules/l-rest-2-2/#l-rest-2-233)) and moves charges of a non-performing loan to suspense ([L-REST-2-234](/kb/rules/l-rest-2-2/#l-rest-2-234)).
3. A credit note waives demands ([L-REST-2-231](/kb/rules/l-rest-2-2/#l-rest-2-231)). Cancelling the invoice cancels a demand ([L-REST-2-235](/kb/rules/l-rest-2-2/#l-rest-2-235)).

### 6. Bank reconciliation

A deposit can be turned into a Loan Repayment from the reconciliation tool: pick loan, optional disbursement and repayment type, then call the creation method ([L-REST-2-072](/kb/rules/l-rest-2-1/#l-rest-2-072) to [L-REST-2-074](/kb/rules/l-rest-2-1/#l-rest-2-074)).

## Calculations

### Decision variables

| Variable or step | How it is obtained | Rules |
|---|---|---|
| Application facts | Amount and tenure only when positive; applications also give rate, proposed EMI and LTV; missing values are left out | [L-REST-2-134](/kb/rules/l-rest-2-2/#l-rest-2-134) |
| Income, age, employment | From the lead, or the application's originating lead | [L-REST-2-135](/kb/rules/l-rest-2-2/#l-rest-2-135) |
| Bureau score and obligations | Score only when positive; obligations only when known | [L-REST-2-136](/kb/rules/l-rest-2-2/#l-rest-2-136) to [L-REST-2-138](/kb/rules/l-rest-2-2/#l-rest-2-138) |
| `dti_ratio`, `foir_ratio` | Obligations over income; obligations plus proposed EMI over income. Fractions, unrounded | [L-REST-2-141](/kb/rules/l-rest-2-2/#l-rest-2-141) |
| `ltv_ratio` | Loan amount over total proposed pledges, secured loans only | [L-REST-2-142](/kb/rules/l-rest-2-2/#l-rest-2-142) |

### Selecting strategy and scorecard

A record for the product beats a product-agnostic one; then highest priority (strategies only) and latest modified ([L-REST-2-147](/kb/rules/l-rest-2-2/#l-rest-2-147), [L-REST-2-148](/kb/rules/l-rest-2-2/#l-rest-2-148)). A record supplied by the user must be applicable ([L-REST-2-149](/kb/rules/l-rest-2-2/#l-rest-2-149), [L-REST-2-178](/kb/rules/l-rest-2-2/#l-rest-2-178) to [L-REST-2-180](/kb/rules/l-rest-2-2/#l-rest-2-180)).

### Scoring and rule evaluation

- Score = base score plus points of every band containing the value, both ends included ([L-REST-2-150](/kb/rules/l-rest-2-2/#l-rest-2-150)). The grade comes from the first matching band ([L-REST-2-151](/kb/rules/l-rest-2-2/#l-rest-2-151)).
- Rules run by sequence then row position. A rule with a missing variable is skipped. A match applies the outcome and stops if `stop_on_match` is on ([L-REST-2-152](/kb/rules/l-rest-2-2/#l-rest-2-152)).
- A change of outcome drops earlier reasons and terms; agreeing rules accumulate reasons ([L-REST-2-155](/kb/rules/l-rest-2-2/#l-rest-2-155)). Among agreeing rules keep the highest rate and the lowest amount and tenure caps ([L-REST-2-156](/kb/rules/l-rest-2-2/#l-rest-2-156)).
- Operators and comparisons: [L-REST-2-157](/kb/rules/l-rest-2-2/#l-rest-2-157) to [L-REST-2-161](/kb/rules/l-rest-2-2/#l-rest-2-161).

### Report figures

Outstanding principal as on date, repayments counted, adjustments, disbursed amounts, instalment counts and overdues are [L-REST-2-101](/kb/rules/l-rest-2-1/#l-rest-2-101) to [L-REST-2-107](/kb/rules/l-rest-2-1/#l-rest-2-107). Pledged quantity netting and pricing are [L-REST-2-089](/kb/rules/l-rest-2-1/#l-rest-2-089) to [L-REST-2-093](/kb/rules/l-rest-2-1/#l-rest-2-093). Collateral valuation and LTV are [L-REST-2-124](/kb/rules/l-rest-2-2/#l-rest-2-124), [L-REST-2-125](/kb/rules/l-rest-2-2/#l-rest-2-125) and [L-REST-2-130](/kb/rules/l-rest-2-2/#l-rest-2-130). Maturity buckets are [L-REST-2-088](/kb/rules/l-rest-2-1/#l-rest-2-088).

Lead age is completed years, and 0 for non-individuals ([L-REST-2-194](/kb/rules/l-rest-2-2/#l-rest-2-194)). The live loan count is [L-REST-2-191](/kb/rules/l-rest-2-2/#l-rest-2-191) and the last rejection lookup [L-REST-2-212](/kb/rules/l-rest-2-2/#l-rest-2-212).

## Ledger postings

| Event | Effect | Amount | Reversal | Rules |
|---|---|---|---|---|
| Loan Sales Invoice submit, partner accounting on | Debit income or tax account, credit partner payable, both against the customer | Partner collection percentage of each shareable item and its tax; positive shares only; only with loan accounting on | Not established in this code (open question) | [L-REST-2-232](/kb/rules/l-rest-2-2/#l-rest-2-232), [L-REST-2-233](/kb/rules/l-rest-2-2/#l-rest-2-233) |
| Loan Sales Invoice, loan flagged non-performing | Receivable charges moved to the suspense ledger | Invoice charges, with its posting and value dates | See the suspense routine's package | [L-REST-2-234](/kb/rules/l-rest-2-2/#l-rest-2-234) |
| Charge demand creation (sub-ledger) | Demand of type Charges per item | Net plus item tax, 2 decimals, small rounding difference on the last item | Cancel of the invoice cancels one demand | [L-REST-2-229](/kb/rules/l-rest-2-2/#l-rest-2-229), [L-REST-2-230](/kb/rules/l-rest-2-2/#l-rest-2-230), [L-REST-2-235](/kb/rules/l-rest-2-2/#l-rest-2-235) |
| Credit note waiver (sub-ledger) | Waived amount up, outstanding down | Absolute net plus tax; refused if it exceeds outstanding by 1 or more | The cancel handler does not reverse it | [L-REST-2-231](/kb/rules/l-rest-2-2/#l-rest-2-231) |

GL rows also receive a value date ([L-REST-2-227](/kb/rules/l-rest-2-2/#l-rest-2-227)).

## Validations by document

| Document | Validation | Rules |
|---|---|---|
| Credit Bureau Report | Report date not in the future; ownership test when used by a decision | [L-REST-2-168](/kb/rules/l-rest-2-2/#l-rest-2-168), [L-REST-2-140](/kb/rules/l-rest-2-2/#l-rest-2-140) |
| Decision Strategy | Per row in order: unique sequence, known variable, operator and value, applicant types, reason code on declines | [L-REST-2-169](/kb/rules/l-rest-2-2/#l-rest-2-169) to [L-REST-2-176](/kb/rules/l-rest-2-2/#l-rest-2-176) |
| Scorecard | Known attributes; no inverted, overlapping or touching ranges | [L-REST-2-220](/kb/rules/l-rest-2-2/#l-rest-2-220) to [L-REST-2-222](/kb/rules/l-rest-2-2/#l-rest-2-222) |
| Loan Decision | Decision reached, variables unchanged, application still draft | [L-REST-2-183](/kb/rules/l-rest-2-2/#l-rest-2-183), [L-REST-2-184](/kb/rules/l-rest-2-2/#l-rest-2-184) |
| Loan Lead | OTP request checks, status write check, mandatory verification, live loan limit, cooling period, bulk limit of 50 | [L-REST-2-189](/kb/rules/l-rest-2-2/#l-rest-2-189), [L-REST-2-201](/kb/rules/l-rest-2-2/#l-rest-2-201), [L-REST-2-202](/kb/rules/l-rest-2-2/#l-rest-2-202), [L-REST-2-204](/kb/rules/l-rest-2-2/#l-rest-2-204), [L-REST-2-206](/kb/rules/l-rest-2-2/#l-rest-2-206), [L-REST-2-210](/kb/rules/l-rest-2-2/#l-rest-2-210) |
| Loan Application / Loan Lead | Knockout refusal on decline or unverifiable decline rule | [L-REST-2-144](/kb/rules/l-rest-2-2/#l-rest-2-144) |
| Loan Origination Settings | OTP media prerequisites first, then a registered bureau adapter | [L-REST-2-214](/kb/rules/l-rest-2-2/#l-rest-2-214) to [L-REST-2-216](/kb/rules/l-rest-2-2/#l-rest-2-216) |
| Company | No duplicate classification or provisioning rows; consolidation start date later than the last loan GL and today | [L-REST-2-223](/kb/rules/l-rest-2-2/#l-rest-2-223) to [L-REST-2-225](/kb/rules/l-rest-2-2/#l-rest-2-225) |
| Sales Invoice (credit note) | Waiver may not exceed outstanding by 1 or more | [L-REST-2-231](/kb/rules/l-rest-2-2/#l-rest-2-231) |
| Rule operands | Unsupported operator, bad between bounds, numeric value against non-numeric rule text | [L-REST-2-157](/kb/rules/l-rest-2-2/#l-rest-2-157), [L-REST-2-158](/kb/rules/l-rest-2-2/#l-rest-2-158), [L-REST-2-160](/kb/rules/l-rest-2-2/#l-rest-2-160) |
| Reports | Required dates or filters | [L-REST-2-097](/kb/rules/l-rest-2-1/#l-rest-2-097), [L-REST-2-099](/kb/rules/l-rest-2-1/#l-rest-2-099), [L-REST-2-110](/kb/rules/l-rest-2-1/#l-rest-2-110), [L-REST-2-114](/kb/rules/l-rest-2-1/#l-rest-2-114), [L-REST-2-127](/kb/rules/l-rest-2-2/#l-rest-2-127) |

### Permissions

Document permissions are in the permission rules ([L-REST-2-002](/kb/rules/l-rest-2-1/#l-rest-2-002), [L-REST-2-005](/kb/rules/l-rest-2-1/#l-rest-2-005), [L-REST-2-009](/kb/rules/l-rest-2-1/#l-rest-2-009), [L-REST-2-013](/kb/rules/l-rest-2-1/#l-rest-2-013), [L-REST-2-019](/kb/rules/l-rest-2-1/#l-rest-2-019), [L-REST-2-021](/kb/rules/l-rest-2-1/#l-rest-2-021), [L-REST-2-028](/kb/rules/l-rest-2-1/#l-rest-2-028), [L-REST-2-032](/kb/rules/l-rest-2-1/#l-rest-2-032), [L-REST-2-034](/kb/rules/l-rest-2-1/#l-rest-2-034), [L-REST-2-036](/kb/rules/l-rest-2-1/#l-rest-2-036)). Bureau raw payload and PDF are restricted by permission level ([L-REST-2-008](/kb/rules/l-rest-2-1/#l-rest-2-008)). Running rules needs write permission on the record ([L-REST-2-143](/kb/rules/l-rest-2-2/#l-rest-2-143)); an explicitly named bureau report needs read permission ([L-REST-2-139](/kb/rules/l-rest-2-2/#l-rest-2-139)); rules that name a lead check permission on it ([L-REST-2-207](/kb/rules/l-rest-2-2/#l-rest-2-207)) and cannot be called directly over HTTP ([L-REST-2-208](/kb/rules/l-rest-2-2/#l-rest-2-208)). The live loan count needs read permission on Loan ([L-REST-2-190](/kb/rules/l-rest-2-2/#l-rest-2-190)). The setup page is for System Manager and Loan Manager ([L-REST-2-041](/kb/rules/l-rest-2-1/#l-rest-2-041), [L-REST-2-083](/kb/rules/l-rest-2-1/#l-rest-2-083)).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| `unique_customer` | Adds or removes unique constraints on Customer mobile and email on every settings save | [L-REST-2-029](/kb/rules/l-rest-2-1/#l-rest-2-029), [L-REST-2-050](/kb/rules/l-rest-2-1/#l-rest-2-050), [L-REST-2-217](/kb/rules/l-rest-2-2/#l-rest-2-217) to [L-REST-2-219](/kb/rules/l-rest-2-2/#l-rest-2-219) |
| `employee_loans` | Adds the option to have employee loans | [L-REST-2-029](/kb/rules/l-rest-2-1/#l-rest-2-029) |
| `otp_for_email`, `otp_for_sms` | Enable lead verification per medium | [L-REST-2-030](/kb/rules/l-rest-2-1/#l-rest-2-030), [L-REST-2-203](/kb/rules/l-rest-2-2/#l-rest-2-203), [L-REST-2-204](/kb/rules/l-rest-2-2/#l-rest-2-204), [L-REST-2-216](/kb/rules/l-rest-2-2/#l-rest-2-216) |
| `otp_verification_mandatory` | Blocks conversion until enabled media are verified | [L-REST-2-206](/kb/rules/l-rest-2-2/#l-rest-2-206) |
| `credit_bureau_adapter` | Provider for bureau pulls; empty turns pulls off | [L-REST-2-031](/kb/rules/l-rest-2-1/#l-rest-2-031), [L-REST-2-215](/kb/rules/l-rest-2-2/#l-rest-2-215) |
| Other adapter fields | Providers for tax ID, KYC, bank account and eSign checks | [L-REST-2-031](/kb/rules/l-rest-2-1/#l-rest-2-031), [L-REST-2-071](/kb/rules/l-rest-2-1/#l-rest-2-071) |
| `bureau_consent_version`, `bureau_consent_text` | Consent wording and recorded version | [L-REST-2-031](/kb/rules/l-rest-2-1/#l-rest-2-031), [L-REST-2-195](/kb/rules/l-rest-2-2/#l-rest-2-195) |
| Loan Product `cooling_period_days` | Overrides the caller's cooling period when non-zero | [L-REST-2-210](/kb/rules/l-rest-2-2/#l-rest-2-210) |
| Company `enable_loan_accounting` | Ledger button, invoice demands, partner GL, demand cancellation | [L-REST-2-077](/kb/rules/l-rest-2-1/#l-rest-2-077), [L-REST-2-229](/kb/rules/l-rest-2-2/#l-rest-2-229), [L-REST-2-232](/kb/rules/l-rest-2-2/#l-rest-2-232), [L-REST-2-235](/kb/rules/l-rest-2-2/#l-rest-2-235) |
| Company consolidation flag and start date | Start date validation | [L-REST-2-224](/kb/rules/l-rest-2-2/#l-rest-2-224) |
| Loan Partner `enable_partner_accounting` | Partner share of charges | [L-REST-2-232](/kb/rules/l-rest-2-2/#l-rest-2-232) |

## Scheduled and background work

No rule of this package describes a scheduled job: the scheduled entries in the application hooks point to code outside it. Event-driven work here:

| Event | Behaviour | Rules |
|---|---|---|
| Company save | Loan table and consolidation checks | [L-REST-2-223](/kb/rules/l-rest-2-2/#l-rest-2-223) |
| Custom Field insert | Accounting dimension fields fetch from the loan | [L-REST-2-226](/kb/rules/l-rest-2-2/#l-rest-2-226) |
| Journal Entry cancel | Loan-related links ignored | [L-REST-2-228](/kb/rules/l-rest-2-2/#l-rest-2-228) |
| Sales Invoice events | Demands, waivers, partner GL, suspense | [L-REST-2-229](/kb/rules/l-rest-2-2/#l-rest-2-229) to [L-REST-2-236](/kb/rules/l-rest-2-2/#l-rest-2-236) |

Usage telemetry runs in the browser only ([L-REST-2-079](/kb/rules/l-rest-2-1/#l-rest-2-079) to [L-REST-2-082](/kb/rules/l-rest-2-1/#l-rest-2-082)). Desk scripts are loaded by one bundle ([L-REST-2-075](/kb/rules/l-rest-2-1/#l-rest-2-075)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_collateral_kinds` | Collateral kinds with onboarding progress | [L-REST-2-083](/kb/rules/l-rest-2-1/#l-rest-2-083), [L-REST-2-084](/kb/rules/l-rest-2-1/#l-rest-2-084) |
| `adapter_choices` | Adapter options per provider type | [L-REST-2-071](/kb/rules/l-rest-2-1/#l-rest-2-071) |
| `run_pre_qualification_rules`, `run_knockout_rules` | Run a strategy on a lead or application | [L-REST-2-143](/kb/rules/l-rest-2-2/#l-rest-2-143) to [L-REST-2-146](/kb/rules/l-rest-2-2/#l-rest-2-146) |
| `compare_strategies` | Dry-run comparison of underwriting strategies | [L-REST-2-162](/kb/rules/l-rest-2-2/#l-rest-2-162) to [L-REST-2-166](/kb/rules/l-rest-2-2/#l-rest-2-166) |
| `send_otp` (30 per hour) | Send a code | [L-REST-2-199](/kb/rules/l-rest-2-2/#l-rest-2-199) |
| `verify_otp` (60 per hour) | Verify a code | [L-REST-2-200](/kb/rules/l-rest-2-2/#l-rest-2-200) |
| Bulk OTP method (5 per hour) | Send codes to up to 50 leads | [L-REST-2-202](/kb/rules/l-rest-2-2/#l-rest-2-202) |
| Enabled media method | Which OTP media are on | [L-REST-2-203](/kb/rules/l-rest-2-2/#l-rest-2-203) |
| `create_loan_repayment_bts` | Create a repayment from a bank transaction (called here, implemented elsewhere) | [L-REST-2-074](/kb/rules/l-rest-2-1/#l-rest-2-074) |

The live loan limit and cooling period checks are rule functions, reachable only through workflow tasks or server scripts ([L-REST-2-188](/kb/rules/l-rest-2-2/#l-rest-2-188), [L-REST-2-208](/kb/rules/l-rest-2-2/#l-rest-2-208), [L-REST-2-209](/kb/rules/l-rest-2-2/#l-rest-2-209)).

## Collateral setup page and desk helpers

- The page offers Mutual Funds, Gold, Shares and Vehicles; only Mutual Funds has an onboarding checklist and workspace, so the others appear disabled ([L-REST-2-039](/kb/rules/l-rest-2-1/#l-rest-2-039), [L-REST-2-040](/kb/rules/l-rest-2-1/#l-rest-2-040), [L-REST-2-084](/kb/rules/l-rest-2-1/#l-rest-2-084)).
- A Customer not flagged non-performing offers a new Loan Application ([L-REST-2-076](/kb/rules/l-rest-2-1/#l-rest-2-076)).
- Loan documents offer a General Ledger button ([L-REST-2-077](/kb/rules/l-rest-2-1/#l-rest-2-077)). Changing the applicant on a Loan fills the name ([L-REST-2-078](/kb/rules/l-rest-2-1/#l-rest-2-078)).
- The Loan Decision form limits its pickers ([L-REST-2-067](/kb/rules/l-rest-2-1/#l-rest-2-067)).

## India-specific behaviour

- A lead's `pan` field is shown only when the applicant country is India ([L-REST-2-023](/kb/rules/l-rest-2-1/#l-rest-2-023), [L-REST-2-047](/kb/rules/l-rest-2-1/#l-rest-2-047)). A PAN, when present, is the sole identity of an applicant ([L-REST-2-211](/kb/rules/l-rest-2-2/#l-rest-2-211)).
- Bureau choices include CIBIL, Experian, Equifax, CRIF and Manual ([L-REST-2-007](/kb/rules/l-rest-2-1/#l-rest-2-007)).
- FOIR is one of the decision ratios ([L-REST-2-141](/kb/rules/l-rest-2-2/#l-rest-2-141)).

## Reports

| Report | What it answers | Filters | Columns and figures |
|---|---|---|---|
| ALM Audit Report | Maturity profile of live loans | Company, as-on date ([L-REST-2-052](/kb/rules/l-rest-2-1/#l-rest-2-052)) | Overdue row then future instalments by maturity bucket: principal, interest, penalty, total ([L-REST-2-085](/kb/rules/l-rest-2-1/#l-rest-2-085) to [L-REST-2-088](/kb/rules/l-rest-2-1/#l-rest-2-088)) |
| Applicant-Wise Loan Security Exposure | Collateral concentration per applicant | Company ([L-REST-2-053](/kb/rules/l-rest-2-1/#l-rest-2-053)) | Security, applicant, quantity, latest value, share of applicant portfolio ([L-REST-2-089](/kb/rules/l-rest-2-1/#l-rest-2-089) to [L-REST-2-092](/kb/rules/l-rest-2-1/#l-rest-2-092)) |
| Loan Security Exposure | Concentration per security | Company ([L-REST-2-053](/kb/rules/l-rest-2-1/#l-rest-2-053)) | Quantity, value, share of total, pledging applicants ([L-REST-2-093](/kb/rules/l-rest-2-1/#l-rest-2-093), [L-REST-2-094](/kb/rules/l-rest-2-1/#l-rest-2-094)) |
| Disbursement Analysis Report | Disbursements and their charges | Company, applicant type and applicant, product, loan, disbursement; no dates ([L-REST-2-054](/kb/rules/l-rest-2-1/#l-rest-2-054), [L-REST-2-055](/kb/rules/l-rest-2-1/#l-rest-2-055)) | Tranche, rate, maturity date, amounts, charge type and amount ([L-REST-2-095](/kb/rules/l-rest-2-1/#l-rest-2-095), [L-REST-2-096](/kb/rules/l-rest-2-1/#l-rest-2-096)) |
| Future Cashflow Report | Instalments not yet demanded | Company, as-on date, product, loan, disbursement ([L-REST-2-058](/kb/rules/l-rest-2-1/#l-rest-2-058), [L-REST-2-097](/kb/rules/l-rest-2-1/#l-rest-2-097)) | Payment date, principal, interest, total ([L-REST-2-098](/kb/rules/l-rest-2-1/#l-rest-2-098)) |
| Loan Outstanding Report | Position of each disbursement as on a date | Company, as-on date, applicant, product, loan, disbursement ([L-REST-2-056](/kb/rules/l-rest-2-1/#l-rest-2-056), [L-REST-2-057](/kb/rules/l-rest-2-1/#l-rest-2-057), [L-REST-2-099](/kb/rules/l-rest-2-1/#l-rest-2-099)) | Principal outstanding, instalments, overdues and current loan values; donut chart ([L-REST-2-100](/kb/rules/l-rest-2-1/#l-rest-2-100) to [L-REST-2-108](/kb/rules/l-rest-2-1/#l-rest-2-108)) |
| Loan Repayment and Closure | Repayments received | Company, dates, applicant type and applicant, product, loan ([L-REST-2-060](/kb/rules/l-rest-2-1/#l-rest-2-060)) | Dates, type, payable, principal, interest, penalty, paid ([L-REST-2-109](/kb/rules/l-rest-2-1/#l-rest-2-109)) |
| Loan Security Ledger | Pledge movements | Loan, applicant or security; loan or applicant required ([L-REST-2-063](/kb/rules/l-rest-2-1/#l-rest-2-063), [L-REST-2-110](/kb/rules/l-rest-2-1/#l-rest-2-110)) | Releases, assignments, sales and a running balance for one security ([L-REST-2-111](/kb/rules/l-rest-2-1/#l-rest-2-111), [L-REST-2-112](/kb/rules/l-rest-2-1/#l-rest-2-112)) |
| Loan Security Status | Pledged lines and their status | Company, applicant, pledge status ([L-REST-2-061](/kb/rules/l-rest-2-1/#l-rest-2-061)) | Stored price and value, not revalued ([L-REST-2-113](/kb/rules/l-rest-2-1/#l-rest-2-113)) |
| Loan Statement of Account | Borrower statement | Company, applicant, loan, product, dates, view ([L-REST-2-062](/kb/rules/l-rest-2-1/#l-rest-2-062), [L-REST-2-114](/kb/rules/l-rest-2-1/#l-rest-2-114)) | Debits for disbursements and non-principal demands, credits for repayments, opening, total, closing, running balance; Grouped view merges lines ([L-REST-2-115](/kb/rules/l-rest-2-1/#l-rest-2-115) to [L-REST-2-122](/kb/rules/l-rest-2-2/#l-rest-2-122)) |
| LTV by Loan | Loans against their LTV limit | Company, applicant, product, only above limit ([L-REST-2-064](/kb/rules/l-rest-2-1/#l-rest-2-064)) | Outstanding, collateral value, allowed amount, headroom, current, limit and sell LTV, open shortfall ([L-REST-2-123](/kb/rules/l-rest-2-2/#l-rest-2-123) to [L-REST-2-126](/kb/rules/l-rest-2-2/#l-rest-2-126)) |
| Past Cashflow Report | Money received up to a date | Company, as-on date, applicant, product, loan ([L-REST-2-059](/kb/rules/l-rest-2-1/#l-rest-2-059), [L-REST-2-127](/kb/rules/l-rest-2-2/#l-rest-2-127)) | Per-loan principal, interest, additional interest, charges, penalty, excess; waivers excluded ([L-REST-2-128](/kb/rules/l-rest-2-2/#l-rest-2-128)) |
| Pledged Collateral | What is held against each loan | Company, loan, applicant, security type ([L-REST-2-065](/kb/rules/l-rest-2-1/#l-rest-2-065)) | Quantity, current price, value, ratio, allowed amount ([L-REST-2-129](/kb/rules/l-rest-2-2/#l-rest-2-129), [L-REST-2-130](/kb/rules/l-rest-2-2/#l-rest-2-130)) |
| Shortfall Ageing | How long shortfalls have been open | Company, applicant, status ([L-REST-2-066](/kb/rules/l-rest-2-1/#l-rest-2-066)) | Days open, age band, days past cure date, linked sale ([L-REST-2-131](/kb/rules/l-rest-2-2/#l-rest-2-131) to [L-REST-2-133](/kb/rules/l-rest-2-2/#l-rest-2-133)) |

## Porting notes

**Framework assumptions.** Several writes go straight to the database and bypass document events: pre-qualification results ([L-REST-2-146](/kb/rules/l-rest-2-2/#l-rest-2-146)), verification statuses ([L-REST-2-201](/kb/rules/l-rest-2-2/#l-rest-2-201)), decision terms on the application ([L-REST-2-185](/kb/rules/l-rest-2-2/#l-rest-2-185)) and demand waivers ([L-REST-2-231](/kb/rules/l-rest-2-2/#l-rest-2-231)). Server rules rely on a distinction between direct web requests and safe script execution ([L-REST-2-208](/kb/rules/l-rest-2-2/#l-rest-2-208)). Bulk OTP relies on savepoints ([L-REST-2-202](/kb/rules/l-rest-2-2/#l-rest-2-202)). Unique constraints are added and found through the database catalogue ([L-REST-2-218](/kb/rules/l-rest-2-2/#l-rest-2-218), [L-REST-2-219](/kb/rules/l-rest-2-2/#l-rest-2-219)).

**Behaviour to decide on before copying (apparent source defects).**

- The live loan limit workflow task passes 0 and so never refuses ([L-REST-2-188](/kb/rules/l-rest-2-2/#l-rest-2-188)).
- A knockout run with no applicable strategy lets the action continue ([L-REST-2-143](/kb/rules/l-rest-2-2/#l-rest-2-143)).
- A decision with no strategy keeps earlier reason codes and terms ([L-REST-2-182](/kb/rules/l-rest-2-2/#l-rest-2-182)).
- Only one of several charge demands is cancelled with an invoice ([L-REST-2-235](/kb/rules/l-rest-2-2/#l-rest-2-235)); the credit note waiver is not reversed ([L-REST-2-231](/kb/rules/l-rest-2-2/#l-rest-2-231)).
- The charge demand rounding adjustment compares a document-currency total with company-currency amounts ([L-REST-2-229](/kb/rules/l-rest-2-2/#l-rest-2-229)).
- Exposure reports use the latest dated price even if expired or future, while LTV and pledged collateral use only currently valid prices ([L-REST-2-090](/kb/rules/l-rest-2-1/#l-rest-2-090), [L-REST-2-124](/kb/rules/l-rest-2-2/#l-rest-2-124), [L-REST-2-130](/kb/rules/l-rest-2-2/#l-rest-2-130)).
- Loan Repayment and Closure ignores its date and applicant type filters; the security status and past cashflow reports ignore applicant type ([L-REST-2-060](/kb/rules/l-rest-2-1/#l-rest-2-060), [L-REST-2-109](/kb/rules/l-rest-2-1/#l-rest-2-109), [L-REST-2-113](/kb/rules/l-rest-2-1/#l-rest-2-113), [L-REST-2-128](/kb/rules/l-rest-2-2/#l-rest-2-128)).
- The outstanding report repeats loan-level principal and repayments on every disbursement row of a non Line of Credit loan, and the chart sums them ([L-REST-2-101](/kb/rules/l-rest-2-1/#l-rest-2-101), [L-REST-2-103](/kb/rules/l-rest-2-1/#l-rest-2-103), [L-REST-2-108](/kb/rules/l-rest-2-1/#l-rest-2-108)).
- The ALM report omits overdue demands of loans outside its three statuses ([L-REST-2-085](/kb/rules/l-rest-2-1/#l-rest-2-085)).

**Performance and ordering.** Reports aggregate in application code over whole loan books (for example [L-REST-2-089](/kb/rules/l-rest-2-1/#l-rest-2-089), [L-REST-2-101](/kb/rules/l-rest-2-1/#l-rest-2-101), [L-REST-2-107](/kb/rules/l-rest-2-1/#l-rest-2-107)). Some queries set no ordering where the result can depend on it ([L-REST-2-096](/kb/rules/l-rest-2-1/#l-rest-2-096), [L-REST-2-109](/kb/rules/l-rest-2-1/#l-rest-2-109), [L-REST-2-126](/kb/rules/l-rest-2-2/#l-rest-2-126)).

## Open questions

- The order of rows in reports that set none depends on the framework ([L-REST-2-109](/kb/rules/l-rest-2-1/#l-rest-2-109)).
- The effect of excluding Principal demands on demands with an empty subtype depends on the framework ([L-REST-2-118](/kb/rules/l-rest-2-1/#l-rest-2-118)).
- How partner share GL rows are reversed on invoice cancel depends on code outside the handler ([L-REST-2-232](/kb/rules/l-rest-2-2/#l-rest-2-232)).
- The behaviour of unique constraint handling depends on the database engine ([L-REST-2-218](/kb/rules/l-rest-2-2/#l-rest-2-218)).
- The applicant name helper reads fields that a Customer is not known to have from these files ([L-REST-2-078](/kb/rules/l-rest-2-1/#l-rest-2-078)).
- The `loan_product` filter of Loan Repayment and Closure declares no link options ([L-REST-2-060](/kb/rules/l-rest-2-1/#l-rest-2-060)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/l-rest-2-1/) | L-REST-2-001 to L-REST-2-120 |
| [Part 2](/kb/rules/l-rest-2-2/) | L-REST-2-121 to L-REST-2-236 |
