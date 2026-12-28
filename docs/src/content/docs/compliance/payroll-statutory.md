---
title: "Payroll statutory pack"
description: "Labour-code wage definition, provident fund, state insurance, salary withholding, professional tax, welfare fund, gratuity, bonus and leave: what the finance platform must know even when payroll is computed elsewhere."
sidebar:
  order: 5
---

[core] Dated statutory rules and tax trace. [module: payroll and HR] Employment inputs and payroll runs. A register feed uses the same [finance controls](/workflows/payroll-accounting/).

The platform **books** payroll from a register ([payroll accounting](/workflows/payroll-accounting/)) at P0 and can **compute** statutory payroll in the optional [payroll and HR module](/modules/payroll-and-hr/) at P2. Either way the finance side needs a correct model of the liabilities, their bases and their due dates. For the dated figures see [payroll and labour rules](/evidence/payroll-and-labour-rules/).

:::caution[Unsettled ground]
The four labour codes commenced on 21 November 2025 and central rules were published in May 2026, but state rules are uneven and several state schedules could not be confirmed from primary sources. The pack's [certainty labels](/compliance/pack-architecture/#certainty-labels) matter most here: unverified state rules never drive an automatic deduction. The pay run still goes on and raises an exception for a person to decide [decision SWEEP-CMP-11].
:::

## What selects the law

~~~mermaid
flowchart LR
  E[Employing legal entity] --> G[Appropriate government<br/>central or state]
  G --> S[Establishment and its registrations]
  S --> W[Place of work of the employee]
  W --> C[Coverage history<br/>head-count, wage level, past membership]
  C --> R[Applicable rules for each component]
~~~

A branch dimension on a journal line cannot select labour law. The employing entity, the establishment and the work location do.

## One employee, several "wages"

The same pay produces different bases for different purposes. The pack classifies every pay component once and derives each base by rule.

| Purpose | Base | Note |
|---|---|---|
| Labour-code wages | Start with included remuneration, including basic, dearness and retaining allowance. Add the positive excess of exclusions (a) to (i) over the dated share of total remuneration, ordinarily half | Record both sets and avoid counting a component twice (`03-015`, `03-016`, `03-017`, `R-CMP-015`) [review S4-35] |
| Provident fund and pension | Covered wages up to the statutory ceiling unless a higher base is opted | Screen continuing, newly covered and higher-base cases separately. Check pension membership independently. Use ₹15,000 through 16 September 2026 and ₹25,000 from 17 September as monthly ceilings. Calculate the two segments with their own service days within one September return (`R-CMP-012`, `03-078`) [review S4-36]. The Gazette and the EPFO examples agree (`S-LIT-035`, `S-LIT-036`) [review L2-078]. Add the segments, then round each contribution to the nearest rupee (`S-LIT-034`) [review L2-079] |
| State insurance | Wages by its definition, with its own coverage ceiling | From 21 November 2026 test entry against ₹21,000 monthly generally and ₹25,000 for the specified disability class (`R-CMP-013`). Track contribution continuity separately from the benefit period. Recheck on entry, wage changes and period rollover [review S4-37]. An employee whose wages cross the ceiling after a contribution period begins stays covered, on actual wages, to the end of that period (`S-LIT-031`, `S-LIT-032`) [review L2-074]. Round each share up to the next rupee (`S-LIT-030`) [review L2-075] |
| Gratuity | Last drawn wages and qualifying service | Different formula for the accounting provision (actuarial) and the exit payment |
| Bonus | Eligibility ceiling is one number; the calculation ceiling is another | Never collapse the two |
| Income-tax salary | Annual projection under the chosen regime, with declarations, perquisites and previous-employer income | Deducted on payment; resets each tax year |
| Professional tax | State slab on salary or a half-yearly income test | State content |
| Welfare fund | State-specific amounts and months | State content |
| Overtime, leave encashment, notice pay | Each by its own rule | |

For the half test show the Ministry interpretation separately. Include overtime, statutory employer PF and pension, and statutory bonus in the working. Exclude ESI, gratuity and other retirement benefits (`R-CMP-011`). Store in-kind and reimbursed components separately. Detect a circular PF basis and show an unresolved calculation with manual input. With ₹20,000 included and ₹40,000 counted exclusions alone, total ₹60,000 gives a ₹10,000 add-back and ₹30,000 wages. Separately check deductions against 50% of wages per wage period, showing excess and recovery history (`R-CMP-015`). Departures affecting employee pay ask for a reason. [review S4-35]

## Components

| Component | Employee | Employer | Period and due date | Return or file | Certainty |
|---|---|---|---|---|---|
| Provident fund | Yes | Yes, split between fund and pension | Monthly, by mid following month | Electronic challan-cum-return | EPFO transition guidance (`03-074`) [review S4-36] |
| Pension scheme | No | Part of employer share, capped | With provident fund | Same file | Verified |
| Deposit-linked insurance and administration charge | No | Yes | With provident fund | Same file | Verified |
| State insurance | Yes | Yes | Contributions within 15 days of calendar month end or permanent closure | Form 2 within 15 days of month end for direct and contractor staff with contributions due. All monthly returns within 45 days of contribution period end, or 15 days of permanent closure | Gazette `R-CMP-014` supersedes the evidence caveat (`03-199`, `03-200`, `03-202`) [review S4-37] |
| ESI benefit return (separate from contributions) | No | No | At least monthly, on the employer portal | Form 8B for insured workers certified unable to work or with covered benefits claimed or paid. Include a nil return when none qualify. Restrict medical evidence to authorised reviewers | `R-CMP-043` [review S4-80] |
| Salary withholding | Yes | No | Use the payer's [deposit route](/compliance/calendar/) (`R-CMP-002`) | Quarterly statement; annual certificate | Verified under the new Act [review S4-38] |
| Professional tax | Yes (and employer's own in some states) | State-specific | State-specific | State-specific | Mixed |
| Labour welfare fund | Yes | Yes | Half-yearly or yearly by state | State-specific | Mixed |
| Gratuity | No | Provision; paid on exit | On exit within 30 days | Payment evidence | Verified |
| Statutory bonus | No | Yes | Normally within eight months of year-end, subject to extension (`03-046`) | Register | Verified |
| Leave encashment | No | Provision; paid on demand or exit | | Leave record | Verified in outline |

## Finance controls

| Control | Detail |
|---|---|
| Liability per registration, component and month | Each payable is an [obligation](/compliance/pack-architecture/#obligations-and-the-calendar) with a due date |
| Challan match | Each deposit is allocated to the month's lines; principal, interest and damages are separate |
| Register tie-out | Gross, deductions, employer cost and net per run equal the journal; the test fixture in the research balances to the rupee |
| Payment failures | A confirmed rejection leaves wages open. If settlement was posted, reverse only the failed allocation to employee payable against bank or clearing as evidenced. An unknown transfer stays in reconciliation without a second payment [review S4-40] |
| Default cost | Interest and damages on late deposit are computed by rule and shown before the due date passes |
| Contractor labour | Designated payers withhold on covered resident work contracts when the single or aggregate threshold is crossed (`03-221`); the principal employer's exposure for the contractor's statutory dues is tracked per site and month. Compare attendance, wage register, customer bill and allocated PF and ESI deposits. Missing proof asks for a reason and leaves a chase task. Assemble a scoped licence, register and challan packet. Show missing periods and mask unrelated employees. Export or send only under separate grants [review S4-39] |
| Wage and exit dates | Ordinarily pay monthly wages by the seventh of the following month. Track wages within two working days for removal, dismissal, retrenchment, resignation and qualifying closure, subject to applicable variations (`R-CMP-015`). Give leave, notice and gratuity separate tasks [review S4-38] |
| Provisions | Gratuity and leave by monthly rule or from an actuarial figure supplied; bonus by accrual |
| Cost allocation | Split by branch, department and project with deterministic rounding; liability stays with the employing entity and its registration |
| Multi-entity payroll | One balanced batch per employing entity; shared staff are recharged by a cross-charge, not by splitting the liability. By default a reason is asked for; approval is an option the entity may set [decision SWEEP-CMP-12] |

Use the [shared command contract](/compliance/pack-architecture/#commands-and-jobs) for register import, booking and deposit. Enforce one source per entity, branch and month across feed and module. Key each run and correction by stable source identity. Commit employee allocations, journal and liability movements together per employing entity. Replaying a re-export with a renamed file has no second effect. Reconcile corrections to prior deposits by worker and period. [review S4-40]

Test gross ₹100, deductions ₹12 and employer cost above gross ₹8. Debit wages ₹100 and employer contributions ₹8. Credit employee payable ₹88, deducted liabilities ₹12 and employer dues ₹8. Use a prior provision before charging expense on settlement. An unexplained register difference warns and offers a balanced unassigned posting. Never silently change take-home pay.

## Salary withholding in outline

| Step | Model |
|---|---|
| Regime | The employee's choice recorded per tax year |
| Projection | Annual taxable salary from current structure, year-to-date actuals, declared investments and other income, previous-employer figures |
| Payment amount | At payment apply the annual average rate to taxable pay with a traced year-to-date adjustment for prior deductions. Reproject on bonuses, arrears, join, exit and off-cycle runs. Allocate any remaining adjustment over expected payments by taxable pay and show the final residual for review. No remaining pay creates an exception (`R-CMP-005`) [review S4-38] |
| Proofs | Declarations versus verified proofs, with a cut-off. By default unverified items drop out of the projection; a user may keep one, which is a check at level warn that the entity may raise [decision SWEEP-CMP-13] |
| Perquisites | Valued by rule, including employer-provided accommodation (`12-019`) |
| Year-end | Statement, certificate, and the reconciliation of total deducted with total deposited |
| Cut-over | The tax-year reset on 1 April 2026 and new form numbers handled by the legal reference map |

## State content

Professional tax and welfare fund vary by state in slabs, periods, forms and even existence. The pack holds one rule set per state with its source and certainty label. Where the research found only secondary sources or conflicting ones, the label is **unverified** and the platform asks a person to confirm before deducting. The pay run does not wait: it shows the suggested amount and raises an exception, and a person may confirm it or enter an amount by hand [decision SWEEP-CMP-11]. A state abolishing a levy closes the rule and leaves history intact.

Every override of a check is recorded and shown on the exception list.

## Evidence

- Commencement of the codes and state rule status: 03-001 to 03-014, 03-223 to 03-225.
- Wage definition and half test in 03-015 to 03-022. The worked example in 03-308 uses ₹40,000 for the add-back but lists ₹56,000 in total allowances. Do not use it as a test. The October 2026 Ministry compilation gives ₹20,000 basic pay, ₹40,000 allowances, a ₹10,000 add-back and wages of ₹30,000 (`S-LIT-037`). [review L2-081]
- Provident fund, pension, insurance and administration: 03-047, 03-060 to 03-079, 03-186 to 03-194, 03-230.
- State insurance: 03-080 to 03-091, 03-199 to 03-207.
- Gratuity, bonus, leave, exit clocks: 03-027, 03-031 to 03-046, 03-098, 03-099, 03-141.
- Salary withholding under the new Act: 03-102 to 03-133.
- State professional tax and welfare fund register: 03-153 to 03-185, 03-239 to 03-307.
- Accounting entries in 03-134 and 03-147 to 03-150. PF amounts in 03-075.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PST-01 | Payable per registration, component and month with due dates and challan matching | P0 |
| PST-02 | Register tie-out and payment-failure handling | P0 |
| PST-03 | Interest and damages estimate on late statutory deposits | P1 |
| PST-04 | Contractor-bill check for proof of statutory deposits | P2 |
| PST-05 | Component classification with per-purpose wage bases, including the half test | P2 |
| PST-06 | Provident fund, pension and insurance computation with dated ceilings and mid-month change handling | P2 |
| PST-07 | State insurance computation with contribution and benefit periods | P2 |
| PST-08 | Salary withholding projection with regimes, declarations and proofs | P2 |
| PST-09 | State professional tax and welfare fund rule sets with certainty labels | P2 |
| PST-10 | Gratuity, bonus and leave provisions and exit settlement tasks | P1 |
| PST-11 | Statutory file generation in current formats | P2 |

## Open questions from review

[review S4-41] [review L2-083] Which State rules are final? A status table updated to 28 December 2026 lists nine States and Union Territories with all four sets and seventeen with none (`S-LIT-059`). It is a secondary source, so each State row needs its Gazette link. When did the ESI portal move to the new forms, and in what layout? This needs an employer login. [review L2-077] No official worked method was found for a circular PF basis. Show a solved figure as a suggestion and accept manual input. [review L2-082]

Above the ceiling, EPFO shows ₹25,000 giving ₹3,000, ₹2,083 and ₹917. An employee on ₹35,000 who joined above the ceiling has no pension share, so the whole employer 12% on ₹25,000 goes to the fund (`S-LIT-036`). [review L2-080]
