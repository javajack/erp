# HR and payroll products for Indian SMEs

## Summary

- **26 December 2026.** The comparison covers the 18 requested products. The strongest common ground in the evidence matrix is leave, attendance, payroll and payslips. See Tables 1 and 5 for exact coverage and references.
- **Test the change between runs.** A correction can become a later earning, a payment can be deferred, and a locked run can have a separate differential run. A single “processed” flag would hide these distinctions (14-023, 14-055, 14-078, 14-167).
- **Keep four distinct outcomes for statutory work.** Examples include an ESI statement, an upload format, managed returns and a payment that still requires an external portal (14-135, 14-017, 14-079, 14-085, 14-095).
- **The highest-value compliance test is a transition.** Compare the September PF guidance with 03-078. Test the change from 24Q to 138 against actual generated files, including corrections (14-025, 14-033, 14-040, 14-060, 14-163).
- **Treat payroll as an accounting event.** Test payroll accrual, employee advances, cost allocation, settlement and reversals together (14-046, 14-166, 14-174, 14-226, 14-229).
- **Prioritise recovery from missing punches.** A delayed sync, an absent checkout and a genuine absence need different responses before pay is reduced (14-190, 14-201, 14-209, 14-232–235).
- **Evidence boundary.** These are published capabilities and attributed reports. The study did not run licensed tenants, obtain binding quotes or submit returns. It does not rank market share or assume that reviewers represent Indian SMEs.

## Findings

### Employee records, onboarding and exit

| Decision | Evidence | Acceptance test to run |
|---|---|---|
| Candidate becomes employee | Keka links offer rollout, checks, documents, pre-joining tasks and a candidate portal to a broader lifecycle with transfers and promotions (14-006–008). Marg covers offer, appointment and promotion letters (14-147). | Retry a failed onboarding without reissuing the offer or duplicating the employee. |
| Trial period and confirmation | greytHR configures probation by category and gives reviewers tasks, documents and forms for confirmation (14-028–029). Kredily has team-specific probation limits for leave (14-114). | Extend probation after the leave calendar was generated. Re-evaluate future entitlements with an audit record. |
| India identifiers | TallyPrime lists PAN, Aadhaar, UAN, PF number, ESI number and PRAN, and offers a missing-PRAN exception report (14-141–142). greytHR exposes PF joining date, UAN and document type in KYC (14-026). Zoho Payroll includes PAN, address, birth date, father’s name and custom fields (14-047). | Preserve leading zeroes and effective dates. Distinguish uncollected, inapplicable and failed verification. Do not make all fields universally mandatory. |
| Payment identity | Zoho Payroll allows re-initiation after account and IFSC changes. Frappe conditions IFSC and MICR visibility on the default company’s country (14-054, 14-181). | Test a bank correction between authorisation and settlement, then switch the default company. |
| Exit and rehire | Pocket computes gratuity, leave cash-out, bonus, tax and deductions in its settlement flow. Zoho distinguishes amounts owed in either direction during notice and supports rehiring. Keka exposes an exit cancellation event (14-108, 14-048–049, 14-009). | Reverse an approved exit before disbursement. Preserve prior service and year-to-date balances, and create a new employment interval on rehire. Check wage, leave and gratuity obligations separately against 03-027, 03-031–033 and 03-039. |

### Time, shifts, leave and the path into payroll

| Stage | Verified behaviour | Failure case to test |
|---|---|---|
| Schedule | Keka schedules by role, site and team. greytHR supports rotation, exceptions and weekends. Marg lists rosters, overtime, manual entry and Excel alongside biometric input (14-005, 14-015, 14-146, 14-148). | A roster changes after a cross-midnight punch. Compare the original and revised assignments before recomputing hours (14-233–235). |
| Capture | Pocket supports biometric, mobile and geotagged punches. HROne Basic includes fencing, selfie and offline attendance. Kredily puts selfie, fencing, face recognition, biometric integration and automatic clock-in on paid plans (14-104, 14-099, 14-113). | Buffer an offline event with its original timestamp. Reject a duplicate device upload without losing the original. |
| Review | Zoho Payroll and People both cover missed punches. Frappe can generate attendance from shift logs, but the request flow can leave working hours empty. Zoho People reverses sandwich absences when related absences become attendance (14-064, 14-073, 14-171, 14-182, 14-075). | Compare corrected presence with recorded hours. Remove any associated sandwich charge before salary close. |
| Balance | Pocket combines accrual, carry and encashment. Frappe caps carry and expires days after a configured interval. Zoho Payroll offers carry or cash-out at reset (14-105, 14-169, 14-063). | Store expiring balances by grant. Test unused balance at reset, retroactive leave and a partial cash-out. |
| Holidays | factoHR lists location calendars, sandwich and comp-off. Zoho can apply holidays to selected sites. Odoo 20.0 documents the India time-off dependency for optional holidays and sandwich leave (14-118, 14-062, 14-185). | Transfer between holiday calendars during a leave interval. Test weekend, optional holiday and compensatory accrual separately. |
| Payroll inputs | Zoho People feeds loss of pay into Zoho Payroll through a one-way integration. Zoho Payroll requires at least four continuous days in the selection used for payable days and LOP. greytHR ties LOP to salary deductions (14-050, 14-052, 14-020). | Reconcile pending regularisations before accepting LOP. Show the source of each day and who may correct it. |
| Hours and days | Frappe illustrates 26 − 2 − 0.5 = 23.5 paid days. A payment-dependent amount scales by paid days divided by working days. Its overtime slip creates additional salary. Holiday work can earn compensatory leave (14-183, 14-168, 14-179, 14-178). | Exercise half-days, changed holiday inclusion (14-170), overtime approval and the same hours claimed as comp-off. |

### Calculation, approvals and payment

| Question | Product evidence |
|---|---|
| Where does the CTC difference go? | Zoho Payroll accepts annual CTC with monthly amounts. It documents a component sum mismatch of 1 or −1 (14-068–069). This is evidence of an error case. An allowed rounding tolerance is UNVERIFIED. |
| How expressive must the salary model be? | Frappe uses abbreviated formula references with distinct employer contributions. RazorpayX describes multiple structures by employee group, performance-linked amounts and live estimates of tax savings from flexible benefits. BUSY lists HRA and conveyance plus monthly, daily and production pay modes (14-165, 14-087, 14-089, 14-091, 14-151, 14-154). |
| How does a revision reach an employee? | Zoho has revision approval and employee-facing history. factoHR addresses backdating. greytHR batches arrears. Frappe compares submitted slips with the new assignment and creates component-level adjustments. Its correction workflow can pay later (14-056, 14-034, 14-117, 14-019, 14-180, 14-167). |
| How do recoveries and claims behave? | greytHR computes monthly loan deductions. Zoho supports pausing instalments and placing expenses in current or future payroll. Spine groups loans, advances, arrears and extra payouts. RazorpayX offers immediate or salary-linked reimbursement (14-027, 14-059, 14-067, 14-129, 14-076). |
| What is final? | greytHR separates locking from slip distribution and supports differential supplementary processing. Zoho has conditional approvals, record lock, withholding and off-cycle bonus or withheld pay. RazorpayX resumes after the selected skip month (14-022–023, 14-043, 14-045, 14-055, 14-071, 14-078). Record locking alone does not establish an immutable payroll run. |
| Which payment surfaces matter? | Kredily distinguishes a bank file from a paid payout plan. Zoho documents direct credit and offline cheque recording. TallyPrime covers single and multiple slips and payment advice (14-111–112, 14-035, 14-144). |

### Statutory handling and change control

The left column points into [ledger 03](claims/03-payroll-labour.jsonl). Use those authorities for the legal test and the dated vendor evidence for product behaviour. A form name alone says nothing about current portal acceptance.

| Test from the statutory ledger | What a buyer can check |
|---|---|
| PF ceiling and split period · 03-073, 03-078 | Zoho’s 24 September release and settings guide cover ₹25,000 with the guide dating the revision to 17 September 2026. greytHR’s article still describes uncertainty over September proration (14-033, 14-040, 14-025). Require a replay of the official split-period example before sign-off. |
| Voluntary and international PF · 03-066–068 | Zoho offers percentage of basic or fixed VPF. RazorpayX describes skipping finalisation for a ₹1 PF difference (14-061, 14-084). Test voluntary contributions separately from the matched base. The treatment of voluntary amounts by that check and the detached-worker workflow are UNVERIFIED. |
| ECR lifecycle · 03-058, 03-060 | Frappe requires UAN on ECR export. Tally uses an attendance voucher for non-contribution days (14-159, 14-134). Earlier Keka field and export evidence remains in 03-136. Verify a rejected line, corrected submission and independent payment receipt. |
| ESI limits and periods · 03-083, 03-085–087, 03-089 | Frappe reports monthly shares of 0.75% and 3.25%. Its above-ceiling wording leaves an important timing question. RazorpayX restricts stopping to April or October (14-161, 14-157, 14-086). Test a rise above ₹21,000 during a contribution period against 03-085–086. |
| PT and welfare funds · 03-252, 03-259, 03-297, 03-301 | Frappe uses `employment_state`, shows Andhra Pradesh PT bands, monthly Haryana welfare deductions and June/December Maharashtra deductions. factoHR mentions state PT and Form 5. RazorpayX directs Karnataka payment through e-Prerana (14-176, 14-156, 14-158, 14-121, 14-085, 14-095). Do not generalise a form number to every state. |
| Salary TDS for 2026–27 · 03-126–128, 03-130–131 | Under the Income-tax Act 2025 transition, check Form 124 for 12BB, 123 for 12BA, 130 for 16 and 138 for 24Q. The 138 calendar in 03-131 gives 31 July, 31 October, 31 January and the following 31 May. Zoho documents old/new choice, a month for proof processing, mobile Form 130 and a quarterly 138 text file. Frappe compares regimes and checks challans against TRACES (14-057–058, 14-038, 14-060, 14-160, 14-164). |
| Wage definition · 03-015, 03-017, 03-019–022 | Zoho exposes three inclusion choices with a conditional gross-pay label. greytHR describes adding back excess allowances above 50% (14-051, 14-031). Check component inclusion and the denominator against the authorities before using either description as a formula. |
| Bonus and gratuity · 03-031–033, 03-043–044 | greytHR lists bonus calculations and reports. Pocket includes bonus and gratuity at exit. Frappe illustrates a performance bonus as additional salary (14-018, 14-108, 14-175). No inference about statutory eligibility follows from a discretionary bonus example. |

### Books, entities and integrations

- **Choose the posting basis.** Zoho’s Books integration allows journal posting and maps expense and liability accounts for payday posting on a cash basis (14-039, 14-046). See 03-134 for the earlier journal summary. Frappe’s settlement draft debits payroll payable and credits the payment account for net pay (14-166).
- **Keep allocation separate from settlement.** Frappe supports percentage splits and defaults first to employee then department. Darwinbox describes automated journals, cost centres and variance reporting (14-174, 14-096). Branch-specific journal mapping is UNVERIFIED.
- **Offer transfers and files.** greytHR documents direct Tally JV transfer and SFTP file delivery, sumHR lists Tally and Excel exports, and HROne names SAP, Tally and Oracle ERP (14-030, 14-021, 14-124, 14-100). Only the first reference establishes that specific automated JV route.
- **Do not use pay groups as registration keys.** Keka separates schedules or business units. Zoho can split payroll within one schedule. Frappe records registrations by company, Saral documents multiple ESI codes and BUSY’s Emerald bundle includes multiple branches (14-003, 14-044, 14-162, 14-126, 14-152).
- **Make self-service observable.** Zoho’s assistant can explain pay using employee data. RazorpayX offers Slack payroll tasks. Pocket shares slips via WhatsApp. Darwinbox lists chatbot payroll queries (14-066, 14-092, 14-109, 14-097).
- **MCP already appears in the product comparison.** Keka describes workforce analysis and reports in Claude or ChatGPT. greytHR includes MCP for Premium customers with API user access. Its troubleshooting guide points to the API user’s scope when unexpected records appear (14-243–245). Test the effective permissions of both identities.\n- **Design for limits.** Keka advertises a marketplace, salary pagination with `pageNumber` and `pageSize` default 100 and maximum 200, and `exitCancelled` after exit approval (14-012, 14-010, 14-009). Zoho People’s shift lookup accepts Map ID, Email ID or EmpID, specifies `yyyy-MM-dd`, a 60-request threshold and a five-minute lock (14-074). Zoho Payroll supports event notifications and a multiplicative workflow retry policy (14-041–042).

### What users value and what breaks

The same reviewer can like a product and still find a specific path difficult. A factoHR reviewer likes the interface but wants easier leave approvals (14-217). Another praises reliability (14-241). A Spine reviewer is satisfied overall yet wants better report customisation and speed (14-223). Saral earns praise for ease of use in finance (14-242). The evidence supports testing both everyday tasks and exceptions. It cannot establish that every competitor misses a particular capability.

## Table 1 · Feature matrix

170 capabilities across 18 products. Each populated product cell gives a supporting ledger ID. Empty cells in Tables 1 and 2 mean UNVERIFIED in the selected evidence. They do not indicate absence. The matrices combine editions for discovery. Check the linked plan or version before procurement. Each capability counts once per product even when several sources cover it.

| Key | Product | Key | Product | Key | Product |
| --- | --- | --- | --- | --- | --- |
| K | Keka | H | HROne | I | Spine HR |
| G | greytHR | O | Pocket HRMS | T | TallyPrime |
| Z | Zoho Payroll | C | Kredily | M | Marg HrXpert |
| P | Zoho People | F | factoHR | B | BUSY |
| R | RazorpayX Payroll | S | sumHR | E | Frappe HR |
| D | Darwinbox | A | Saral PayPack | W | Odoo India |

### People and organisation

| Capability | K | G | Z | P | R | D | H | O | C | F | S | A | I | T | M | B | E | W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employee record management | 14-004 |  | 14-047 |  |  |  |  |  |  | 14-119 |  |  | 14-131 | 14-141 |  | 14-155 |  |  |
| Hiring workflow | 14-006 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Onboarding | 14-006 | 14-016 |  |  |  |  |  |  |  | 14-120 |  |  |  |  |  |  |  |  |
| Offer letters or offer rollout | 14-007 |  |  |  | 14-077 |  |  |  |  |  |  |  |  |  | 14-147 |  |  |  |
| Background checks | 14-007 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Candidate portal | 14-008 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Document collection or management | 14-004 | 14-028 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Appointment letters |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-147 |  |  |  |
| Configurable probation |  | 14-029 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Leave restriction during probation |  |  |  |  |  |  |  |  | 14-114 |  |  |  |  |  |  |  |  |  |
| Confirmation workflow |  | 14-028 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Employee transfer | 14-006 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Promotion workflow or letter | 14-006 |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-147 |  |  |  |
| Designation history |  |  | 14-034 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Exit workflow | 14-006 | 14-016 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Rehire after exit |  |  | 14-049 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Final settlement |  | 14-013 |  |  | 14-077 |  |  | 14-108 |  |  |  | 14-125 |  |  |  |  |  |  |
| Exit receivable or payable |  |  | 14-048 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Multiple legal entities | 14-002 |  |  |  |  |  | 14-099 |  |  |  |  |  |  |  |  |  | 14-162 |  |
| Statutory registration per company |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-162 |  |
| Multi-branch operations |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-152 |  |  |
| Pay groups | 14-003 |  | 14-044 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Custom employee fields |  |  | 14-047 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| PAN field |  |  | 14-047 |  |  |  |  |  |  |  |  |  |  | 14-141 |  |  |  |  |
| Aadhaar field |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-141 |  |  |  |  |
| UAN capture or registration |  | 14-026 |  |  | 14-082 |  |  |  |  |  |  |  |  | 14-141 |  |  | 14-159 |  |
| PF number |  | 14-026 |  |  |  |  |  |  |  |  |  |  |  | 14-141 |  |  |  |  |
| ESI number |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-141 |  |  |  |  |
| PRAN field |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-141 |  |  |  |  |
| Missing-ID reports |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-142 |  |  |  |  |
| Bank account and IFSC |  |  | 14-054 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Country-gated IFSC and MICR |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-181 |  |
| PF KYC view |  | 14-026 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

### Time and leave

| Capability | K | G | Z | P | R | D | H | O | C | F | S | A | I | T | M | B | E | W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Attendance or time tracking | 14-011 | 14-015 | 14-064 | 14-072 | 14-077 | 14-098 | 14-099 | 14-104 | 14-113 | 14-116 | 14-123 | 14-125 | 14-132 | 14-133 | 14-148 | 14-153 | 14-171 |  |
| Shift configuration | 14-005 | 14-015 |  |  |  | 14-098 |  |  |  |  | 14-123 |  |  |  | 14-148 |  | 14-171 |  |
| Roster management |  |  |  | 14-072 |  |  |  |  |  |  |  |  |  |  | 14-148 |  |  |  |
| Rotating shifts |  | 14-015 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Weekend or weekly off rules |  | 14-015 |  |  |  |  | 14-102 |  |  |  |  |  |  |  |  |  |  |  |
| Working hours calculation |  | 14-015 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-171 |  |
| Timesheets |  |  |  | 14-072 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Biometric input |  |  |  |  |  |  |  | 14-104 | 14-113 |  | 14-123 |  |  |  | 14-146 |  | 14-177 |  |
| Mobile access |  |  | 14-038 |  |  |  |  | 14-104 |  |  |  |  |  |  |  |  |  |  |
| GPS attendance |  |  |  |  |  |  |  |  |  |  | 14-123 |  |  |  |  |  |  |  |
| Geofencing |  |  |  |  |  |  | 14-099 |  | 14-113 | 14-116 |  |  |  |  |  |  |  |  |
| Location tagging |  |  |  |  |  |  |  | 14-103 |  | 14-116 |  |  |  |  |  |  |  |  |
| Selfie attendance |  |  |  |  |  |  | 14-099 |  | 14-113 |  |  |  |  |  |  |  |  |  |
| Face checks |  |  |  |  |  |  |  |  | 14-113 | 14-116 |  |  |  |  |  |  |  |  |
| Automatic clock-in |  |  |  |  |  |  |  |  | 14-113 |  |  |  |  |  |  |  |  |  |
| Offline attendance |  |  |  |  |  |  | 14-099 |  |  |  |  |  |  |  |  |  |  |  |
| Spreadsheet attendance import |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-148 |  |  |  |
| Attendance corrections |  |  | 14-064 | 14-073 |  |  |  | 14-109 |  |  |  |  |  |  |  |  |  |  |
| Attendance or LOP linked to pay | 14-011 |  | 14-050 |  | 14-080 |  | 14-102 |  |  |  |  |  | 14-132 |  | 14-148 |  |  |  |
| Leave management or input | 14-011 | 14-014 | 14-063 | 14-075 | 14-077 | 14-098 | 14-101 | 14-103 | 14-114 | 14-118 | 14-123 | 14-125 | 14-132 | 14-143 |  | 14-153 | 14-169 | 14-185 |
| Leave accrual |  |  |  |  |  |  |  | 14-105 |  |  |  |  |  |  |  |  |  |  |
| Leave grants |  | 14-014 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-178 |  |
| Leave year-end |  | 14-014 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Leave carry-forward |  | 14-014 | 14-063 |  |  |  | 14-101 | 14-105 | 14-114 |  |  |  |  |  |  |  | 14-169 |  |
| Carry cap |  |  |  |  |  |  |  |  | 14-114 |  |  |  |  |  |  |  | 14-169 |  |
| Leave expiry |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-169 |  |
| Leave encashment |  | 14-014 | 14-063 |  |  |  | 14-101 | 14-105 | 14-114 |  |  |  |  | 14-143 |  |  | 14-173 |  |
| Sandwich leave rule |  |  |  | 14-075 |  |  |  |  | 14-114 | 14-118 |  |  |  |  |  |  |  | 14-185 |
| Undo sandwich absence |  |  |  | 14-075 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Optional holidays |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-185 |
| Compensatory leave |  |  |  |  |  |  | 14-102 |  |  | 14-118 |  |  |  |  |  |  | 14-178 |  |
| Holiday list |  |  | 14-062 |  |  |  |  |  |  | 14-118 |  |  |  |  |  |  | 14-172 |  |
| Location calendars |  |  | 14-062 |  |  |  |  |  |  | 14-118 |  |  |  |  |  |  |  |  |
| Overtime management |  |  |  |  |  |  | 14-102 |  |  |  |  |  |  |  | 14-148 |  | 14-179 |  |
| Include holidays in working days |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-170 |  |
| Working day selection |  |  | 14-052 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Loss of pay |  | 14-020 | 14-050 |  | 14-090 |  |  |  | 14-114 |  |  |  |  |  |  |  | 14-183 |  |

### Pay calculation and close

| Capability | K | G | Z | P | R | D | H | O | C | F | S | A | I | T | M | B | E | W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Payroll processing or plan inclusion | 14-003 | 14-016 | 14-071 |  | 14-076 | 14-098 | 14-099 |  | 14-115 | 14-119 | 14-123 | 14-128 | 14-129 |  | 14-148 | 14-152 |  |  |
| Multiple salary structures |  |  |  |  | 14-087 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Annual CTC and monthly component setup |  |  | 14-068 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Salary components |  |  | 14-068 |  |  |  |  |  |  |  |  |  |  |  |  | 14-149 | 14-165 |  |
| HRA component |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-151 |  |  |
| Employer contribution component |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-165 |  |
| Component formula references |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-165 |  |
| CTC mismatch warning |  |  | 14-069 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Daily or production mode |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-154 |  |  |
| Payment-day proration |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-168 |  |
| Variable or performance pay |  |  |  |  | 14-089 |  |  |  |  |  |  |  |  |  |  |  | 14-175 |  |
| Salary revision |  |  | 14-034 |  |  |  |  |  |  | 14-117 |  |  |  |  |  |  |  |  |
| Arrears |  | 14-013 | 14-053 |  |  |  |  |  |  | 14-117 |  |  | 14-129 |  |  |  | 14-167 |  |
| Batch arrears |  | 14-019 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Loan management or visibility |  | 14-013 | 14-059 |  |  |  |  | 14-106 |  |  |  |  | 14-129 |  |  |  |  |  |
| Instalment computation |  | 14-027 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Pause loan recovery |  |  | 14-059 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Advances |  |  |  |  |  |  |  |  |  |  |  |  | 14-129 |  |  |  |  |  |
| Expense management or integration |  |  | 14-067 |  |  |  |  |  |  |  | 14-123 |  |  |  |  |  |  |  |
| Reimbursements |  | 14-013 | 14-036 |  | 14-076 |  |  |  |  |  |  | 14-125 |  |  |  |  |  |  |
| Flexible benefits |  | 14-013 |  |  | 14-087 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Bonus |  | 14-018 | 14-071 |  |  |  |  | 14-108 |  |  |  |  |  |  |  |  | 14-175 |  |
| Gratuity |  |  |  |  |  |  |  | 14-108 |  |  |  |  |  |  |  |  |  |  |
| Additional salary or payouts |  |  |  |  |  |  |  |  |  |  |  |  | 14-129 |  |  |  | 14-167 |  |
| Supplementary or off-cycle runs |  | 14-023 | 14-071 |  | 14-076 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Differential run |  | 14-023 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Approval workflows |  |  | 14-043 |  | 14-088 | 14-097 |  | 14-110 |  |  |  |  |  |  |  |  |  |  |
| Criteria-based approvals |  |  | 14-043 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Hold or skip pay |  |  | 14-055 |  | 14-078 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Payroll lock |  | 14-022 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Record locking |  |  | 14-045 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Payslip access or generation |  | 14-013 | 14-037 |  | 14-092 | 14-097 |  | 14-106 | 14-112 |  |  | 14-125 | 14-129 | 14-144 |  | 14-153 | 14-167 |  |
| Selective release |  | 14-022 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Bank transfer |  | 14-013 | 14-035 |  | 14-094 |  |  |  | 14-111 |  |  |  |  |  |  |  |  |  |
| NEFT |  |  |  |  |  |  |  |  | 14-111 |  |  |  |  |  |  |  |  |  |
| Offline cheque recording |  |  | 14-035 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Bank payment file |  |  |  |  |  |  |  |  | 14-112 |  |  |  |  |  |  |  |  |  |
| Payment advice report |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-144 |  |  |  |  |
| Retry after account edit |  |  | 14-054 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

### Statutory processing

| Capability | K | G | Z | P | R | D | H | O | C | F | S | A | I | T | M | B | E | W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PF handling | 14-001 | 14-024 | 14-033 |  | 14-079 |  |  | 14-106 | 14-112 |  |  | 14-127 | 14-130 | 14-133 |  |  | 14-159 | 14-184 |
| EPS details |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-133 |  |  |  |  |
| PF ECR or ECR-ready report | 14-001 |  |  |  |  |  |  |  |  |  |  | 14-127 |  | 14-134 |  |  | 14-159 |  |
| PF report |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-184 |
| Non-contribution days |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-134 |  |  |  |  |
| Voluntary PF |  |  | 14-061 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| PF mismatch control |  |  |  |  | 14-084 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ESI handling | 14-001 | 14-017 |  |  | 14-079 |  |  | 14-107 | 14-112 |  |  | 14-126 | 14-130 | 14-133 |  |  | 14-157 | 14-186 |
| ESI stopping window |  |  |  |  | 14-086 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ESI statement or report |  | 14-017 |  |  |  |  |  |  |  |  |  | 14-126 |  | 14-135 |  |  | 14-161 | 14-186 |
| ESI upload or filing-ready return |  | 14-017 |  |  |  |  |  |  |  |  |  | 14-126 |  |  |  |  |  |  |
| Multiple ESI codes |  |  |  |  |  |  |  |  |  |  |  | 14-126 |  |  |  |  |  |  |
| Unpaid half-day calculation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-183 |  |
| Professional tax | 14-011 | 14-024 | 14-053 |  | 14-079 |  |  | 14-107 | 14-112 | 14-121 |  | 14-127 | 14-130 | 14-136 |  |  | 14-156 |  |
| PT statement or form |  |  | 14-053 |  |  |  |  |  |  | 14-121 |  |  |  | 14-136 |  |  |  |  |
| Labour welfare fund |  | 14-024 |  |  |  |  |  | 14-107 |  |  |  | 14-127 |  |  |  |  | 14-158 | 14-186 |
| Welfare fund report |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-186 |
| Employment state rule selector |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-176 |  |
| Wage definition guidance or classification |  | 14-031 | 14-051 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Salary TDS | 14-011 | 14-024 | 14-060 |  | 14-079 |  |  | 14-107 | 14-112 |  |  |  | 14-130 |  |  |  |  |  |
| Tax regime |  |  | 14-057 |  |  |  |  |  |  |  |  |  |  | 14-133 |  |  | 14-160 |  |
| Compare tax regimes |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-160 |  |
| Investment declarations |  |  | 14-038 |  |  |  |  | 14-107 |  |  |  |  |  |  |  |  |  |  |
| Investment proof workflow |  |  | 14-038 |  | 14-081 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| TDS challan record |  |  | 14-053 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-186 |
| TRACES reconciliation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-164 |  |
| Form 16 label |  | 14-018 |  |  | 14-081 |  |  |  |  |  |  |  |  | 14-138 |  |  |  |  |
| Form 24Q label |  | 14-018 |  |  | 14-081 |  |  |  |  |  |  | 14-127 |  | 14-137 |  |  | 14-163 |  |
| Form 12BA label |  |  | 14-060 |  |  |  |  |  |  |  |  |  |  | 14-139 |  |  |  |  |
| Form 130 |  |  | 14-038 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Form 138 |  |  | 14-060 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-186 |
| FVU workflow |  | 14-018 |  |  |  |  |  |  |  |  |  | 14-127 |  |  |  |  | 14-163 |  |
| Invalidate prior validation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-163 |  |
| Filing service or portal filing claim |  | 14-024 |  |  | 14-079 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Automatic regulatory updates | 14-002 | 14-024 |  |  |  |  |  | 14-107 |  |  |  |  |  |  |  |  |  |  |

### Books and platform

| Capability | K | G | Z | P | R | D | H | O | C | F | S | A | I | T | M | B | E | W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Journal entry or voucher |  | 14-013 | 14-039 |  |  | 14-096 |  |  |  |  |  |  |  |  |  |  | 14-166 |  |
| Bank settlement entry |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-166 |  |
| Cost centre |  |  |  |  |  | 14-096 |  |  |  |  |  |  |  |  |  |  | 14-174 |  |
| Percentage cost split |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 14-174 |  |
| Cash-basis journal timing |  |  | 14-046 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Map expense and liability accounts |  |  | 14-046 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Tally interface or export |  | 14-030 |  |  |  |  | 14-100 |  |  |  | 14-124 |  |  |  |  |  |  |  |
| SAP integration or handoff |  |  |  |  |  |  | 14-100 |  |  |  |  |  |  |  |  |  |  |  |
| Oracle ERP integration |  |  |  |  |  |  | 14-100 |  |  |  |  |  |  |  |  |  |  |  |
| Books integration |  |  | 14-039 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| People integration |  |  | 14-050 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| SFTP pickup |  | 14-021 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Excel export |  |  |  |  |  |  |  |  |  |  | 14-124 |  |  |  |  |  |  |  |
| Variance reporting |  |  |  |  |  | 14-096 |  |  |  |  |  |  |  |  |  |  |  |  |
| Audit trail | 14-002 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Role-based access | 14-002 | 14-245 |  |  | 14-088 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Employee self-service |  |  | 14-034 |  |  |  |  | 14-106 |  |  |  |  | 14-131 |  |  |  |  |  |
| AI assistant | 14-243 |  | 14-036 |  |  | 14-097 |  |  | 14-115 |  |  |  |  |  |  |  |  |  |
| Slack |  |  |  |  | 14-092 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| WhatsApp |  |  |  |  |  |  |  | 14-109 |  |  |  |  |  |  |  |  |  |  |
| API | 14-010 |  |  | 14-074 |  |  |  |  |  |  |  |  |  |  |  |  | 14-177 |  |
| API numeric limits | 14-010 |  |  | 14-074 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Webhook event or delivery | 14-009 |  | 14-041 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Workflow retry policy |  |  | 14-042 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Integrations marketplace | 14-012 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| MCP server or connector | 14-243 | 14-244 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Table 2 · Statutory output matrix

Separate a calculation, a report, a file and a managed filing. Older form numbers are included to identify migration risk. Only named artefacts or explicit service claims appear here. A generic PF or PT feature does not qualify. References beginning with 03 point to earlier evidence.

| Product | PF | ESI | PT | LWF | Tax forms | Other or service |
| --- | --- | --- | --- | --- | --- | --- |
| Keka | ECR-ready PF report 14-001, export 03-136 | ESI reporting 14-001 |  |  |  |  |
| greytHR | ECR 03-135 | Monthly upload format, statement, summary and half-yearly Form 7 14-017, challans 03-135 |  |  | 16 and 24Q with FVU 14-018 | Bonus reporting 14-018, portal filing advertised 14-024 |
| Zoho Payroll | PF payslip deductions 14-037 |  | PT return statements 14-053 |  | 130 with signer 14-053, 138 text, 12BA support 14-060 | TDS challan recording 14-053 |
| Zoho People |  |  |  |  |  |  |
| RazorpayX Payroll | Monthly service 03-137 | Monthly service 03-137 | Karnataka manual payment 14-085, 14-095 |  | Quarterly 24Q and year-end 16 14-081 | Periodic filings 14-079 |
| Darwinbox |  |  |  |  |  |  |
| HROne |  |  |  |  |  |  |
| Pocket HRMS |  |  |  |  |  |  |
| Kredily |  |  |  |  |  |  |
| factoHR |  |  | Form 5 14-121 |  |  |  |
| sumHR |  |  |  |  |  |  |
| Saral PayPack | ECR 14-127 | Payment reports and ready-to-file returns for several codes 14-126 |  |  | 24Q with FVU validation 14-127 |  |
| Spine HR |  |  |  |  |  |  |
| TallyPrime | ECR with non-contribution days 14-134, export 03-139 | Monthly statement 14-135 | Monthly employee statement 14-136 |  | 24Q print 14-137, 16 with annexures 14-138, 12BA print 14-139 |  |
| Marg HrXpert |  |  |  |  |  |  |
| BUSY |  |  |  |  |  |  |
| Frappe HR | UAN-gated ECR 14-159 | Monthly register 14-161 |  |  | 24Q TXT, FVU and 27A dependency 14-163 | Challan checks on TRACES 14-164 |
| Odoo India | 19.0 XLSX 14-184 | saas-19.3 report 14-187 |  | saas-20.1 report 14-186 | saas-20.1 TDS challan and 138 report 14-186 | Salary register 14-186 |

## Table 3 · Published pricing and packaging

Prices are vendor displays for the cited configuration. Compare bundle size, billing commitment and eligible users before deriving unit costs. No tax, onboarding or support fee has been added by inference.

| Product | Verified offer or unresolved terms |
| --- | --- |
| Keka | UNVERIFIED. Pricing page exposed features but no reliable numeric tier in extracted text (14-007). |
| greytHR | Essential offers payroll, leave, employee self-onboarding and exit at ₹3,495 monthly plus ₹45 per head above 50. 14-016 Premium includes greytHR MCP with API user access. 14-244 |
| Zoho Payroll | Standard includes 25 employees at ₹1,250 monthly or ₹1,000 per month billed annually with respective extra rates of ₹50 and ₹40. 14-032 |
| Zoho People | UNVERIFIED. Comparison text supported roster and attendance, but no unambiguous India rate (14-072). |
| RazorpayX Payroll | Plan guide shows Prime for 11–30 employees and Elite for 31–1000. 14-083 Prime costs ₹3,499 monthly billed annually and covers up to 20 employees. 14-093 |
| Darwinbox | UNVERIFIED. India payroll and global product pages checked (14-096–098). |
| HROne | Basic lists ₹4,950 monthly for 50 users plus ₹99 per extra user with multi-entity, geo-tagging or fencing, selfie and offline attendance and payroll. 14-099 |
| Pocket HRMS | Standard is ₹2,995 monthly billed annually for 50 employees plus ₹60 per additional employee with leave management and geotagging. 14-103 |
| Kredily | Bharat Payroll OS starts at ₹1,250 monthly for a 25-employee minimum at ₹50 each with ICICI and NEFT payouts. 14-111 Lists free unlimited employees, PF, ESI, PT and TDS computation, bank file and payslips. 14-112 |
| factoHR | The ₹4,999 monthly tier covers up to 50 staff plus ₹99 per additional employee monthly billed quarterly and includes onboarding, attendance and leave. 14-120 |
| sumHR | Startup shows ₹49 per user per month billed annually under exclusive Jupiter Salary Accounts pricing. 14-122 |
| Saral PayPack | Lists attendance, leave, reimbursement, payslips and settlement with prices of ₹53,700 single user and ₹81,600 multi user. 14-125 |
| Spine HR | UNVERIFIED. Payroll and HR suite pages checked (14-129–132). |
| TallyPrime | UNVERIFIED. Payroll setup and report help checked (14-133–144). |
| Marg HrXpert | UNVERIFIED. HrXpert feature and product pages checked (14-145–148). |
| BUSY | Emerald advertises ₹10,000 for 360 days with multiple branches, voucher or master approval and payroll. 14-152 |
| Frappe HR | UNVERIFIED. HR and India Payroll module documentation checked (14-156–183). Hosting costs unresolved. |
| Odoo India | UNVERIFIED. Localisation manuals checked (14-184–187). No India-specific payroll licence amount established. |

## Table 4 · Pain-point ledger

Each row is one attributed experience, reported issue or request. A product page and a reviews index may surface overlapping reviews. The selections use different passages and avoid counting the same complaint twice. Issue reports can describe old or resolved behaviour. Sample size by platform reflects accessibility, not prevalence.

| ID | Product | Workflow | Reported friction | Verbatim passage | URL |
| --- | --- | --- | --- | --- | --- |
| 14-188 | Keka | Login | Routine two-factor prompts feel intrusive. | The two-factor authentication process can feel irritating during routine use. A smoother authentication experience that maintains account security would make the platform more convenient. | <https://www.softwaresuggest.com/keka/reviews> |
| 14-189 | Keka | Comp-off | Describes a missed compensatory time claim after three days. | If anybody forget to claim com off after 3 days of working day he or she can not allow to do so. | <https://www.techjockey.com/reviews/keka-hris> |
| 14-190 | Keka | Attendance | Reports being unable to check in for 30 minutes. | I have been trying to check in on Keka for the last 30 minutes, but it is still not working. I have already switched between | <https://play.google.com/store/apps/details?gl=US&hl=en_US&id=com.keka.xhr> |
| 14-191 | Keka | Configuration | Finds that payroll rules, roles and workflow setup require planning. | Setting up policies, roles, payroll rules, and custom workflows requires careful planning. Some reporting and performance features are available only under higher plans. What features | <https://www.softwaresuggest.com/keka> |
| 14-192 | greytHR | Configuration | Attendance masters and policy edits are hard to configure independently. | Configuration is not easy for DIY types. Such policies, edit of attendance masters. What features is greytHR currently missing? | <https://www.softwaresuggest.com/greythr/reviews> |
| 14-193 | greytHR | Attendance | Reports difficulty administering home attendance without location entry. | The location data entry feature is missing, which makes it a task to manage WFH attendance. | <https://www.techjockey.com/reviews/greythr> |
| 14-194 | greytHR | Login | Likes the feature breadth but reports repeated login redirects. | great app with lots of feature but it is so irritating when logging in. It is contnously redirecting me to the webpage where i am | <https://play.google.com/store/apps/details?gl=us&hl=en&id=com.greytip.ghress> |
| 14-195 | greytHR | Talent | Tentatively requests more appraisal and hiring functionality. | Not very sure, maybe the talent areas like appraisal and hiring require some more features. | <https://www.softwaresuggest.com/greythr> |
| 14-196 | Zoho Payroll | Day | Reports missing half-day and declared-holiday work options and a payslip showing 31 paid days for April 2025. | No half-day leave possible 2) No provision for working on declared holidays 3) Payslip showing 31 days as paid days for Apr 2025. For all | <https://www.softwaresuggest.com/zoho-payroll/reviews> |
| 14-197 | Zoho Payroll | Pay | Wants batch runs to save time with larger staff lists. | One thing I wish it had is the ability to run payroll in batches, which would save time when managing a lot of employees. | <https://www.techjockey.com/reviews/zoho-payroll> |
| 14-198 | Zoho Payroll | Mobile | Wants payroll and shifts in one app. | July 13, 2026 It should all be one app for payroll, shifts & everything. It sucks! Did you find this helpful? Yes No Zoho Corporation | <https://play.google.com/store/apps/details?id=com.zoho.payroll&gl=in> |
| 14-199 | Zoho Payroll | Reporting | Requests an annual CTC breakdown alongside monthly figures. | Salary details show only monthly salary breakups. If showing annual CTC and breakups is also included, then it will be good. Annual salary breakup is | <https://www.softwaresuggest.com/zoho-payroll> |
| 14-200 | Zoho People | Attendance | Reports unreliable portal punches and wants better support. | Customer support can be improved. Sometimes, clocking in and out in the HR portal does not work properly. | <https://www.softwaresuggest.com/zoho-people/reviews> |
| 14-201 | Zoho People | Attendance | Location sync and fetching attendance can lag. | Sometimes issues with location sync, experiencing delays in fetching attendance entries. Switched from : Jio BeatPlanner Reason to switch : Job Change Features 5/5 Value | <https://www.techjockey.com/reviews/zoho-people> |
| 14-202 | Zoho People | Mobile | Reports installation failures and unreliable push notifications. | Latest updates are failing to install and it feels like the push notifications are glitchy and the updates on the App seems out of sync | <https://play.google.com/store/apps/details?id=com.zoho.people&hl=en_IN> |
| 14-203 | Zoho People | Reporting | Wants better reports and a more intuitive interface. | Enhancement needed in reporting capabilities; user interface could be more intuitive. What features is Zoho People currently missing? Not for now, but will update if | <https://www.softwaresuggest.com/zoho-people> |
| 14-204 | RazorpayX Payroll | Approvals | Wants a comment box for approving or declining reimbursements or contractor payments. | What do you dislike about RazorpayX Payroll? Comment box to approve or decline the reimbursements/contractor payments. | <https://www.softwaresuggest.com/razorpayx-payroll/reviews> |
| 14-205 | RazorpayX Payroll | Integration | Wants tighter vendor module integration. | What do you dislike about RazorpayX Payroll? Better Integration with X Razorpay Vendor Module Do | <https://www.softwaresuggest.com/razorpayx-payroll> |
| 14-206 | Darwinbox | Login | Complains of pop-ups, automatic logout and a complicated performance workflow. | The negative part is Sign off Policy pop-ups, auto Log out, Mood Smily Pop-ups, Unnecessary Complication of Performance | <https://www.techjockey.com/reviews/darwinbox-hr> |
| 14-207 | Darwinbox | Login | Reports crashes followed by QR login prompts. | worst app ever I saw . every time it crashes and ask for qr code to login which | <https://play.google.com/store/apps/details?id=com.darwinbox.darwinbox&hl=en_IN> |
| 14-208 | HROne | Mobile | Dislikes the mobile home screen and limited customisation. | Mobile app customization is not very good, and the mobile apps main page is not well designed. | <https://www.softwaresuggest.com/hrone/reviews> |
| 14-209 | HROne | Attendance | Reports being marked absent after multiple attendance attempts. | even after marking attendance multiple times, it still shows me as absent. It doesn't provide any punch-in or punch-out notifications, | <https://play.google.com/store/apps/details?id=com.hrone.android&hl=en_IN> |
| 14-210 | HROne | Login | Objects to repeated mood prompts at login. | I did not like the popup while login How is your mood today .It asks everytime you login and sometimes becomes annoying. | <https://www.softwaresuggest.com/hrone> |
| 14-211 | Pocket HRMS | Navigation | Finds the interface less smooth than competing tools. | I believe the user interface can be optimized for a better look and feel. The current UI lacks the smoothness of competitors. | <https://www.softwaresuggest.com/pocket-hrms/reviews> |
| 14-212 | Pocket HRMS | Navigation | Wants a dashboard navigation menu. | and startups. Cons : The dashboard could have had a navigation menu. Rest is satisfactory. Features 5/5 Value for Money 5/5 Customer Support 5/5 Ease | <https://www.techjockey.com/reviews/pocket-hrms> |
| 14-213 | Pocket HRMS | Mobile | Finds the app very slow. | 12 November 2026 very very slow app i wish I could give no stars for review the worst apps i ever used till now | <https://play.google.com/store/apps/details?id=com.pocket.hrms&hl=en_IN> |
| 14-214 | Pocket HRMS | Reporting | Wants stronger reporting and analytics. | One area that could be improved in pocketHRMS is the reporting and analytics functionality. While the software offers a range of reports, expanding the reporting | <https://www.softwaresuggest.com/pocket-hrms> |
| 14-215 | Kredily | Configuration | Needs payroll setup help and requests payslip template creation. | The user interface could be better. Setting up payroll needs assistance. What features is Kredily currently missing? Creation of payslip template | <https://www.softwaresuggest.com/kredily/reviews> |
| 14-216 | Kredily | Support | Reports waiting two or three days for query responses. | The customer support team is not so supportive. Every time I contact them with any queries, they respond in 2 or 3 days. | <https://www.techjockey.com/reviews/kredily> |
| 14-217 | factoHR | Approvals | Likes the interface but wants simpler leave approvals. | Its user interface is very easy and useful, but some of the in-depth features, like leave approval, can be made easier. | <https://www.softwaresuggest.com/factohr/reviews> |
| 14-218 | factoHR | Learning | Notes delayed updates and time needed for advanced functions. | Occasional delays in implementing new feature updates. Advanced functionalities may take some time to learn for non-technical users. | <https://www.techjockey.com/reviews/factohr> |
| 14-219 | factoHR | Scheduling | Asks for updated shift timings. | This application is not working properly. Please update the shift wise timings in this application. There is also a problem with location tracking. | <https://play.google.com/store/apps/details?id=com.hrplug.ess&hl=en_IN> |
| 14-220 | sumHR | Payslips | Reports incorrect payroll information and trouble downloading slips in the app. | the payroll section should be more accurate. Sometimes, the system pulls up the wrong information. Cant download payslips through the app | <https://www.softwaresuggest.com/sumhr/reviews> |
| 14-221 | sumHR | Navigation | Mentions slow page response and the attendance screen. | Yeah, response time and web page take time. My desk UI and attendance logging screen page. What features is sumHR currently missing? Not missing know | <https://www.softwaresuggest.com/sumhr> |
| 14-222 | Saral PayPack | Support | Calls out post-sale service and follow-up on updates. | What do you dislike about Saral PayPack? After-sale services and regular follow-ups for software updates | <https://www.softwaresuggest.com/saral-paypack/reviews> |
| 14-223 | Spine HR | Reporting | Satisfied overall but requests faster operation and better report customisation. | Overall, I am satisfied with Spine HR Suite. Minor improvements in the user interface, report customization, and system speed would make the software even better. | <https://www.softwaresuggest.com/spine-hr/reviews> |
| 14-224 | Spine HR | Loans | Suggests improving loans and the interface. | Loan module can be improve, user interface can be more better What other products like Spine | <https://www.softwaresuggest.com/spine-hr> |
| 14-225 | Frappe HR | Approvals | Reports direct access to submission on individual slips created as bulk drafts. | When Salary Slips are bulk-created as Drafts via the Payroll Entry document, users can still navigate to an individual Salary Slip and click the Submit | <https://github.com/frappe/hrms/issues/4615> |
| 14-226 | Frappe HR | Journal | Reports slip submission failure during accrual journal creation with employee-wise accounting. | When Process Payroll Accounting Entry Based on Employee is enabled, submitting Salary Slips can fail while HRMS creates the accrual Journal Entry: Total Debit must | <https://github.com/frappe/hrms/issues/5138> |
| 14-227 | Frappe HR | Payslips | Reports an already-existing slip error on payroll entry. | during payroll entry, we are getting the following error. Salary Slip Sal Slip/EMP-00012/00001 already exists Check Error Log f7dg3qvhrg for more details. The document naming | <https://github.com/frappe/hrms/issues/3491> |
| 14-228 | Frappe HR | Payslips | Reports a structure assignment error during slip generation. | We are not able to generate salary slip using payroll entry features, getting error like- salary structure is not assigned to employee for payroll start | <https://github.com/frappe/hrms/issues/3698> |
| 14-229 | Frappe HR | Advances | Reports an already-adjusted journal on advance recovery. | Payroll Entry fails to submit when a Salary Slip recovers an Employee Advance: "Against Journal Entry X is already adjusted against some other voucher" | <https://github.com/frappe/hrms/issues/5137> |
| 14-230 | Frappe HR | Formula | Reports failures when formulas reference slip fields outside a short list. | A salary structure formula that references any Salary Slip field outside a short hard-coded list now fails at salary slip creation with: Error while evaluating | <https://github.com/frappe/hrms/issues/5057> |
| 14-231 | Frappe HR | Journal | Reports an already-adjusted journal on slip submission. | After creating a payroll entry, when try to submit salary slips, it gives the following error: Against Journal Entry ACC-JV-2025-12117 is already adjusted against some | <https://github.com/frappe/hrms/issues/3548> |
| 14-232 | Frappe HR | Attendance | Half-day remainder reportedly becomes absent when check-ins are missing after shift sync. | after enabling auto shift sync based on Employee Check-ins, the system marks the remaining half as Absent due to missing check-ins. In this case, the | <https://github.com/frappe/hrms/issues/4531> |
| 14-233 | Frappe HR | Attendance | Reports skipped processing in HRMS v16 when entry and exit map to different shifts. | Auto Attendance Skips Processing When IN and OUT Check-ins Get Mapped to Different Shifts (HRMS v16) Summary In Frappe HRMS v16 , when an employee | <https://github.com/frappe/hrms/issues/3839> |
| 14-234 | Frappe HR | Attendance | Reports erroneous classification of the next day’s first log as checkout. | out at the end of the day, Frappe HR incorrectly marks the next day's first attendance log as a check-out instead of a check-in. This | <https://github.com/frappe/hrms/issues/3859> |
| 14-235 | Frappe HR | Attendance | Reports incorrect punch assignment across midnight. | ERPNext fails to correctly map employee check-in/check-out records to the intended shift when shift types span across two days (e.g., 6 PM to 7 AM), | <https://github.com/frappe/hrms/issues/3298> |
| 14-236 | Frappe HR | Attendance | Reports a mark-attendance error in shift type with hrms 15.35.3, erpnext 15.44.0 and frappe 15.48.1. | Error occur when mark attendance btn click inside shift type Module HR Version "erpnext": "15.44.0", "frappe": "15.48.1", "helpdesk": "1.0.0", "hrms": "15.35.3", Installation method None Relevant | <https://github.com/frappe/hrms/issues/2479> |
| 14-237 | Frappe HR | Attendance | Unsaved web app punches reportedly prevent auto attendance. | The check-in's which were done over the PWA are all unsaved. As long as they are not saved the auto-attendance is not working. Module HR | <https://github.com/frappe/hrms/issues/1758> |
| 14-238 | Frappe HR | Scheduling | Disputes conditions used to expire shift assignments. | There is a bug here related to c585621 The conditions in the code for expiring (making the shift assignment inactive) is not correct. This marks | <https://github.com/frappe/hrms/issues/4367> |
| 14-239 | Frappe HR | Scheduling | Wants attendance and request forms to use assigned shifts. | In Attendance and Attendance Request, the system should fetch the shift from the Shift Assignment instead of retrieving all shifts. Currently, the document fetches all | <https://github.com/frappe/hrms/issues/4413> |
| 14-240 | Frappe HR | Formula | Reports failure when a structure depends on gross_year_to_date. | processing a Payroll Entry or generating a Salary Slip fails completely if the Salary Structure formula relies on gross_year_to_date . Previously, gross_year_to_date was successfully evaluated | <https://github.com/frappe/hrms/issues/4903> |

## Table 5 · Table stakes and opportunities

A strict majority of all 18 named products qualifies here. This measures public evidence under the broad row definitions in Table 1, including payroll plan inclusion and input support. It does not weight products by installed base.

| Capability | Documented | Product key and evidence |
| --- | --- | --- |
| Attendance or time tracking | 17/18 | K 14-011, G 14-015, Z 14-064, P 14-072, R 14-077, D 14-098, H 14-099, O 14-104, C 14-113, F 14-116, S 14-123, A 14-125, I 14-132, T 14-133, M 14-148, B 14-153, E 14-171 |
| Leave management or input | 17/18 | K 14-011, G 14-014, Z 14-063, P 14-075, R 14-077, D 14-098, H 14-101, O 14-103, C 14-114, F 14-118, S 14-123, A 14-125, I 14-132, T 14-143, B 14-153, E 14-169, W 14-185 |
| Payroll processing or plan inclusion | 13/18 | K 14-003, G 14-016, Z 14-071, R 14-076, D 14-098, H 14-099, C 14-115, F 14-119, S 14-123, A 14-128, I 14-129, M 14-148, B 14-152 |
| Payslip access or generation | 11/18 | G 14-013, Z 14-037, R 14-092, D 14-097, O 14-106, C 14-112, A 14-125, I 14-129, T 14-144, B 14-153, E 14-167 |
| PF handling | 11/18 | K 14-001, G 14-024, Z 14-033, R 14-079, O 14-106, C 14-112, A 14-127, I 14-130, T 14-133, E 14-159, W 14-184 |
| ESI handling | 10/18 | K 14-001, G 14-017, R 14-079, O 14-107, C 14-112, A 14-126, I 14-130, T 14-133, E 14-157, W 14-186 |
| Professional tax | 11/18 | K 14-011, G 14-024, Z 14-053, R 14-079, O 14-107, C 14-112, F 14-121, A 14-127, I 14-130, T 14-136, E 14-156 |

| Opportunity to test | Evidence of need | Proposed demonstration |
| --- | --- | --- |
| Explain a missing day | Keka, People and HROne reports 14-190, 14-201, 14-209. Shift edge cases 14-232–235. | Show source punches, effective roster, attendance decision, leave charge and proposed net pay change together. |
| Keep configuration approachable | Keka, greytHR and Kredily setup 14-191–192, 14-215. | Import an existing policy, replay a prior closed month, explain every difference and obtain approval. |
| Explain statutory drift | Conflicting September guidance 14-025, 03-078. Mixed tax form generations 14-060, 14-081, 14-163. | Compare effective versions and block stale export templates for new periods. |
| Make corrections safe | Duplicate slips, journal failures and advance interactions 14-226–229, 14-231. | Rebuild only changed lines, prove balancing entries and show the previous payout reference. |
| Close the reporting loop | Annual CTC and report requests 14-199, 14-203, 14-214, 14-223. | Drill from annual CTC through monthly components to net pay, bank settlement and ledger account. |
| Reduce channel switching | Split apps, Slack, WhatsApp and AI 14-198, 14-092, 14-109, 14-066. | Offer the same authorised explanation and correction status in self-service and through an MCP tool. |

## Conflicts and unknowns

### Decisions for December 2026

| Issue | Evidence and decision |
|---|---|
| September migration | greytHR describes proration as unresolved (14-025). EPFO directly addresses the period split (03-078). Prefer the agency’s specific filing example over provider commentary. Zoho’s change notice establishes published support, not successful migration of a particular tenant (14-033, 14-040). |
| ESI crossing | Frappe describes removing an above-ceiling row (14-157). RazorpayX gives April/October stopping windows (14-086). Apply the Ministry’s period-continuity test (03-086). Actual Frappe handling of a mid-period raise is UNVERIFIED. |
| Return generation | Zoho lists 138 text and 130 alongside 12BA support (14-060). Frappe documents 24Q regeneration and Tally still documents 24Q and 12BA print paths (14-163, 14-137, 14-139). Use the Income Tax Department mappings (03-126–128, 03-130) for current templates. Legacy screens could serve historical years. Their presence cannot establish a current filing defect. |
| State payments | RazorpayX’s broad compliance claim (14-079) is qualified by the Karnataka-specific FAQ and instructions (14-085, 14-095). Prefer the state-specific procedure. Store a pending manual payment until receipt reconciliation. |
| BUSY leave | One FAQ describes manual input without built-in leave management (14-150). Another lists attendance and leave records (14-153). Record keeping and policy automation are different tests. Give the specific manual instructions priority for this path. Edition-specific accrual and approvals remain UNVERIFIED. |
| RazorpayX Prime | The plan guide lists 11–30, the pricing page gives coverage up to 20 at the quoted price (14-083, 14-093). Use the dedicated pricing page for cost comparisons. The upper eligibility limit is UNVERIFIED. |
| Reviewer versus feature page | A Zoho Payroll review reports half-day and holiday issues (14-196). The holiday and leave pages cover location selection and reset options (14-062–063). Neither resolves the reviewer’s configuration. Reproduce with their calendar before assigning a defect. |

### Evidence still missing

- **UNVERIFIED** — automatic detached-worker treatment, certificate expiry, VPF mismatch exceptions and multiple independent PF codes under a single entity. Checked PF setup, pay group, KYC and multi-company documentation (14-026, 14-044, 14-061, 14-084, 14-159, 14-162) and searched vendor help for international workers. The multi-code evidence is for ESI (14-126).
- **UNVERIFIED** — product-wide Form 123/124 generation, every state and local PT or LWF return, revised-return acknowledgements and current validation utility versions. Checked named tax outputs, report catalogues and statutory instructions in Table 2. The report evidence does not prove accepted filings.
- **UNVERIFIED** — end-to-end branch journals for all vendors, transaction-level reconciliation after bank retries, native MCP write controls and uniform API error codes. Checked integration, API and payroll help (14-009–010, 14-021, 14-030, 14-039–042, 14-046, 14-054, 14-096, 14-100, 14-166, 14-243–245). No universal negative follows.
- **UNVERIFIED** — broader complaint frequency and reviewer geography. G2 and Capterra returned access challenges. Reddit threads exposed no usable text to the fetcher. Keka’s help centre returned 403 for the MCP connector and several payroll articles including the earlier ECR reference. Marg’s help articles returned 500. SoftwareSuggest, Techjockey, Google Play and the Frappe issue tracker supplied the quoted reports. A ticket describes the reporter’s environment at that time.
- **UNVERIFIED** — whether an uncited alternative meets a strong Indian SME adoption threshold. No additional product was ranked by popularity. Prices outside the supported offers in Table 3 require a fresh vendor quote.

### Announced for 2027

**UNVERIFIED.** No independently dated 2027 product change was established in the checked Zoho release notes, Razorpay changelog, greytHR updates and Odoo India manuals. Calendar deadlines falling in 2027 for the 2026–27 tax year (03-126, 03-131) are separate from product launches. A future year in an example, documentation title or edition name was excluded.

## Product requirements derived

These are proposed acceptance criteria for the platform. The references identify the evidence motivating each decision.

| Priority | Requirement | Evidence |
|---|---|---|
| MUST | Version identity, employment, work location, bank details, registrations and pay-group membership independently. Validate required identifiers before export and show affected staff without exposing full identifiers to unauthorised roles. | 14-026, 14-044, 14-054, 14-126, 14-141–142, 14-159, 14-162 |
| MUST | Keep raw punches and source IDs. Resolve the effective shift before pairing events. Queue an unmatched punch for review and retain the pre-correction payroll result. | 14-064, 14-171, 14-182, 14-209, 14-232–237 |
| MUST | Track leave in dated grants and consumptions. Recompute sandwich, expiry, cash-out and LOP on correction. Expose holiday lists and the proration denominator on each slip. | 14-052, 14-062–065, 14-075, 14-105, 14-168–170, 14-183 |
| MUST | Validate formula references before saving, reconcile annual CTC to monthly amounts and show rounding per component. Reject ambiguous dependencies before any slip is submitted. | 14-068–069, 14-165, 14-230, 14-240 |
| MUST | Enforce approval and lock state across individual slips, batch jobs, APIs and MCP. Process arrears and exit corrections as referenced differences with separate release and payment states. | 14-022–023, 14-043, 14-048, 14-108, 14-167, 14-180, 14-225 |
| MUST | Make wage inclusion, eligibility, rates, caps, rounding and filing formats effective-dated. Replay a split PF month, unmatched contributions and ESI continuation after a raise. | 03-015, 03-017, 03-066, 03-078, 03-083, 03-086, 14-025, 14-051, 14-084, 14-157 |
| MUST | Keep tax regime, declarations, approved evidence and processing month distinct. Version salary forms by year and invalidate dependent files on regeneration. Record portal response separately from validation. | 03-126–128, 03-130–131, 14-038, 14-057–060, 14-160, 14-163–164 |
| MUST | Reconcile net wages to bank instructions and the payable ledger. Reject unbalanced entries and duplicate settlements. Handle advances, partial failures and manual remittances explicitly. | 14-054, 14-085, 14-112, 14-166, 14-174, 14-226, 14-229, 14-231 |
| MUST | Give the assistant read-only explanation tools by default. Require a preview, employee and entity scope, authorised approval and an idempotency key for pay-changing commands. Log the request and outcome. | 14-002, 14-043, 14-066, 14-088, 14-225, 14-227, 14-243–245 |
| SHOULD | Offer pollable exports, Tally vouchers, account mapping and cost allocation. Attach an import receipt and expose any difference by employee and ledger. | 14-021, 14-030, 14-046, 14-096, 14-124, 14-174 |
| SHOULD | Publish paginated and rate-limited reads, event IDs, backoff rules, replay and failure logs. Keep an exit cancellation distinct from the original exit. | 14-009–010, 14-041–042, 14-074 |
| SHOULD | Provide mobile receipts for punches and downloaded slips. Surface an approval comment, correction owner and due date without requiring another login for routine navigation. | 14-188, 14-194, 14-204, 14-209, 14-220 |
| SHOULD | Preview the monthly invoice before activation, showing included employees, chargeable extras, billing cycle and paid attendance or payout features. | 14-032, 14-083, 14-093, 14-099, 14-103, 14-111–113 |
| COULD | Offer multilingual self-service and opt-in chat notifications with a secure link to the underlying calculation and an escalation path. | 14-036, 14-066, 14-092, 14-109–110 |

## Sources

The [machine-readable ledger](claims/14-hr-payroll-products-india.jsonl) contains the complete passage, URL, source class, effective date and confidence for each ID. Product identity and edition are in the category and value. The claim describes the specific page or the individual report. A null date means no exact effective day was established for that behaviour. An update date, example month or review timestamp is not treated as commencement.

For reused statutory evidence, consult [03-payroll-labour.jsonl](claims/03-payroll-labour.jsonl). The key authorities include the [EPFO September FAQ](https://pmvbry-cdn.epfindia.gov.in/wp-content/uploads/2026/09/EPFO_Wage_Ceiling_FAQs.pdf), [Ministry ESI clarification](https://www.labour.gov.in/static/uploads/2026/12/c04cb2d8b2c5c0cf867ffa37f23f7f43.pdf), and the Income Tax Department documents for [123](https://www.incometaxindia.gov.in/documents/d/guest/fn-123), [124](https://www.incometaxindia.gov.in/documents/d/guest/form-124-faqs), [130](https://www.incometaxindia.gov.in/documents/d/guest/form-130-faqs) and [138](https://www.incometaxindia.gov.in/documents/d/guest/form-138-faqs). Earlier product references 03-135–139 are cross-references, excluded from the count of new claims.

### Source index

The entries below link each ID directly to its source. High confidence applies to the documented action or named field. Marketing pages and user observations generally carry medium confidence. Neither rating certifies deployed behaviour.

#### Keka

| ID and source | Finding |
| --- | --- |
| [14-001](https://www.keka.com/payroll-software) | Describes PF calculations for employee and employer, ECR-ready reporting and ESI computations. |
| [14-002](https://www.keka.com/payroll-compliance) | Lists automatic rule updates, multiple entities, audit trails and role-based access. |
| [14-003](https://www.keka.com/payroll-processing) | Pay groups can separate schedules and business units. |
| [14-004](https://www.keka.com/hr-software) | Record and document management share one system. |
| [14-005](https://www.keka.com/workforce-management-software) | Shift schedules can vary by role, site and team. |
| [14-006](https://www.keka.com/hr-workflow-automation) | Configurable workflows span hiring, onboarding, transfers, promotion, payroll and exit. |
| [14-007](https://www.keka.com/pricing) | Preboarding covers offer rollout, checks, document collection and pre-joining work. |
| [14-008](https://www.keka.com/employee-onboarding-software) | Candidates get a portal before joining. |
| [14-009](https://developers.keka.com/docs/getting-started-with-webhooks) | Lists exitCancelled when a departure is cancelled during the exit process after approval. |
| [14-010](https://developers.keka.com/reference/get_payroll-salaries) | The pageNumber and pageSize parameters use a default page size of 100 and maximum of 200. |
| [14-011](https://www.keka.com/) | Live attendance and leave inputs feed payroll with TDS, PF, ESI and PT. |
| [14-012](https://www.keka.com/marketplace) | Advertises 100+ integrations. |
| [14-188](https://www.softwaresuggest.com/keka/reviews) | User report · Routine two-factor prompts feel intrusive. |
| [14-189](https://www.techjockey.com/reviews/keka-hris) | User report · Describes a missed compensatory time claim after three days. |
| [14-190](https://play.google.com/store/apps/details?gl=US&hl=en_US&id=com.keka.xhr) | User report · Reports being unable to check in for 30 minutes. |
| [14-191](https://www.softwaresuggest.com/keka) | User report · Finds that payroll rules, roles and workflow setup require planning. |
| [14-243](https://www.keka.com/keka-ai) | MCP connects Keka with Claude and ChatGPT for workforce analysis and reporting. |

#### greytHR

| ID and source | Finding |
| --- | --- |
| [14-013](https://www.greythr.com/payroll-software/) | Lists settlement, loans, transfers, FBP, arrears, reimbursements and journal vouchers. |
| [14-014](https://www.greythr.com/leave-management-software/) | Year-end processing covers carry-forward, grant and encashment. |
| [14-015](https://www.greythr.com/attendance-management-software/) | Supports shift rotation, attendance exceptions, weekend policies and work-hour logic. |
| [14-016](https://www.greythr.com/pricing/) | Essential offers payroll, leave, employee self-onboarding and exit at ₹3,495 monthly plus ₹45 per head above 50. |
| [14-017](https://www.greythr.com/help-admin/statutory-compliance-reports/generate-statutory-compliance-reports/) | ESI list includes monthly upload format, monthly statement and summary, plus half-yearly Form 7. |
| [14-018](https://www.greythr.com/help-admin/know-more-greythr/feature-comparison-starter-essential/) | Feature comparison lists Form 16, Form 24Q with automatic FVU validation and bonus reporting. |
| [14-019](https://www.greythr.com/help-admin/payroll/calculate-process-employee-arrears/) | Arrears can be processed in batches with individual detail downloads. |
| [14-020](https://www.greythr.com/help-admin/payroll/manage-employee-lop-days/) | Updated loss-of-pay days determine salary deductions. |
| [14-021](https://www.greythr.com/help-admin/greythr-integrations/deliver-jv-files-sftp-greythr) | Generates the JV file and sends it to the designated SFTP location. |
| [14-022](https://www.greythr.com/help-admin/payroll/lock-payroll-release-payslips/) | Describes payroll lock with selective payslip release. |
| [14-023](https://www.greythr.com/help-admin/payroll/supplementary-payroll-greythr) | Supplementary processing calculates differences while regular payroll stays locked. |
| [14-024](https://www.greythr.com/) | Advertises automatic PF, ESI, PT, LWF and TDS with rule updates. |
| [14-025](https://www.greythr.com/help-admin/payroll/epf-wage-ceiling-increase/) | Guide calls full September versus prorated coverage unresolved pending clarification. |
| [14-026](https://www.greythr.com/help-admin/payroll/pf-kyc-mapping-guide/) | PF KYC view includes PF number, join date, UAN and document type. |
| [14-027](https://www.greythr.com/help-admin/payroll/manage-employee-loans/) | Loan page computes monthly salary deductions. |
| [14-028](https://www.greythr.com/help-admin/workflows-use-cases/employee-confirmation-process-guide/) | Confirmation workflow includes reviewer tasks and document attachments. |
| [14-029](https://www.greythr.com/help-admin/employee-settings/configure-employee-probation-period/) | Probation periods can differ by employee category. |
| [14-030](https://www.greythr.com/help-admin/greythr-integrations/integrate-greythr-tally-api/) | Transfers payroll journal vouchers from greytHR into Tally. |
| [14-031](https://www.greythr.com/help-admin/statutory-compliance-reports/code-on-wages-2019-guide/) | Guide describes adding excess allowances above 50% back into wages. |
| [14-192](https://www.softwaresuggest.com/greythr/reviews) | User report · Attendance masters and policy edits are hard to configure independently. |
| [14-193](https://www.techjockey.com/reviews/greythr) | User report · Reports difficulty administering home attendance without location entry. |
| [14-194](https://play.google.com/store/apps/details?gl=us&hl=en&id=com.greytip.ghress) | User report · Likes the feature breadth but reports repeated login redirects. |
| [14-195](https://www.softwaresuggest.com/greythr) | User report · Tentatively requests more appraisal and hiring functionality. |
| [14-244](https://www.greythr.com/greythr-mcp/) | Premium includes greytHR MCP with API user access. |
| [14-245](https://www.greythr.com/help-admin/new-releases/connect-greythr-to-claude-chatgpt-mcp-connector/) | The guide attributes out-of-scope data visibility to a wider API user role. |

#### Zoho Payroll

| ID and source | Finding |
| --- | --- |
| [14-032](https://www.zoho.com/in/payroll/pricing/) | Standard includes 25 employees at ₹1,250 monthly or ₹1,000 per month billed annually with respective extra rates of ₹50 and ₹40. |
| [14-033](https://www.zoho.com/in/payroll/whats-new/) | The 24 September 2026 release advertises revised ₹25,000 EPF ceiling support. |
| [14-034](https://www.zoho.com/in/payroll/employees-onboarding/) | Tracks pay revisions and designation changes with self-service updates. |
| [14-035](https://www.zoho.com/in/payroll/payroll-processing/) | Direct bank credit and offline cheque recording are available. |
| [14-036](https://www.zoho.com/in/payroll/features/employee-self-service-portal/) | Zia assists with salary queries and reimbursement claims around the clock. |
| [14-037](https://www.zoho.com/in/payroll/payroll-compliance/) | The two PF shares feed payslip deductions. |
| [14-038](https://www.zoho.com/in/payroll/mobile-apps/) | Employees can download Form 130 and review declarations and proof status on mobile. |
| [14-039](https://www.zoho.com/in/payroll/help/employer/pay-runs/) | Users can opt to post a payroll journal into Books. |
| [14-040](https://www.zoho.com/in/payroll/help/employer/settings/set-statutory-components.html) | Guide gives a ₹25,000 EPF threshold from 17 September 2026 and uses strict less-than wording. |
| [14-041](https://www.zoho.com/in/payroll/help/employer/settings/automation/workflow-actions/webhooks.html) | Webhooks send immediate notifications to third parties. |
| [14-042](https://www.zoho.com/in/payroll/help/employer/settings/automation/workflow-logs.html) | Multiplicative retry policy scales each prior interval by a factor. |
| [14-043](https://www.zoho.com/in/payroll/help/employer/settings/configure-approvals.html) | Multi-level or custom approvals can require multiple approvers or criteria. |
| [14-044](https://www.zoho.com/in/payroll/help/employer/settings/pay-groups.html) | Groups enable separate runs within a single pay schedule. |
| [14-045](https://www.zoho.com/in/payroll/help/employer/settings/record-locking.html) | Updates to locked records require sufficient permissions. |
| [14-046](https://www.zoho.com/in/payroll/help/employer/integrations/integrations-books.html) | Cash-basis journals post on payday with expense and liability account selection. |
| [14-047](https://www.zoho.com/in/payroll/help/employer/employees/) | Fields include mobile, birth date, father’s name, PAN, residential address and optional custom fields. |
| [14-048](https://www.zoho.com/in/payroll/help/employer/employees/employee-exits.html) | For staff in notice, amounts owed to employees use Payable and amounts due from them use Receivable. |
| [14-049](https://www.zoho.com/in/payroll/help/employer/employees/rehire-employees.html) | Previously exited employees can be rehired. |
| [14-050](https://www.zoho.com/in/payroll/help/employer/integrations/integrations-people.html) | One-way integration sends LOP into Zoho Payroll for salary computation. |
| [14-051](https://www.zoho.com/in/payroll/help/employer/settings/set-salary-components.html) | The Wages classification can always include, conditionally include below 50% of gross pay, or exclude. |
| [14-052](https://www.zoho.com/in/payroll/help/employer/settings/set-pay-schedule.html) | Day selection affects payable days and loss of pay and requires at least four continuous days. |
| [14-053](https://www.zoho.com/in/payroll/pricing-comparison/) | Comparison lists PT return statements, Form 130 with signer and TDS challan recording. |
| [14-054](https://www.zoho.com/in/payroll/kb/employer/direct-deposit/edit-payment-details.html) | Bank account and IFSC edits precede payment re-initiation. |
| [14-055](https://www.zoho.com/in/payroll/help/employer/pay-runs/salary-withhold.html) | Withheld salary may be paid the next month or later. |
| [14-056](https://www.zoho.com/in/payroll/help/employer/approvals/salary-revision.html) | Approval queue includes salary revision review. |
| [14-057](https://www.zoho.com/in/payroll/help/employer/it-declaration.html) | Employee portal declaration supports old and new regimes once released. |
| [14-058](https://www.zoho.com/in/payroll/help/employer/poi.html) | Tax processing uses investment amounts from the selected proof processing month. |
| [14-059](https://www.zoho.com/in/payroll/help/employer/loans/) | Loan instalment deductions can be suspended. |
| [14-060](https://www.zoho.com/in/payroll/payroll-faq/) | Advertises employee Form 130, quarterly TDS Form 138 text files and Form 12BA support. |
| [14-061](https://www.zoho.com/in/payroll/kb/employer/general/how-to-add-vpf.html) | Voluntary contributions can use a percentage of basic or a fixed amount. |
| [14-062](https://www.zoho.com/in/payroll/help/employer/leave-and-attendance/holiday.html) | A holiday can cover selected locations or all. |
| [14-063](https://www.zoho.com/in/payroll/help/employer/leave-and-attendance/leave-types.html) | At reset, unused leave may be carried forward or encashed. |
| [14-064](https://www.zoho.com/in/payroll/help/employer/leave-and-attendance/manage-attendance.html) | Policy can permit corrections of missed arrival or departure punches. |
| [14-065](https://www.zoho.com/in/payroll/help/employer/leave-and-attendance/preferences.html) | Attendance cycle aligns records with payroll. |
| [14-066](https://www.zoho.com/in/payroll/ai-assistant-in-zoho-payroll/) | Assistant answers salary, deduction and tax questions. |
| [14-067](https://www.zoho.com/in/payroll/help/employer/integrations/integrations-expense.html) | Expense reimbursements can use current or upcoming pay runs. |
| [14-068](https://www.zoho.com/in/payroll/kb/employer/employees/assign-salary-structure-employee.html) | Salary setup pairs annual CTC with monthly component amounts. |
| [14-069](https://www.zoho.com/in/payroll/kb/employer/settings/monthly-ctc-differs-from-components.html) | An edit can raise a monthly CTC versus component total difference of 1 or -1. |
| [14-070](https://www.zoho.com/in/payroll/help/employer/employees/leave-and-attendance.html) | Employees can request leave and attendance regularisation through the portal. |
| [14-071](https://www.zoho.com/in/payroll/) | Off-cycle runs can pay bonuses and withheld salaries. |
| [14-196](https://www.softwaresuggest.com/zoho-payroll/reviews) | User report · Reports missing half-day and declared-holiday work options and a payslip showing 31 paid days for April 2025. |
| [14-197](https://www.techjockey.com/reviews/zoho-payroll) | User report · Wants batch runs to save time with larger staff lists. |
| [14-198](https://play.google.com/store/apps/details?id=com.zoho.payroll&gl=in) | User report · Wants payroll and shifts in one app. |
| [14-199](https://www.softwaresuggest.com/zoho-payroll) | User report · Requests an annual CTC breakdown alongside monthly figures. |

#### Zoho People

| ID and source | Finding |
| --- | --- |
| [14-072](https://www.zoho.com/people/zohopeople-pricing.html) | The plan comparison groups attendance, timesheets and roster management. |
| [14-073](https://www.zoho.com/people/attendance-management-system.html) | Regularisation covers mistakes and missing punches. |
| [14-074](https://www.zoho.com/people/api/attendance-shift-details.html) | Specify Map ID, Email ID or EmpID and yyyy-MM-dd dates. The threshold is 60 requests and the lock lasts five minutes. |
| [14-075](https://www.zoho.com/people/whats-new.html) | Sandwich absences can be reversed automatically. |
| [14-200](https://www.softwaresuggest.com/zoho-people/reviews) | User report · Reports unreliable portal punches and wants better support. |
| [14-201](https://www.techjockey.com/reviews/zoho-people) | User report · Location sync and fetching attendance can lag. |
| [14-202](https://play.google.com/store/apps/details?id=com.zoho.people&hl=en_IN) | User report · Reports installation failures and unreliable push notifications. |
| [14-203](https://www.softwaresuggest.com/zoho-people) | User report · Wants better reports and a more intuitive interface. |

#### RazorpayX Payroll

| ID and source | Finding |
| --- | --- |
| [14-076](https://razorpay.com/payroll/) | Reimbursements can be settled immediately or alongside monthly salaries and payroll includes off-cycle processing. |
| [14-077](https://razorpay.com/payroll/hr-software/) | Lists final settlement, leave, attendance, reimbursement and offer letters. |
| [14-078](https://razorpay.com/payroll/payroll-processing/) | After a temporary salary skip the system resumes processing automatically after the selected month. |
| [14-079](https://razorpay.com/payroll/payroll-compliance/) | Advertises periodic returns alongside TDS, PF, ESI and PT. |
| [14-080](https://razorpay.com/payroll/leave-management-system/) | Advertises payroll sync and configurable leave policies. |
| [14-081](https://razorpay.com/docs/payroll/statutory-compliance) | Lists January tax document verification, quarterly 24Q filing and year-end Form 16 generation. |
| [14-082](https://razorpay.com/docs/payroll/account?preferred-country=US) | Admins can update applicable UAN details. |
| [14-083](https://razorpay.com/docs/payroll/plans) | Plan guide shows Prime for 11–30 employees and Elite for 31–1000. |
| [14-084](https://razorpay.com/docs/payroll/provident-fund) | The documented check skips payroll finalisation even for a ₹1 PF mismatch. |
| [14-085](https://razorpay.com/docs/payroll/professional-tax) | Karnataka instructions direct PT payments to e-Prerana after monthly payroll. |
| [14-086](https://razorpay.com/docs/payroll/esi) | ESI contributions may only be stopped in April or October according to the guide. |
| [14-087](https://razorpay.com/docs/payroll/changelog) | April 2026 update covers multiple salary structures across groups and compensation pages for CTC and flexi components. |
| [14-088](https://razorpay.com/docs/payroll/payroll-payouts) | Roles and approval workflows can restrict access. |
| [14-089](https://razorpay.com/docs/payroll/salary) | Variable components can depend on performance targets. |
| [14-090](https://razorpay.com/docs/payroll/execute-payroll) | Variable adjustments include loss of pay, recoveries and reimbursements. |
| [14-091](https://razorpay.com/docs/payroll/compensation/flexi-benefits) | Flexible benefit management includes real-time tax calculations. |
| [14-092](https://razorpay.com/payroll/slack/) | Slack app supports leave, reimbursements and payslips. |
| [14-093](https://razorpay.com/payroll/pricing/) | Prime costs ₹3,499 monthly billed annually and covers up to 20 employees. |
| [14-094](https://razorpay.com/docs/payroll) | Calculates salaries after leave and statutory deductions and deposits directly into employee accounts. |
| [14-095](https://razorpay.com/docs/payroll/faqs) | FAQ says automatic PT payment is unavailable for Karnataka-based employees. |
| [14-204](https://www.softwaresuggest.com/razorpayx-payroll/reviews) | User report · Wants a comment box for approving or declining reimbursements or contractor payments. |
| [14-205](https://www.softwaresuggest.com/razorpayx-payroll) | User report · Wants tighter vendor module integration. |

#### Darwinbox

| ID and source | Finding |
| --- | --- |
| [14-096](https://darwinbox.com/products/payroll) | Automates payroll journals, cost centre allocations and variance reports. |
| [14-097](https://darwinbox.com/en-us/products/payroll/payroll-for-india) | Lists finance approvals, variance tracking, chatbot payroll queries and payslip access. |
| [14-098](https://darwinbox.com/) | Advertises time, leave and shifts alongside multi-country payroll, tax and settlement. |
| [14-206](https://www.techjockey.com/reviews/darwinbox-hr) | User report · Complains of pop-ups, automatic logout and a complicated performance workflow. |
| [14-207](https://play.google.com/store/apps/details?id=com.darwinbox.darwinbox&hl=en_IN) | User report · Reports crashes followed by QR login prompts. |

#### HROne

| ID and source | Finding |
| --- | --- |
| [14-099](https://hrone.cloud/pricing/) | Basic lists ₹4,950 monthly for 50 users plus ₹99 per extra user with multi-entity, geo-tagging or fencing, selfie and offline attendance and payroll. |
| [14-100](https://hrone.cloud/hr-software/payroll/) | Lists payroll integration with Tally, SAP and Oracle ERP. |
| [14-101](https://hrone.cloud/hr-software/leave-management/) | Lists leave encashment and carry-forward. |
| [14-102](https://hrone.cloud/hr-software/attendance/) | Automatic payday calculation accompanies attendance tracking, overtime, comp-offs and weekly offs. |
| [14-208](https://www.softwaresuggest.com/hrone/reviews) | User report · Dislikes the mobile home screen and limited customisation. |
| [14-209](https://play.google.com/store/apps/details?id=com.hrone.android&hl=en_IN) | User report · Reports being marked absent after multiple attendance attempts. |
| [14-210](https://www.softwaresuggest.com/hrone) | User report · Objects to repeated mood prompts at login. |

#### Pocket HRMS

| ID and source | Finding |
| --- | --- |
| [14-103](https://www.pockethrms.com/pricing/) | Standard is ₹2,995 monthly billed annually for 50 employees plus ₹60 per additional employee with leave management and geotagging. |
| [14-104](https://www.pockethrms.com/attendance-management-system/) | Captures attendance via biometrics, mobile and geotagging. |
| [14-105](https://www.pockethrms.com/leave-management-system/) | Lists accrual rules, carry-forward and leave encashment settings. |
| [14-106](https://www.pockethrms.com/employee-self-service-portal/) | Staff can see payslips, PF, tax to date and company loan information independently. |
| [14-107](https://www.pockethrms.com/payroll-software/) | Advertises automated updates covering PF, ESI, TDS, PT and LWF. |
| [14-108](https://www.pockethrms.com/employee-fnf-settlement/) | Computes gratuity, leave encashment, bonus, TDS and deductions and generates an itemised FnF statement. |
| [14-109](https://www.pockethrms.com/integrations-overview/) | Mentions attendance regularisation and sharing payslips and notifications via WhatsApp. |
| [14-110](https://www.pockethrms.com/) | Mobile app covers attendance, leave, payslips and approvals. |
| [14-211](https://www.softwaresuggest.com/pocket-hrms/reviews) | User report · Finds the interface less smooth than competing tools. |
| [14-212](https://www.techjockey.com/reviews/pocket-hrms) | User report · Wants a dashboard navigation menu. |
| [14-213](https://play.google.com/store/apps/details?id=com.pocket.hrms&hl=en_IN) | User report · Finds the app very slow. |
| [14-214](https://www.softwaresuggest.com/pocket-hrms) | User report · Wants stronger reporting and analytics. |

#### Kredily

| ID and source | Finding |
| --- | --- |
| [14-111](https://kredily.com/pricing/) | Bharat Payroll OS starts at ₹1,250 monthly for a 25-employee minimum at ₹50 each with ICICI and NEFT payouts. |
| [14-112](https://kredily.com/payroll-software/) | Lists free unlimited employees, PF, ESI, PT and TDS computation, bank file and payslips. |
| [14-113](https://kredily.com/attendance-management-system/) | Paid plans offer selfie checks, fencing, face recognition, biometrics and automatic clock-in. |
| [14-114](https://kredily.com/leave-management/) | Teams can have different carry caps, encashment, sandwich and probation restrictions. |
| [14-115](https://kredily.com/) | Combines payroll, attendance and leave with an AI assistant. |
| [14-215](https://www.softwaresuggest.com/kredily/reviews) | User report · Needs payroll setup help and requests payslip template creation. |
| [14-216](https://www.techjockey.com/reviews/kredily) | User report · Reports waiting two or three days for query responses. |

#### factoHR

| ID and source | Finding |
| --- | --- |
| [14-116](https://factohr.com/attendance-management-system/) | Face checks, fencing and tags identify the punch origin. |
| [14-117](https://factohr.com/payroll-software/) | Handles backdated salary revisions and arrears. |
| [14-118](https://factohr.com/leave-management-system/) | Lists comp-off, sandwich leave and multiple location calendars. |
| [14-119](https://factohr.com/hr-software/) | Groups employee records, attendance, leave and payroll. |
| [14-120](https://factohr.com/plans/) | The ₹4,999 monthly tier covers up to 50 staff plus ₹99 per additional employee monthly billed quarterly and includes onboarding, attendance and leave. |
| [14-121](https://factohr.com/payroll-compliance/) | State PT calculation includes Form 5 generation. |
| [14-217](https://www.softwaresuggest.com/factohr/reviews) | User report · Likes the interface but wants simpler leave approvals. |
| [14-218](https://www.techjockey.com/reviews/factohr) | User report · Notes delayed updates and time needed for advanced functions. |
| [14-219](https://play.google.com/store/apps/details?id=com.hrplug.ess&hl=en_IN) | User report · Asks for updated shift timings. |
| [14-241](https://www.softwaresuggest.com/factohr) | Praise · Praises dependable core functions. |

#### sumHR

| ID and source | Finding |
| --- | --- |
| [14-122](https://sumhr.com/pricing-signup/) | Startup shows ₹49 per user per month billed annually under exclusive Jupiter Salary Accounts pricing. |
| [14-123](https://sumhr.com/attendance-management-system) | Biometric and GPS attendance sits alongside shift, leave, payroll and claims workflows. |
| [14-124](https://sumhr.com/payroll-software/) | Supports exports to Tally and Excel. |
| [14-220](https://www.softwaresuggest.com/sumhr/reviews) | User report · Reports incorrect payroll information and trouble downloading slips in the app. |
| [14-221](https://www.softwaresuggest.com/sumhr) | User report · Mentions slow page response and the attendance screen. |

#### Saral PayPack

| ID and source | Finding |
| --- | --- |
| [14-125](https://saralpaypack.com/desktop-pricing/) | Lists attendance, leave, reimbursement, payslips and settlement with prices of ₹53,700 single user and ₹81,600 multi user. |
| [14-126](https://saralpaypack.com/payroll-software/) | Creates payment reports and filing-ready returns across multiple ESI codes. |
| [14-127](https://saral.pro/payroll-software/) | Lists PF ECR, state PT and welfare fund calculations and Form 24Q generation with FVU validation. |
| [14-128](https://saral.pro/payroll-software-in-bangalore/) | Lists salary processing, PF, ESIC, PT, income tax, reimbursements and reports. |
| [14-222](https://www.softwaresuggest.com/saral-paypack/reviews) | User report · Calls out post-sale service and follow-up on updates. |
| [14-242](https://www.softwaresuggest.com/saral-paypack) | Praise · Finds finance functions easy to use. |

#### Spine HR

| ID and source | Finding |
| --- | --- |
| [14-129](https://spinetechnologies.com/payroll-and-compliance/) | Handles loans, advances, arrears and additional payouts. |
| [14-130](https://spinetechnologies.com/core-hris/) | Links salary processing with PF, ESI, PT and TDS. |
| [14-131](https://spinetechnologies.com/employee-self-service/) | Employees can update profiles and view payslips. |
| [14-132](https://spinetechnologies.com/hrsuite/) | Payroll, attendance, leave and performance share data. |
| [14-223](https://www.softwaresuggest.com/spine-hr/reviews) | User report · Satisfied overall but requests faster operation and better report customisation. |
| [14-224](https://www.softwaresuggest.com/spine-hr) | User report · Suggests improving loans and the interface. |

#### TallyPrime

| ID and source | Finding |
| --- | --- |
| [14-133](https://help.tallysolutions.com/payroll-features-of-tally-erp-tally/) | Employee setup covers tax regime, PF, ESI and EPS details. |
| [14-134](https://help.tallysolutions.com/tally-prime/provident-fund-reports/payroll-e-challan-returns-tally/) | Attendance voucher can supply monthly non-contribution days for ECR generation. |
| [14-135](https://help.tallysolutions.com/monthly-statement-esi-tally/) | Monthly ESI statement reports employee and employer contributions. |
| [14-136](https://help.tallysolutions.com/professional-tax-statement-tally/) | PT monthly statement breaks contributions out by employee. |
| [14-137](https://help.tallysolutions.com/income-tax-form-24q-tally/) | Print settings cover quarterly Form 24Q. |
| [14-138](https://help.tallysolutions.com/income-tax-form-16-tally/) | Form 16 annexure A or B depends on the configured deductor type. |
| [14-139](https://help.tallysolutions.com/income-tax-form-12-ba-tally/) | Form 12BA can be previewed or printed. |
| [14-140](https://help.tallysolutions.com/income-tax-declarations-tally/) | Tax regime can be set across employees. |
| [14-141](https://help.tallysolutions.com/payroll-create-employees-tally/) | Employee records include PAN, Aadhaar, UAN, PF and ESI numbers and PRAN. |
| [14-142](https://help.tallysolutions.com/tally-prime/payroll-reports/all-employees-report-payroll-tally/) | Exception reports flag missing PRAN and email. |
| [14-143](https://help.tallysolutions.com/tally-prime/payroll/payroll-faq/) | Leave encashment uses a paid leave attendance type, attendance voucher and pay head. |
| [14-144](https://help.tallysolutions.com/payroll-reports/) | Single and multiple slips and a payment advice report are available. |

#### Marg HrXpert

| ID and source | Finding |
| --- | --- |
| [14-145](https://margcompusoft.com/hrxpert/about-us.html) | Marg ERP identifies HrXpert as its own payroll product. |
| [14-146](https://margcompusoft.com/hrxpert/features.html) | Biometric integration names eSSL and Real-time. |
| [14-147](https://margcompusoft.com/hrxpert/products.html) | Supports offer, appointment and promotion letters. |
| [14-148](https://margcompusoft.com/hrxpert/index.html) | Lists biometrics, Excel import, manual attendance, rosters and overtime. |

#### BUSY

| ID and source | Finding |
| --- | --- |
| [14-149](https://busy.in/faqs/how-to-process-payroll-for-employees-in-busy-answerid-65784/) | Provides predefined salary components. |
| [14-150](https://busy.in/faqs/how-are-monthly-salaries-calculated-including-leaves-and-other-deductions-answerid-59688/) | FAQ describes missing built-in leave management and manual input of attendance-related salary data. |
| [14-151](https://busy.in/faqs/how-to-setup-payroll-and-process-salaries-in-busy-answerid-63047/) | Salary setup includes basic salary, HRA and conveyance. |
| [14-152](https://busy.in/busy-software-products/) | Emerald advertises ₹10,000 for 360 days with multiple branches, voucher or master approval and payroll. |
| [14-153](https://busy.in/faqs/features/enterprise/25/) | FAQ includes salary slips, deductions, allowances and attendance and leave records. |
| [14-154](https://busy.in/faqs/features/enterprise/9/) | Salary modes include monthly, daily and production. |
| [14-155](https://busy.in/faqs/features/enterprise/5/) | Enterprise edition includes payroll and employee management. |

#### Frappe HR

| ID and source | Finding |
| --- | --- |
| [14-156](https://docs.frappe.io/hr/india-payroll/professional-tax) | The Andhra Pradesh row pairs 15,000 with 0 and 20,000 with 150, then lists 200 above 20,000. |
| [14-157](https://docs.frappe.io/hr/india-payroll/employee-state-insurance) | Guide describes removing the existing ESI row when ESI wages exceed the ceiling. |
| [14-158](https://docs.frappe.io/hr/india-payroll/labour-welfare-fund) | The schedule lists Haryana monthly and Maharashtra half-yearly in June and December. |
| [14-159](https://docs.frappe.io/hr/india-payroll/employee-provident-fund) | UAN is mandatory for ECR export and failure lists affected staff. |
| [14-160](https://docs.frappe.io/hr/india-payroll/tax-regime-selector) | Regime selector supports comparing regimes and recording an employee choice. |
| [14-161](https://docs.frappe.io/hr/india-payroll/reports) | Monthly ESIC register shows gross wages, coverage status, employee 0.75% and employer 3.25%. |
| [14-162](https://docs.frappe.io/hr/india-payroll/multi-company-settings) | Statutory registration details can be stored per company. |
| [14-163](https://docs.frappe.io/hr/india-payroll/tds-filing) | Regenerating Form 24Q TXT clears the dependent FVU and Form 27A. |
| [14-164](https://docs.frappe.io/hr/india-payroll/syncing-tds-challans) | Pre-filing TRACES checks can find absent or mismatched challans. |
| [14-165](https://docs.frappe.io/hr/salary-component) | Formula references use abbreviations and components distinguish earnings, deductions and employer contributions. |
| [14-166](https://docs.frappe.io/hr/payroll-entry) | Draft bank entry debits payroll payable and credits the payment account for total net pay. |
| [14-167](https://docs.frappe.io/hr/payroll-correction) | Submission creates additional salary for payment on a later slip. |
| [14-168](https://docs.frappe.io/hr/working-days-calculation-in-the-salary-slip) | Payment-dependent components use amount multiplied by payment days divided by working days. |
| [14-169](https://docs.frappe.io/hr/leave-management/help-articles/how-do-i-set-up-carry-forward-and-expiry-of-unused-leave) | Carry-forward can be capped and set to expire after a specified day count. |
| [14-170](https://docs.frappe.io/hr/payroll-settings) | A setting includes holidays in working days. |
| [14-171](https://docs.frappe.io/hr/auto-attendance) | Groups check-ins by shift, computes hours and creates submitted attendance. |
| [14-172](https://docs.frappe.io/hr/hr/leave-management/holiday-list-assignment) | Individual holiday lists can differ from the company list. |
| [14-173](https://docs.frappe.io/hr/leave-encashment) | Encashment can go through the next salary or separate payment. |
| [14-174](https://docs.frappe.io/hr/salary-structure-assignment) | Salary costs split by percentage with fallback to employee and then department. |
| [14-175](https://docs.frappe.io/hr/additional-salary) | Example records a one-off performance bonus as additional salary. |
| [14-176](https://docs.frappe.io/hr/india-payroll/introduction) | State rules read employment_state on Salary Structure Assignment. |
| [14-177](https://docs.frappe.io/hr/integrating-frappe-hr-with-biometric-attendance-devices) | Describes API sync of biometric device logs from multiple locations. |
| [14-178](https://docs.frappe.io/hr/compensatory-leave-request) | Submission turns holiday work into compensatory leave. |
| [14-179](https://docs.frappe.io/hr/overtime) | Submitting a period’s overtime slip creates additional salary. |
| [14-180](https://docs.frappe.io/hr/arrears) | Arrears processing compares submitted slips against the new assignment and creates additional salary per component. |
| [14-181](https://docs.frappe.io/hr/reports/salary-payments-via-ecs) | IFSC and MICR display only if the default company country is India. |
| [14-182](https://docs.frappe.io/hr/attendance-request) | The operation leaves hours empty without check-in logs. Auto Attendance preserves submitted records. |
| [14-183](https://docs.frappe.io/hr/leave-management/help-articles/leave-calculation-in-salary-slip) | Worked example uses 26 working days less 2 unpaid days and 0.5 unpaid half-day for 23.5 payment days. |
| [14-225](https://github.com/frappe/hrms/issues/4615) | User report · Reports direct access to submission on individual slips created as bulk drafts. |
| [14-226](https://github.com/frappe/hrms/issues/5138) | User report · Reports slip submission failure during accrual journal creation with employee-wise accounting. |
| [14-227](https://github.com/frappe/hrms/issues/3491) | User report · Reports an already-existing slip error on payroll entry. |
| [14-228](https://github.com/frappe/hrms/issues/3698) | User report · Reports a structure assignment error during slip generation. |
| [14-229](https://github.com/frappe/hrms/issues/5137) | User report · Reports an already-adjusted journal on advance recovery. |
| [14-230](https://github.com/frappe/hrms/issues/5057) | User report · Reports failures when formulas reference slip fields outside a short list. |
| [14-231](https://github.com/frappe/hrms/issues/3548) | User report · Reports an already-adjusted journal on slip submission. |
| [14-232](https://github.com/frappe/hrms/issues/4531) | User report · Half-day remainder reportedly becomes absent when check-ins are missing after shift sync. |
| [14-233](https://github.com/frappe/hrms/issues/3839) | User report · Reports skipped processing in HRMS v16 when entry and exit map to different shifts. |
| [14-234](https://github.com/frappe/hrms/issues/3859) | User report · Reports erroneous classification of the next day’s first log as checkout. |
| [14-235](https://github.com/frappe/hrms/issues/3298) | User report · Reports incorrect punch assignment across midnight. |
| [14-236](https://github.com/frappe/hrms/issues/2479) | User report · Reports a mark-attendance error in shift type with hrms 15.35.3, erpnext 15.44.0 and frappe 15.48.1. |
| [14-237](https://github.com/frappe/hrms/issues/1758) | User report · Unsaved web app punches reportedly prevent auto attendance. |
| [14-238](https://github.com/frappe/hrms/issues/4367) | User report · Disputes conditions used to expire shift assignments. |
| [14-239](https://github.com/frappe/hrms/issues/4413) | User report · Wants attendance and request forms to use assigned shifts. |
| [14-240](https://github.com/frappe/hrms/issues/4903) | User report · Reports failure when a structure depends on gross_year_to_date. |

#### Odoo India

| ID and source | Finding |
| --- | --- |
| [14-184](https://www.odoo.com/documentation/19.0/applications/hr/payroll/payroll_localizations/india.html) | Odoo India 19.0 · EPF report exports XLSX by year and month. |
| [14-185](https://www.odoo.com/documentation/20.0/applications/hr/payroll/payroll_localizations/india.html) | Odoo India 20.0 · India time-off application enables sandwich leave and optional holidays. |
| [14-186](https://www.odoo.com/documentation/saas-20.1/applications/hr/payroll/payroll_localizations/india.html) | Odoo India saas-20.1 · Reports list includes salary register, EPF, ESI, TDS challan, Form 138 and welfare fund. |
| [14-187](https://www.odoo.com/documentation/saas-19.3/applications/hr/payroll/payroll_localizations/india.html) | Odoo India saas-19.3 · ESI report allows year, month and report type selection. |


## Audit corrections

An independent audit re-opened the sources for 55 of the 245 claims (a spread sample; every quote had already been found on its page by script). 49 were confirmed, 1 of them from another source. The 6 below were not, and where this note and the correction differ, the correction stands. The claims ledger carries the same corrections.

| Claim | Verdict | Correction or note |
|---|---|---|
| 14-025 | outdated | For existing employees, EPFO specifies separate September 2026 calculations using the ₹15,000 ceiling through 16 September and ₹25,000 from 17 September, reported in one ECR. |
| 14-037 | claim overstated | Zoho Payroll records both PF shares. Only the employee share is a wage deduction. The employer share is an employer cost. |
| 14-069 | claim overstated | Zoho Payroll reports a difference of 1 or −1 between monthly CTC and the sum of its components. |
| 14-081 | outdated | Razorpay lists one-time January proof verification. For tax year 2026–27, the quarterly salary TDS statement is Form 138 and the annual certificate is Form 130. Forms 24Q and 16 apply to the earlier period. |
| 14-201 | claim overstated | One Zoho People reviewer reported occasional location sync problems and delays retrieving attendance entries. |
| 14-213 | quote missing | The listing opened without the cited 12 November review. Other locale views and phrase searches did not surface it. The supplied words express dissatisfaction with speed. |
