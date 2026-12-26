---
title: "India payroll rules, APIs, setup and hooks"
description: "What the frappe/hrms code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 6
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/hrms` at commit `e1cfb4c16c63` (3,571 lines of logic in 34 files). **219 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **done**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter follows HRMS from installation to day-to-day use. The most sensitive calculations are the Indian house rent allowance (HRA) exemption, the tax cap before extra charges, and the balances shown to employees. The same employee can see different figures in two views because their date ranges, permission filters and currency bases differ. [H-REST-035](/kb/rules/h-rest-1/#h-rest-035), [H-REST-050](/kb/rules/h-rest-1/#h-rest-050) and [H-REST-114](/kb/rules/h-rest-1/#h-rest-114) give three examples for holidays alone.

The package defines no document types of its own. It adds fields to existing records, supplies regional calculations, exposes self-service operations and connects browser actions and framework events to other controllers. The rules describe this source revision as reviewed on 26 December 2026. They describe software behaviour without asserting current tax law.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
| --- | --- | --- | --- | --- |
| Company | Payroll context | Country, currency, payable accounts, basic and HRA components | Salary Component, Account | A country change, or creation of default accounts, triggers fixtures ([H-REST-005](/kb/rules/h-rest-1/#h-rest-005)). Data patches also add the Indian fields to existing India sites ([H-REST-209](/kb/rules/h-rest-2/#h-rest-209)). |
| Employee | Identity used for work and payroll | User, company, department, manager, bank details, PAN | User, Department, Department Approver | Session lookup requires Active. Tax validation specifically rejects Inactive ([H-REST-027](/kb/rules/h-rest-1/#h-rest-027), [H-REST-193](/kb/rules/h-rest-2/#h-rest-193)). |
| Payroll Period, Salary Structure Assignment | Effective pay coverage | Period endpoints, effective start, structure | Employee, Salary Structure | Only submitted assignments contribute ([H-REST-013](/kb/rules/h-rest-1/#h-rest-013)). |
| Salary Structure, Salary Detail, Salary Slip | Payroll definitions and their calculated earnings and deductions | Frequency, component, amount, gross and net | Salary Component, Employee | A preview supplies earnings. Reports use submitted slips ([H-REST-015](/kb/rules/h-rest-1/#h-rest-015), [H-REST-200](/kb/rules/h-rest-2/#h-rest-200)–202). |
| Employee Tax Exemption Declaration | Proposed annual relief | Monthly rent, metro flag, category rows, annual exemption | Employee, Payroll Period | Another draft or submission blocks the same employee and period ([H-REST-194](/kb/rules/h-rest-2/#h-rest-194)). |
| Employee Tax Exemption Proof Submission | Actual expenditure and eligible relief | Paid rent, endpoints, proof rows, actual and eligible totals | Employee, Payroll Period | Submitted proofs enter the endpoint check. Drafts also enter the uniqueness check ([H-REST-021](/kb/rules/h-rest-1/#h-rest-021), [H-REST-194](/kb/rules/h-rest-2/#h-rest-194)). |
| Income Tax Slab | Basis of annual tax | Thresholds, ordered bands, conditions and charges | Payroll earnings | Eligibility depends on annual income ([H-REST-023](/kb/rules/h-rest-1/#h-rest-023), [H-REST-205](/kb/rules/h-rest-2/#h-rest-205)–206). |
| Shift Request, Attendance Request, Leave Application, Expense Claim | Requests and decisions | Employee, dates, decision, approver | Workflow, PWA Notification | Draft, submitted and cancelled are distinct from the business decision ([H-REST-039](/kb/rules/h-rest-1/#h-rest-039)–044). |
| Leave Ledger Entry, Leave Allocation, Leave Adjustment | Entitlement and consumption | Signed days, carry, expiry, effective dates | Employee, Leave Type | Balances use submitted entries ([H-REST-052](/kb/rules/h-rest-1/#h-rest-052)–055). |
| Employee Advance, Payment Entry, Journal Entry | Advances and settlement references | Party, currency, paid, claimed, returned and outstanding | Employee, Payment Ledger Entry | Submission and cancellation invoke accounting handlers ([H-REST-059](/kb/rules/h-rest-1/#h-rest-059), [H-REST-185](/kb/rules/h-rest-2/#h-rest-185)). |
| Job Opening, Job Applicant | Public vacancies and applications | Company, title, location, publication and posting date | Applicants reference the opening | Only published Open vacancies qualify ([H-REST-121](/kb/rules/h-rest-2/#h-rest-121)). |
| PWA Notification | In-app notice to one user | Recipient, message, read flag, referenced document | User, request documents | Created on assignment and decision, marked read singly or in bulk ([H-REST-032](/kb/rules/h-rest-1/#h-rest-032), [H-REST-033](/kb/rules/h-rest-1/#h-rest-033), [H-REST-108](/kb/rules/h-rest-1/#h-rest-108), [H-REST-109](/kb/rules/h-rest-1/#h-rest-109), [H-REST-210](/kb/rules/h-rest-2/#h-rest-210)). |
| User Type, Custom DocPerm, User | Self-service rights and the accounts holding them | Role, document permission rows, blocked modules | Saving a type rewrites role permissions and its users | [H-REST-095](/kb/rules/h-rest-1/#h-rest-095), [H-REST-096](/kb/rules/h-rest-1/#h-rest-096), [H-REST-215](/kb/rules/h-rest-2/#h-rest-215), [H-REST-216](/kb/rules/h-rest-2/#h-rest-216). |
| Custom Field, Property Setter | Fields and layout changes added to existing documents | Target document type, field name, properties | Employee, Company and others | Applied on install, removed on uninstall ([H-REST-075](/kb/rules/h-rest-1/#h-rest-075), [H-REST-102](/kb/rules/h-rest-1/#h-rest-102), [H-REST-103](/kb/rules/h-rest-1/#h-rest-103), [H-REST-214](/kb/rules/h-rest-2/#h-rest-214)). |
| File | Private attachments | Target type and name, file name, privacy | Any readable document | Separate upload, list and delete checks ([H-REST-066](/kb/rules/h-rest-1/#h-rest-066) to [H-REST-069](/kb/rules/h-rest-1/#h-rest-069), [H-REST-211](/kb/rules/h-rest-2/#h-rest-211)). |
| Social Login Key, System Settings | Mobile sign-in options | Provider client data, stored secret, password-login switch | Mobile login page | [H-REST-071](/kb/rules/h-rest-1/#h-rest-071), [H-REST-072](/kb/rules/h-rest-1/#h-rest-072), [H-REST-213](/kb/rules/h-rest-2/#h-rest-213). |
| Gratuity Rule | Seeded gratuity schedules | Slabs, year bounds, earnings fraction | Company country | Seeded without an earnings component ([H-REST-010](/kb/rules/h-rest-1/#h-rest-010), [H-REST-011](/kb/rules/h-rest-1/#h-rest-011)). |

## Lifecycle and states

The framework stores draft, submitted and cancelled as document statuses 0, 1 and 2. A leave or shift decision can already be Approved or Rejected while the document is a draft. Expense Claim separates approval from payment status. Personal lists exclude cancellations. Approval queues require someone else's draft relative to the employee parameter. With an active workflow, the approver's roles select transition source states without evaluating each transition condition. Without one, shifts allow Draft, Approved and Rejected, leave allows Open, Approved and Rejected, and expenses require Draft. Attendance requests have no extra fallback restriction ([H-REST-037](/kb/rules/h-rest-1/#h-rest-037)–044).

After a request is inserted, notify the assigned approver unless absent or identical to the employee user. On a change to an approval or rejection, notify the employee unless the decision maker is that user. Reading all notifications by POST changes only the session recipient's unread flags and preserves modification times. Clients receive resource invalidations after commit. The bulk mark-read call updates rows directly, so no update handler or refresh event runs, and the mobile page reloads its own list. A record first saved already Approved or Rejected also counts as a decision and notifies the employee ([H-REST-001](/kb/rules/h-rest-1/#h-rest-001), [H-REST-032](/kb/rules/h-rest-1/#h-rest-032)–034, [H-REST-108](/kb/rules/h-rest-1/#h-rest-108)–109, [H-REST-210](/kb/rules/h-rest-2/#h-rest-210)).

Employee validation, updates, insertion and deletion invoke different handlers. Approver changes precede publication on update. Transfer handling runs on trash and publication runs after deletion. Holiday list changes invalidate cache on update and trash. [H-REST-184](/kb/rules/h-rest-2/#h-rest-184)–186 detail these events, account handlers and telemetry. Browser metadata omits the amendment link, while the self-service permission matrix expressly grants submit, cancel and amend for Timesheet and Training Feedback ([H-REST-063](/kb/rules/h-rest-1/#h-rest-063), [H-REST-096](/kb/rules/h-rest-1/#h-rest-096)).

## Main flows

### Install, configure and remove HR

1. Create custom fields (an existing field with the same name has the listed properties overwritten) and reorganize Employee tabs, leaving a site-defined field order alone. Add loan fields if lending is installed. Seed expense, service, leave and hiring records plus appointment and email templates. Individual fixture insert failures roll back to the record savepoint, log the problem and allow the next insert ([H-REST-073](/kb/rules/h-rest-1/#h-rest-073)–088, [H-REST-214](/kb/rules/h-rest-2/#h-rest-214)).
2. Save initial HR preferences, build user types and reapply HR and payroll metadata defaults. In a successful save this later pass turns the interview reminders back off and clears the template links. Saving each non-standard user type rewrites its role permissions and resets the roles and blocked modules of its users. Configure reposting, the HR role profile, ordered patches, permissions and cost-to-company access. Regional patches operate once per distinct country ([H-REST-089](/kb/rules/h-rest-1/#h-rest-089)–096, [H-REST-215](/kb/rules/h-rest-2/#h-rest-215), [H-REST-216](/kb/rules/h-rest-2/#h-rest-216)). Later migration patches add the Indian fields to sites that already have an India company ([H-REST-209](/kb/rules/h-rest-2/#h-rest-209)).
3. On HR-only sites offer the setup questionnaire. A size change resets all module selections. Payroll and leave with attendance stay selected, recruitment starts at the second size band and performance at the third. Send only the selected persona properties. Preserve an existing default app. Hosted sites with the specified domain receive additional workspace and role restrictions on completion. The subscription-update route calls the same routine without its required argument and therefore fails ([H-REST-074](/kb/rules/h-rest-1/#h-rest-074), [H-REST-105](/kb/rules/h-rest-1/#h-rest-105)–106, [H-REST-113](/kb/rules/h-rest-1/#h-rest-113), [H-REST-160](/kb/rules/h-rest-2/#h-rest-160)–161, [H-REST-197](/kb/rules/h-rest-2/#h-rest-197)).
4. Later lending installation adds missing loan permissions. Removal drops those rows and fields. After migration, refresh nonstandard user types only when requested. Full HR removal clears field metadata, selected Employee property setters and regional customizations. Custom permissions, the self-service user type, roles, seeded records, templates and settings values stay behind. Report and propagate cleanup failures outside the explicitly ignored cases ([H-REST-097](/kb/rules/h-rest-1/#h-rest-097)–104).

### Serve the employee and approver

1. Resolve the session user and the Active employee separately. A request for a manager's name must identify that employee's own reporting manager. Distinguish endpoints accepting another employee from ones that always use the session employee ([H-REST-026](/kb/rules/h-rest-1/#h-rest-026)–031). Where another module needs a contact address for an employee, take the first filled of the preferred email, user identifier and company email, else the personal email; an unknown employee causes an error ([H-REST-112](/kb/rules/h-rest-1/#h-rest-112)).
2. For an approval list, apply the workflow rules above and then document permissions. For approver choices, collect enabled departments enclosing the employee's department, including itself. Prefer the employee's choice, then the direct department's first indexed row. Add a missing choice at the front for shifts and at the end for leave or expenses ([H-REST-039](/kb/rules/h-rest-1/#h-rest-039)–048, [H-REST-196](/kb/rules/h-rest-2/#h-rest-196)).
3. For a calendar, check the inclusive date span before resolving the employee. Follow holiday assignments over the range and let submitted attendance win on a shared date. Fetch active submitted shifts independently of today's date ([H-REST-035](/kb/rules/h-rest-1/#h-rest-035)–036, [H-REST-049](/kb/rules/h-rest-1/#h-rest-049)).
4. Obtain form metadata, permitted write fields and state colors separately. Check the target before listing or attaching files. Upload privately after decoding and checking the filename's inferred type. A linked file requires target write permission for removal when both target keys exist, and every removal also needs delete permission on the File record. An unknown file identifier ends in an error. PDF generation checks print access and returns an encoded data URL ([H-REST-063](/kb/rules/h-rest-1/#h-rest-063)–070, [H-REST-211](/kb/rules/h-rest-2/#h-rest-211)).

### Open the mobile and roster apps

1. The login page asks for the password-login switch and hides the password form until the answer is falsey. It also lists social providers. One enabled provider without a stored secret stops the whole list, even if the site configuration holds its credentials ([H-REST-071](/kb/rules/h-rest-1/#h-rest-071), [H-REST-072](/kb/rules/h-rest-1/#h-rest-072), [H-REST-213](/kb/rules/h-rest-2/#h-rest-213)).
2. The mobile page handler creates the session token if needed, commits, and returns token, boot data and site name, which the website renderer merges into its page context. A development build instead requests the boot data itself, which only developer mode allows ([H-REST-115](/kb/rules/h-rest-1/#h-rest-115)–117, [H-REST-218](/kb/rules/h-rest-2/#h-rest-218), [H-REST-219](/kb/rules/h-rest-2/#h-rest-219)).
3. The roster page returns only the token. Unlike the mobile page it is not marked uncacheable, so a direct request for it may cache token-bearing HTML across users ([H-REST-118](/kb/rules/h-rest-1/#h-rest-118), [H-REST-220](/kb/rules/h-rest-2/#h-rest-220)).

### Work in the browser

1. Employee quick entry combines mandatory fields with selected optional groups and defaults joining to today. On a saved active profile, check assignment creation rights and master availability. A holiday start outside the list range produces a warning. Leave policy dates depend on the chosen basis ([H-REST-131](/kb/rules/h-rest-2/#h-rest-131)–136, [H-REST-162](/kb/rules/h-rest-2/#h-rest-162)–163).
2. Filter account and payment references as the party changes. On reference selection fetch totals in the relevant account currency, write the returned fields, then allocate the lesser of outstanding and unallocated without a zero floor ([H-REST-126](/kb/rules/h-rest-2/#h-rest-126)–130, [H-REST-137](/kb/rules/h-rest-2/#h-rest-137)–144, [H-REST-203](/kb/rules/h-rest-2/#h-rest-203)–204).
3. Offer a timesheet-based slip only for a submitted timesheet with an employee, no linked slip and creation permission. Resolve an active submitted pay structure and check timesheet configuration before returning the new slip. The server checks only read access to the timesheet. Submission state, the absence of a linked slip and the right to create slips are browser checks ([H-REST-145](/kb/rules/h-rest-2/#h-rest-145)).
4. For bulk actions check mandatory values before row selection. Rebuild employee choices on filter changes. Distinguish full, partial and failed results. The browser also manages geolocation, shift tools, leave links, payroll suggestions, print previews and navigation telemetry ([H-REST-164](/kb/rules/h-rest-2/#h-rest-164)–178).

## Calculations

### Rent and income tax

1. Check employee status and duplicate subcategories first. For declarations check document uniqueness before totals. For proofs compute actual and eligible amounts, including rent, before the document uniqueness check. Apply each nonzero row ceiling before applying the category ceiling to the running subtotal. Later negative amounts may reduce an already capped subtotal ([H-REST-193](/kb/rules/h-rest-2/#h-rest-193)–195).
2. If proof rent is truthy, validate the dates. Divide inclusive days by 30 and round to the nearest half month by doubling, rounding to an even integer on ties and halving. Divide rent paid by this factor and write monthly rent before computing annual relief ([H-REST-019](/kb/rules/h-rest-1/#h-rest-019)–022).
3. Order submitted assignments by effective start within the period. Add the latest preceding assignment when needed and move its start to the period boundary. End each interval the day before the next start or at period end. Skip both basic and HRA for structures without the HRA earning. Preview pay at each retained start and scan until both amounts are truthy. The preview is for one full pay period, so holidays, attendance, unpaid leave and joining dates do not reduce it ([H-REST-012](/kb/rules/h-rest-1/#h-rest-012)–015).
4. Multiply each preview amount by inclusive days for daily pay, whole groups of seven or fourteen days for weekly or fortnightly pay, inclusive calendar months for monthly pay or half those months for bimonthly pay. Sum basic and HRA separately. Partial calendar months count fully, so adjacent intervals can both count the same month. An empty or unknown frequency stops the calculation, and a reversed interval can subtract ([H-REST-016](/kb/rules/h-rest-1/#h-rest-016)).
5. With nonzero HRA and rent, take the least of actual HRA, twelve monthly rents minus one tenth of basic, and half of basic in a metro or two fifths elsewhere. Keep only positive relief. Divide by twelve for monthly relief. A declaration adds annual relief, while proof adds monthly relief times the rental factor. Round each stored result to its own field precision. Do not reuse a rounded display value for proration ([H-REST-017](/kb/rules/h-rest-1/#h-rest-017)–018, [H-REST-022](/kb/rules/h-rest-1/#h-rest-022)–025).
6. For annual taxable income at or below the lower relief threshold return zero tax and charges. Otherwise calculate eligible slabs in lower-bound order, accounting for bands that start one unit above the prior upper bound. Strictly between the lower and enabled upper limits, cap base tax at income above the lower threshold. Apply surcharge and then percentage charges to successive running totals ([H-REST-023](/kb/rules/h-rest-1/#h-rest-023), [H-REST-205](/kb/rules/h-rest-2/#h-rest-205)–206).

In the declaration and proof examples cited in [H-REST-024](/kb/rules/h-rest-1/#h-rest-024), monthly rent of INR 50,000 yields monthly relief of INR 3,000. The proof starts with INR 600,000 paid rent plus INR 150,000 of other spending. The actual total is INR 750,000. The eligible total is INR 136,000, comprising INR 100,000 of capped ordinary relief and INR 36,000 of rent relief.

### Payment references

Selecting a reference fetches its total, outstanding amount and exchange rate. Employee references and standard references are resolved separately. The row then receives the smaller of the outstanding and unallocated amounts, with no zero floor or rounding. A submitted multi-currency journal uses the booked rate from its account rows, taken as 1 when the denominator is zero, and ignores delinked ledger rows. A missing rate is looked up and can come back as zero ([H-REST-143](/kb/rules/h-rest-2/#h-rest-143), [H-REST-144](/kb/rules/h-rest-2/#h-rest-144), [H-REST-203](/kb/rules/h-rest-2/#h-rest-203), [H-REST-204](/kb/rules/h-rest-2/#h-rest-204)).

### Dates, lists and pages

| Calculation | Behaviour | Rules |
| --- | --- | --- |
| Date ranges | Both ends included. A reversed range gives no dates. | [H-REST-111](/kb/rules/h-rest-1/#h-rest-111) |
| Retirement date | Birth date plus the configured years, 60 if unset. | [H-REST-132](/kb/rules/h-rest-2/#h-rest-132) |
| Leave policy dates | From joining date plus 12 months, or from the chosen leave period. | [H-REST-136](/kb/rules/h-rest-2/#h-rest-136) |
| API list limits | A negative or non-integer effective limit is refused and zero means unlimited. | [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) |
| Jobs pages | Page length 20, pages rounded up, offset not clamped, a non-integer page fails. | [H-REST-120](/kb/rules/h-rest-1/#h-rest-120), [H-REST-122](/kb/rules/h-rest-2/#h-rest-122), [H-REST-208](/kb/rules/h-rest-2/#h-rest-208) |

### Leave, advances and ratings

The leave map starts with current allocations and adjustments and includes future leave in the allocation period. Apply signed use and manual expiry. Allocate use through carry expiry to carried days first and transfer excess to the new allocation. Drop unused carry only after expiry. Clip partially overlapping leave applications and recompute days including half-day and holiday rules. Partial encashments contribute nothing. Recomputing a clipped application looks up holiday lists again and can fail when none is assigned. Round the allocated and remaining amounts separately ([H-REST-051](/kb/rules/h-rest-1/#h-rest-051)–055).

The self-service advance balance subtracts claimed and returned amounts from paid, retaining zero and negative results in the original currency. The overview instead aggregates positive unsettled amounts in company currency and separately computes amounts still due to be paid ([H-REST-059](/kb/rules/h-rest-1/#h-rest-059), [H-REST-155](/kb/rules/h-rest-2/#h-rest-155)). Feedback percentages use all submitted reviews for the employee and appraisal as denominator, with score bands from each whole score through that score plus 0.99 ([H-REST-157](/kb/rules/h-rest-2/#h-rest-157)–158).

## Ledger postings

No routine in this package creates a debit or credit entry directly. The following boundaries distinguish the balances it reads from events it dispatches to accounting controllers.

| Ledger or process | Amount and account basis | Submission, cancellation and reversal | Rules |
| --- | --- | --- | --- |
| Leave | Signed days per employee and leave type | Balances read submitted entries only. The scheduled expiry handler belongs to the leave controller. | [H-REST-052](/kb/rules/h-rest-1/#h-rest-052)–055, [H-REST-190](/kb/rules/h-rest-2/#h-rest-190) |
| Payment | Journal totals use linked, not delinked, payment ledger amounts in party account currency. The booked rate divides net company debits by net account-currency debits. | Reference selection changes the payment row. A cancelled journal has no submitted balance calculation. | [H-REST-143](/kb/rules/h-rest-2/#h-rest-143)–144, [H-REST-203](/kb/rules/h-rest-2/#h-rest-203)–204 |
| Expense settlement | Claim payment and payroll references connect to accounting events. | Payment and journal submission, cancellation and post-submit changes invoke claim handling. Journal cancellation next unlinks the slip, then refreshes final settlement and withholding. Unreconciliation submission also triggers claim handling. | [H-REST-137](/kb/rules/h-rest-2/#h-rest-137), [H-REST-182](/kb/rules/h-rest-2/#h-rest-182), [H-REST-185](/kb/rules/h-rest-2/#h-rest-185) |
| Payroll tax | Relief adjusts eligible document amounts and tax calculations. | No independent journal or reversal is generated by the relief calculation. | [H-REST-023](/kb/rules/h-rest-1/#h-rest-023)–025 |

## Validations by document

| Document or request | When processing stops | Rules |
| --- | --- | --- |
| Employee Tax Exemption Declaration and Employee Tax Exemption Proof Submission | Reject an Inactive employee, a repeated subcategory or another noncancelled record of the same type, employee and period. A rent calculation requires both company components. Submission additionally requires a submitted assignment. | [H-REST-012](/kb/rules/h-rest-1/#h-rest-012)–013, [H-REST-193](/kb/rules/h-rest-2/#h-rest-193)–194 |
| Employee Tax Exemption Proof Submission | A truthy payment requires both dates and at least fifteen inclusive days. Reject a submitted proof for the employee and period with either stored endpoint inside the proposed dates. A surrounding interval can escape this check but another record still fails the later uniqueness check. | [H-REST-019](/kb/rules/h-rest-1/#h-rest-019)–022, [H-REST-194](/kb/rules/h-rest-2/#h-rest-194) |
| Income Tax Slab | Reject failing conditions with separate diagnostics for unresolved names, invalid syntax and other errors. | [H-REST-205](/kb/rules/h-rest-2/#h-rest-205) |
| Appraisal, Appraisal Template, Employee Performance Feedback | Check each populated weight table independently. Round the sum to two decimals and require exactly 100. On failure identify the table and unrounded sum. | [H-REST-107](/kb/rules/h-rest-1/#h-rest-107) |
| Loan | Salary deduction for an employee requires applicant, company, Employee read access and a latest submitted assignment in company currency. Even a future assignment may be latest. Salary deduction also requires a term loan. | [H-REST-198](/kb/rules/h-rest-2/#h-rest-198)–199 |
| Attendance calendar | Reject more than 366 inclusive days. A reversed interval produces no events. | [H-REST-035](/kb/rules/h-rest-1/#h-rest-035) |
| File | The upload requires target write permission and an allowed type inferred from the name. Apply orientation and re-encode only qualifying JPEG files within the pixel ceiling. Listing needs target read access. Deletion needs File delete permission and, for linked files, target write access. | [H-REST-066](/kb/rules/h-rest-1/#h-rest-066)–069, [H-REST-211](/kb/rules/h-rest-2/#h-rest-211) |
| Employee lookups and lists | A manager name is returned only for one's own manager. A session without an active employee is refused. Holiday, approver and leave type lookups need the matching Employee or leave access. | [H-REST-029](/kb/rules/h-rest-1/#h-rest-029), [H-REST-030](/kb/rules/h-rest-1/#h-rest-030), [H-REST-046](/kb/rules/h-rest-1/#h-rest-046)–051 |
| Workflow, expense type, company accounts, overview | Refuse a caller without the respective read permission. | [H-REST-037](/kb/rules/h-rest-1/#h-rest-037), [H-REST-057](/kb/rules/h-rest-1/#h-rest-057), [H-REST-062](/kb/rules/h-rest-1/#h-rest-062), [H-REST-147](/kb/rules/h-rest-2/#h-rest-147) |
| Payment reference | Refuse an unreadable reference. A rate that must come from the external provider is refused to non-system users. | [H-REST-143](/kb/rules/h-rest-2/#h-rest-143), [H-REST-144](/kb/rules/h-rest-2/#h-rest-144), [H-REST-203](/kb/rules/h-rest-2/#h-rest-203), [H-REST-204](/kb/rules/h-rest-2/#h-rest-204) |
| Journal reference search | Invoices and orders need the account or party fields. A non-text account or party is an invalid filter. | [H-REST-139](/kb/rules/h-rest-2/#h-rest-139), [H-REST-140](/kb/rules/h-rest-2/#h-rest-140) |
| Timesheet salary slip | Refuse without read access, active structure, configuration or timesheet salary component. | [H-REST-145](/kb/rules/h-rest-2/#h-rest-145) |
| Delivery Trip expense claim | The server checks trip read and, unless strict user permissions apply, claim create access. | [H-REST-129](/kb/rules/h-rest-2/#h-rest-129) |
| Social login list and development boot | Refuse a provider with a missing or undecryptable stored secret. Refuse boot data outside developer mode. | [H-REST-071](/kb/rules/h-rest-1/#h-rest-071), [H-REST-116](/kb/rules/h-rest-1/#h-rest-116) |
| Browser forms | Bulk tools need mandatory values and selected rows. Quick entry returns nothing if a selected section is invalid. | [H-REST-163](/kb/rules/h-rest-2/#h-rest-163), [H-REST-167](/kb/rules/h-rest-2/#h-rest-167) |

## Configuration switches

| Setting | Effect | Rule IDs |
| --- | --- | --- |
| Company country, request flags and System Settings country | A selected company supplies its country even when blank. Without one, try the country flag then the system setting. The last matching regional override wins. | [H-REST-002](/kb/rules/h-rest-1/#h-rest-002)–004 |
| Company basic and HRA components | Both identify preview earnings. The browser offers earning components for HRA. | [H-REST-007](/kb/rules/h-rest-1/#h-rest-007), [H-REST-012](/kb/rules/h-rest-1/#h-rest-012), [H-REST-128](/kb/rules/h-rest-2/#h-rest-128) |
| Income Tax Slab relief and marginal limits | The lower threshold controls full relief. A truthy upper threshold enables the open interval cap. | [H-REST-008](/kb/rules/h-rest-1/#h-rest-008), [H-REST-023](/kb/rules/h-rest-1/#h-rest-023) |
| System Settings rounding method and float precision | Server rounding defaults to legacy banker rounding. Modern banker and commercial rounding use different tie and floating-point handling. Leave precision falls back to two for a falsey integer. | [H-REST-025](/kb/rules/h-rest-1/#h-rest-025), [H-REST-055](/kb/rules/h-rest-1/#h-rest-055), [H-REST-149](/kb/rules/h-rest-2/#h-rest-149) |
| HR Settings mobile and expense preferences | Mobile check-in defaults on. Geolocation, prevention of self-approval and multiple expense currencies default off. | [H-REST-031](/kb/rules/h-rest-1/#h-rest-031) |
| HR Settings employee naming and retirement | Naming Series is the default. Other choices hide the series. The retirement calculation falls back to age 60. | [H-REST-031](/kb/rules/h-rest-1/#h-rest-031), [H-REST-131](/kb/rules/h-rest-2/#h-rest-131)–132 |
| HR Settings approver requirements | Both leave and expense requirements default off. The API returns the applicable flag with the choice. | [H-REST-047](/kb/rules/h-rest-1/#h-rest-047)–048 |
| HR Settings interview reminders | Setup enables both flags. Reapplying metadata can disable both and clear template links. The interval defaults to fifteen minutes. | [H-REST-089](/kb/rules/h-rest-1/#h-rest-089)–090 |
| Workflow status override | Suppress the extra workflow field when enabled. Workflow approval filtering remains separate. | [H-REST-038](/kb/rules/h-rest-1/#h-rest-038)–040 |
| Leave Type holiday inclusion | When disabled, exclude holidays when recomputing a clipped application. | [H-REST-054](/kb/rules/h-rest-1/#h-rest-054) |
| Push relay, social providers and password login | Expose relay availability and the login disable flag. Social providers require enabled login and usable credentials. | [H-REST-034](/kb/rules/h-rest-1/#h-rest-034), [H-REST-071](/kb/rules/h-rest-1/#h-rest-071)–072 |
| Site HR-only flag, default app and developer mode | Control personalization, the initial app and access to guest development boot data. | [H-REST-074](/kb/rules/h-rest-1/#h-rest-074), [H-REST-105](/kb/rules/h-rest-1/#h-rest-105), [H-REST-113](/kb/rules/h-rest-1/#h-rest-113)–117, [H-REST-219](/kb/rules/h-rest-2/#h-rest-219) |
| Site `developer_mode`, `disable_website_cache` | Switch off the page cache that the roster HTML can fall into. | [H-REST-220](/kb/rules/h-rest-2/#h-rest-220) |
| Site `socketio_port`, `push_relay_server_url` | Connection details in mobile boot data, with 9000 and empty text as fallbacks. | [H-REST-117](/kb/rules/h-rest-1/#h-rest-117) |
| Site `ip-api-key` | Key for the guest IP lookup. Its absence is not detected. | [H-REST-110](/kb/rules/h-rest-1/#h-rest-110), [H-REST-217](/kb/rules/h-rest-2/#h-rest-217) |
| `update_select_perm_after_migrate`, `ignore_select_perm` | Control the refresh of select-only permissions on user types. | [H-REST-101](/kb/rules/h-rest-1/#h-rest-101), [H-REST-215](/kb/rules/h-rest-2/#h-rest-215) |
| Accounts Settings `allow_stale`, `stale_days`, `allow_pegged_currencies_exchange_rates`; Currency Exchange Settings `disabled` | Decide how a missing exchange rate is found; a disabled lookup yields zero. | [H-REST-144](/kb/rules/h-rest-2/#h-rest-144) |
| Accounts Settings `repost_allowed_types` | Receives the repost document types at installation, without a duplicate check. | [H-REST-094](/kb/rules/h-rest-1/#h-rest-094) |
| Payroll Settings `payroll_based_on`, `daily_wages_fraction_for_half_day` | Metadata defaults Leave and 0.5 are reapplied at installation. | [H-REST-090](/kb/rules/h-rest-1/#h-rest-090) |
| Job Opening `publish_salary_range`, `publish_applications_received` | Show pay bounds and applicant count on the public page. | [H-REST-207](/kb/rules/h-rest-2/#h-rest-207) |
| Browser boot `rounding_method`, `currency_precision`, `hide_currency_symbol` | Affect dashboard rounding and compact money. | [H-REST-149](/kb/rules/h-rest-2/#h-rest-149), [H-REST-150](/kb/rules/h-rest-2/#h-rest-150) |
| `apply_strict_user_permissions` | Skips the claim create check when mapping a Delivery Trip. | [H-REST-129](/kb/rules/h-rest-2/#h-rest-129) |
| Lending and salary repayment | Installing lending extends permissions and payroll fields. Selecting repayment through salary makes the repayment payroll payable account mandatory. | [H-REST-097](/kb/rules/h-rest-1/#h-rest-097)–100, [H-REST-198](/kb/rules/h-rest-2/#h-rest-198)–199 |

## Scheduled and background work

The schedule registers the following external handlers. Registration order determines the listed order and gives no guarantee that independent workers finish in that order.

| Frequency | Work in registration order | Rule |
| --- | --- | --- |
| Every scheduler cycle | Send interview reminders. | [H-REST-187](/kb/rules/h-rest-2/#h-rest-187) |
| Hourly long queue | Update shift check-in synchronization, process automatic attendance and create shifts from schedules. | [H-REST-188](/kb/rules/h-rest-2/#h-rest-188) |
| Daily | Send birthday, work anniversary and interview feedback reminders, deactivate expired shifts, close expired openings and capture attendance telemetry. | [H-REST-189](/kb/rules/h-rest-2/#h-rest-189) |
| Daily long queue | Process expired allocations, generate leave encashment and allocate earned leave. | [H-REST-190](/kb/rules/h-rest-2/#h-rest-190) |
| Weekly and monthly | Dispatch the corresponding employee reminders in advance. | [H-REST-191](/kb/rules/h-rest-2/#h-rest-191)–192 |

Work triggered by installation, migration and setup, not by the scheduler, is as follows.

| Event | Work | Rules |
| --- | --- | --- |
| After installation | Ordered data patches run with the patch flag set. | [H-REST-092](/kb/rules/h-rest-1/#h-rest-092) |
| Lending installed or removed | Add or remove loan fields and self-service rows. | [H-REST-097](/kb/rules/h-rest-1/#h-rest-097), [H-REST-100](/kb/rules/h-rest-1/#h-rest-100) |
| After migration | Refresh select permissions when the flag asks for it. | [H-REST-101](/kb/rules/h-rest-1/#h-rest-101) |
| Migration patches | Add Indian custom fields to existing India sites. | [H-REST-209](/kb/rules/h-rest-2/#h-rest-209) |
| Setup wizard complete | Restrict hosted workspaces and roles. | [H-REST-197](/kb/rules/h-rest-2/#h-rest-197) |

Bulk operation results arrive through an event listener that replaces the previous listener. Resource refreshes are published only after commit. The roster and mobile shells explicitly commit after obtaining the session token ([H-REST-001](/kb/rules/h-rest-1/#h-rest-001), [H-REST-115](/kb/rules/h-rest-1/#h-rest-115)–118, [H-REST-169](/kb/rules/h-rest-2/#h-rest-169)).

## Callable methods

The table lists package API entry points. Guest access covers the social provider list, password login switch, IP lookup and developer-only boot request. Development boot, marking notifications read, uploading and deleting attachments require POST. Several lookups make no document type permission check, including currency symbols, state colors and writable fields ([H-REST-060](/kb/rules/h-rest-1/#h-rest-060), [H-REST-064](/kb/rules/h-rest-1/#h-rest-064), [H-REST-065](/kb/rules/h-rest-1/#h-rest-065)). The payroll year list makes none either ([H-REST-159](/kb/rules/h-rest-2/#h-rest-159)). Approval-list identifiers come from the caller and are not compared with the session user, although list permissions still apply ([H-REST-039](/kb/rules/h-rest-1/#h-rest-039)). [H-REST-110](/kb/rules/h-rest-1/#h-rest-110) also registers the IP lookup for templates.

| Method | Purpose | Rule IDs |
| --- | --- | --- |
| `hrms.api.get_current_user_info` | Identify the session user | [H-REST-026](/kb/rules/h-rest-1/#h-rest-026) |
| `hrms.api.get_current_employee_info` | Resolve active employee | [H-REST-027](/kb/rules/h-rest-1/#h-rest-027) |
| `hrms.api.get_all_employees` | List visible employees | [H-REST-028](/kb/rules/h-rest-1/#h-rest-028) |
| `hrms.api.get_reports_to_employee_name` | Limit manager name lookup | [H-REST-029](/kb/rules/h-rest-1/#h-rest-029) |
| `hrms.api.get_hr_settings` | Expose mobile HR preferences | [H-REST-031](/kb/rules/h-rest-1/#h-rest-031) |
| `hrms.api.get_unread_notifications_count` | Count unread notifications | [H-REST-032](/kb/rules/h-rest-1/#h-rest-032) |
| `hrms.api.mark_all_notifications_as_read` | Mark notifications read | [H-REST-033](/kb/rules/h-rest-1/#h-rest-033) |
| `hrms.api.are_push_notifications_enabled` | Read push capability | [H-REST-034](/kb/rules/h-rest-1/#h-rest-034) |
| `hrms.api.get_attendance_calendar_events` | Build the attendance calendar | [H-REST-035](/kb/rules/h-rest-1/#h-rest-035) |
| `hrms.api.get_workflow` | Read active workflow | [H-REST-037](/kb/rules/h-rest-1/#h-rest-037) |
| `hrms.api.get_shift_requests` | List Shift Request records | [H-REST-041](/kb/rules/h-rest-1/#h-rest-041) |
| `hrms.api.get_attendance_requests` | List Attendance Request records | [H-REST-042](/kb/rules/h-rest-1/#h-rest-042) |
| `hrms.api.get_leave_applications` | List Leave Application records | [H-REST-043](/kb/rules/h-rest-1/#h-rest-043) |
| `hrms.api.get_expense_claims` | List Expense Claim records | [H-REST-044](/kb/rules/h-rest-1/#h-rest-044) |
| `hrms.api.get_shift_request_approvers` | Choose shift approvers | [H-REST-046](/kb/rules/h-rest-1/#h-rest-046) |
| `hrms.api.get_leave_approval_details` | Choose leave approvers | [H-REST-047](/kb/rules/h-rest-1/#h-rest-047) |
| `hrms.api.get_expense_approval_details` | Choose expense approvers | [H-REST-048](/kb/rules/h-rest-1/#h-rest-048) |
| `hrms.api.get_shifts` | Return assigned shift times | [H-REST-049](/kb/rules/h-rest-1/#h-rest-049) |
| `hrms.api.get_holidays_for_employee` | List employee holidays | [H-REST-050](/kb/rules/h-rest-1/#h-rest-050) |
| `hrms.api.get_leave_types` | Select available leave types | [H-REST-051](/kb/rules/h-rest-1/#h-rest-051) |
| `hrms.api.get_leave_balance_map` | Calculate current allocated and remaining leave by type | [H-REST-052](/kb/rules/h-rest-1/#h-rest-052), [H-REST-053](/kb/rules/h-rest-1/#h-rest-053), [H-REST-054](/kb/rules/h-rest-1/#h-rest-054), [H-REST-055](/kb/rules/h-rest-1/#h-rest-055) |
| `hrms.api.get_expense_claim_summary` | Aggregate employee claims | [H-REST-056](/kb/rules/h-rest-1/#h-rest-056) |
| `hrms.api.get_expense_type_description` | Read an expense type description | [H-REST-057](/kb/rules/h-rest-1/#h-rest-057) |
| `hrms.api.get_expense_claim_types` | List expense types | [H-REST-058](/kb/rules/h-rest-1/#h-rest-058) |
| `hrms.api.get_employee_advance_balance` | Compute advance balances | [H-REST-059](/kb/rules/h-rest-1/#h-rest-059) |
| `hrms.api.get_currency_symbols` | Map currency symbols | [H-REST-060](/kb/rules/h-rest-1/#h-rest-060) |
| `hrms.api.get_company_currencies` | Map company currencies | [H-REST-061](/kb/rules/h-rest-1/#h-rest-061) |
| `hrms.api.get_company_cost_center_and_expense_account` | Fetch company account defaults | [H-REST-062](/kb/rules/h-rest-1/#h-rest-062) |
| `hrms.api.get_doctype_fields` | Select supported form fields | [H-REST-063](/kb/rules/h-rest-1/#h-rest-063) |
| `hrms.api.get_doctype_states` | Map state colors | [H-REST-064](/kb/rules/h-rest-1/#h-rest-064) |
| `hrms.api.get_permitted_fields_for_write` | List writable fields | [H-REST-065](/kb/rules/h-rest-1/#h-rest-065) |
| `hrms.api.get_attachments` | List linked files | [H-REST-066](/kb/rules/h-rest-1/#h-rest-066) |
| `hrms.api.upload_base64_file` | Check and store a private attachment | [H-REST-067](/kb/rules/h-rest-1/#h-rest-067), [H-REST-068](/kb/rules/h-rest-1/#h-rest-068) |
| `hrms.api.delete_attachment` | Delete an attachment | [H-REST-069](/kb/rules/h-rest-1/#h-rest-069) |
| `hrms.api._download_pdf` | Return a printable data URL | [H-REST-070](/kb/rules/h-rest-1/#h-rest-070) |
| `hrms.api.oauth.oauth_providers` | Offer configured social logins | [H-REST-071](/kb/rules/h-rest-1/#h-rest-071) |
| `hrms.api.system_settings.get_user_pass_login_disabled` | Expose password login policy | [H-REST-072](/kb/rules/h-rest-1/#h-rest-072) |
| `hrms.utils.get_country` | Locate guest requests by IP | [H-REST-110](/kb/rules/h-rest-1/#h-rest-110) |
| `hrms.utils.custom_method_for_charts.get_upcoming_holidays` | Count current-month holidays | [H-REST-114](/kb/rules/h-rest-1/#h-rest-114) |
| `hrms.www.hrms.get_context_for_dev` | Protect development boot data | [H-REST-116](/kb/rules/h-rest-1/#h-rest-116) |

The browser also calls methods whose code belongs to other packages or modules.

| Method | Purpose | Rule IDs |
| --- | --- | --- |
| `hrms.overrides.employee_payment_entry.get_payment_reference_details` | Reference amounts and rate | [H-REST-143](/kb/rules/h-rest-2/#h-rest-143), [H-REST-144](/kb/rules/h-rest-2/#h-rest-144), [H-REST-203](/kb/rules/h-rest-2/#h-rest-203), [H-REST-204](/kb/rules/h-rest-2/#h-rest-204) |
| `hrms.overrides.employee_overview` methods | Activity test, summary and recent transactions | [H-REST-147](/kb/rules/h-rest-2/#h-rest-147)–156 |
| `hrms.overrides.employee_master.get_assignable_masters`, `get_retirement_date` | Assignment actions and retirement date | [H-REST-132](/kb/rules/h-rest-2/#h-rest-132), [H-REST-133](/kb/rules/h-rest-2/#h-rest-133) |
| `hrms.hr.doctype.appraisal.appraisal.get_feedback_history` and the appraisal feedback call | Read and submit feedback | [H-REST-157](/kb/rules/h-rest-2/#h-rest-157), [H-REST-158](/kb/rules/h-rest-2/#h-rest-158) |
| `hrms.payroll.doctype.salary_slip.salary_slip.make_salary_slip_from_timesheet` | Slip from a timesheet | [H-REST-145](/kb/rules/h-rest-2/#h-rest-145) |
| `hrms.payroll.doctype.payroll_entry.payroll_entry.get_payroll_entries_for_jv` | Journal reference search | [H-REST-138](/kb/rules/h-rest-2/#h-rest-138) |
| `hrms.hr.doctype.expense_claim.expense_claim.make_expense_claim_for_delivery_trip` | Claim from a trip | [H-REST-129](/kb/rules/h-rest-2/#h-rest-129) |
| `hrms.payroll.utils.get_years` | Report year list | [H-REST-159](/kb/rules/h-rest-2/#h-rest-159) |
| `hrms.hr.doctype.hr_settings.hr_settings.set_proceed_with_frequency_change` | Confirm reminder frequency change | [H-REST-164](/kb/rules/h-rest-2/#h-rest-164) |

Other entry points are framework callbacks. Installation, migration, app attachment and removal are covered by [H-REST-073](/kb/rules/h-rest-1/#h-rest-073) and [H-REST-097](/kb/rules/h-rest-1/#h-rest-097)–104. Setup and boot use [H-REST-105](/kb/rules/h-rest-1/#h-rest-105)–106, [H-REST-113](/kb/rules/h-rest-1/#h-rest-113) and [H-REST-197](/kb/rules/h-rest-2/#h-rest-197). The Desk launcher and controller, dashboard and document-event registrations are covered by [H-REST-179](/kb/rules/h-rest-2/#h-rest-179)–186. The regional functions are selected at call time under [H-REST-002](/kb/rules/h-rest-1/#h-rest-002)–004.

## India-specific behaviour

Indian company setup adds deduction classifications, bank routing fields, PAN and provident fund data. It extends Company, the rent documents and Income Tax Slab. Bank routing fields depend on Bank salary mode. The marginal limit control appears for INR and a positive lower threshold, but the calculation itself tests the thresholds without a currency comparison ([H-REST-005](/kb/rules/h-rest-1/#h-rest-005)–008, [H-REST-023](/kb/rules/h-rest-1/#h-rest-023)). Regional dispatch chooses the Indian functions ([H-REST-002](/kb/rules/h-rest-1/#h-rest-002)–004, [H-REST-022](/kb/rules/h-rest-1/#h-rest-022)). Data patches add the whole Indian field set to existing India sites but create neither report access nor the gratuity rule ([H-REST-209](/kb/rules/h-rest-2/#h-rest-209)). The tax deduction report adds PAN and the bank payment report adds IFSC and MICR ([H-REST-200](/kb/rules/h-rest-2/#h-rest-200), [H-REST-201](/kb/rules/h-rest-2/#h-rest-201)). Compact money uses Indian scales ([H-REST-150](/kb/rules/h-rest-2/#h-rest-150)).

Setup creates missing report access for HR User, HR Manager and Employee. The Indian gratuity rule uses rounded experience, a five-year minimum and a single current slab paying 15/26 of earnings. It is seeded with no earnings component, which must be added before it can produce an amount. Regional cleanup deletes fields only, leaving the report role and gratuity rule. UAE setup has separate limited, termination and resignation schedules with exact completed years ([H-REST-009](/kb/rules/h-rest-1/#h-rest-009)–011). Indian compact money formatting follows the currency grouping pattern and uses crore, lakh and thousand divisors ([H-REST-150](/kb/rules/h-rest-2/#h-rest-150)).

## Reports

The three payroll reports share required company, month and year controls and optional department and branch. Default to the user's company and current month. Populate the year list from distinct slip end years across companies and statuses, newest first, or the current year if empty. All three filter on the slip **start** month and year. A cross-year slip can supply an option for a year in which it does not appear ([H-REST-159](/kb/rules/h-rest-2/#h-rest-159)).

### Income Tax Deductions

Show each tax deduction from permitted submitted slips. Join only deduction details belonging to Salary Slip and matching an income tax component. Show employee identifier and name, component, amount, gross pay and posting date. For an Indian selected company add PAN. Gross pay repeats on every matching component, so summing that column overstates gross for slips with multiple matches ([H-REST-200](/kb/rules/h-rest-2/#h-rest-200)).

### Salary Payments via ECS

Show the branch, employee name and identifier, gross, net, bank and account number. Optionally restrict the employee's payment type to Bank, Cash or Cheque. Branch filtering uses the slip while the displayed branch comes from the employee. Bank rows include IFSC and MICR if the ambient region is India. Other rows show the salary mode in the account number column. Slips are selected directly and the employee lookup uses permitted records. A missing employee can fail the lookup ([H-REST-201](/kb/rules/h-rest-2/#h-rest-201)).

### Salary Payments Based On Payment Mode

Show net pay by branch and mode with row and column totals. Discover columns across submitted slips before filters. Filter permitted submitted slips, additionally by payment mode if supplied. Leave zero cells blank. Derive total deductions by subtracting total net from total gross. With data show summary values in company currency and chart net by mode. The report performs no exchange conversion. A submitted slip without a payment mode adds an unnamed column, and a mode with no slip in the filtered set stays as an empty column ([H-REST-202](/kb/rules/h-rest-2/#h-rest-202)).

### Employee overview and self-service summaries

The overview loads when its tab becomes active and there is visible activity. Fiscal year, previous fiscal year, quarter and trailing twelve-month views govern salary and attendance. Salary uses company-base gross and net grouped by start month, including zero gaps. Compare with the corresponding period twelve months earlier, dividing the difference by absolute prior pay and suppressing change for zero prior pay. Average only nonzero monthly net values. Attendance divides worked days by present, home, half-day and absent marks together. Half days marked absent add nothing to worked days. Leave marks stay outside that denominator ([H-REST-146](/kb/rules/h-rest-2/#h-rest-146)–152).

Leave balances, pending applications, claims and advances use their own current filters. Recent activity merges up to ten rows per readable type and retains ten overall. The mobile expense summary instead aggregates noncancelled claims by approval decision, using claimed amounts for drafts and rejections and both claimed and sanctioned amounts for approvals. It labels the sums with one returned company's currency without grouping or conversion ([H-REST-056](/kb/rules/h-rest-1/#h-rest-056), [H-REST-153](/kb/rules/h-rest-2/#h-rest-153)–156).

The holiday count covers the entire current month including weekly offs. The holiday list endpoint omits weekly offs, and the attendance calendar follows list changes within the selected period ([H-REST-035](/kb/rules/h-rest-1/#h-rest-035)–036, [H-REST-050](/kb/rules/h-rest-1/#h-rest-050), [H-REST-114](/kb/rules/h-rest-1/#h-rest-114)). The recent-activity method itself defaults to 20 rows and caps at 100; the browser asks for 10 ([H-REST-156](/kb/rules/h-rest-2/#h-rest-156)).

### Public vacancies

The jobs page links to open published vacancies and shows their organization, location and dates. Applicant counts and compensation each have a separate publication switch. The visible result count covers the current page. Numbered controls can display an ellipsis while retaining the destination page ([H-REST-207](/kb/rules/h-rest-2/#h-rest-207)–208). Combine repeated values within a filter and intersect company, department, employment type and location filters. Search title or description. Order by posting date descending unless ascending was selected. Show twenty per page and round the matching count divided by page size upward. Company selection narrows the other filter choices independently of search text. No closing-date test is applied ([H-REST-119](/kb/rules/h-rest-1/#h-rest-119)–125).

## Porting notes

- Keep explicit permission checks, permission-aware lists and unrestricted queries distinct. A zero effective list limit leaves results unlimited. PostgreSQL can omit ordering for grouped queries. Do not assume a stable winner for tied assignments or a representative company in an ungrouped expense aggregate ([H-REST-013](/kb/rules/h-rest-1/#h-rest-013), [H-REST-056](/kb/rules/h-rest-1/#h-rest-056), [H-REST-196](/kb/rules/h-rest-2/#h-rest-196)).
- Preserve savepoint scope, after-commit notifications and per-type metadata invalidation. The rent duplicate checks read existing documents separately from saving. Concurrent writers can observe the same absence. Test simultaneous submissions and retries ([H-REST-001](/kb/rules/h-rest-1/#h-rest-001), [H-REST-021](/kb/rules/h-rest-1/#h-rest-021), [H-REST-084](/kb/rules/h-rest-1/#h-rest-084), [H-REST-102](/kb/rules/h-rest-1/#h-rest-102), [H-REST-194](/kb/rules/h-rest-2/#h-rest-194)).
- The first custom permission rule for a document type copies the shipped rules, which then stop following upgrades. Saving a user type replaces its users' roles and deletes other custom permissions of the role ([H-REST-077](/kb/rules/h-rest-1/#h-rest-077), [H-REST-093](/kb/rules/h-rest-1/#h-rest-093), [H-REST-215](/kb/rules/h-rest-2/#h-rest-215), [H-REST-216](/kb/rules/h-rest-2/#h-rest-216)).
- Installation overwrites earlier values: custom field properties, Employee tab labels and singleton settings ([H-REST-075](/kb/rules/h-rest-1/#h-rest-075), [H-REST-090](/kb/rules/h-rest-1/#h-rest-090), [H-REST-214](/kb/rules/h-rest-2/#h-rest-214)). Field removal bypasses document delete events ([H-REST-102](/kb/rules/h-rest-1/#h-rest-102)).
- Do not cache token-bearing HTML under a key shared between users ([H-REST-220](/kb/rules/h-rest-2/#h-rest-220)). IP error replies stay cached for the life of the worker process ([H-REST-217](/kb/rules/h-rest-2/#h-rest-217)).
- Fragile areas: a malformed selector on the jobs page, a shared report filter array mutated by one report, the failing subscription-update route, and report years taken from slip end dates while filtering uses start dates ([H-REST-124](/kb/rules/h-rest-2/#h-rest-124), [H-REST-159](/kb/rules/h-rest-2/#h-rest-159), [H-REST-197](/kb/rules/h-rest-2/#h-rest-197), [H-REST-201](/kb/rules/h-rest-2/#h-rest-201)).
- Put on the server any check that currently only the browser makes, such as the timesheet slip conditions ([H-REST-145](/kb/rules/h-rest-2/#h-rest-145)).
- Salary previews run per eligible assignment. Leave details repeat ledger lookups per type. Browser overview and print requests use sequence checks to discard stale replies. The assignment lookup caches by company and evicts failed requests ([H-REST-014](/kb/rules/h-rest-1/#h-rest-014)–015, [H-REST-052](/kb/rules/h-rest-1/#h-rest-052)–055, [H-REST-133](/kb/rules/h-rest-2/#h-rest-133), [H-REST-146](/kb/rules/h-rest-2/#h-rest-146)–148, [H-REST-174](/kb/rules/h-rest-2/#h-rest-174)).
- Preserve the difference between browser display rounding and server field rounding. Keep programmatic visibility checks separate from server validation. File type inference uses the filename. Guest IP results are cached in process memory, including empty results after parsing failures ([H-REST-025](/kb/rules/h-rest-1/#h-rest-025), [H-REST-067](/kb/rules/h-rest-1/#h-rest-067), [H-REST-110](/kb/rules/h-rest-1/#h-rest-110), [H-REST-149](/kb/rules/h-rest-2/#h-rest-149)).

## Open questions

1. Which site-specific earnings formulas and precision settings alter salary preview amounts before HRA extraction ([H-REST-015](/kb/rules/h-rest-1/#h-rest-015))?
2. Which historical patch transformations are needed for a site with a particular upgrade history ([H-REST-092](/kb/rules/h-rest-1/#h-rest-092))?
3. What value does the mobile client keep when the password-login switch request fails ([H-REST-213](/kb/rules/h-rest-2/#h-rest-213))?
4. Does any code outside the sources set the flag that the after-migration permission refresh depends on ([H-REST-101](/kb/rules/h-rest-1/#h-rest-101))?
5. How does the database treat the negative offset produced by a jobs page number below one, and does the text search ignore letter case ([H-REST-120](/kb/rules/h-rest-1/#h-rest-120), [H-REST-122](/kb/rules/h-rest-2/#h-rest-122))?
6. Does another deployment layer prevent caching of the roster page, and does the built template carry the token as the source entry page suggests ([H-REST-220](/kb/rules/h-rest-2/#h-rest-220))?

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/h-rest-1/) | H-REST-001 to H-REST-120 |
| [Part 2](/kb/rules/h-rest-2/) | H-REST-121 to H-REST-220 |
