# HR reports and pages (H-HR-RPT)

Rule ids below are written as H-HR-RPT-nnn and are defined in `research/kb/rules/H-HR-RPT.jsonl`.

## Purpose and scope

This package holds the read side of HR and two interactive pages:

- the Employee profile page (self service and HR review), with rules on access and display, editing, requests and documents, for example H-HR-RPT-050, H-HR-RPT-236 to H-HR-RPT-244;
- the organizational chart and company directory page, H-HR-RPT-044, H-HR-RPT-080 to H-HR-RPT-090, H-HR-RPT-245 to H-HR-RPT-249;
- two dashboard chart sources, H-HR-RPT-045 to H-HR-RPT-049, H-HR-RPT-072;
- the script reports, H-HR-RPT-091 to H-HR-RPT-092, H-HR-RPT-109 to H-HR-RPT-230, with their browser filters in H-HR-RPT-001 to H-HR-RPT-011, H-HR-RPT-016 to H-HR-RPT-017, H-HR-RPT-157, H-HR-RPT-161, H-HR-RPT-187, H-HR-RPT-190, H-HR-RPT-206, H-HR-RPT-222, H-HR-RPT-226;
- the public job application web form, H-HR-RPT-232 to H-HR-RPT-234.

The package defines no document type of its own. No function in it posts to a ledger. Apart from the public application form creating Job Applicants (H-HR-RPT-233), the data changes are made by the Employee profile page.

## Entities

The package's document type checklist (`doctypes.tsv`) is empty. The table lists the main records it reads or changes; they are defined elsewhere.

| Entity | What it represents here | Key data used | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Employee | The person; profile, chart and most reports | status, `user_id`, `reports_to`, company, joining and relieving dates, bank fields, `profile_sections`, `documents` | Company, Department, manager | Active and other statuses | H-HR-RPT-050, H-HR-RPT-058, H-HR-RPT-069 |
| Bank Details Change Request | Request to change bank data | employee, bank fields, `proof`, status, `rejection_reason` | Employee | draft Open, then submitted Approved or Rejected | H-HR-RPT-063, H-HR-RPT-051 |
| Asset Request | Request to issue or return an asset | type, asset, category, `required_by`, status | Employee, Asset, Asset Movement | as above | H-HR-RPT-059, H-HR-RPT-061 |
| Employee Document Type | Kind of document HR tracks | `is_required`, `has_number`, `has_expiry` | rows on Employee | none | H-HR-RPT-066 |
| File | Upload used as proof, photo or document | creator, attachment target | attached after use | unattached or attached | H-HR-RPT-075, H-HR-RPT-076 |
| Attendance, Employee Checkin, Shift Type | Attendance reports | status, `half_day_status`, late and early flags, shift times, grace | Employee | only submitted attendance | H-HR-RPT-172, H-HR-RPT-208, H-HR-RPT-210 |
| Leave Ledger Entry, Leave Type, Leave Application, Leave Period | Leave reports and leave badges | signed leaves, dates, carry forward and expiry flags | Employee | submitted | H-HR-RPT-140, H-HR-RPT-158, H-HR-RPT-249 |
| Timesheet, Salary Slip, Sales Invoice | Utilisation and profitability | hours, billable flag, gross pay, invoice total | Employee, project | submitted | H-HR-RPT-129, H-HR-RPT-191 |
| Employee Advance, Expense Claim, Payment Ledger Entry | Money owed reports | advance, paid, claimed, returned amounts | Employee | advances include drafts | H-HR-RPT-113, H-HR-RPT-223 |
| Appraisal, Employee Performance Feedback | Appraisal report | scores | Appraisal Cycle | appraisals not cancelled | H-HR-RPT-092 |
| Exit Interview, Full and Final Statement | Exit report | status, decision | Employee | cancelled rows removed | H-HR-RPT-120 |
| Staffing Plan, Job Opening, Job Applicant, Job Offer | Recruitment report and web form | `to_date`, published flag, status | chain | no document status filter | H-HR-RPT-198, H-HR-RPT-233 |
| Vehicle Log | Vehicle report | fuel quantity, price, service rows | license plate, Employee | submitted | H-HR-RPT-227 |

## Lifecycle and states

**Bank and asset requests** (H-HR-RPT-059, H-HR-RPT-063, H-HR-RPT-242, H-HR-RPT-051)

| From | Action | To | Who |
|---|---|---|---|
| none | raise | draft, Open | the employee, for themselves |
| draft, Open | edit | draft, Open | the owner |
| draft, Open | withdraw | discarded draft, shown as cancelled | the owner |
| draft, Open | approve | submitted, Approved | a user with submit permission, never the requester |
| draft, Open | reject with a reason | submitted, Rejected | same |

Approval effects belong to the request documents, not to this package.

**Employee document rows** (H-HR-RPT-079, H-HR-RPT-084, H-HR-RPT-096, H-HR-RPT-099)

| State | Meaning | How reached |
|---|---|---|
| Missing | A required type with no row; shown only, not stored | H-HR-RPT-066 |
| Pending | HR asked for it, or the person removed an upload that had a due date | H-HR-RPT-099, H-HR-RPT-096 |
| Submitted | Uploaded by the person, or by someone without write permission | H-HR-RPT-079 |
| Verified | Verified by a manager of the record, or uploaded by one for someone else | H-HR-RPT-079, H-HR-RPT-084 |
| Rejected | Refused by a manager of the record | H-HR-RPT-084 |

A request for a document does not clear an existing attachment or verification date, works from any previous status, and may be addressed by a manager to themselves (H-HR-RPT-099). Once verified, the person can no longer remove the row, even with write permission (H-HR-RPT-096). A document can be reviewed again whatever its current status (H-HR-RPT-084).

## Main flows

### Opening an employee profile

1. Resolve the employee: the given id, else the user's Active employee (H-HR-RPT-050).
2. A user with read permission on the record gets the private part; anyone else must pass the public access check: desk user, permitted on the profile page, person Active and in an allowed company (H-HR-RPT-050, H-HR-RPT-236).
3. Return the card, the sections, the choice lists and the edit and review flags, plus the private part if entitled (H-HR-RPT-237 to H-HR-RPT-239, H-HR-RPT-055 to H-HR-RPT-058, H-HR-RPT-060 to H-HR-RPT-062, H-HR-RPT-064 to H-HR-RPT-066, H-HR-RPT-241).

### Editing details and sections

1. Decide whether the user may change this record (H-HR-RPT-068).
2. Refuse the whole request if any field is outside the list for this user or not on the definition (H-HR-RPT-052, H-HR-RPT-069).
3. Skip masked or unreadable fields, clean the rest and save; a submitted account number also sets salary mode to Bank (H-HR-RPT-069, H-HR-RPT-070, H-HR-RPT-243).
4. Sections are replaced as a whole and only by the person; they are cleaned before being counted (H-HR-RPT-053, H-HR-RPT-244, H-HR-RPT-073, H-HR-RPT-074).

### Requests and documents

1. Personal actions resolve the employee from the session, not from the client; document removal alone accepts an employee id (H-HR-RPT-067, H-HR-RPT-096).
2. Uploads must be the user's own unused files and are then attached (H-HR-RPT-075, H-HR-RPT-076).
3. A document row is found as the first row of that type (H-HR-RPT-078).
4. Review guards run in a fixed order and refuse self-review (H-HR-RPT-051, H-HR-RPT-084). Follow the state tables above.

### Organizational chart

1. Check user type, page permission and company (H-HR-RPT-245, H-HR-RPT-080, H-HR-RPT-081).
2. Open with the user's company or a fallback; this call itself runs no access check (H-HR-RPT-089).
3. Load roots (people whose manager is not an Active employee of the company), then children on demand, or everyone up to the size limit (H-HR-RPT-082, H-HR-RPT-083).
4. Search, directory and path to a person (H-HR-RPT-167, H-HR-RPT-164, H-HR-RPT-044). Cards are built by H-HR-RPT-248, H-HR-RPT-085 to H-HR-RPT-088.

The shared employee read ignores record permissions, so the access check is the only gate (H-HR-RPT-247).

## Calculations

| Figure | How it is computed | Rules |
|---|---|---|
| Age and brackets | Completed years; five-year bands from 15, then an open band from 80 | H-HR-RPT-045, H-HR-RPT-046 |
| Hiring and attrition | Daily counts accumulated into period-ending buckets | H-HR-RPT-047 to H-HR-RPT-049 |
| Tenure | Month difference minus 1; whole years from 12 months, else months and days | H-HR-RPT-056 |
| Masked bank number | Four bullets and the last 4 characters | H-HR-RPT-060 |
| Retirement date | Birth date plus `retirement_age` years, 60 if unset | H-HR-RPT-243 |
| Leave status and return date | Today's approved leave; next day that is neither holiday nor full leave, within 60 days | H-HR-RPT-249, H-HR-RPT-090 |
| Advance outstanding | Paid minus the sum of claimed and returned | H-HR-RPT-110, H-HR-RPT-112 |
| Exit summary | Row counts, not distinct employees | H-HR-RPT-124 |
| Utilisation (timesheets) | Capacity is standard hours times day span; holidays not removed; untracked floored at 0 | H-HR-RPT-130, H-HR-RPT-132, H-HR-RPT-133 |
| Leave balance | closing = allocated + opening - (expired + taken) | H-HR-RPT-139 to H-HR-RPT-145 |
| Remaining leave (summary) | Balance of each allocation in force on the date | H-HR-RPT-150, H-HR-RPT-151 |
| Attendance totals | Half days split into two halves of 0.5; holidays and unmarked days from dates without attendance | H-HR-RPT-180 to H-HR-RPT-182, H-HR-RPT-185, H-HR-RPT-186 |
| Profit | u = billed hours / (working days x standard hours); profit = invoice total - pay x u | H-HR-RPT-192 |
| Late and early duration | Against shift start or end, adjusted by grace | H-HR-RPT-213 to H-HR-RPT-215 |
| Unpaid claim amount | Sum of non-delinked payment ledger amounts per claim | H-HR-RPT-223 |
| Vehicle expense | Fuel quantity x price, plus service rows | H-HR-RPT-227, H-HR-RPT-229 |

Rounding differs by report: System Settings `float_precision` defaults to 0 in the leave balance report (H-HR-RPT-136) but to 2 in the leave summary, profitability and shift attendance (H-HR-RPT-151, H-HR-RPT-192, H-HR-RPT-216). Timesheet utilisation always uses 2 decimals (H-HR-RPT-132). The rounding method follows System Settings `rounding_method`, Banker's Rounding (legacy) when unset (H-HR-RPT-193, H-HR-RPT-216).

## Ledger postings

None. The package posts nothing to the general, stock, payment, leave or other ledgers. It reads the leave ledger (H-HR-RPT-140, H-HR-RPT-158) and the payment ledger (H-HR-RPT-223).

| Ledger | Debit | Credit | Amount | Rules |
|---|---|---|---|---|
| none | - | - | - | - |

## Validations by document

| Area | Refusals | Rules |
|---|---|---|
| Employee profile access | Not a desk user or no page permission; no employee id; unknown employee; public view not allowed | H-HR-RPT-050, H-HR-RPT-236 |
| Profile details | Not a set of fields; field not permitted or not on the definition; bad option, link, department company, whole number, email or phone | H-HR-RPT-052, H-HR-RPT-068, H-HR-RPT-069, H-HR-RPT-070, H-HR-RPT-243 |
| Profile sections | Not a list; more than 20; unknown type; link not http or https | H-HR-RPT-053, H-HR-RPT-244, H-HR-RPT-073 |
| Uploads | File is not the user's own unattached upload | H-HR-RPT-075 |
| Bank Details Change Request and Asset Request | Wrong values, type or status; not the owner; no longer open; self-review; rejection without reason | H-HR-RPT-051, H-HR-RPT-059, H-HR-RPT-063, H-HR-RPT-077, H-HR-RPT-242 |
| Bank number reveal | Request of another employee; no read permission | H-HR-RPT-054 |
| Employee documents | No write permission; own document review; bad status; no attachment; removal not allowed | H-HR-RPT-079, H-HR-RPT-084, H-HR-RPT-096, H-HR-RPT-099 |
| Organizational chart | User type, page or company not allowed; more than 1000 active employees (exactly 1000 passes) | H-HR-RPT-245, H-HR-RPT-083 |
| Reports | Company missing; bad date order; missing standard working hours; zero working days; attendance filter checks; unusable vehicle chart period | H-HR-RPT-114, H-HR-RPT-118, H-HR-RPT-125, H-HR-RPT-135, H-HR-RPT-160, H-HR-RPT-192, H-HR-RPT-194, H-HR-RPT-231 |
| Leave data access | Leave period lookup without permission; opening balance and summary check access to the employee's leave | H-HR-RPT-010, H-HR-RPT-157, H-HR-RPT-141, H-HR-RPT-151 |
| Browser only | Attendance date range above 90 days (the server checks it too, H-HR-RPT-160); resume link warning (not blocking, no server check) | H-HR-RPT-017, H-HR-RPT-234 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| HR Settings `show_org_chart_to_all_employees` | Lets ordinary employees see their own company's chart | H-HR-RPT-080, H-HR-RPT-089 |
| HR Settings `send_birthday_reminders` | Celebration flag in the directory; birthday day and month on public cards | H-HR-RPT-246, H-HR-RPT-055, H-HR-RPT-164 |
| HR Settings `send_work_anniversary_reminders` | Work anniversary years in the directory | H-HR-RPT-246, H-HR-RPT-164 |
| HR Settings `retirement_age` | Retirement date when birth date changes (default 60) | H-HR-RPT-243 |
| HR Settings `standard_working_hours` | Required daily capacity for utilisation and profitability | H-HR-RPT-125, H-HR-RPT-132, H-HR-RPT-194 |
| System Settings `float_precision` | Rounding of report figures | H-HR-RPT-136, H-HR-RPT-151, H-HR-RPT-192, H-HR-RPT-216 |
| System Settings `rounding_method` | How halves round | H-HR-RPT-193, H-HR-RPT-216 |
| System Settings `apply_strict_user_permissions` | Hides records with an empty restricted link field | H-HR-RPT-173, H-HR-RPT-209 |

## Scheduled and background work

No scheduled or background job points into this package (no matching entry in the application's event wiring). The reminder switches above only decide what the pages show.

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_data` (employees_by_age) | Age chart | H-HR-RPT-072 |
| `get_data` (hiring_vs_attrition_count) | Hiring and attrition chart | H-HR-RPT-071 |
| `get_profile` | Open a profile | H-HR-RPT-050 |
| `get_bank_number` | Reveal a whole account number, logged | H-HR-RPT-054 |
| `save_details` | Change detail fields | H-HR-RPT-052, H-HR-RPT-069 |
| `save_sections` | Replace own profile sections | H-HR-RPT-053 |
| `request_bank_details_change` | Raise or edit a bank request | H-HR-RPT-063 |
| `request_asset` | Raise or edit an asset request | H-HR-RPT-059 |
| `withdraw_request` | Discard own open request | H-HR-RPT-242 |
| `review_request` | Approve or reject | H-HR-RPT-051 |
| `upload_document`, `review_document`, `request_document`, `remove_document` | Document handling | H-HR-RPT-079, H-HR-RPT-084, H-HR-RPT-099, H-HR-RPT-096 |
| `get_chart_context`, `get_children`, `get_all_nodes`, `get_directory`, `search_employees`, `get_path` | Organizational chart | H-HR-RPT-089, H-HR-RPT-082, H-HR-RPT-083, H-HR-RPT-164, H-HR-RPT-167, H-HR-RPT-044 |
| `get_attendance_years` | Year filter choices, no permission filter | H-HR-RPT-187 |
| `get_leave_period` | Preset dates of the leave reports | H-HR-RPT-010, H-HR-RPT-157 |
| job application web form context | Title of a published opening, without login | H-HR-RPT-232 |

## India-specific behaviour

The only India item is the `ifsc_code` bank field, added by the India regional setup. It appears on the profile only when the Employee definition has it (H-HR-RPT-240, H-HR-RPT-058), and can be requested or edited with the other bank fields (H-HR-RPT-052, H-HR-RPT-063).

## Reports

Charts from dashboard sources:

| Chart | Question | Filters | Output | Rules |
|---|---|---|---|---|
| Employees by Age | How are Active employees spread by age? | company | head count per age band | H-HR-RPT-001, H-HR-RPT-072, H-HR-RPT-045, H-HR-RPT-046 |
| Hiring vs Attrition Count | How many joined and left per period? | company, from and to dates, interval | two series | H-HR-RPT-002, H-HR-RPT-071, H-HR-RPT-047 to H-HR-RPT-049 |

### Appraisal Overview
- Answers: how appraisals scored. Filters: company (required), cycle, employee, department, designation (H-HR-RPT-003).
- Columns: employee, name, designation, cycle, appraisal, feedback count, average feedback, goal, self and final scores, department (H-HR-RPT-091).
- Goal score is `total_score`; feedback count is submitted feedback records (H-HR-RPT-092). The chart takes the first 10 rows, ordered by cycle then score (H-HR-RPT-109).

### Employee Advance Summary
- Answers: what advances are outstanding. Filters: company, employee, dates, status, departments, branches, advance accounts, grouping (H-HR-RPT-004, H-HR-RPT-113).
- Columns (H-HR-RPT-111): title, employee, advance account, department, branch, company, posting date, advance, paid, claimed, returned, outstanding, status, currency.
- Outstanding and grouped totals: H-HR-RPT-110, H-HR-RPT-112. Totals mix currencies without conversion.

### Employee Analytics
- Answers: who works here by branch, grade, department, designation or employment type. Filters: company, parameter (H-HR-RPT-005).
- Columns: employee, name, birth date, branch, department, designation, gender, company (H-HR-RPT-114, H-HR-RPT-115).
- Donut of counts per value plus Not Set (H-HR-RPT-116, H-HR-RPT-117).

### Employee Birthday
- Answers: whose birthday is in a month. Filters: company, month (H-HR-RPT-006).
- Columns: id, name, birth date, branch, department, designation, gender, company; unsorted (H-HR-RPT-118).

### Employee Exits
- Answers: who is leaving and what exit work is open. Filters: H-HR-RPT-007, H-HR-RPT-121, H-HR-RPT-122.
- Columns: employee, name, joining and relieving dates, exit interview, interview status, decision, full and final statement, department, designation, manager (H-HR-RPT-119).
- Row selection, including the loss of employees whose only interview or statement is cancelled (H-HR-RPT-120). Decision donut and counts (H-HR-RPT-123, H-HR-RPT-124).

### Employee Hours Utilization Based On Timesheet
- Answers: how much of capacity was logged and billed. Filters: company, dates, employee, department, project (H-HR-RPT-008, H-HR-RPT-128). The start date must be before the end date (H-HR-RPT-125).
- Columns: employee, department, total, billed, non-billed, untracked hours, two utilisation percentages (H-HR-RPT-126, H-HR-RPT-132).
- Rows H-HR-RPT-127, H-HR-RPT-129 to H-HR-RPT-131; summary H-HR-RPT-133; chart of the first 30 rows H-HR-RPT-134.

### Employee Information
A report builder definition with no script; the package's rules describe no behaviour for it.

### Employee Leave Balance
- Answers: opening, allocated, taken, expired and closing leave per type and employee. Filters: dates, company, employee, department, status, consolidation (H-HR-RPT-009, H-HR-RPT-010).
- Rows H-HR-RPT-135 to H-HR-RPT-137, H-HR-RPT-235; figures H-HR-RPT-139 to H-HR-RPT-145.
- The chart has data only when an employee is filtered (H-HR-RPT-250, H-HR-RPT-147).

### Employee Leave Balance Summary
- Answers: remaining leave per type for each employee on a date. Filters: date, company, employee, department, status (H-HR-RPT-011, H-HR-RPT-149).
- Columns: id, name, department, one per Leave Type (H-HR-RPT-148); figures H-HR-RPT-150, H-HR-RPT-151.

### Employees working on a holiday
- Answers: who attended on a holiday or weekly off. Filters: dates, company, holiday list, department (H-HR-RPT-154).
- Columns: employee, name, date, status, holiday description (H-HR-RPT-152, H-HR-RPT-154); selection H-HR-RPT-153, H-HR-RPT-155.

### Leave Ledger
- Answers: which leave ledger entries exist. Filters, default dates, colouring and the View Ledger button: H-HR-RPT-157.
- Columns: H-HR-RPT-156; selection H-HR-RPT-158. A total row appears only under the conditions of H-HR-RPT-159.

### Monthly Attendance Sheet
- Answers: attendance per employee per day, or summarised. Filters and checks: H-HR-RPT-161, H-HR-RPT-016, H-HR-RPT-017, H-HR-RPT-160, H-HR-RPT-187. Cell colouring: H-HR-RPT-162.
- Codes and legend: H-HR-RPT-251. Columns: H-HR-RPT-165, H-HR-RPT-166, H-HR-RPT-252.
- Period: H-HR-RPT-168 to H-HR-RPT-170, H-HR-RPT-177.
- Data and rows: H-HR-RPT-163, H-HR-RPT-171 to H-HR-RPT-176, H-HR-RPT-178, H-HR-RPT-179.
- Cells and totals: H-HR-RPT-180 to H-HR-RPT-186. Chart: H-HR-RPT-188.

### Project Profitability
- Answers: invoice amount against salary cost used on billed timesheets. Filters: company, dates, customer, employee, project (H-HR-RPT-190).
- Only timesheets on both a salary slip and a sales invoice count, and whole invoice and pay amounts repeat per timesheet (H-HR-RPT-191).
- Columns H-HR-RPT-196; figures H-HR-RPT-189, H-HR-RPT-192, H-HR-RPT-194; chart H-HR-RPT-195.

### Recruitment Analytics
- Answers: progress from staffing plan to offer. Filters: company, date (H-HR-RPT-021).
- Columns H-HR-RPT-197; tree H-HR-RPT-198 to H-HR-RPT-204. Only the first offer per applicant shows.

### Shift Attendance
- Answers: attendance against shift times. Filters and highlighting: H-HR-RPT-206.
- Columns H-HR-RPT-205; assembly H-HR-RPT-207, H-HR-RPT-208, H-HR-RPT-209 to H-HR-RPT-211.
- Durations and display H-HR-RPT-212 to H-HR-RPT-218; summary and chart H-HR-RPT-219, H-HR-RPT-220.

### Unpaid Expense Claim
- Answers: which claims are still owed. Filters: company, employee, department, branch, grouping (H-HR-RPT-222).
- Columns: employee, name, claim, posting date, company, department, branch, sanctioned, paid, outstanding (H-HR-RPT-221); selection and grouping H-HR-RPT-223, H-HR-RPT-224.

### Vehicle Expenses
- Answers: fuel and service cost by vehicle log. Filters: basis, fiscal year or dates, vehicle, employee (H-HR-RPT-226, H-HR-RPT-228).
- Columns H-HR-RPT-225; figures H-HR-RPT-227, H-HR-RPT-229; monthly chart H-HR-RPT-230, H-HR-RPT-231.

## Porting notes

**Permissions are uneven; decide each deliberately.**
- No record permission condition: Leave Ledger (H-HR-RPT-158), attendance sheet employees and summary totals (H-HR-RPT-175, H-HR-RPT-182, H-HR-RPT-185, H-HR-RPT-186), attendance years (H-HR-RPT-187), profitability (H-HR-RPT-191), unpaid claims (H-HR-RPT-223), vehicle logs (H-HR-RPT-227), chart employee reads (H-HR-RPT-247, H-HR-RPT-086).
- The attendance sheet's record read does apply one (H-HR-RPT-172, H-HR-RPT-173).
- Profile saves by the person bypass permission checks and rely on the field list and change tracking (H-HR-RPT-053, H-HR-RPT-069). Uploads are attached by writing the File record directly (H-HR-RPT-076).

**Framework assumptions.** Draft, submitted and cancelled states and draft discard (H-HR-RPT-242, H-HR-RPT-051); field level and masked read permission (H-HR-RPT-058, H-HR-RPT-069); permission-filtered list queries and user permissions (H-HR-RPT-081, H-HR-RPT-137); a chart cache wrapper (H-HR-RPT-072).

**Behaviour that looks fragile.**
- Leave reports preset dates from the first returned leave period without checking that one exists (H-HR-RPT-010, H-HR-RPT-157).
- The attendance filter flags change only when the basis changes (H-HR-RPT-016).
- The leave summary filters Employee on a field named `employee` (H-HR-RPT-149).
- The appraisal chart is not a top ten (H-HR-RPT-109).
- A grouped attendance sheet drops employees with an empty group value (H-HR-RPT-171).
- Unmarked days include future dates and ignore relieving dates (H-HR-RPT-181).
- The hiring series has no status filter (H-HR-RPT-047).
- Staffing plans, offers and openings are not filtered by document status (H-HR-RPT-199, H-HR-RPT-202, H-HR-RPT-204).

**Performance.** The organizational chart reads have no row limit; only opening everyone is capped (H-HR-RPT-247, H-HR-RPT-083). Leave balance and leave summary compute per employee and leave type (H-HR-RPT-136, H-HR-RPT-150). Holiday resolution is built per employee and date range (H-HR-RPT-153, H-HR-RPT-155, H-HR-RPT-176).

## Open questions

- How the framework computes permission-filtered lists, month differences, phone and email validation, draft discard and the chart cache was not traced (H-HR-RPT-072, H-HR-RPT-056, H-HR-RPT-243, H-HR-RPT-242).
- The period-ending helper of the hiring chart was not read beyond its use (H-HR-RPT-048).
- Whether the leave summary's employee filter works is not established (H-HR-RPT-149).
- The effect of approving a bank or asset request belongs to those documents (H-HR-RPT-051).
- The profitability currency column is never filled, so money formatting is left to the framework (H-HR-RPT-196).
- Half day statuses are renamed on read and not charted as half days; intent unknown (H-HR-RPT-172, H-HR-RPT-188).
- Whether the missing permission condition on summarised attendance queries is intended is unknown (H-HR-RPT-182).
- Framework behaviour of permission condition builders, the period list of the vehicle chart and duration formatting was not traced (H-HR-RPT-209, H-HR-RPT-215, H-HR-RPT-231).
- Whether the Leave Ledger's Active default still applies when opened from View Ledger is not traced (H-HR-RPT-157).
- How the framework treats unticked Shift Attendance checks, and how it enforces the web form's single-submission and edit settings for guests, was not traced (H-HR-RPT-208, H-HR-RPT-233).

