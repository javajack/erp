---
title: "Recruitment, appraisal, training and remaining HR documents"
description: "What the frappe/hrms code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 5
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/hrms` at commit `e1cfb4c16c63` (4,243 lines of logic in 127 files). **464 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **28 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter covers the HRMS records that take a person from a staffing need to an appointment letter, then measure performance, run training, and hold smaller HR records: grievances, referrals, employee documents, notifications and the HR Settings record. It defines 57 document types. None of the rules in this package posts to a general, stock, payment, tax or leave ledger. No rule is specific to India, and the package has no report of its own. The package name includes the source file areas, so a few rules concern browser forms whose document type lives elsewhere (Interview Round, Employee Promotion, Employee Transfer).

## Entities

"Sub" means submittable (draft, submitted, cancelled). "Child" means rows that exist only inside a parent record. Field lists and role rights are in the rules named in the last column.

### Recruitment

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
| --- | --- | --- | --- | --- | --- |
| Staffing Plan | Hiring budget for a period | company, department, from and to dates, total budget | rows of Staffing Plan Detail | Sub | [H-RECRUIT-PERF-134](/kb/rules/h-recruit-perf-2/#h-recruit-perf-134) to [H-RECRUIT-PERF-136](/kb/rules/h-recruit-perf-2/#h-recruit-perf-136) |
| Staffing Plan Detail | One designation in a plan | vacancies, cost per position, current count and openings | Designation | Child | [H-RECRUIT-PERF-137](/kb/rules/h-recruit-perf-2/#h-recruit-perf-137), [H-RECRUIT-PERF-138](/kb/rules/h-recruit-perf-2/#h-recruit-perf-138) |
| Job Requisition | A request to fill positions | designation, positions, compensation, status, requester | Job Opening | not Sub | [H-RECRUIT-PERF-118](/kb/rules/h-recruit-perf-1/#h-recruit-perf-118) to [H-RECRUIT-PERF-121](/kb/rules/h-recruit-perf-2/#h-recruit-perf-121) |
| Job Opening | A vacancy, optionally public | company, designation, status, publish, route, closing dates | Staffing Plan, Job Requisition | not Sub | [H-RECRUIT-PERF-108](/kb/rules/h-recruit-perf-1/#h-recruit-perf-108) to [H-RECRUIT-PERF-113](/kb/rules/h-recruit-perf-1/#h-recruit-perf-113) |
| Job Opening Template | Reusable opening content | designation, location, salary range | Job Opening | not Sub | [H-RECRUIT-PERF-114](/kb/rules/h-recruit-perf-1/#h-recruit-perf-114) to [H-RECRUIT-PERF-117](/kb/rules/h-recruit-perf-1/#h-recruit-perf-117) |
| Job Applicant | A candidate | email, status, opening, source, rating | Job Opening, Employee Referral | not Sub | [H-RECRUIT-PERF-089](/kb/rules/h-recruit-perf-1/#h-recruit-perf-089) to [H-RECRUIT-PERF-093](/kb/rules/h-recruit-perf-1/#h-recruit-perf-093) |
| Job Applicant Source | Where applicants come from | name, details | Job Applicant | not Sub | [H-RECRUIT-PERF-094](/kb/rules/h-recruit-perf-1/#h-recruit-perf-094), [H-RECRUIT-PERF-095](/kb/rules/h-recruit-perf-1/#h-recruit-perf-095) |
| Employee Referral | An employee recommending a candidate | referrer, email, status, bonus flags | Job Applicant, Additional Salary | Sub | [H-RECRUIT-PERF-051](/kb/rules/h-recruit-perf-1/#h-recruit-perf-051) to [H-RECRUIT-PERF-054](/kb/rules/h-recruit-perf-1/#h-recruit-perf-054) |
| Interview | A scheduled interview | applicant, type, date and times, status, rating | Interview Type, Interview Feedback | Sub | [H-RECRUIT-PERF-077](/kb/rules/h-recruit-perf-1/#h-recruit-perf-077) to [H-RECRUIT-PERF-080](/kb/rules/h-recruit-perf-1/#h-recruit-perf-080) |
| Interview Type | Reusable interview definition | designation, expected skills, interviewers, expected rating | Expected Skill Set, Interviewer | not Sub | [H-RECRUIT-PERF-085](/kb/rules/h-recruit-perf-1/#h-recruit-perf-085) to [H-RECRUIT-PERF-087](/kb/rules/h-recruit-perf-1/#h-recruit-perf-087) |
| Interview Detail | One interviewer on an interview | interviewer | Interview | Child | [H-RECRUIT-PERF-081](/kb/rules/h-recruit-perf-1/#h-recruit-perf-081) |
| Interviewer | One default interviewer | user | Interview Type | Child | [H-RECRUIT-PERF-088](/kb/rules/h-recruit-perf-1/#h-recruit-perf-088) |
| Interview Feedback | One interviewer's verdict | skill ratings, result, average rating | Interview | Sub | [H-RECRUIT-PERF-082](/kb/rules/h-recruit-perf-1/#h-recruit-perf-082) to [H-RECRUIT-PERF-084](/kb/rules/h-recruit-perf-1/#h-recruit-perf-084) |
| Skill Assessment | A rated skill in a feedback | skill, rating | Skill | Child | [H-RECRUIT-PERF-133](/kb/rules/h-recruit-perf-2/#h-recruit-perf-133) |
| Expected Skill Set | A skill expected by a type | skill, description | Skill | Child | [H-RECRUIT-PERF-058](/kb/rules/h-recruit-perf-1/#h-recruit-perf-058) |
| Job Offer | Offer of employment with pay breakup | applicant, designation, status, salary structure, base, CTC, leave and holidays | Job Applicant, Staffing Plan | Sub | [H-RECRUIT-PERF-096](/kb/rules/h-recruit-perf-1/#h-recruit-perf-096) to [H-RECRUIT-PERF-102](/kb/rules/h-recruit-perf-1/#h-recruit-perf-102) |
| Job Offer Component | One line of the pay breakup | component, per cycle, yearly, summary flag | Job Offer | Child | [H-RECRUIT-PERF-103](/kb/rules/h-recruit-perf-1/#h-recruit-perf-103), [H-RECRUIT-PERF-104](/kb/rules/h-recruit-perf-1/#h-recruit-perf-104) |
| Job Offer Term | One term on an offer | term, value | Offer Term | Child | [H-RECRUIT-PERF-105](/kb/rules/h-recruit-perf-1/#h-recruit-perf-105) |
| Job Offer Term Template | A reusable set of terms | title, terms | Job Offer | not Sub | [H-RECRUIT-PERF-106](/kb/rules/h-recruit-perf-1/#h-recruit-perf-106), [H-RECRUIT-PERF-107](/kb/rules/h-recruit-perf-1/#h-recruit-perf-107) |
| Offer Term | Name of a term | name | Job Offer Term | not Sub | [H-RECRUIT-PERF-124](/kb/rules/h-recruit-perf-2/#h-recruit-perf-124), [H-RECRUIT-PERF-125](/kb/rules/h-recruit-perf-2/#h-recruit-perf-125) |
| Appointment Letter | Letter confirming appointment | offer, applicant, dates, shift, hours, body | Job Offer, Employee, Appointment Letter Template | not Sub | [H-RECRUIT-PERF-001](/kb/rules/h-recruit-perf-1/#h-recruit-perf-001) to [H-RECRUIT-PERF-005](/kb/rules/h-recruit-perf-1/#h-recruit-perf-005) |
| Appointment Letter Template | Letter body text | name, body, default flag | Appointment Letter | not Sub | [H-RECRUIT-PERF-006](/kb/rules/h-recruit-perf-1/#h-recruit-perf-006), [H-RECRUIT-PERF-007](/kb/rules/h-recruit-perf-1/#h-recruit-perf-007) |

### Appraisal and skills

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
| --- | --- | --- | --- | --- | --- |
| Appraisal Cycle | A review period | dates, company, method, formula, status | Appraisee, Appraisal, Goal | not Sub | [H-RECRUIT-PERF-013](/kb/rules/h-recruit-perf-1/#h-recruit-perf-013) to [H-RECRUIT-PERF-016](/kb/rules/h-recruit-perf-1/#h-recruit-perf-016) |
| Appraisee | An employee listed in a cycle | employee, template | Appraisal Cycle | Child | [H-RECRUIT-PERF-025](/kb/rules/h-recruit-perf-1/#h-recruit-perf-025), [H-RECRUIT-PERF-026](/kb/rules/h-recruit-perf-1/#h-recruit-perf-026) |
| Appraisal Template | Key result areas and rating criteria | goals, criteria, weightages | Designation | not Sub | [H-RECRUIT-PERF-021](/kb/rules/h-recruit-perf-1/#h-recruit-perf-021) to [H-RECRUIT-PERF-023](/kb/rules/h-recruit-perf-1/#h-recruit-perf-023) |
| Appraisal Template Goal | One key result area with weight | KRA, weightage | Appraisal Template | Child | [H-RECRUIT-PERF-024](/kb/rules/h-recruit-perf-1/#h-recruit-perf-024) |
| Appraisal | One employee's review in a cycle | scores, key result areas or goals, self ratings | Employee, Appraisal Cycle | Sub | [H-RECRUIT-PERF-008](/kb/rules/h-recruit-perf-1/#h-recruit-perf-008) to [H-RECRUIT-PERF-012](/kb/rules/h-recruit-perf-1/#h-recruit-perf-012) |
| Appraisal KRA | Key result area row (automated scoring) | KRA, weightage, completion, score | Appraisal | Child | [H-RECRUIT-PERF-019](/kb/rules/h-recruit-perf-1/#h-recruit-perf-019), [H-RECRUIT-PERF-020](/kb/rules/h-recruit-perf-1/#h-recruit-perf-020) |
| Appraisal Goal | Manually rated goal row | text, weightage, score, earned score | Appraisal | Child | [H-RECRUIT-PERF-017](/kb/rules/h-recruit-perf-1/#h-recruit-perf-017), [H-RECRUIT-PERF-018](/kb/rules/h-recruit-perf-1/#h-recruit-perf-018) |
| KRA | A key result area | title, description | templates, goals | not Sub | [H-RECRUIT-PERF-122](/kb/rules/h-recruit-perf-2/#h-recruit-perf-122), [H-RECRUIT-PERF-123](/kb/rules/h-recruit-perf-2/#h-recruit-perf-123) |
| Goal | A target, arranged as a tree | employee, progress, status, parent, KRA, cycle | Goal, Appraisal Cycle | tree, not Sub | [H-RECRUIT-PERF-059](/kb/rules/h-recruit-perf-1/#h-recruit-perf-059) to [H-RECRUIT-PERF-063](/kb/rules/h-recruit-perf-1/#h-recruit-perf-063), [H-RECRUIT-PERF-463](/kb/rules/h-recruit-perf-4/#h-recruit-perf-463) |
| Employee Performance Feedback | One reviewer's feedback | reviewer, ratings, total score | Appraisal | Sub | [H-RECRUIT-PERF-046](/kb/rules/h-recruit-perf-1/#h-recruit-perf-046) to [H-RECRUIT-PERF-049](/kb/rules/h-recruit-perf-1/#h-recruit-perf-049) |
| Employee Feedback Criteria | A rating criterion | name | ratings | not Sub | [H-RECRUIT-PERF-034](/kb/rules/h-recruit-perf-1/#h-recruit-perf-034), [H-RECRUIT-PERF-035](/kb/rules/h-recruit-perf-1/#h-recruit-perf-035) |
| Employee Feedback Rating | Criterion, weight and stars | criteria, weightage, rating | Appraisal, templates, feedback | Child | [H-RECRUIT-PERF-036](/kb/rules/h-recruit-perf-1/#h-recruit-perf-036) |
| Skill | A named skill | name, description | several | not Sub | [H-RECRUIT-PERF-131](/kb/rules/h-recruit-perf-2/#h-recruit-perf-131), [H-RECRUIT-PERF-132](/kb/rules/h-recruit-perf-2/#h-recruit-perf-132) |
| Designation Skill | Skill listed on a designation | skill | Designation | Child | [H-RECRUIT-PERF-028](/kb/rules/h-recruit-perf-1/#h-recruit-perf-028) |

### Training and other records

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
| --- | --- | --- | --- | --- | --- |
| Training Program | A training offering | name, status, trainer | Training Event | not Sub | [H-RECRUIT-PERF-149](/kb/rules/h-recruit-perf-2/#h-recruit-perf-149) to [H-RECRUIT-PERF-151](/kb/rules/h-recruit-perf-2/#h-recruit-perf-151) |
| Training Event | A scheduled session | times, location, type, status, attendees | Training Program | Sub | [H-RECRUIT-PERF-139](/kb/rules/h-recruit-perf-2/#h-recruit-perf-139) to [H-RECRUIT-PERF-143](/kb/rules/h-recruit-perf-2/#h-recruit-perf-143) |
| Training Event Employee | One attendee | status, attendance, mandatory flag | Training Event | Child | [H-RECRUIT-PERF-144](/kb/rules/h-recruit-perf-2/#h-recruit-perf-144), [H-RECRUIT-PERF-145](/kb/rules/h-recruit-perf-2/#h-recruit-perf-145) |
| Training Feedback | An attendee's feedback | employee, event, text | Training Event | Sub | [H-RECRUIT-PERF-146](/kb/rules/h-recruit-perf-2/#h-recruit-perf-146) to [H-RECRUIT-PERF-148](/kb/rules/h-recruit-perf-2/#h-recruit-perf-148) |
| Training Result | Outcome of an event | event, employee rows | Training Event | Sub | [H-RECRUIT-PERF-152](/kb/rules/h-recruit-perf-2/#h-recruit-perf-152) to [H-RECRUIT-PERF-154](/kb/rules/h-recruit-perf-2/#h-recruit-perf-154) |
| Training Result Employee | One outcome row | hours, grade, comments | Training Result | Child | [H-RECRUIT-PERF-155](/kb/rules/h-recruit-perf-2/#h-recruit-perf-155), [H-RECRUIT-PERF-156](/kb/rules/h-recruit-perf-2/#h-recruit-perf-156) |
| Employee Training | A training entry on an employee | event, date | Training Event | Child | [H-RECRUIT-PERF-055](/kb/rules/h-recruit-perf-1/#h-recruit-perf-055) |
| Employee Grievance | A complaint | type, raised by, against whom, status, resolution | Grievance Type | Sub | [H-RECRUIT-PERF-039](/kb/rules/h-recruit-perf-1/#h-recruit-perf-039) to [H-RECRUIT-PERF-043](/kb/rules/h-recruit-perf-1/#h-recruit-perf-043) |
| Grievance Type | Category of grievance | name, description | Employee Grievance | not Sub | [H-RECRUIT-PERF-064](/kb/rules/h-recruit-perf-1/#h-recruit-perf-064), [H-RECRUIT-PERF-065](/kb/rules/h-recruit-perf-1/#h-recruit-perf-065) |
| Employee Grade | A pay grade | default salary structure and base | Job Offer | not Sub | [H-RECRUIT-PERF-037](/kb/rules/h-recruit-perf-1/#h-recruit-perf-037), [H-RECRUIT-PERF-038](/kb/rules/h-recruit-perf-1/#h-recruit-perf-038) |
| Employment Type | Kind of employment | name | offers, openings | not Sub | [H-RECRUIT-PERF-056](/kb/rules/h-recruit-perf-1/#h-recruit-perf-056), [H-RECRUIT-PERF-057](/kb/rules/h-recruit-perf-1/#h-recruit-perf-057) |
| Department Approver | An approver listed on a department | user | Department | Child | [H-RECRUIT-PERF-027](/kb/rules/h-recruit-perf-1/#h-recruit-perf-027) |
| Employee Document | A document held for an employee | type, status, expiry, due and verified dates | Employee | Child | [H-RECRUIT-PERF-029](/kb/rules/h-recruit-perf-1/#h-recruit-perf-029), [H-RECRUIT-PERF-030](/kb/rules/h-recruit-perf-1/#h-recruit-perf-030) |
| Employee Document Type | Kind of employee document | required, numbered, expiring flags | Employee Document | not Sub | [H-RECRUIT-PERF-031](/kb/rules/h-recruit-perf-1/#h-recruit-perf-031) to [H-RECRUIT-PERF-033](/kb/rules/h-recruit-perf-1/#h-recruit-perf-033) |
| Employee Health Insurance | A health insurance name | name | Employee | not Sub | [H-RECRUIT-PERF-044](/kb/rules/h-recruit-perf-1/#h-recruit-perf-044), [H-RECRUIT-PERF-045](/kb/rules/h-recruit-perf-1/#h-recruit-perf-045) |
| Employee Profile Section | A section of a profile page | type, title, content | Employee | Child | [H-RECRUIT-PERF-050](/kb/rules/h-recruit-perf-1/#h-recruit-perf-050) |
| Interest | A named interest | name | profiles | not Sub | [H-RECRUIT-PERF-075](/kb/rules/h-recruit-perf-1/#h-recruit-perf-075), [H-RECRUIT-PERF-076](/kb/rules/h-recruit-perf-1/#h-recruit-perf-076) |
| Purpose of Travel | Reason for travel | name | travel requests | not Sub | [H-RECRUIT-PERF-129](/kb/rules/h-recruit-perf-2/#h-recruit-perf-129), [H-RECRUIT-PERF-130](/kb/rules/h-recruit-perf-2/#h-recruit-perf-130) |
| PWA Notification | A message for the mobile app | from, to, message, read flag, reference | User | not Sub | [H-RECRUIT-PERF-126](/kb/rules/h-recruit-perf-2/#h-recruit-perf-126) to [H-RECRUIT-PERF-128](/kb/rules/h-recruit-perf-2/#h-recruit-perf-128) |
| HR Settings | Module wide switches | see Configuration switches | all | single record | [H-RECRUIT-PERF-066](/kb/rules/h-recruit-perf-1/#h-recruit-perf-066) to [H-RECRUIT-PERF-072](/kb/rules/h-recruit-perf-1/#h-recruit-perf-072), [H-RECRUIT-PERF-462](/kb/rules/h-recruit-perf-4/#h-recruit-perf-462) |
| HR Telemetry Milestone | A one-time event marker | event name (unique) | none | not Sub | [H-RECRUIT-PERF-073](/kb/rules/h-recruit-perf-1/#h-recruit-perf-073), [H-RECRUIT-PERF-074](/kb/rules/h-recruit-perf-1/#h-recruit-perf-074) |

## Lifecycle and states

| Record | Statuses | What drives them |
| --- | --- | --- |
| Job Requisition | Pending, Open &amp; Approved, Rejected, Filled, On Hold, Cancelled | Set by users. A linked Job Opening that is saved as Closed sets Filled ([H-RECRUIT-PERF-430](/kb/rules/h-recruit-perf-4/#h-recruit-perf-430)). Time to fill is computed when Filled with a completion date ([H-RECRUIT-PERF-434](/kb/rules/h-recruit-perf-4/#h-recruit-perf-434)). |
| Job Opening | Open, Closed | Form button ([H-RECRUIT-PERF-242](/kb/rules/h-recruit-perf-3/#h-recruit-perf-242)), daily closing after closes_on ([H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432)). Closing empties closes_on and fills closed_on; reopening empties closed_on ([H-RECRUIT-PERF-425](/kb/rules/h-recruit-perf-4/#h-recruit-perf-425), [H-RECRUIT-PERF-426](/kb/rules/h-recruit-perf-4/#h-recruit-perf-426)). |
| Job Applicant | Open, Replied, Shortlisted, Rejected, Hold, Accepted | Form actions ([H-RECRUIT-PERF-215](/kb/rules/h-recruit-perf-2/#h-recruit-perf-215)), interview outcome on request ([H-RECRUIT-PERF-361](/kb/rules/h-recruit-perf-3/#h-recruit-perf-361), [H-RECRUIT-PERF-369](/kb/rules/h-recruit-perf-4/#h-recruit-perf-369)), offer Accepted or Rejected ([H-RECRUIT-PERF-405](/kb/rules/h-recruit-perf-4/#h-recruit-perf-405)). |
| Employee Referral | Pending, In Process, Accepted, Rejected, Cancelled | Each validated save, including submission, sets Pending ([H-RECRUIT-PERF-331](/kb/rules/h-recruit-perf-3/#h-recruit-perf-331)); later saves of a submitted referral do not validate, so a Rejected set from the form stays ([H-RECRUIT-PERF-184](/kb/rules/h-recruit-perf-2/#h-recruit-perf-184)). Creating an applicant sets In Process ([H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335)). The applicant status is copied back ([H-RECRUIT-PERF-389](/kb/rules/h-recruit-perf-4/#h-recruit-perf-389)). Discard sets Cancelled ([H-RECRUIT-PERF-334](/kb/rules/h-recruit-perf-3/#h-recruit-perf-334)). The separate bonus payment status is Unpaid when eligible ([H-RECRUIT-PERF-333](/kb/rules/h-recruit-perf-3/#h-recruit-perf-333)), and submitting or cancelling a referencing Additional Salary writes Paid or Unpaid ([H-RECRUIT-PERF-333](/kb/rules/h-recruit-perf-3/#h-recruit-perf-333)). |
| Interview | Pending, Under Review, Cleared, Rejected, Cancelled | Only Cleared or Rejected can be submitted ([H-RECRUIT-PERF-360](/kb/rules/h-recruit-perf-3/#h-recruit-perf-360)). Discard sets Cancelled ([H-RECRUIT-PERF-364](/kb/rules/h-recruit-perf-4/#h-recruit-perf-364)). |
| Job Offer | Draft, Ready to Send, Awaiting Response, Accepted, Rejected, Cancelled | Submission moves Draft to Ready to Send ([H-RECRUIT-PERF-398](/kb/rules/h-recruit-perf-4/#h-recruit-perf-398)). A sent email to the applicant moves it to Awaiting Response ([H-RECRUIT-PERF-399](/kb/rules/h-recruit-perf-4/#h-recruit-perf-399)). Discard sets Cancelled ([H-RECRUIT-PERF-406](/kb/rules/h-recruit-perf-4/#h-recruit-perf-406)). |
| Appraisal Cycle | Not Started, In Progress, Completed | Form actions ([H-RECRUIT-PERF-171](/kb/rules/h-recruit-perf-2/#h-recruit-perf-171)). Completion needs no draft appraisals ([H-RECRUIT-PERF-310](/kb/rules/h-recruit-perf-3/#h-recruit-perf-310)). A Completed cycle blocks appraisals, feedback and goals ([H-RECRUIT-PERF-311](/kb/rules/h-recruit-perf-3/#h-recruit-perf-311)). |
| Goal | Pending, In Progress, Completed, Archived, Closed | Derived from progress unless Archived or Closed ([H-RECRUIT-PERF-341](/kb/rules/h-recruit-perf-3/#h-recruit-perf-341)); user actions ([H-RECRUIT-PERF-188](/kb/rules/h-recruit-perf-2/#h-recruit-perf-188), [H-RECRUIT-PERF-192](/kb/rules/h-recruit-perf-2/#h-recruit-perf-192), [H-RECRUIT-PERF-350](/kb/rules/h-recruit-perf-3/#h-recruit-perf-350)). |
| Employee Grievance | Open, Investigated, Resolved, Invalid, Cancelled | Only Invalid or Resolved can be submitted ([H-RECRUIT-PERF-323](/kb/rules/h-recruit-perf-3/#h-recruit-perf-323)). Discard sets Cancelled ([H-RECRUIT-PERF-324](/kb/rules/h-recruit-perf-3/#h-recruit-perf-324)). |
| Training Event | Scheduled, Completed, Cancelled | A submitted Training Result sets Completed, even from Cancelled ([H-RECRUIT-PERF-460](/kb/rules/h-recruit-perf-4/#h-recruit-perf-460)); a change saved on a submitted event updates attendees ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455)). Cancelling the result reverts nothing ([H-RECRUIT-PERF-460](/kb/rules/h-recruit-perf-4/#h-recruit-perf-460)). |
| Training attendee | Open, Invited, Completed, Feedback Submitted | Event status ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455)) and feedback submit or cancel ([H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457)). |

## Main flows

### Planning and vacancy

1. HR builds a Staffing Plan, by hand or from requisitions ([H-RECRUIT-PERF-253](/kb/rules/h-recruit-perf-3/#h-recruit-perf-253), [H-RECRUIT-PERF-450](/kb/rules/h-recruit-perf-4/#h-recruit-perf-450)). Each row's positions are vacancies plus current employees ([H-RECRUIT-PERF-445](/kb/rules/h-recruit-perf-4/#h-recruit-perf-445)).
2. On save the period is checked, then overlap, subsidiary and parent limits, then row costs ([H-RECRUIT-PERF-443](/kb/rules/h-recruit-perf-4/#h-recruit-perf-443) to [H-RECRUIT-PERF-449](/kb/rules/h-recruit-perf-4/#h-recruit-perf-449)). The subsidiary and parent cost limits test the row cost as it stood before this recalculation ([H-RECRUIT-PERF-466](/kb/rules/h-recruit-perf-4/#h-recruit-perf-466)).
3. A Job Requisition is raised. A duplicate only produces a warning ([H-RECRUIT-PERF-250](/kb/rules/h-recruit-perf-3/#h-recruit-perf-250), [H-RECRUIT-PERF-435](/kb/rules/h-recruit-perf-4/#h-recruit-perf-435)).
4. A Job Opening is created from the requisition ([H-RECRUIT-PERF-437](/kb/rules/h-recruit-perf-4/#h-recruit-perf-437)), from a template ([H-RECRUIT-PERF-433](/kb/rules/h-recruit-perf-4/#h-recruit-perf-433)), or an existing one is associated ([H-RECRUIT-PERF-436](/kb/rules/h-recruit-perf-4/#h-recruit-perf-436)).
5. On save the opening gets a route, attaches the staffing plan active today and refuses when the planned positions are already taken ([H-RECRUIT-PERF-424](/kb/rules/h-recruit-perf-4/#h-recruit-perf-424), [H-RECRUIT-PERF-428](/kb/rules/h-recruit-perf-4/#h-recruit-perf-428), [H-RECRUIT-PERF-429](/kb/rules/h-recruit-perf-4/#h-recruit-perf-429)).
6. Saving a Closed opening that came from a requisition fills the requisition ([H-RECRUIT-PERF-430](/kb/rules/h-recruit-perf-4/#h-recruit-perf-430)); Open openings past `closes_on` are closed daily ([H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432)).

### Application to offer

1. A candidate applies (web page [H-RECRUIT-PERF-270](/kb/rules/h-recruit-perf-3/#h-recruit-perf-270), [H-RECRUIT-PERF-431](/kb/rules/h-recruit-perf-4/#h-recruit-perf-431)) or HR enters the applicant. Web applications need a published Open opening; a Closed opening refuses everyone ([H-RECRUIT-PERF-387](/kb/rules/h-recruit-perf-4/#h-recruit-perf-387), [H-RECRUIT-PERF-388](/kb/rules/h-recruit-perf-4/#h-recruit-perf-388)).
2. A referral can create the applicant ([H-RECRUIT-PERF-184](/kb/rules/h-recruit-perf-2/#h-recruit-perf-184), [H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335)).
3. An Interview is scheduled from the applicant ([H-RECRUIT-PERF-218](/kb/rules/h-recruit-perf-2/#h-recruit-perf-218), [H-RECRUIT-PERF-393](/kb/rules/h-recruit-perf-4/#h-recruit-perf-393)). It must match the applicant designation ([H-RECRUIT-PERF-359](/kb/rules/h-recruit-perf-3/#h-recruit-perf-359)) and must not repeat a submitted interview of the same type ([H-RECRUIT-PERF-358](/kb/rules/h-recruit-perf-3/#h-recruit-perf-358)).
4. Each listed interviewer submits one feedback, not before the interview date ([H-RECRUIT-PERF-373](/kb/rules/h-recruit-perf-4/#h-recruit-perf-373), [H-RECRUIT-PERF-376](/kb/rules/h-recruit-perf-4/#h-recruit-perf-376) to [H-RECRUIT-PERF-378](/kb/rules/h-recruit-perf-4/#h-recruit-perf-378)). The interview shows the averages ([H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379), [H-RECRUIT-PERF-380](/kb/rules/h-recruit-perf-4/#h-recruit-perf-380)).
5. The interview is submitted as Cleared or Rejected, and the applicant status is offered for update ([H-RECRUIT-PERF-360](/kb/rules/h-recruit-perf-3/#h-recruit-perf-360), [H-RECRUIT-PERF-361](/kb/rules/h-recruit-perf-3/#h-recruit-perf-361)).
6. A Job Offer is raised. Saving sets the status, checks vacancies and duplicates, computes pay, then leave and holidays ([H-RECRUIT-PERF-397](/kb/rules/h-recruit-perf-4/#h-recruit-perf-397)).
7. The offer is submitted, emailed, then marked Accepted or Rejected, which is copied to the applicant ([H-RECRUIT-PERF-399](/kb/rules/h-recruit-perf-4/#h-recruit-perf-399), [H-RECRUIT-PERF-405](/kb/rules/h-recruit-perf-4/#h-recruit-perf-405)).
8. An Employee record is prepared from the offer or applicant ([H-RECRUIT-PERF-390](/kb/rules/h-recruit-perf-4/#h-recruit-perf-390), [H-RECRUIT-PERF-407](/kb/rules/h-recruit-perf-4/#h-recruit-perf-407)). An Appointment Letter is written ([H-RECRUIT-PERF-271](/kb/rules/h-recruit-perf-3/#h-recruit-perf-271) to [H-RECRUIT-PERF-282](/kb/rules/h-recruit-perf-3/#h-recruit-perf-282)).

### Appraisal

1. Define KRAs and an Appraisal Template; set templates on designations ([H-RECRUIT-PERF-307](/kb/rules/h-recruit-perf-3/#h-recruit-perf-307), [H-RECRUIT-PERF-315](/kb/rules/h-recruit-perf-3/#h-recruit-perf-315)).
2. Create a cycle, fetch employees, create appraisals; more than 30 appraisees are processed in the background ([H-RECRUIT-PERF-306](/kb/rules/h-recruit-perf-3/#h-recruit-perf-306) to [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309)).
3. Employees hold Goals in a tree; progress rolls up to parents and into the appraisal ([H-RECRUIT-PERF-342](/kb/rules/h-recruit-perf-3/#h-recruit-perf-342) to [H-RECRUIT-PERF-345](/kb/rules/h-recruit-perf-3/#h-recruit-perf-345), [H-RECRUIT-PERF-299](/kb/rules/h-recruit-perf-3/#h-recruit-perf-299)).
4. The employee adds self ratings; reviewers submit feedback ([H-RECRUIT-PERF-298](/kb/rules/h-recruit-perf-3/#h-recruit-perf-298), [H-RECRUIT-PERF-325](/kb/rules/h-recruit-perf-3/#h-recruit-perf-325) to [H-RECRUIT-PERF-330](/kb/rules/h-recruit-perf-3/#h-recruit-perf-330)).
5. Submit appraisals and complete the cycle ([H-RECRUIT-PERF-310](/kb/rules/h-recruit-perf-3/#h-recruit-perf-310)).

### Training

1. Create and submit a Training Event with attendees ([H-RECRUIT-PERF-453](/kb/rules/h-recruit-perf-4/#h-recruit-perf-453), [H-RECRUIT-PERF-454](/kb/rules/h-recruit-perf-4/#h-recruit-perf-454)). Submission emails the attendees through a standard notification ([H-RECRUIT-PERF-467](/kb/rules/h-recruit-perf-4/#h-recruit-perf-467)).
2. Attendees give feedback, unless marked Absent ([H-RECRUIT-PERF-456](/kb/rules/h-recruit-perf-4/#h-recruit-perf-456), [H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457)).
3. A Training Result is submitted, which completes the event ([H-RECRUIT-PERF-458](/kb/rules/h-recruit-perf-4/#h-recruit-perf-458) to [H-RECRUIT-PERF-461](/kb/rules/h-recruit-perf-4/#h-recruit-perf-461)). Submission also emails a request for feedback ([H-RECRUIT-PERF-468](/kb/rules/h-recruit-perf-4/#h-recruit-perf-468)).

### Referral bonus

An Accepted, bonus-eligible referral offers to prepare an Additional Salary for the referrer. Component, amount and date are entered by the user ([H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185), [H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336)).

## Calculations

### Appointment letter

- Working hours are (end minus start) modulo 86400 seconds, divided by 3600, rounded to 2 decimals. Missing times or equal times give 0. A non-zero value already entered is kept on save ([H-RECRUIT-PERF-161](/kb/rules/h-recruit-perf-2/#h-recruit-perf-161), [H-RECRUIT-PERF-273](/kb/rules/h-recruit-perf-3/#h-recruit-perf-273), [H-RECRUIT-PERF-274](/kb/rules/h-recruit-perf-3/#h-recruit-perf-274)).
- The shift comes from the latest-starting active assignment on the appointment date, else the employee's default shift ([H-RECRUIT-PERF-275](/kb/rules/h-recruit-perf-3/#h-recruit-perf-275)).
- Placeholders are filled only in the printed copy, with HTML escaping ([H-RECRUIT-PERF-276](/kb/rules/h-recruit-perf-3/#h-recruit-perf-276) to [H-RECRUIT-PERF-282](/kb/rules/h-recruit-perf-3/#h-recruit-perf-282)). Probation counts divisible by 30 are worded in months ([H-RECRUIT-PERF-281](/kb/rules/h-recruit-perf-3/#h-recruit-perf-281)).

### Appraisal scores

| Quantity | Formula | Rules |
| --- | --- | --- |
| Manual goal earned | score x weightage / 100 (the row value is not rounded); total is the sum, rounded to field precision. A score above the star count (the field options, else 5) is refused. A non-zero weightage total other than 100 is refused. | [H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293) |
| Automated goal completion | average progress of the employee's top level, non-Archived Goals for the KRA and cycle | [H-RECRUIT-PERF-299](/kb/rules/h-recruit-perf-3/#h-recruit-perf-299) |
| Automated goal score | per row, completion x weightage / 100, rounded; goal_score_percentage is the rounded sum; total_score is the unrounded sum / 20, rounded | [H-RECRUIT-PERF-294](/kb/rules/h-recruit-perf-3/#h-recruit-perf-294), [H-RECRUIT-PERF-299](/kb/rules/h-recruit-perf-3/#h-recruit-perf-299) |
| self_score | sum of rating x stars x weightage / 100, rounded to field precision | [H-RECRUIT-PERF-295](/kb/rules/h-recruit-perf-3/#h-recruit-perf-295) |
| Feedback total_score | sum of rating x 5 x weightage / 100 (star count fixed at 5) | [H-RECRUIT-PERF-328](/kb/rules/h-recruit-perf-3/#h-recruit-perf-328) |
| avg_feedback_score | average of submitted feedback totals, 0 when none | [H-RECRUIT-PERF-296](/kb/rules/h-recruit-perf-3/#h-recruit-perf-296) |
| final_score | (total_score + avg_feedback_score + self_score) / 3, or the cycle's formula | [H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297) |

Weightages of each table must total 100 after rounding to 2 decimals ([H-RECRUIT-PERF-288](/kb/rules/h-recruit-perf-3/#h-recruit-perf-288), [H-RECRUIT-PERF-315](/kb/rules/h-recruit-perf-3/#h-recruit-perf-315)). The browser computes manual scores without rounding and resets any score above 5 to 0 ([H-RECRUIT-PERF-168](/kb/rules/h-recruit-perf-2/#h-recruit-perf-168), [H-RECRUIT-PERF-169](/kb/rules/h-recruit-perf-2/#h-recruit-perf-169)), while the server uses the star count of the field. Feedback history shows shares by whole-star band ([H-RECRUIT-PERF-301](/kb/rules/h-recruit-perf-3/#h-recruit-perf-301), [H-RECRUIT-PERF-302](/kb/rules/h-recruit-perf-3/#h-recruit-perf-302)).

### Goal progress

A parent's progress is the rounded average of its direct, non-Archived children belonging to the current goal's employee, or 0 ([H-RECRUIT-PERF-343](/kb/rules/h-recruit-perf-3/#h-recruit-perf-343)). A group node shows completed children out of all children, Archived included ([H-RECRUIT-PERF-347](/kb/rules/h-recruit-perf-3/#h-recruit-perf-347)).

### Staffing plan

For each row, positions = vacancies + employee count; cost = vacancies x cost per position when positions are above 0 and both values are filled; budget = sum of rows ([H-RECRUIT-PERF-445](/kb/rules/h-recruit-perf-4/#h-recruit-perf-445)). The browser raises positions to at least employees plus vacancies and never lowers them ([H-RECRUIT-PERF-254](/kb/rules/h-recruit-perf-3/#h-recruit-perf-254), [H-RECRUIT-PERF-256](/kb/rules/h-recruit-perf-3/#h-recruit-perf-256)).

### Job offer pay

1. No structure or basis: gross 0 and an empty breakup; CTC is also zeroed when a structure has no basis ([H-RECRUIT-PERF-408](/kb/rules/h-recruit-perf-4/#h-recruit-perf-408)).
2. Recompute only if the inputs changed, so a saved or submitted breakup keeps its figures ([H-RECRUIT-PERF-409](/kb/rules/h-recruit-perf-4/#h-recruit-perf-409), [H-RECRUIT-PERF-410](/kb/rules/h-recruit-perf-4/#h-recruit-perf-410)).
3. Pay is evaluated on an unsaved salary structure assignment for an imaginary employee with the offer's attributes ([H-RECRUIT-PERF-411](/kb/rules/h-recruit-perf-4/#h-recruit-perf-411), [H-RECRUIT-PERF-412](/kb/rules/h-recruit-perf-4/#h-recruit-perf-412)).
4. With basis CTC the base is solved for the target, keeping the current base when it already reaches the target within tolerance; a target of 0 or less, or a zero base on the other basis, gives an empty result. Otherwise CTC and gross follow from the base ([H-RECRUIT-PERF-414](/kb/rules/h-recruit-perf-4/#h-recruit-perf-414), [H-RECRUIT-PERF-415](/kb/rules/h-recruit-perf-4/#h-recruit-perf-415)).
5. The solver rounds bases to 2 decimals with tolerance 0.01. When CTC rises between two trial bases it tries a linear solution, then bisection with up to 20 doublings and 60 halvings. When CTC does not rise it bisects first, then either returns the lower trial base or tries a second linear solution ([H-RECRUIT-PERF-416](/kb/rules/h-recruit-perf-4/#h-recruit-perf-416)). ctc_adjusted warns when the target cannot be reached ([H-RECRUIT-PERF-237](/kb/rules/h-recruit-perf-2/#h-recruit-perf-237)).
6. Periods per year: Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365, otherwise 12 ([H-RECRUIT-PERF-417](/kb/rules/h-recruit-perf-4/#h-recruit-perf-417)).
7. gross is annual gross earning divided by periods; CTC is gross plus earnings excluded from the total plus employer contributions, annualised, statistical components left out ([H-RECRUIT-PERF-414](/kb/rules/h-recruit-perf-4/#h-recruit-perf-414), [H-RECRUIT-PERF-418](/kb/rules/h-recruit-perf-4/#h-recruit-perf-418)).
8. Breakup rows are earnings, gross summary, employer contributions, CTC summary and take home summary ([H-RECRUIT-PERF-413](/kb/rules/h-recruit-perf-4/#h-recruit-perf-413), [H-RECRUIT-PERF-417](/kb/rules/h-recruit-perf-4/#h-recruit-perf-417)).

Leave allocations come from the leave policy, without leave-without-pay types ([H-RECRUIT-PERF-400](/kb/rules/h-recruit-perf-4/#h-recruit-perf-400), [H-RECRUIT-PERF-421](/kb/rules/h-recruit-perf-4/#h-recruit-perf-421)). Weekly off names and the public holiday count come from the holiday list and are refilled only for a new offer or a changed list ([H-RECRUIT-PERF-401](/kb/rules/h-recruit-perf-4/#h-recruit-perf-401), [H-RECRUIT-PERF-422](/kb/rules/h-recruit-perf-4/#h-recruit-perf-422)).

### Interview ratings

Feedback average = sum of filled skill ratings / number of rows ([H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379)). Interview average = average of submitted feedback averages ([H-RECRUIT-PERF-380](/kb/rules/h-recruit-perf-4/#h-recruit-perf-380)). Displays multiply by the star count or 5 ([H-RECRUIT-PERF-204](/kb/rules/h-recruit-perf-2/#h-recruit-perf-204), [H-RECRUIT-PERF-367](/kb/rules/h-recruit-perf-4/#h-recruit-perf-367), [H-RECRUIT-PERF-394](/kb/rules/h-recruit-perf-4/#h-recruit-perf-394)). Skill averages are per skill ([H-RECRUIT-PERF-368](/kb/rules/h-recruit-perf-4/#h-recruit-perf-368)).

### Figures for dashboards

Applicant to hire percentage ([H-RECRUIT-PERF-395](/kb/rules/h-recruit-perf-4/#h-recruit-perf-395)), offer acceptance rate ([H-RECRUIT-PERF-420](/kb/rules/h-recruit-perf-4/#h-recruit-perf-420)), average time to fill ([H-RECRUIT-PERF-438](/kb/rules/h-recruit-perf-4/#h-recruit-perf-438)), cycle summary counts ([H-RECRUIT-PERF-312](/kb/rules/h-recruit-perf-3/#h-recruit-perf-312) to [H-RECRUIT-PERF-314](/kb/rules/h-recruit-perf-3/#h-recruit-perf-314)).

## Ledger postings

| Ledger | Posting |
| --- | --- |
| None | No rule in this package posts entries. The referral bonus only prepares a draft Additional Salary ([H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336)), and payroll processing is outside this package. |

## Validations by document

| Document | Refused or blocked when | Rules |
| --- | --- | --- |
| Appraisal | Inactive employee; Completed cycle; duplicate by cycle or overlapping period; weightage not 100; manual score above star count | [H-RECRUIT-PERF-286](/kb/rules/h-recruit-perf-3/#h-recruit-perf-286) to [H-RECRUIT-PERF-294](/kb/rules/h-recruit-perf-3/#h-recruit-perf-294), [H-RECRUIT-PERF-311](/kb/rules/h-recruit-perf-3/#h-recruit-perf-311) |
| Appraisal Cycle | end before start; method changed after appraisals exist; no appraisees or a missing template at creation; drafts exist at completion | [H-RECRUIT-PERF-305](/kb/rules/h-recruit-perf-3/#h-recruit-perf-305), [H-RECRUIT-PERF-308](/kb/rules/h-recruit-perf-3/#h-recruit-perf-308), [H-RECRUIT-PERF-310](/kb/rules/h-recruit-perf-3/#h-recruit-perf-310) |
| Appraisal Template | weightage not 100 | [H-RECRUIT-PERF-315](/kb/rules/h-recruit-perf-3/#h-recruit-perf-315) |
| Employee Performance Feedback | reviewer not yourself (without a suitable role); self review; Inactive party; appraisal of another employee; weightage not 100 | [H-RECRUIT-PERF-325](/kb/rules/h-recruit-perf-3/#h-recruit-perf-325) to [H-RECRUIT-PERF-327](/kb/rules/h-recruit-perf-3/#h-recruit-perf-327) |
| Goal | Completed cycle; Inactive employee; parent mismatch; end before start; progress above 100 or negative; parent is itself, a descendant or not a group; non-group goal with children; deleting a goal with children; no right to change another's goal | [H-RECRUIT-PERF-338](/kb/rules/h-recruit-perf-3/#h-recruit-perf-338) to [H-RECRUIT-PERF-340](/kb/rules/h-recruit-perf-3/#h-recruit-perf-340), [H-RECRUIT-PERF-345](/kb/rules/h-recruit-perf-3/#h-recruit-perf-345), [H-RECRUIT-PERF-348](/kb/rules/h-recruit-perf-3/#h-recruit-perf-348), [H-RECRUIT-PERF-463](/kb/rules/h-recruit-perf-4/#h-recruit-perf-463) |
| Employee Grievance | raising for another without a suitable role; submit unless Invalid or Resolved | [H-RECRUIT-PERF-322](/kb/rules/h-recruit-perf-3/#h-recruit-perf-322), [H-RECRUIT-PERF-323](/kb/rules/h-recruit-perf-3/#h-recruit-perf-323) |
| Employee Referral | duplicate email among non-cancelled; Inactive referrer | [H-RECRUIT-PERF-331](/kb/rules/h-recruit-perf-3/#h-recruit-perf-331), [H-RECRUIT-PERF-332](/kb/rules/h-recruit-perf-3/#h-recruit-perf-332) |
| Job Applicant | invalid email; web application to a closed or unpublished opening; duplicate where prevented; designation mismatch when scheduling | [H-RECRUIT-PERF-386](/kb/rules/h-recruit-perf-4/#h-recruit-perf-386), [H-RECRUIT-PERF-387](/kb/rules/h-recruit-perf-4/#h-recruit-perf-387), [H-RECRUIT-PERF-392](/kb/rules/h-recruit-perf-4/#h-recruit-perf-392), [H-RECRUIT-PERF-393](/kb/rules/h-recruit-perf-4/#h-recruit-perf-393) |
| Job Opening | `closes_on` or `closed_on` before posting; planned positions already filled; missing permission for the plan lookup | [H-RECRUIT-PERF-426](/kb/rules/h-recruit-perf-4/#h-recruit-perf-426), [H-RECRUIT-PERF-428](/kb/rules/h-recruit-perf-4/#h-recruit-perf-428), [H-RECRUIT-PERF-429](/kb/rules/h-recruit-perf-4/#h-recruit-perf-429) |
| Staffing Plan | from after to; overlapping plan; over parent limit; under direct subsidiary total; missing permission for the count and plan lookups | [H-RECRUIT-PERF-444](/kb/rules/h-recruit-perf-4/#h-recruit-perf-444), [H-RECRUIT-PERF-446](/kb/rules/h-recruit-perf-4/#h-recruit-perf-446) to [H-RECRUIT-PERF-449](/kb/rules/h-recruit-perf-4/#h-recruit-perf-449), [H-RECRUIT-PERF-451](/kb/rules/h-recruit-perf-4/#h-recruit-perf-451), [H-RECRUIT-PERF-452](/kb/rules/h-recruit-perf-4/#h-recruit-perf-452), [H-RECRUIT-PERF-466](/kb/rules/h-recruit-perf-4/#h-recruit-perf-466) |
| Interview | duplicate submitted interview; designation mismatch; submit in another status; reschedule when not draft | [H-RECRUIT-PERF-358](/kb/rules/h-recruit-perf-3/#h-recruit-perf-358) to [H-RECRUIT-PERF-360](/kb/rules/h-recruit-perf-3/#h-recruit-perf-360), [H-RECRUIT-PERF-362](/kb/rules/h-recruit-perf-3/#h-recruit-perf-362) |
| Interview Feedback | interviewer not listed; submit before the date; second submitted feedback; not your own | [H-RECRUIT-PERF-373](/kb/rules/h-recruit-perf-4/#h-recruit-perf-373), [H-RECRUIT-PERF-376](/kb/rules/h-recruit-perf-4/#h-recruit-perf-376) to [H-RECRUIT-PERF-378](/kb/rules/h-recruit-perf-4/#h-recruit-perf-378) |
| Job Offer | another open offer for the email; no vacancy when `check_vacancies` is on; failure to save the applicant when copying Accepted or Rejected | [H-RECRUIT-PERF-402](/kb/rules/h-recruit-perf-4/#h-recruit-perf-402) to [H-RECRUIT-PERF-405](/kb/rules/h-recruit-perf-4/#h-recruit-perf-405) |
| Training Event | end not after start | [H-RECRUIT-PERF-454](/kb/rules/h-recruit-perf-4/#h-recruit-perf-454) |
| Training Feedback | event not submitted; not an attendee; Absent | [H-RECRUIT-PERF-456](/kb/rules/h-recruit-perf-4/#h-recruit-perf-456) |
| Training Result | event not submitted; second non-cancelled result | [H-RECRUIT-PERF-458](/kb/rules/h-recruit-perf-4/#h-recruit-perf-458), [H-RECRUIT-PERF-459](/kb/rules/h-recruit-perf-4/#h-recruit-perf-459) |
| Interview reminders (scheduled jobs) | the configured email template cannot be loaded | [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370), [H-RECRUIT-PERF-371](/kb/rules/h-recruit-perf-4/#h-recruit-perf-371) |
| Actions that create other records | no right on the source or no right to create the target (applicant, employee, opening); wrong interviewer when submitting feedback from the interview | [H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335), [H-RECRUIT-PERF-373](/kb/rules/h-recruit-perf-4/#h-recruit-perf-373), [H-RECRUIT-PERF-390](/kb/rules/h-recruit-perf-4/#h-recruit-perf-390), [H-RECRUIT-PERF-407](/kb/rules/h-recruit-perf-4/#h-recruit-perf-407), [H-RECRUIT-PERF-433](/kb/rules/h-recruit-perf-4/#h-recruit-perf-433) |
| Department Approver lookup | no employee; no permission; no approver found | [H-RECRUIT-PERF-316](/kb/rules/h-recruit-perf-3/#h-recruit-perf-316), [H-RECRUIT-PERF-320](/kb/rules/h-recruit-perf-3/#h-recruit-perf-320), [H-RECRUIT-PERF-321](/kb/rules/h-recruit-perf-3/#h-recruit-perf-321) |
| HR Settings | retirement age above 100; frequency change warning | [H-RECRUIT-PERF-354](/kb/rules/h-recruit-perf-3/#h-recruit-perf-354) to [H-RECRUIT-PERF-356](/kb/rules/h-recruit-perf-3/#h-recruit-perf-356) |

### Permissions

Role rights per document type are listed in [H-RECRUIT-PERF-005](/kb/rules/h-recruit-perf-1/#h-recruit-perf-005), [H-RECRUIT-PERF-007](/kb/rules/h-recruit-perf-1/#h-recruit-perf-007), [H-RECRUIT-PERF-012](/kb/rules/h-recruit-perf-1/#h-recruit-perf-012), [H-RECRUIT-PERF-016](/kb/rules/h-recruit-perf-1/#h-recruit-perf-016), [H-RECRUIT-PERF-023](/kb/rules/h-recruit-perf-1/#h-recruit-perf-023), [H-RECRUIT-PERF-033](/kb/rules/h-recruit-perf-1/#h-recruit-perf-033), [H-RECRUIT-PERF-035](/kb/rules/h-recruit-perf-1/#h-recruit-perf-035), [H-RECRUIT-PERF-038](/kb/rules/h-recruit-perf-1/#h-recruit-perf-038), [H-RECRUIT-PERF-043](/kb/rules/h-recruit-perf-1/#h-recruit-perf-043), [H-RECRUIT-PERF-045](/kb/rules/h-recruit-perf-1/#h-recruit-perf-045), [H-RECRUIT-PERF-049](/kb/rules/h-recruit-perf-1/#h-recruit-perf-049), [H-RECRUIT-PERF-054](/kb/rules/h-recruit-perf-1/#h-recruit-perf-054), [H-RECRUIT-PERF-057](/kb/rules/h-recruit-perf-1/#h-recruit-perf-057), [H-RECRUIT-PERF-063](/kb/rules/h-recruit-perf-1/#h-recruit-perf-063), [H-RECRUIT-PERF-065](/kb/rules/h-recruit-perf-1/#h-recruit-perf-065), [H-RECRUIT-PERF-072](/kb/rules/h-recruit-perf-1/#h-recruit-perf-072), [H-RECRUIT-PERF-074](/kb/rules/h-recruit-perf-1/#h-recruit-perf-074), [H-RECRUIT-PERF-076](/kb/rules/h-recruit-perf-1/#h-recruit-perf-076), [H-RECRUIT-PERF-080](/kb/rules/h-recruit-perf-1/#h-recruit-perf-080), [H-RECRUIT-PERF-084](/kb/rules/h-recruit-perf-1/#h-recruit-perf-084), [H-RECRUIT-PERF-087](/kb/rules/h-recruit-perf-1/#h-recruit-perf-087), [H-RECRUIT-PERF-093](/kb/rules/h-recruit-perf-1/#h-recruit-perf-093), [H-RECRUIT-PERF-095](/kb/rules/h-recruit-perf-1/#h-recruit-perf-095), [H-RECRUIT-PERF-102](/kb/rules/h-recruit-perf-1/#h-recruit-perf-102), [H-RECRUIT-PERF-107](/kb/rules/h-recruit-perf-1/#h-recruit-perf-107), [H-RECRUIT-PERF-113](/kb/rules/h-recruit-perf-1/#h-recruit-perf-113), [H-RECRUIT-PERF-117](/kb/rules/h-recruit-perf-1/#h-recruit-perf-117), [H-RECRUIT-PERF-121](/kb/rules/h-recruit-perf-2/#h-recruit-perf-121), [H-RECRUIT-PERF-123](/kb/rules/h-recruit-perf-2/#h-recruit-perf-123), [H-RECRUIT-PERF-125](/kb/rules/h-recruit-perf-2/#h-recruit-perf-125), [H-RECRUIT-PERF-128](/kb/rules/h-recruit-perf-2/#h-recruit-perf-128), [H-RECRUIT-PERF-130](/kb/rules/h-recruit-perf-2/#h-recruit-perf-130), [H-RECRUIT-PERF-132](/kb/rules/h-recruit-perf-2/#h-recruit-perf-132), [H-RECRUIT-PERF-136](/kb/rules/h-recruit-perf-2/#h-recruit-perf-136), [H-RECRUIT-PERF-143](/kb/rules/h-recruit-perf-2/#h-recruit-perf-143), [H-RECRUIT-PERF-148](/kb/rules/h-recruit-perf-2/#h-recruit-perf-148), [H-RECRUIT-PERF-151](/kb/rules/h-recruit-perf-2/#h-recruit-perf-151) and [H-RECRUIT-PERF-154](/kb/rules/h-recruit-perf-2/#h-recruit-perf-154). Beyond them: notifications are visible only to their recipient except to System Manager ([H-RECRUIT-PERF-442](/kb/rules/h-recruit-perf-4/#h-recruit-perf-442)); goals of others need one of HR_ROLES ([H-RECRUIT-PERF-348](/kb/rules/h-recruit-perf-3/#h-recruit-perf-348)); approver lists are restricted ([H-RECRUIT-PERF-316](/kb/rules/h-recruit-perf-3/#h-recruit-perf-316) to [H-RECRUIT-PERF-321](/kb/rules/h-recruit-perf-3/#h-recruit-perf-321)). Some actions need more than their button suggests: adding feedback from an appraisal fails for a user who cannot submit feedback ([H-RECRUIT-PERF-298](/kb/rules/h-recruit-perf-3/#h-recruit-perf-298)), and in the shipped definition only the Interviewer role can submit Interview Feedback ([H-RECRUIT-PERF-373](/kb/rules/h-recruit-perf-4/#h-recruit-perf-373)).

## Configuration switches

| Setting | Effect | Rules |
| --- | --- | --- |
| HR Settings emp_created_by | Naming Series shows and requires the series on Employee and hides employee_number; any other value does the reverse and fills empty employee numbers with the record name | [H-RECRUIT-PERF-353](/kb/rules/h-recruit-perf-3/#h-recruit-perf-353), [H-RECRUIT-PERF-462](/kb/rules/h-recruit-perf-4/#h-recruit-perf-462) |
| HR Settings retirement_age | Capped at 100; printed in letters | [H-RECRUIT-PERF-278](/kb/rules/h-recruit-perf-3/#h-recruit-perf-278), [H-RECRUIT-PERF-354](/kb/rules/h-recruit-perf-3/#h-recruit-perf-354) |
| HR Settings frequency | Holiday reminder frequency; a change that leaves a gap stops the save until confirmed | [H-RECRUIT-PERF-269](/kb/rules/h-recruit-perf-3/#h-recruit-perf-269), [H-RECRUIT-PERF-355](/kb/rules/h-recruit-perf-3/#h-recruit-perf-355), [H-RECRUIT-PERF-356](/kb/rules/h-recruit-perf-3/#h-recruit-perf-356) |
| HR Settings check_vacancies | Turns on the offer vacancy check (off by default) | [H-RECRUIT-PERF-070](/kb/rules/h-recruit-perf-1/#h-recruit-perf-070), [H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403) |
| HR Settings send_interview_reminder, remind_before, interview_reminder_template, hiring_sender_email | Interview reminder mail | [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370) |
| HR Settings send_interview_feedback_reminder, feedback_reminder_notification_template | Feedback reminder mail | [H-RECRUIT-PERF-371](/kb/rules/h-recruit-perf-4/#h-recruit-perf-371) |
| Other HR Settings fields | Leave, shift, expense, advance and organisation chart switches defined here and consumed elsewhere | [H-RECRUIT-PERF-067](/kb/rules/h-recruit-perf-1/#h-recruit-perf-067) to [H-RECRUIT-PERF-071](/kb/rules/h-recruit-perf-1/#h-recruit-perf-071) |
| Appraisal Cycle kra_evaluation_method | Automated from goal progress, or manual rating | [H-RECRUIT-PERF-290](/kb/rules/h-recruit-perf-3/#h-recruit-perf-290), [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309) |
| Appraisal Cycle calculate_final_score_based_on_formula | Replaces the three score average | [H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297) |
| Appointment Letter Template is_default | Template used when none is chosen | [H-RECRUIT-PERF-271](/kb/rules/h-recruit-perf-3/#h-recruit-perf-271), [H-RECRUIT-PERF-283](/kb/rules/h-recruit-perf-3/#h-recruit-perf-283) to [H-RECRUIT-PERF-285](/kb/rules/h-recruit-perf-3/#h-recruit-perf-285) |
| Notification records Training Scheduled, Training Feedback | Enabled as shipped; disabling stops the training emails | [H-RECRUIT-PERF-467](/kb/rules/h-recruit-perf-4/#h-recruit-perf-467), [H-RECRUIT-PERF-468](/kb/rules/h-recruit-perf-4/#h-recruit-perf-468) |
| Job Opening publish, prevent_duplicate_applicant, publish_salary_range, publish_applications_received | Public page behaviour | [H-RECRUIT-PERF-108](/kb/rules/h-recruit-perf-1/#h-recruit-perf-108), [H-RECRUIT-PERF-112](/kb/rules/h-recruit-perf-1/#h-recruit-perf-112), [H-RECRUIT-PERF-387](/kb/rules/h-recruit-perf-4/#h-recruit-perf-387) |
| Employee Referral is_applicable_for_referral_bonus | Payment status and bonus action | [H-RECRUIT-PERF-333](/kb/rules/h-recruit-perf-3/#h-recruit-perf-333), [H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185) |

## Scheduled and background work

| When | Work | Rules |
| --- | --- | --- |
| Every scheduler tick | One email per Pending, not yet reminded interview dated from today up to the date of now plus `remind_before`; only dates are compared, so the start time is ignored. The field default is 00:15:00; an empty value is read as 01:00:00 | [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370) |
| Daily | Feedback reminders for interviews Under Review dated today or earlier whose `to_time` is not after the current time of day; repeated on every run | [H-RECRUIT-PERF-371](/kb/rules/h-recruit-perf-4/#h-recruit-perf-371) |
| Daily | Close Open openings whose closes_on has passed | [H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432) |
| Queued (long queue, timeout 600) | Appraisal creation for more than 30 appraisees | [H-RECRUIT-PERF-308](/kb/rules/h-recruit-perf-3/#h-recruit-perf-308), [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309) |
| Submission of a Training Event or Training Result | Email to attendees | [H-RECRUIT-PERF-467](/kb/rules/h-recruit-perf-4/#h-recruit-perf-467), [H-RECRUIT-PERF-468](/kb/rules/h-recruit-perf-4/#h-recruit-perf-468) |
| Install or upgrade | Create or mark the default appointment letter template | [H-RECRUIT-PERF-285](/kb/rules/h-recruit-perf-3/#h-recruit-perf-285) |
| On save events | Push notification delivery ([H-RECRUIT-PERF-439](/kb/rules/h-recruit-perf-4/#h-recruit-perf-439) to [H-RECRUIT-PERF-441](/kb/rules/h-recruit-perf-4/#h-recruit-perf-441)); goal and appraisal roll up ([H-RECRUIT-PERF-342](/kb/rules/h-recruit-perf-3/#h-recruit-perf-342) to [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344)); feedback averages ([H-RECRUIT-PERF-329](/kb/rules/h-recruit-perf-3/#h-recruit-perf-329), [H-RECRUIT-PERF-380](/kb/rules/h-recruit-perf-4/#h-recruit-perf-380)) | |

## Callable methods

| Method | Purpose | Rules |
| --- | --- | --- |
| set_shift_from_employee | Fill shift and hours on a letter | [H-RECRUIT-PERF-274](/kb/rules/h-recruit-perf-3/#h-recruit-perf-274) |
| set_appraisal_template, set_kras_and_rating_criteria | Load template rows into an appraisal | [H-RECRUIT-PERF-291](/kb/rules/h-recruit-perf-3/#h-recruit-perf-291), [H-RECRUIT-PERF-292](/kb/rules/h-recruit-perf-3/#h-recruit-perf-292) |
| add_feedback, get_feedback_history, get_kras_for_employee | Appraisal feedback and lookups | [H-RECRUIT-PERF-298](/kb/rules/h-recruit-perf-3/#h-recruit-perf-298), [H-RECRUIT-PERF-301](/kb/rules/h-recruit-perf-3/#h-recruit-perf-301) to [H-RECRUIT-PERF-303](/kb/rules/h-recruit-perf-3/#h-recruit-perf-303) |
| set_employees, create_appraisals, complete_cycle, get_appraisal_cycle_summary, get_employees_without_feedback | Cycle operations | [H-RECRUIT-PERF-306](/kb/rules/h-recruit-perf-3/#h-recruit-perf-306) to [H-RECRUIT-PERF-314](/kb/rules/h-recruit-perf-3/#h-recruit-perf-314) |
| get_approvers | Approver search for requests | [H-RECRUIT-PERF-316](/kb/rules/h-recruit-perf-3/#h-recruit-perf-316) to [H-RECRUIT-PERF-321](/kb/rules/h-recruit-perf-3/#h-recruit-perf-321) |
| set_feedback_criteria | Load rating criteria into feedback | [H-RECRUIT-PERF-330](/kb/rules/h-recruit-perf-3/#h-recruit-perf-330) |
| create_job_applicant, create_additional_salary | Referral actions | [H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335), [H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336) |
| get_children, add_tree_node, update_progress, update_status | Goal tree | [H-RECRUIT-PERF-346](/kb/rules/h-recruit-perf-3/#h-recruit-perf-346) to [H-RECRUIT-PERF-351](/kb/rules/h-recruit-perf-3/#h-recruit-perf-351) |
| set_proceed_with_frequency_change | Skip the frequency warning once | [H-RECRUIT-PERF-269](/kb/rules/h-recruit-perf-3/#h-recruit-perf-269) |
| reschedule_interview, get_interviewers, get_feedback, get_skill_wise_average_rating, update_job_applicant_status, get_expected_skill_set, create_interview_feedback, get_interviewer_list, get_events, get_applicable_interviewers | Interview operations | [H-RECRUIT-PERF-362](/kb/rules/h-recruit-perf-3/#h-recruit-perf-362) to [H-RECRUIT-PERF-369](/kb/rules/h-recruit-perf-4/#h-recruit-perf-369), [H-RECRUIT-PERF-372](/kb/rules/h-recruit-perf-4/#h-recruit-perf-372) to [H-RECRUIT-PERF-375](/kb/rules/h-recruit-perf-4/#h-recruit-perf-375), [H-RECRUIT-PERF-381](/kb/rules/h-recruit-perf-4/#h-recruit-perf-381) |
| create_interview (Interview Round, Interview Type, Job Applicant), schedule_interview, get_interview_details | Create and list interviews | [H-RECRUIT-PERF-382](/kb/rules/h-recruit-perf-4/#h-recruit-perf-382), [H-RECRUIT-PERF-383](/kb/rules/h-recruit-perf-4/#h-recruit-perf-383), [H-RECRUIT-PERF-392](/kb/rules/h-recruit-perf-4/#h-recruit-perf-392) to [H-RECRUIT-PERF-394](/kb/rules/h-recruit-perf-4/#h-recruit-perf-394) |
| make_employee (applicant, offer), create_kanban_board, get_applicant_to_hire_percentage | Applicant actions | [H-RECRUIT-PERF-390](/kb/rules/h-recruit-perf-4/#h-recruit-perf-390), [H-RECRUIT-PERF-391](/kb/rules/h-recruit-perf-4/#h-recruit-perf-391), [H-RECRUIT-PERF-395](/kb/rules/h-recruit-perf-4/#h-recruit-perf-395), [H-RECRUIT-PERF-407](/kb/rules/h-recruit-perf-4/#h-recruit-perf-407) |
| get_compensation_details, get_offer_acceptance_rate, get_leave_allocations, get_holiday_summary | Offer support | [H-RECRUIT-PERF-419](/kb/rules/h-recruit-perf-4/#h-recruit-perf-419) to [H-RECRUIT-PERF-422](/kb/rules/h-recruit-perf-4/#h-recruit-perf-422) |
| get_close_warning | Warning before closing an opening that has a staffing plan | [H-RECRUIT-PERF-427](/kb/rules/h-recruit-perf-4/#h-recruit-perf-427) |
| create_job_opening_from_template, make_job_opening, associate_job_opening, check_duplicate_job_requisition, get_avg_time_to_fill | Opening and requisition | [H-RECRUIT-PERF-433](/kb/rules/h-recruit-perf-4/#h-recruit-perf-433), [H-RECRUIT-PERF-435](/kb/rules/h-recruit-perf-4/#h-recruit-perf-435) to [H-RECRUIT-PERF-438](/kb/rules/h-recruit-perf-4/#h-recruit-perf-438) |
| set_job_requisitions, get_designation_counts, get_active_staffing_plan_details | Staffing plan | [H-RECRUIT-PERF-450](/kb/rules/h-recruit-perf-4/#h-recruit-perf-450) to [H-RECRUIT-PERF-452](/kb/rules/h-recruit-perf-4/#h-recruit-perf-452) |
| get_employees (Training Result) | Attendee rows of an event | [H-RECRUIT-PERF-461](/kb/rules/h-recruit-perf-4/#h-recruit-perf-461) |

## Behaviour that lives in the browser

These have no server counterpart unless a rule says otherwise, so a new system must decide whether to enforce them.

| Form | Behaviour | Rules |
| --- | --- | --- |
| Appointment Letter | Filters, default template, preview, email | [H-RECRUIT-PERF-157](/kb/rules/h-recruit-perf-2/#h-recruit-perf-157) to [H-RECRUIT-PERF-163](/kb/rules/h-recruit-perf-2/#h-recruit-perf-163) |
| Appraisal and cycle | Template loading, charts, manual score entry, cycle actions | [H-RECRUIT-PERF-164](/kb/rules/h-recruit-perf-2/#h-recruit-perf-164) to [H-RECRUIT-PERF-175](/kb/rules/h-recruit-perf-2/#h-recruit-perf-175) |
| Appraisal Template, Employee Grade | Grid and list filters | [H-RECRUIT-PERF-176](/kb/rules/h-recruit-perf-2/#h-recruit-perf-176), [H-RECRUIT-PERF-177](/kb/rules/h-recruit-perf-2/#h-recruit-perf-177) |
| Employee Grievance | Limits on the accused party and linked document types | [H-RECRUIT-PERF-178](/kb/rules/h-recruit-perf-2/#h-recruit-perf-178) to [H-RECRUIT-PERF-180](/kb/rules/h-recruit-perf-2/#h-recruit-perf-180) |
| Performance feedback | Default reviewer, filters | [H-RECRUIT-PERF-181](/kb/rules/h-recruit-perf-2/#h-recruit-perf-181) to [H-RECRUIT-PERF-183](/kb/rules/h-recruit-perf-2/#h-recruit-perf-183) |
| Referral | Reject, create applicant and bonus actions | [H-RECRUIT-PERF-184](/kb/rules/h-recruit-perf-2/#h-recruit-perf-184) to [H-RECRUIT-PERF-186](/kb/rules/h-recruit-perf-2/#h-recruit-perf-186) |
| Goal | Parent and KRA filters, bulk status actions, tree | [H-RECRUIT-PERF-187](/kb/rules/h-recruit-perf-2/#h-recruit-perf-187) to [H-RECRUIT-PERF-196](/kb/rules/h-recruit-perf-2/#h-recruit-perf-196) |
| HR Settings | Sender filters, cloud settings button | [H-RECRUIT-PERF-197](/kb/rules/h-recruit-perf-2/#h-recruit-perf-197), [H-RECRUIT-PERF-198](/kb/rules/h-recruit-perf-2/#h-recruit-perf-198) |
| Interview and feedback | Scheduling, feedback dialog, calendar, filters | [H-RECRUIT-PERF-199](/kb/rules/h-recruit-perf-2/#h-recruit-perf-199) to [H-RECRUIT-PERF-208](/kb/rules/h-recruit-perf-2/#h-recruit-perf-208) |
| Interview Round, Interview Type | Create interview, load designation skills | [H-RECRUIT-PERF-209](/kb/rules/h-recruit-perf-2/#h-recruit-perf-209) to [H-RECRUIT-PERF-212](/kb/rules/h-recruit-perf-2/#h-recruit-perf-212) |
| Job Applicant | Actions, resume preview, schedule dialog, kanban | [H-RECRUIT-PERF-213](/kb/rules/h-recruit-perf-2/#h-recruit-perf-213) to [H-RECRUIT-PERF-221](/kb/rules/h-recruit-perf-2/#h-recruit-perf-221) |
| Job Offer | Filters, email, recalculation queue, stale answer guard, telemetry | [H-RECRUIT-PERF-222](/kb/rules/h-recruit-perf-2/#h-recruit-perf-222) to [H-RECRUIT-PERF-241](/kb/rules/h-recruit-perf-3/#h-recruit-perf-241) |
| Job Opening and template | Plan lookup, close warning, template copy, route | [H-RECRUIT-PERF-242](/kb/rules/h-recruit-perf-3/#h-recruit-perf-242) to [H-RECRUIT-PERF-247](/kb/rules/h-recruit-perf-3/#h-recruit-perf-247) |
| Job Requisition | Referral headline, opening actions, duplicate warning | [H-RECRUIT-PERF-248](/kb/rules/h-recruit-perf-3/#h-recruit-perf-248) to [H-RECRUIT-PERF-251](/kb/rules/h-recruit-perf-3/#h-recruit-perf-251) |
| Staffing Plan | Row recalculation and checks | [H-RECRUIT-PERF-252](/kb/rules/h-recruit-perf-3/#h-recruit-perf-252) to [H-RECRUIT-PERF-256](/kb/rules/h-recruit-perf-3/#h-recruit-perf-256) |
| Training | Attendee filters, copy from event, result rows | [H-RECRUIT-PERF-257](/kb/rules/h-recruit-perf-3/#h-recruit-perf-257) to [H-RECRUIT-PERF-261](/kb/rules/h-recruit-perf-3/#h-recruit-perf-261) |
| Employee Promotion and Transfer | Property change picker | [H-RECRUIT-PERF-262](/kb/rules/h-recruit-perf-3/#h-recruit-perf-262) to [H-RECRUIT-PERF-265](/kb/rules/h-recruit-perf-3/#h-recruit-perf-265) |
| HR Settings tour | Three guided stops over naming, working hours and leave and expense settings | [H-RECRUIT-PERF-462](/kb/rules/h-recruit-perf-4/#h-recruit-perf-462) |

## India-specific behaviour

None was found in this package. Job Offer and the simulated salary assignment pass regional fields and offer a regional hook for hiding components ([H-RECRUIT-PERF-410](/kb/rules/h-recruit-perf-4/#h-recruit-perf-410), [H-RECRUIT-PERF-412](/kb/rules/h-recruit-perf-4/#h-recruit-perf-412), [H-RECRUIT-PERF-413](/kb/rules/h-recruit-perf-4/#h-recruit-perf-413)); any India content would be in the regional code outside this package.

## Reports

The package defines no reports. The dashboard figures are listed under Calculations (the applicant to hire figure ignores record-level access, [H-RECRUIT-PERF-465](/kb/rules/h-recruit-perf-4/#h-recruit-perf-465)), and the calendar, Gantt and tree views under the browser table.

## Porting notes

- The framework supplies document statuses, mandatory and fetch behaviour, naming series, mapping between documents, permissions and the tree positions of Goal. Rules describe definitions, not framework internals.
- Many writes go straight to the database and skip validation: discard statuses ([H-RECRUIT-PERF-324](/kb/rules/h-recruit-perf-3/#h-recruit-perf-324), [H-RECRUIT-PERF-334](/kb/rules/h-recruit-perf-3/#h-recruit-perf-334), [H-RECRUIT-PERF-364](/kb/rules/h-recruit-perf-4/#h-recruit-perf-364), [H-RECRUIT-PERF-406](/kb/rules/h-recruit-perf-4/#h-recruit-perf-406)), appraisal roll ups even on submitted records ([H-RECRUIT-PERF-300](/kb/rules/h-recruit-perf-3/#h-recruit-perf-300), [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344)), rescheduling ([H-RECRUIT-PERF-362](/kb/rules/h-recruit-perf-3/#h-recruit-perf-362)), referral sync ([H-RECRUIT-PERF-389](/kb/rules/h-recruit-perf-4/#h-recruit-perf-389)), attendee statuses ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455)), requisition association ([H-RECRUIT-PERF-436](/kb/rules/h-recruit-perf-4/#h-recruit-perf-436)). Make these explicit state transitions.
- The proceed flag for frequency change is held in one server process and shared by all users, so it is unreliable with several processes; a save refused before the reminder check also leaves it set ([H-RECRUIT-PERF-269](/kb/rules/h-recruit-perf-3/#h-recruit-perf-269)).
- Appraisal creation has no per employee transaction boundary; only duplicate errors are skipped ([H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309)).
- Uniqueness and limit checks (duplicate appraisal, offer, feedback, staffing limits, vacancies) are read then write with no lock visible in the code, so concurrent saves can pass both. HR Telemetry Milestone instead relies on a primary key ([H-RECRUIT-PERF-073](/kb/rules/h-recruit-perf-1/#h-recruit-perf-073)).
- Staffing Plan parent and subsidiary checks use row costs from before the current recomputation, so a new row without a cost escapes the parent cost limit and can fail the subsidiary minimum ([H-RECRUIT-PERF-443](/kb/rules/h-recruit-perf-4/#h-recruit-perf-443), [H-RECRUIT-PERF-466](/kb/rules/h-recruit-perf-4/#h-recruit-perf-466)).
- The staffing plan lookup for offers takes the first of several matches in no defined order ([H-RECRUIT-PERF-404](/kb/rules/h-recruit-perf-4/#h-recruit-perf-404)). The approver list has no guaranteed order ([H-RECRUIT-PERF-319](/kb/rules/h-recruit-perf-3/#h-recruit-perf-319)).
- The mappings for opening template and requisition place their field map outside the document entry, so it is not applied; framework copying of same-named and link fields, and a fetch on vacancies, fill the values ([H-RECRUIT-PERF-433](/kb/rules/h-recruit-perf-4/#h-recruit-perf-433), [H-RECRUIT-PERF-437](/kb/rules/h-recruit-perf-4/#h-recruit-perf-437)).
- Fragile or apparently unused: the Interview Round callable and form without a document type ([H-RECRUIT-PERF-209](/kb/rules/h-recruit-perf-2/#h-recruit-perf-209), [H-RECRUIT-PERF-382](/kb/rules/h-recruit-perf-4/#h-recruit-perf-382)); the interviewer search testing a lower case role name with no caller ([H-RECRUIT-PERF-374](/kb/rules/h-recruit-perf-4/#h-recruit-perf-374)); the parent goal save setting its skip flags as plain attributes ([H-RECRUIT-PERF-343](/kb/rules/h-recruit-perf-3/#h-recruit-perf-343)); an unreachable clear statement on Interview Feedback ([H-RECRUIT-PERF-208](/kb/rules/h-recruit-perf-2/#h-recruit-perf-208)).
- Inconsistencies to decide on: browser and server build opening routes differently ([H-RECRUIT-PERF-246](/kb/rules/h-recruit-perf-3/#h-recruit-perf-246), [H-RECRUIT-PERF-424](/kb/rules/h-recruit-perf-4/#h-recruit-perf-424)); manual score limit is 5 in the browser but the star count on the server ([H-RECRUIT-PERF-168](/kb/rules/h-recruit-perf-2/#h-recruit-perf-168), [H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293)); feedback fixes 5 stars while self rating reads the field ([H-RECRUIT-PERF-295](/kb/rules/h-recruit-perf-3/#h-recruit-perf-295), [H-RECRUIT-PERF-328](/kb/rules/h-recruit-perf-3/#h-recruit-perf-328)); offer vacancy check counts offers of every status ([H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403)); creating an employee from an offer checks no status on the server ([H-RECRUIT-PERF-407](/kb/rules/h-recruit-perf-4/#h-recruit-perf-407)); creating an additional salary is blocked by any referencing record while the form counts only submitted ones ([H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185), [H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336)); creating a referral applicant checks no earlier applicant, and its test for the spelling In process means an In Process or Cancelled referral produces an invalid applicant status ([H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335)).
- Failures a port should handle deliberately: an empty final score formula ([H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297)), a plan without a row for the opening designation ([H-RECRUIT-PERF-429](/kb/rules/h-recruit-perf-4/#h-recruit-perf-429)), an existing draft Additional Salary when drafting a referral bonus ([H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336)), one invalid opening stopping the daily closing run ([H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432)), and a caught applicant status failure that is not rolled back ([H-RECRUIT-PERF-369](/kb/rules/h-recruit-perf-4/#h-recruit-perf-369)).
- Appraisal refresh writes rows before the total is checked and relies on the surrounding transaction ([H-RECRUIT-PERF-300](/kb/rules/h-recruit-perf-3/#h-recruit-perf-300)). Duplicate Training Results are checked by a read before write ([H-RECRUIT-PERF-459](/kb/rules/h-recruit-perf-4/#h-recruit-perf-459)).
- Performance: goal saves cascade up the tree and each may recompute an appraisal ([H-RECRUIT-PERF-342](/kb/rules/h-recruit-perf-3/#h-recruit-perf-342) to [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344)); the offer solver evaluates the salary structure repeatedly ([H-RECRUIT-PERF-416](/kb/rules/h-recruit-perf-4/#h-recruit-perf-416)).

## Open questions

- How does a referral `department` get a value, given that its fetch source field does not exist ([H-RECRUIT-PERF-052](/kb/rules/h-recruit-perf-1/#h-recruit-perf-052))?
- After the browser rejects a manual score above 5, the earned score of the row may stay as it was until another edit ([H-RECRUIT-PERF-168](/kb/rules/h-recruit-perf-2/#h-recruit-perf-168)). A port should decide whether to recompute it.
- The server and the browser can build different opening routes ([H-RECRUIT-PERF-246](/kb/rules/h-recruit-perf-3/#h-recruit-perf-246), [H-RECRUIT-PERF-424](/kb/rules/h-recruit-perf-4/#h-recruit-perf-424)). Which form should a port keep?
- Appraisal start and end dates are not filled by this package, so the period overlap test may rarely apply ([H-RECRUIT-PERF-289](/kb/rules/h-recruit-perf-3/#h-recruit-perf-289)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/h-recruit-perf-1/) | H-RECRUIT-PERF-001 to H-RECRUIT-PERF-120 |
| [Part 2](/kb/rules/h-recruit-perf-2/) | H-RECRUIT-PERF-121 to H-RECRUIT-PERF-240 |
| [Part 3](/kb/rules/h-recruit-perf-3/) | H-RECRUIT-PERF-241 to H-RECRUIT-PERF-363 |
| [Part 4](/kb/rules/h-recruit-perf-4/) | H-RECRUIT-PERF-364 to H-RECRUIT-PERF-468 |
