---
title: "HR reports and pages"
description: "What the frappe/hrms code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 4
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/hrms` at commit `e1cfb4c16c63` (5,399 lines of logic in 58 files). **224 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids below are written as H-HR-RPT-nnn and are defined in `research/kb/rules/H-HR-RPT.jsonl`.

## Purpose and scope

This package holds the read side of HR and two interactive pages:

- the Employee profile page (self service and HR review), rules [H-HR-RPT-026](/kb/rules/h-hr-rpt-1/#h-hr-rpt-026) to [H-HR-RPT-034](/kb/rules/h-hr-rpt-1/#h-hr-rpt-034) and [H-HR-RPT-051](/kb/rules/h-hr-rpt-1/#h-hr-rpt-051) to [H-HR-RPT-090](/kb/rules/h-hr-rpt-1/#h-hr-rpt-090);
- the organizational chart and company directory page, [H-HR-RPT-035](/kb/rules/h-hr-rpt-1/#h-hr-rpt-035) to [H-HR-RPT-041](/kb/rules/h-hr-rpt-1/#h-hr-rpt-041) and [H-HR-RPT-091](/kb/rules/h-hr-rpt-1/#h-hr-rpt-091) to [H-HR-RPT-108](/kb/rules/h-hr-rpt-1/#h-hr-rpt-108);
- two dashboard chart sources, [H-HR-RPT-044](/kb/rules/h-hr-rpt-1/#h-hr-rpt-044) to [H-HR-RPT-050](/kb/rules/h-hr-rpt-1/#h-hr-rpt-050);
- the script reports, [H-HR-RPT-109](/kb/rules/h-hr-rpt-1/#h-hr-rpt-109) to [H-HR-RPT-222](/kb/rules/h-hr-rpt-2/#h-hr-rpt-222), with their browser filters in [H-HR-RPT-001](/kb/rules/h-hr-rpt-1/#h-hr-rpt-001) to [H-HR-RPT-025](/kb/rules/h-hr-rpt-1/#h-hr-rpt-025) and [H-HR-RPT-138](/kb/rules/h-hr-rpt-2/#h-hr-rpt-138);
- the public job application web form, [H-HR-RPT-223](/kb/rules/h-hr-rpt-2/#h-hr-rpt-223) and [H-HR-RPT-224](/kb/rules/h-hr-rpt-2/#h-hr-rpt-224).

The package defines no document type of its own. No function in it posts to a ledger. The only data changes are made by the Employee profile page.

## Entities

The package's document type checklist (`doctypes.tsv`) is empty. The table lists the main records it reads or changes; they are defined elsewhere.

| Entity | What it represents here | Key data used | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Employee | The person; profile, chart and most reports | status, `user_id`, `reports_to`, company, joining and relieving dates, bank fields, `profile_sections`, `documents` | Company, Department, manager | Active and other statuses | [H-HR-RPT-055](/kb/rules/h-hr-rpt-1/#h-hr-rpt-055), [H-HR-RPT-059](/kb/rules/h-hr-rpt-1/#h-hr-rpt-059), [H-HR-RPT-095](/kb/rules/h-hr-rpt-1/#h-hr-rpt-095) |
| Bank Details Change Request | Request to change bank data | employee, bank fields, `proof`, status, `rejection_reason` | Employee | draft Open, then submitted Approved or Rejected | [H-HR-RPT-081](/kb/rules/h-hr-rpt-1/#h-hr-rpt-081), [H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085) |
| Asset Request | Request to issue or return an asset | type, asset, category, `required_by`, status | Employee, Asset, Asset Movement | as above | [H-HR-RPT-082](/kb/rules/h-hr-rpt-1/#h-hr-rpt-082), [H-HR-RPT-062](/kb/rules/h-hr-rpt-1/#h-hr-rpt-062) |
| Employee Document Type | Kind of document HR tracks | `is_required`, `has_number`, `has_expiry` | rows on Employee | none | [H-HR-RPT-068](/kb/rules/h-hr-rpt-1/#h-hr-rpt-068) |
| File | Upload used as proof, photo or document | creator, attachment target | attached after use | unattached or attached | [H-HR-RPT-079](/kb/rules/h-hr-rpt-1/#h-hr-rpt-079), [H-HR-RPT-080](/kb/rules/h-hr-rpt-1/#h-hr-rpt-080) |
| Attendance, Employee Checkin, Shift Type | Attendance reports | status, `half_day_status`, late and early flags, shift times, grace | Employee | only submitted attendance | [H-HR-RPT-172](/kb/rules/h-hr-rpt-2/#h-hr-rpt-172), [H-HR-RPT-204](/kb/rules/h-hr-rpt-2/#h-hr-rpt-204) |
| Leave Ledger Entry, Leave Type, Leave Application, Leave Period | Leave reports and leave badges | signed leaves, dates, carry forward and expiry flags | Employee | submitted | [H-HR-RPT-142](/kb/rules/h-hr-rpt-2/#h-hr-rpt-142), [H-HR-RPT-160](/kb/rules/h-hr-rpt-2/#h-hr-rpt-160) |
| Timesheet, Salary Slip, Sales Invoice | Utilisation and profitability | hours, billable flag, gross pay, invoice total | Employee, project | submitted | [H-HR-RPT-131](/kb/rules/h-hr-rpt-2/#h-hr-rpt-131), [H-HR-RPT-189](/kb/rules/h-hr-rpt-2/#h-hr-rpt-189) |
| Employee Advance, Expense Claim, Payment Ledger Entry | Money owed reports | advance, paid, claimed, returned amounts | Employee | advances include drafts | [H-HR-RPT-115](/kb/rules/h-hr-rpt-1/#h-hr-rpt-115), [H-HR-RPT-216](/kb/rules/h-hr-rpt-2/#h-hr-rpt-216) |
| Appraisal, Employee Performance Feedback | Appraisal report | scores | Appraisal Cycle | appraisals not cancelled | [H-HR-RPT-110](/kb/rules/h-hr-rpt-1/#h-hr-rpt-110) |
| Exit Interview, Full and Final Statement | Exit report | status, decision | Employee | cancelled rows removed | [H-HR-RPT-122](/kb/rules/h-hr-rpt-2/#h-hr-rpt-122) |
| Staffing Plan, Job Opening, Job Applicant, Job Offer | Recruitment report and web form | `to_date`, published flag, status | chain | no document status filter | [H-HR-RPT-195](/kb/rules/h-hr-rpt-2/#h-hr-rpt-195) |
| Vehicle Log | Vehicle report | fuel quantity, price, service rows | license plate, Employee | submitted | [H-HR-RPT-219](/kb/rules/h-hr-rpt-2/#h-hr-rpt-219) |

## Lifecycle and states

**Bank and asset requests** ([H-HR-RPT-081](/kb/rules/h-hr-rpt-1/#h-hr-rpt-081) to [H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085))

| From | Action | To | Who |
|---|---|---|---|
| none | raise | draft, Open | the employee, for themselves |
| draft, Open | edit | draft, Open | the owner |
| draft, Open | withdraw | discarded draft, shown as cancelled | the owner |
| draft, Open | approve | submitted, Approved | a user with submit permission, never the requester |
| draft, Open | reject with a reason | submitted, Rejected | same |

Approval effects belong to the request documents, not to this package.

**Employee document rows** ([H-HR-RPT-086](/kb/rules/h-hr-rpt-1/#h-hr-rpt-086) to [H-HR-RPT-089](/kb/rules/h-hr-rpt-1/#h-hr-rpt-089))

| State | Meaning | How reached |
|---|---|---|
| Missing | A required type with no row; shown only, not stored | [H-HR-RPT-068](/kb/rules/h-hr-rpt-1/#h-hr-rpt-068) |
| Pending | HR asked for it, or the person removed an upload that had a due date | [H-HR-RPT-088](/kb/rules/h-hr-rpt-1/#h-hr-rpt-088), [H-HR-RPT-089](/kb/rules/h-hr-rpt-1/#h-hr-rpt-089) |
| Submitted | Uploaded by the person, or by someone without write permission | [H-HR-RPT-086](/kb/rules/h-hr-rpt-1/#h-hr-rpt-086) |
| Verified | Verified by a manager of the record, or uploaded by one for someone else | [H-HR-RPT-086](/kb/rules/h-hr-rpt-1/#h-hr-rpt-086), [H-HR-RPT-087](/kb/rules/h-hr-rpt-1/#h-hr-rpt-087) |
| Rejected | Refused by a manager of the record | [H-HR-RPT-087](/kb/rules/h-hr-rpt-1/#h-hr-rpt-087) |

A request for a document does not clear an existing attachment or verification date ([H-HR-RPT-088](/kb/rules/h-hr-rpt-1/#h-hr-rpt-088)). Once verified, the person can no longer remove the row ([H-HR-RPT-089](/kb/rules/h-hr-rpt-1/#h-hr-rpt-089)).

## Main flows

### Opening an employee profile

1. Check that the user is a desk user permitted on the profile page ([H-HR-RPT-034](/kb/rules/h-hr-rpt-1/#h-hr-rpt-034)).
2. Resolve the employee: the given id, else the user's Active employee ([H-HR-RPT-051](/kb/rules/h-hr-rpt-1/#h-hr-rpt-051)).
3. Users with read permission on the record get the private part; others must pass the public access check ([H-HR-RPT-052](/kb/rules/h-hr-rpt-1/#h-hr-rpt-052)).
4. Return the card, the sections, the choice lists, the edit and review flags and, if entitled, the private part ([H-HR-RPT-053](/kb/rules/h-hr-rpt-1/#h-hr-rpt-053) to [H-HR-RPT-059](/kb/rules/h-hr-rpt-1/#h-hr-rpt-059)).

### Editing details and sections

1. Decide whether the user may change this record ([H-HR-RPT-070](/kb/rules/h-hr-rpt-1/#h-hr-rpt-070)).
2. Refuse any field outside the list for this user ([H-HR-RPT-027](/kb/rules/h-hr-rpt-1/#h-hr-rpt-027), [H-HR-RPT-071](/kb/rules/h-hr-rpt-1/#h-hr-rpt-071)).
3. Skip masked or unreadable fields, clean the rest and save; a new account number also sets salary mode to Bank ([H-HR-RPT-072](/kb/rules/h-hr-rpt-1/#h-hr-rpt-072) to [H-HR-RPT-074](/kb/rules/h-hr-rpt-1/#h-hr-rpt-074)).
4. Sections are replaced as a whole and only by the person ([H-HR-RPT-026](/kb/rules/h-hr-rpt-1/#h-hr-rpt-026), [H-HR-RPT-075](/kb/rules/h-hr-rpt-1/#h-hr-rpt-075) to [H-HR-RPT-078](/kb/rules/h-hr-rpt-1/#h-hr-rpt-078)).

### Requests and documents

1. Personal actions resolve the employee from the session, never from the client ([H-HR-RPT-069](/kb/rules/h-hr-rpt-1/#h-hr-rpt-069)).
2. Uploads must be the user's own unused files and are then attached ([H-HR-RPT-079](/kb/rules/h-hr-rpt-1/#h-hr-rpt-079), [H-HR-RPT-080](/kb/rules/h-hr-rpt-1/#h-hr-rpt-080)).
3. Follow the state tables above.

### Organizational chart

1. Check user type, page permission and company ([H-HR-RPT-035](/kb/rules/h-hr-rpt-1/#h-hr-rpt-035), [H-HR-RPT-091](/kb/rules/h-hr-rpt-1/#h-hr-rpt-091) to [H-HR-RPT-093](/kb/rules/h-hr-rpt-1/#h-hr-rpt-093)).
2. Open with the user's company or a fallback ([H-HR-RPT-094](/kb/rules/h-hr-rpt-1/#h-hr-rpt-094)).
3. Load roots, then children on demand, or everyone up to the size limit ([H-HR-RPT-095](/kb/rules/h-hr-rpt-1/#h-hr-rpt-095), [H-HR-RPT-096](/kb/rules/h-hr-rpt-1/#h-hr-rpt-096), [H-HR-RPT-038](/kb/rules/h-hr-rpt-1/#h-hr-rpt-038)).
4. Search, directory and path to a person ([H-HR-RPT-097](/kb/rules/h-hr-rpt-1/#h-hr-rpt-097), [H-HR-RPT-099](/kb/rules/h-hr-rpt-1/#h-hr-rpt-099), [H-HR-RPT-100](/kb/rules/h-hr-rpt-1/#h-hr-rpt-100)).

The shared employee read ignores record permissions, so the access check is the only gate ([H-HR-RPT-101](/kb/rules/h-hr-rpt-1/#h-hr-rpt-101)).

## Calculations

| Figure | How it is computed | Rules |
|---|---|---|
| Age and brackets | Completed years; five-year bands from 15, then an open band from 80 | [H-HR-RPT-045](/kb/rules/h-hr-rpt-1/#h-hr-rpt-045), [H-HR-RPT-046](/kb/rules/h-hr-rpt-1/#h-hr-rpt-046) |
| Hiring and attrition | Daily counts accumulated into period-ending buckets | [H-HR-RPT-048](/kb/rules/h-hr-rpt-1/#h-hr-rpt-048) to [H-HR-RPT-050](/kb/rules/h-hr-rpt-1/#h-hr-rpt-050) |
| Tenure | Month difference minus 1; whole years from 12 months, else months and days | [H-HR-RPT-057](/kb/rules/h-hr-rpt-1/#h-hr-rpt-057) |
| Masked bank number | Four bullets and the last 4 characters | [H-HR-RPT-061](/kb/rules/h-hr-rpt-1/#h-hr-rpt-061) |
| Retirement date | Birth date plus `retirement_age` years, 60 if unset | [H-HR-RPT-074](/kb/rules/h-hr-rpt-1/#h-hr-rpt-074) |
| Leave status and return date | Today's approved leave; next day that is neither holiday nor full leave, within 60 days | [H-HR-RPT-107](/kb/rules/h-hr-rpt-1/#h-hr-rpt-107), [H-HR-RPT-108](/kb/rules/h-hr-rpt-1/#h-hr-rpt-108) |
| Advance outstanding | Paid minus claimed plus returned | [H-HR-RPT-112](/kb/rules/h-hr-rpt-1/#h-hr-rpt-112), [H-HR-RPT-114](/kb/rules/h-hr-rpt-1/#h-hr-rpt-114) |
| Exit summary | Row counts, not distinct employees | [H-HR-RPT-126](/kb/rules/h-hr-rpt-2/#h-hr-rpt-126) |
| Utilisation (timesheets) | Capacity is standard hours times day span; holidays not removed; untracked floored at 0 | [H-HR-RPT-132](/kb/rules/h-hr-rpt-2/#h-hr-rpt-132), [H-HR-RPT-134](/kb/rules/h-hr-rpt-2/#h-hr-rpt-134), [H-HR-RPT-135](/kb/rules/h-hr-rpt-2/#h-hr-rpt-135) |
| Leave balance | closing = allocated + opening - (expired + taken) | [H-HR-RPT-142](/kb/rules/h-hr-rpt-2/#h-hr-rpt-142) to [H-HR-RPT-149](/kb/rules/h-hr-rpt-2/#h-hr-rpt-149) |
| Remaining leave (summary) | Balance of each allocation in force on the date | [H-HR-RPT-154](/kb/rules/h-hr-rpt-2/#h-hr-rpt-154), [H-HR-RPT-155](/kb/rules/h-hr-rpt-2/#h-hr-rpt-155) |
| Attendance totals | Half days split into two halves of 0.5; holidays and unmarked days from dates without attendance | [H-HR-RPT-179](/kb/rules/h-hr-rpt-2/#h-hr-rpt-179) to [H-HR-RPT-181](/kb/rules/h-hr-rpt-2/#h-hr-rpt-181) |
| Profit | u = billed hours / (working days x standard hours); profit = invoice total - pay x u | [H-HR-RPT-190](/kb/rules/h-hr-rpt-2/#h-hr-rpt-190) |
| Late and early duration | Against shift start or end, adjusted by grace | [H-HR-RPT-208](/kb/rules/h-hr-rpt-2/#h-hr-rpt-208), [H-HR-RPT-209](/kb/rules/h-hr-rpt-2/#h-hr-rpt-209) |
| Unpaid claim amount | Sum of non-delinked payment ledger amounts per claim | [H-HR-RPT-216](/kb/rules/h-hr-rpt-2/#h-hr-rpt-216) |
| Vehicle expense | Fuel quantity x price, plus service rows | [H-HR-RPT-219](/kb/rules/h-hr-rpt-2/#h-hr-rpt-219), [H-HR-RPT-221](/kb/rules/h-hr-rpt-2/#h-hr-rpt-221) |

Rounding differs by report: System Settings `float_precision` defaults to 0 in the leave balance report ([H-HR-RPT-139](/kb/rules/h-hr-rpt-2/#h-hr-rpt-139)) but to 2 in the leave summary, profitability and shift attendance ([H-HR-RPT-155](/kb/rules/h-hr-rpt-2/#h-hr-rpt-155), [H-HR-RPT-190](/kb/rules/h-hr-rpt-2/#h-hr-rpt-190), [H-HR-RPT-210](/kb/rules/h-hr-rpt-2/#h-hr-rpt-210)). Timesheet utilisation always uses 2 decimals ([H-HR-RPT-134](/kb/rules/h-hr-rpt-2/#h-hr-rpt-134)).

## Ledger postings

None. The package posts nothing to the general, stock, payment, leave or other ledgers. It reads the leave ledger ([H-HR-RPT-141](/kb/rules/h-hr-rpt-2/#h-hr-rpt-141)) and the payment ledger ([H-HR-RPT-216](/kb/rules/h-hr-rpt-2/#h-hr-rpt-216)).

| Ledger | Debit | Credit | Amount | Rules |
|---|---|---|---|---|
| none | - | - | - | - |

## Validations by document

| Area | Refusals | Rules |
|---|---|---|
| Employee profile access | Not a desk user or no page permission; no employee id; unknown employee; public view not allowed | [H-HR-RPT-034](/kb/rules/h-hr-rpt-1/#h-hr-rpt-034), [H-HR-RPT-051](/kb/rules/h-hr-rpt-1/#h-hr-rpt-051), [H-HR-RPT-052](/kb/rules/h-hr-rpt-1/#h-hr-rpt-052) |
| Profile details | Not a set of fields; field not permitted or not on the definition; bad option, link, department company, whole number, email or phone | [H-HR-RPT-027](/kb/rules/h-hr-rpt-1/#h-hr-rpt-027), [H-HR-RPT-033](/kb/rules/h-hr-rpt-1/#h-hr-rpt-033), [H-HR-RPT-071](/kb/rules/h-hr-rpt-1/#h-hr-rpt-071), [H-HR-RPT-073](/kb/rules/h-hr-rpt-1/#h-hr-rpt-073), [H-HR-RPT-074](/kb/rules/h-hr-rpt-1/#h-hr-rpt-074) |
| Profile sections | Not a list; more than 20; unknown type; link not http or https | [H-HR-RPT-026](/kb/rules/h-hr-rpt-1/#h-hr-rpt-026), [H-HR-RPT-075](/kb/rules/h-hr-rpt-1/#h-hr-rpt-075) to [H-HR-RPT-077](/kb/rules/h-hr-rpt-1/#h-hr-rpt-077) |
| Uploads | File is not the user's own unattached upload | [H-HR-RPT-079](/kb/rules/h-hr-rpt-1/#h-hr-rpt-079) |
| Bank Details Change Request and Asset Request | Wrong values, type or status; not the owner; self-review; rejection without reason | [H-HR-RPT-029](/kb/rules/h-hr-rpt-1/#h-hr-rpt-029), [H-HR-RPT-081](/kb/rules/h-hr-rpt-1/#h-hr-rpt-081) to [H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085) |
| Bank number reveal | Request of another employee; no read permission | [H-HR-RPT-066](/kb/rules/h-hr-rpt-1/#h-hr-rpt-066) |
| Employee documents | No write permission; own document review; bad status; no attachment; removal not allowed | [H-HR-RPT-069](/kb/rules/h-hr-rpt-1/#h-hr-rpt-069), [H-HR-RPT-070](/kb/rules/h-hr-rpt-1/#h-hr-rpt-070), [H-HR-RPT-087](/kb/rules/h-hr-rpt-1/#h-hr-rpt-087), [H-HR-RPT-089](/kb/rules/h-hr-rpt-1/#h-hr-rpt-089) |
| Organizational chart | User type, page or company not allowed; more than 1000 active employees | [H-HR-RPT-035](/kb/rules/h-hr-rpt-1/#h-hr-rpt-035), [H-HR-RPT-038](/kb/rules/h-hr-rpt-1/#h-hr-rpt-038), [H-HR-RPT-091](/kb/rules/h-hr-rpt-1/#h-hr-rpt-091), [H-HR-RPT-096](/kb/rules/h-hr-rpt-1/#h-hr-rpt-096) |
| Reports | Company missing; bad date order; missing standard working hours; zero working days; attendance filter checks | [H-HR-RPT-116](/kb/rules/h-hr-rpt-1/#h-hr-rpt-116), [H-HR-RPT-120](/kb/rules/h-hr-rpt-1/#h-hr-rpt-120), [H-HR-RPT-127](/kb/rules/h-hr-rpt-2/#h-hr-rpt-127), [H-HR-RPT-137](/kb/rules/h-hr-rpt-2/#h-hr-rpt-137), [H-HR-RPT-162](/kb/rules/h-hr-rpt-2/#h-hr-rpt-162), [H-HR-RPT-190](/kb/rules/h-hr-rpt-2/#h-hr-rpt-190), [H-HR-RPT-191](/kb/rules/h-hr-rpt-2/#h-hr-rpt-191) |
| Browser only | Attendance date range above 90 days (the server checks it too, [H-HR-RPT-162](/kb/rules/h-hr-rpt-2/#h-hr-rpt-162)); resume link warning (not blocking, no server check) | [H-HR-RPT-017](/kb/rules/h-hr-rpt-1/#h-hr-rpt-017), [H-HR-RPT-224](/kb/rules/h-hr-rpt-2/#h-hr-rpt-224) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| HR Settings `show_org_chart_to_all_employees` | Lets ordinary employees see their own company's chart | [H-HR-RPT-092](/kb/rules/h-hr-rpt-1/#h-hr-rpt-092), [H-HR-RPT-094](/kb/rules/h-hr-rpt-1/#h-hr-rpt-094) |
| HR Settings `send_birthday_reminders` | Celebration flag in the directory; birthday day and month on public cards | [H-HR-RPT-040](/kb/rules/h-hr-rpt-1/#h-hr-rpt-040), [H-HR-RPT-056](/kb/rules/h-hr-rpt-1/#h-hr-rpt-056), [H-HR-RPT-098](/kb/rules/h-hr-rpt-1/#h-hr-rpt-098) |
| HR Settings `send_work_anniversary_reminders` | Work anniversary flag | [H-HR-RPT-040](/kb/rules/h-hr-rpt-1/#h-hr-rpt-040), [H-HR-RPT-098](/kb/rules/h-hr-rpt-1/#h-hr-rpt-098) |
| HR Settings `retirement_age` | Retirement date when birth date changes (default 60) | [H-HR-RPT-074](/kb/rules/h-hr-rpt-1/#h-hr-rpt-074) |
| HR Settings `standard_working_hours` | Required daily capacity for utilisation and profitability | [H-HR-RPT-127](/kb/rules/h-hr-rpt-2/#h-hr-rpt-127), [H-HR-RPT-134](/kb/rules/h-hr-rpt-2/#h-hr-rpt-134), [H-HR-RPT-191](/kb/rules/h-hr-rpt-2/#h-hr-rpt-191) |
| System Settings `float_precision` | Rounding of report figures | [H-HR-RPT-139](/kb/rules/h-hr-rpt-2/#h-hr-rpt-139), [H-HR-RPT-155](/kb/rules/h-hr-rpt-2/#h-hr-rpt-155), [H-HR-RPT-190](/kb/rules/h-hr-rpt-2/#h-hr-rpt-190), [H-HR-RPT-210](/kb/rules/h-hr-rpt-2/#h-hr-rpt-210) |

## Scheduled and background work

No scheduled or background job points into this package (no matching entry in the application's event wiring). The reminder switches above only decide what the pages show.

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_data` (employees_by_age) | Age chart | [H-HR-RPT-044](/kb/rules/h-hr-rpt-1/#h-hr-rpt-044) |
| `get_data` (hiring_vs_attrition_count) | Hiring and attrition chart | [H-HR-RPT-047](/kb/rules/h-hr-rpt-1/#h-hr-rpt-047) |
| `get_profile` | Open a profile | [H-HR-RPT-051](/kb/rules/h-hr-rpt-1/#h-hr-rpt-051) |
| `get_bank_number` | Reveal a whole account number, logged | [H-HR-RPT-066](/kb/rules/h-hr-rpt-1/#h-hr-rpt-066) |
| `save_details` | Change detail fields | [H-HR-RPT-027](/kb/rules/h-hr-rpt-1/#h-hr-rpt-027), [H-HR-RPT-033](/kb/rules/h-hr-rpt-1/#h-hr-rpt-033), [H-HR-RPT-071](/kb/rules/h-hr-rpt-1/#h-hr-rpt-071), [H-HR-RPT-072](/kb/rules/h-hr-rpt-1/#h-hr-rpt-072) |
| `save_sections` | Replace own profile sections | [H-HR-RPT-026](/kb/rules/h-hr-rpt-1/#h-hr-rpt-026), [H-HR-RPT-075](/kb/rules/h-hr-rpt-1/#h-hr-rpt-075) |
| `request_bank_details_change` | Raise or edit a bank request | [H-HR-RPT-081](/kb/rules/h-hr-rpt-1/#h-hr-rpt-081) |
| `request_asset` | Raise or edit an asset request | [H-HR-RPT-082](/kb/rules/h-hr-rpt-1/#h-hr-rpt-082) |
| `withdraw_request` | Discard own open request | [H-HR-RPT-083](/kb/rules/h-hr-rpt-1/#h-hr-rpt-083) |
| `review_request` | Approve or reject | [H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085) |
| `upload_document`, `review_document`, `request_document`, `remove_document` | Document handling | [H-HR-RPT-086](/kb/rules/h-hr-rpt-1/#h-hr-rpt-086) to [H-HR-RPT-089](/kb/rules/h-hr-rpt-1/#h-hr-rpt-089) |
| `get_chart_context`, `get_children`, `get_all_nodes`, `get_directory`, `search_employees`, `get_path` | Organizational chart | [H-HR-RPT-094](/kb/rules/h-hr-rpt-1/#h-hr-rpt-094) to [H-HR-RPT-100](/kb/rules/h-hr-rpt-1/#h-hr-rpt-100) |
| `get_attendance_years` | Year filter choices, no permission filter | [H-HR-RPT-186](/kb/rules/h-hr-rpt-2/#h-hr-rpt-186) |
| job application web form context | Title of a published opening, without login | [H-HR-RPT-223](/kb/rules/h-hr-rpt-2/#h-hr-rpt-223) |

## India-specific behaviour

The only India item is the `ifsc_code` bank field, added by the India regional setup. It appears on the profile only when the Employee definition has it ([H-HR-RPT-032](/kb/rules/h-hr-rpt-1/#h-hr-rpt-032), [H-HR-RPT-060](/kb/rules/h-hr-rpt-1/#h-hr-rpt-060)), and can be requested or edited with the other bank fields ([H-HR-RPT-071](/kb/rules/h-hr-rpt-1/#h-hr-rpt-071), [H-HR-RPT-081](/kb/rules/h-hr-rpt-1/#h-hr-rpt-081)).

## Reports

Charts from dashboard sources:

| Chart | Question | Filters | Output | Rules |
|---|---|---|---|---|
| Employees by Age | How are Active employees spread by age? | company | head count per age band | [H-HR-RPT-001](/kb/rules/h-hr-rpt-1/#h-hr-rpt-001), [H-HR-RPT-044](/kb/rules/h-hr-rpt-1/#h-hr-rpt-044) to [H-HR-RPT-046](/kb/rules/h-hr-rpt-1/#h-hr-rpt-046) |
| Hiring vs Attrition Count | How many joined and left per period? | company, from and to dates, interval | two series | [H-HR-RPT-002](/kb/rules/h-hr-rpt-1/#h-hr-rpt-002), [H-HR-RPT-047](/kb/rules/h-hr-rpt-1/#h-hr-rpt-047) to [H-HR-RPT-050](/kb/rules/h-hr-rpt-1/#h-hr-rpt-050) |

### Appraisal Overview
- Answers: how appraisals scored. Filters: company (required), cycle, employee, department, designation ([H-HR-RPT-003](/kb/rules/h-hr-rpt-1/#h-hr-rpt-003)).
- Columns: employee, name, designation, cycle, appraisal, feedback count, average feedback, goal, self and final scores, department ([H-HR-RPT-109](/kb/rules/h-hr-rpt-1/#h-hr-rpt-109)).
- Goal score is `total_score`; feedback count is submitted feedback records ([H-HR-RPT-110](/kb/rules/h-hr-rpt-1/#h-hr-rpt-110)). The chart takes the first 10 rows, ordered by cycle then score ([H-HR-RPT-111](/kb/rules/h-hr-rpt-1/#h-hr-rpt-111)).

### Employee Advance Summary
- Answers: what advances are outstanding. Filters: company, employee, dates, status, departments, branches, advance accounts, grouping ([H-HR-RPT-004](/kb/rules/h-hr-rpt-1/#h-hr-rpt-004), [H-HR-RPT-115](/kb/rules/h-hr-rpt-1/#h-hr-rpt-115)).
- Columns ([H-HR-RPT-113](/kb/rules/h-hr-rpt-1/#h-hr-rpt-113)): title, employee, advance account, department, branch, company, posting date, advance, paid, claimed, returned, outstanding, status, currency.
- Outstanding and grouped totals: [H-HR-RPT-112](/kb/rules/h-hr-rpt-1/#h-hr-rpt-112), [H-HR-RPT-114](/kb/rules/h-hr-rpt-1/#h-hr-rpt-114). Totals mix currencies without conversion.

### Employee Analytics
- Answers: who works here by branch, grade, department, designation or employment type. Filters: company, parameter ([H-HR-RPT-005](/kb/rules/h-hr-rpt-1/#h-hr-rpt-005)).
- Columns: employee, name, birth date, branch, department, designation, gender, company ([H-HR-RPT-116](/kb/rules/h-hr-rpt-1/#h-hr-rpt-116), [H-HR-RPT-117](/kb/rules/h-hr-rpt-1/#h-hr-rpt-117)).
- Donut of counts per value plus Not Set ([H-HR-RPT-118](/kb/rules/h-hr-rpt-1/#h-hr-rpt-118), [H-HR-RPT-119](/kb/rules/h-hr-rpt-1/#h-hr-rpt-119)).

### Employee Birthday
- Answers: whose birthday is in a month. Filters: company, month ([H-HR-RPT-006](/kb/rules/h-hr-rpt-1/#h-hr-rpt-006)).
- Columns: id, name, birth date, branch, department, designation, gender, company; unsorted ([H-HR-RPT-120](/kb/rules/h-hr-rpt-1/#h-hr-rpt-120)).

### Employee Exits
- Answers: who is leaving and what exit work is open. Filters: [H-HR-RPT-007](/kb/rules/h-hr-rpt-1/#h-hr-rpt-007), [H-HR-RPT-123](/kb/rules/h-hr-rpt-2/#h-hr-rpt-123), [H-HR-RPT-124](/kb/rules/h-hr-rpt-2/#h-hr-rpt-124).
- Columns: employee, name, joining and relieving dates, exit interview, interview status, decision, full and final statement, department, designation, manager ([H-HR-RPT-121](/kb/rules/h-hr-rpt-2/#h-hr-rpt-121)).
- Row selection, including the loss of employees whose only interview or statement is cancelled ([H-HR-RPT-122](/kb/rules/h-hr-rpt-2/#h-hr-rpt-122)). Decision donut and counts ([H-HR-RPT-125](/kb/rules/h-hr-rpt-2/#h-hr-rpt-125), [H-HR-RPT-126](/kb/rules/h-hr-rpt-2/#h-hr-rpt-126)).

### Employee Hours Utilization Based On Timesheet
- Answers: how much of capacity was logged and billed. Filters: company, dates, employee, department, project ([H-HR-RPT-008](/kb/rules/h-hr-rpt-1/#h-hr-rpt-008), [H-HR-RPT-130](/kb/rules/h-hr-rpt-2/#h-hr-rpt-130)).
- Columns: employee, department, total, billed, non-billed, untracked hours, two utilisation percentages ([H-HR-RPT-128](/kb/rules/h-hr-rpt-2/#h-hr-rpt-128), [H-HR-RPT-134](/kb/rules/h-hr-rpt-2/#h-hr-rpt-134)).
- Rows [H-HR-RPT-129](/kb/rules/h-hr-rpt-2/#h-hr-rpt-129), [H-HR-RPT-131](/kb/rules/h-hr-rpt-2/#h-hr-rpt-131) to [H-HR-RPT-133](/kb/rules/h-hr-rpt-2/#h-hr-rpt-133); summary [H-HR-RPT-135](/kb/rules/h-hr-rpt-2/#h-hr-rpt-135); chart of the first 30 rows [H-HR-RPT-136](/kb/rules/h-hr-rpt-2/#h-hr-rpt-136).

### Employee Information
A report builder definition with no script; the package's rules describe no behaviour for it.

### Employee Leave Balance
- Answers: opening, allocated, taken, expired and closing leave per type and employee. Filters: dates, company, employee, department, status, consolidation ([H-HR-RPT-009](/kb/rules/h-hr-rpt-1/#h-hr-rpt-009), [H-HR-RPT-010](/kb/rules/h-hr-rpt-1/#h-hr-rpt-010), [H-HR-RPT-138](/kb/rules/h-hr-rpt-2/#h-hr-rpt-138)).
- Rows [H-HR-RPT-139](/kb/rules/h-hr-rpt-2/#h-hr-rpt-139) to [H-HR-RPT-141](/kb/rules/h-hr-rpt-2/#h-hr-rpt-141); figures [H-HR-RPT-142](/kb/rules/h-hr-rpt-2/#h-hr-rpt-142) to [H-HR-RPT-149](/kb/rules/h-hr-rpt-2/#h-hr-rpt-149).
- The chart has data only when an employee is filtered ([H-HR-RPT-150](/kb/rules/h-hr-rpt-2/#h-hr-rpt-150), [H-HR-RPT-151](/kb/rules/h-hr-rpt-2/#h-hr-rpt-151)).

### Employee Leave Balance Summary
- Answers: remaining leave per type for each employee on a date. Filters: date, company, employee, department, status ([H-HR-RPT-011](/kb/rules/h-hr-rpt-1/#h-hr-rpt-011), [H-HR-RPT-153](/kb/rules/h-hr-rpt-2/#h-hr-rpt-153)).
- Columns: id, name, department, one per Leave Type ([H-HR-RPT-152](/kb/rules/h-hr-rpt-2/#h-hr-rpt-152)); figures [H-HR-RPT-154](/kb/rules/h-hr-rpt-2/#h-hr-rpt-154), [H-HR-RPT-155](/kb/rules/h-hr-rpt-2/#h-hr-rpt-155).

### Employees working on a holiday
- Answers: who attended on a holiday or weekly off. Filters: dates, company, holiday list, department ([H-HR-RPT-012](/kb/rules/h-hr-rpt-1/#h-hr-rpt-012)).
- Columns: employee, name, date, status, holiday description ([H-HR-RPT-156](/kb/rules/h-hr-rpt-2/#h-hr-rpt-156)); selection [H-HR-RPT-157](/kb/rules/h-hr-rpt-2/#h-hr-rpt-157), [H-HR-RPT-158](/kb/rules/h-hr-rpt-2/#h-hr-rpt-158).

### Leave Ledger
- Answers: which leave ledger entries exist. Filters and colouring: [H-HR-RPT-013](/kb/rules/h-hr-rpt-1/#h-hr-rpt-013), [H-HR-RPT-014](/kb/rules/h-hr-rpt-1/#h-hr-rpt-014), [H-HR-RPT-160](/kb/rules/h-hr-rpt-2/#h-hr-rpt-160).
- Columns: [H-HR-RPT-159](/kb/rules/h-hr-rpt-2/#h-hr-rpt-159). A total row appears only under the conditions of [H-HR-RPT-161](/kb/rules/h-hr-rpt-2/#h-hr-rpt-161).

### Monthly Attendance Sheet
- Answers: attendance per employee per day, or summarised. Filters: [H-HR-RPT-015](/kb/rules/h-hr-rpt-1/#h-hr-rpt-015) to [H-HR-RPT-019](/kb/rules/h-hr-rpt-1/#h-hr-rpt-019), [H-HR-RPT-162](/kb/rules/h-hr-rpt-2/#h-hr-rpt-162), [H-HR-RPT-186](/kb/rules/h-hr-rpt-2/#h-hr-rpt-186).
- Codes and legend: [H-HR-RPT-042](/kb/rules/h-hr-rpt-1/#h-hr-rpt-042), [H-HR-RPT-164](/kb/rules/h-hr-rpt-2/#h-hr-rpt-164). Columns: [H-HR-RPT-043](/kb/rules/h-hr-rpt-1/#h-hr-rpt-043), [H-HR-RPT-165](/kb/rules/h-hr-rpt-2/#h-hr-rpt-165) to [H-HR-RPT-167](/kb/rules/h-hr-rpt-2/#h-hr-rpt-167).
- Period: [H-HR-RPT-168](/kb/rules/h-hr-rpt-2/#h-hr-rpt-168) to [H-HR-RPT-170](/kb/rules/h-hr-rpt-2/#h-hr-rpt-170), [H-HR-RPT-176](/kb/rules/h-hr-rpt-2/#h-hr-rpt-176).
- Data and rows: [H-HR-RPT-163](/kb/rules/h-hr-rpt-2/#h-hr-rpt-163), [H-HR-RPT-171](/kb/rules/h-hr-rpt-2/#h-hr-rpt-171) to [H-HR-RPT-175](/kb/rules/h-hr-rpt-2/#h-hr-rpt-175), [H-HR-RPT-177](/kb/rules/h-hr-rpt-2/#h-hr-rpt-177), [H-HR-RPT-178](/kb/rules/h-hr-rpt-2/#h-hr-rpt-178).
- Cells and totals: [H-HR-RPT-179](/kb/rules/h-hr-rpt-2/#h-hr-rpt-179) to [H-HR-RPT-185](/kb/rules/h-hr-rpt-2/#h-hr-rpt-185). Chart: [H-HR-RPT-187](/kb/rules/h-hr-rpt-2/#h-hr-rpt-187).

### Project Profitability
- Answers: invoice amount against salary cost used on billed timesheets. Filters: company, dates, customer, employee, project ([H-HR-RPT-020](/kb/rules/h-hr-rpt-1/#h-hr-rpt-020)).
- Only timesheets on both a salary slip and a sales invoice count, and whole invoice and pay amounts repeat per timesheet ([H-HR-RPT-189](/kb/rules/h-hr-rpt-2/#h-hr-rpt-189)).
- Columns [H-HR-RPT-193](/kb/rules/h-hr-rpt-2/#h-hr-rpt-193); figures [H-HR-RPT-188](/kb/rules/h-hr-rpt-2/#h-hr-rpt-188), [H-HR-RPT-190](/kb/rules/h-hr-rpt-2/#h-hr-rpt-190), [H-HR-RPT-191](/kb/rules/h-hr-rpt-2/#h-hr-rpt-191); chart [H-HR-RPT-192](/kb/rules/h-hr-rpt-2/#h-hr-rpt-192).

### Recruitment Analytics
- Answers: progress from staffing plan to offer. Filters: company, date ([H-HR-RPT-021](/kb/rules/h-hr-rpt-1/#h-hr-rpt-021)).
- Columns [H-HR-RPT-194](/kb/rules/h-hr-rpt-2/#h-hr-rpt-194); tree [H-HR-RPT-195](/kb/rules/h-hr-rpt-2/#h-hr-rpt-195) to [H-HR-RPT-201](/kb/rules/h-hr-rpt-2/#h-hr-rpt-201). Only the first offer per applicant shows.

### Shift Attendance
- Answers: attendance against shift times. Filters: [H-HR-RPT-022](/kb/rules/h-hr-rpt-1/#h-hr-rpt-022), [H-HR-RPT-204](/kb/rules/h-hr-rpt-2/#h-hr-rpt-204); highlighting [H-HR-RPT-023](/kb/rules/h-hr-rpt-1/#h-hr-rpt-023).
- Columns [H-HR-RPT-202](/kb/rules/h-hr-rpt-2/#h-hr-rpt-202); assembly [H-HR-RPT-203](/kb/rules/h-hr-rpt-2/#h-hr-rpt-203), [H-HR-RPT-205](/kb/rules/h-hr-rpt-2/#h-hr-rpt-205) to [H-HR-RPT-207](/kb/rules/h-hr-rpt-2/#h-hr-rpt-207).
- Durations and display [H-HR-RPT-208](/kb/rules/h-hr-rpt-2/#h-hr-rpt-208) to [H-HR-RPT-212](/kb/rules/h-hr-rpt-2/#h-hr-rpt-212); summary and chart [H-HR-RPT-213](/kb/rules/h-hr-rpt-2/#h-hr-rpt-213), [H-HR-RPT-214](/kb/rules/h-hr-rpt-2/#h-hr-rpt-214).

### Unpaid Expense Claim
- Answers: which claims are still owed. Filters: company, employee, department, branch, grouping ([H-HR-RPT-024](/kb/rules/h-hr-rpt-1/#h-hr-rpt-024)).
- Columns: employee, name, claim, posting date, company, department, branch, sanctioned, paid, outstanding ([H-HR-RPT-215](/kb/rules/h-hr-rpt-2/#h-hr-rpt-215)); selection and grouping [H-HR-RPT-216](/kb/rules/h-hr-rpt-2/#h-hr-rpt-216), [H-HR-RPT-217](/kb/rules/h-hr-rpt-2/#h-hr-rpt-217).

### Vehicle Expenses
- Answers: fuel and service cost by vehicle log. Filters: basis, fiscal year or dates, vehicle, employee ([H-HR-RPT-025](/kb/rules/h-hr-rpt-1/#h-hr-rpt-025), [H-HR-RPT-220](/kb/rules/h-hr-rpt-2/#h-hr-rpt-220)).
- Columns [H-HR-RPT-218](/kb/rules/h-hr-rpt-2/#h-hr-rpt-218); figures [H-HR-RPT-219](/kb/rules/h-hr-rpt-2/#h-hr-rpt-219), [H-HR-RPT-221](/kb/rules/h-hr-rpt-2/#h-hr-rpt-221); monthly chart [H-HR-RPT-222](/kb/rules/h-hr-rpt-2/#h-hr-rpt-222).

## Porting notes

**Permissions are uneven; decide each deliberately.**
- No record permission condition: Leave Ledger ([H-HR-RPT-160](/kb/rules/h-hr-rpt-2/#h-hr-rpt-160)), attendance sheet employees and summary totals ([H-HR-RPT-174](/kb/rules/h-hr-rpt-2/#h-hr-rpt-174), [H-HR-RPT-181](/kb/rules/h-hr-rpt-2/#h-hr-rpt-181), [H-HR-RPT-184](/kb/rules/h-hr-rpt-2/#h-hr-rpt-184)), attendance years ([H-HR-RPT-186](/kb/rules/h-hr-rpt-2/#h-hr-rpt-186)), profitability ([H-HR-RPT-189](/kb/rules/h-hr-rpt-2/#h-hr-rpt-189)), unpaid claims ([H-HR-RPT-216](/kb/rules/h-hr-rpt-2/#h-hr-rpt-216)), vehicle logs ([H-HR-RPT-219](/kb/rules/h-hr-rpt-2/#h-hr-rpt-219)), chart employee reads ([H-HR-RPT-101](/kb/rules/h-hr-rpt-1/#h-hr-rpt-101), [H-HR-RPT-104](/kb/rules/h-hr-rpt-1/#h-hr-rpt-104)).
- The attendance sheet's record read does apply one ([H-HR-RPT-172](/kb/rules/h-hr-rpt-2/#h-hr-rpt-172)).
- Profile saves by the person bypass permission checks and rely on the field list and change tracking ([H-HR-RPT-072](/kb/rules/h-hr-rpt-1/#h-hr-rpt-072)). Uploads are re-attached by writing the File record directly ([H-HR-RPT-080](/kb/rules/h-hr-rpt-1/#h-hr-rpt-080)).

**Framework assumptions.** Draft, submitted and cancelled states and draft discard ([H-HR-RPT-083](/kb/rules/h-hr-rpt-1/#h-hr-rpt-083), [H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085)); field level and masked read permission ([H-HR-RPT-059](/kb/rules/h-hr-rpt-1/#h-hr-rpt-059), [H-HR-RPT-072](/kb/rules/h-hr-rpt-1/#h-hr-rpt-072)); permission-filtered list queries and user permissions ([H-HR-RPT-093](/kb/rules/h-hr-rpt-1/#h-hr-rpt-093), [H-HR-RPT-140](/kb/rules/h-hr-rpt-2/#h-hr-rpt-140)); a chart cache wrapper ([H-HR-RPT-044](/kb/rules/h-hr-rpt-1/#h-hr-rpt-044)).

**Behaviour that looks fragile.**
- Leave reports preset dates from the first returned leave period ([H-HR-RPT-010](/kb/rules/h-hr-rpt-1/#h-hr-rpt-010), [H-HR-RPT-014](/kb/rules/h-hr-rpt-1/#h-hr-rpt-014)).
- The attendance filter flags change only when the basis changes ([H-HR-RPT-016](/kb/rules/h-hr-rpt-1/#h-hr-rpt-016)).
- The leave summary filters Employee on a field named `employee` ([H-HR-RPT-153](/kb/rules/h-hr-rpt-2/#h-hr-rpt-153)).
- The appraisal chart is not a top ten ([H-HR-RPT-111](/kb/rules/h-hr-rpt-1/#h-hr-rpt-111)).
- A grouped attendance sheet drops employees with an empty group value ([H-HR-RPT-171](/kb/rules/h-hr-rpt-2/#h-hr-rpt-171)).
- Unmarked days include future dates and ignore relieving dates ([H-HR-RPT-180](/kb/rules/h-hr-rpt-2/#h-hr-rpt-180)).
- The hiring series has no status filter ([H-HR-RPT-048](/kb/rules/h-hr-rpt-1/#h-hr-rpt-048)).
- Staffing plans, offers and openings are not filtered by document status ([H-HR-RPT-196](/kb/rules/h-hr-rpt-2/#h-hr-rpt-196), [H-HR-RPT-199](/kb/rules/h-hr-rpt-2/#h-hr-rpt-199)).

**Performance.** The organizational chart reads have no row limit; only opening everyone is capped ([H-HR-RPT-041](/kb/rules/h-hr-rpt-1/#h-hr-rpt-041), [H-HR-RPT-096](/kb/rules/h-hr-rpt-1/#h-hr-rpt-096), [H-HR-RPT-101](/kb/rules/h-hr-rpt-1/#h-hr-rpt-101)). Leave balance and leave summary compute per employee and leave type ([H-HR-RPT-139](/kb/rules/h-hr-rpt-2/#h-hr-rpt-139), [H-HR-RPT-154](/kb/rules/h-hr-rpt-2/#h-hr-rpt-154)). Holiday resolution is built per employee and date range ([H-HR-RPT-157](/kb/rules/h-hr-rpt-2/#h-hr-rpt-157), [H-HR-RPT-158](/kb/rules/h-hr-rpt-2/#h-hr-rpt-158), [H-HR-RPT-175](/kb/rules/h-hr-rpt-2/#h-hr-rpt-175)).

## Open questions

- How the framework computes permission-filtered lists, month differences, phone and email validation, draft discard and the chart cache was not traced ([H-HR-RPT-044](/kb/rules/h-hr-rpt-1/#h-hr-rpt-044), [H-HR-RPT-057](/kb/rules/h-hr-rpt-1/#h-hr-rpt-057), [H-HR-RPT-074](/kb/rules/h-hr-rpt-1/#h-hr-rpt-074), [H-HR-RPT-083](/kb/rules/h-hr-rpt-1/#h-hr-rpt-083)).
- The period-ending helper of the hiring chart was not read beyond its use ([H-HR-RPT-049](/kb/rules/h-hr-rpt-1/#h-hr-rpt-049)).
- Whether the leave summary's employee filter works is not established ([H-HR-RPT-153](/kb/rules/h-hr-rpt-2/#h-hr-rpt-153)).
- The effect of approving a bank or asset request belongs to those documents ([H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085)).
- The profitability currency column is never filled, so money formatting is left to the framework ([H-HR-RPT-193](/kb/rules/h-hr-rpt-2/#h-hr-rpt-193)).
- Half day statuses are renamed on read and not charted as half days; intent unknown ([H-HR-RPT-172](/kb/rules/h-hr-rpt-2/#h-hr-rpt-172), [H-HR-RPT-187](/kb/rules/h-hr-rpt-2/#h-hr-rpt-187)).
- Whether the missing permission condition on summarised attendance queries is intended is unknown ([H-HR-RPT-181](/kb/rules/h-hr-rpt-2/#h-hr-rpt-181)).
- Framework behaviour of permission condition builders, the period list of the vehicle chart and duration formatting was not traced ([H-HR-RPT-208](/kb/rules/h-hr-rpt-2/#h-hr-rpt-208), [H-HR-RPT-222](/kb/rules/h-hr-rpt-2/#h-hr-rpt-222)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/h-hr-rpt-1/) | H-HR-RPT-001 to H-HR-RPT-120 |
| [Part 2](/kb/rules/h-hr-rpt-2/) | H-HR-RPT-121 to H-HR-RPT-224 |
