---
title: "HR: recruitment, performance, training and HR records (part 4)"
description: "Staffing plans, job openings, applicants, interviews, offers, appointment letters, appraisal, goals, training, grievances and referrals."
sidebar:
  order: 63
---

## Scope

This part covers the path from a staffing need to an appointment letter, performance review, training, grievances, referrals and small HR records. None of these posts to any ledger. The only hand-off to payroll is a referral bonus draft and the simulated pay breakup of a job offer.

The rules for this part were read once and not re-read line by line. Every requirement here carries the tag [single pass]: confirm it before building.

## Concepts and records

| Record | Represents | ERPNext name |
|---|---|---|
| Staffing plan and row | Hiring budget for a period by designation | Staffing Plan, Staffing Plan Detail ([H-RECRUIT-PERF-134](/kb/rules/h-recruit-perf-2/#h-recruit-perf-134), [H-RECRUIT-PERF-445](/kb/rules/h-recruit-perf-4/#h-recruit-perf-445)) |
| Requisition | Request to fill positions | Job Requisition ([H-RECRUIT-PERF-119](/kb/rules/h-recruit-perf-1/#h-recruit-perf-119)) |
| Opening and template | A vacancy, optionally public | Job Opening, Job Opening Template ([H-RECRUIT-PERF-424](/kb/rules/h-recruit-perf-4/#h-recruit-perf-424), [H-RECRUIT-PERF-433](/kb/rules/h-recruit-perf-4/#h-recruit-perf-433)) |
| Applicant and source | A candidate | Job Applicant, Job Applicant Source ([H-RECRUIT-PERF-386](/kb/rules/h-recruit-perf-4/#h-recruit-perf-386)) |
| Referral | Employee recommends a candidate | Employee Referral ([H-RECRUIT-PERF-331](/kb/rules/h-recruit-perf-3/#h-recruit-perf-331)) |
| Interview, type, feedback | Scheduled interview and verdicts | Interview, Interview Type, Interview Feedback ([H-RECRUIT-PERF-358](/kb/rules/h-recruit-perf-3/#h-recruit-perf-358), [H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379)) |
| Job offer and terms | Offer with pay breakup | Job Offer, Offer Term ([H-RECRUIT-PERF-397](/kb/rules/h-recruit-perf-4/#h-recruit-perf-397)) |
| Appointment letter and template | Letter of appointment | Appointment Letter, Appointment Letter Template ([H-RECRUIT-PERF-271](/kb/rules/h-recruit-perf-3/#h-recruit-perf-271)) |
| Appraisal cycle, template, appraisal | Review period and reviews | Appraisal Cycle, Appraisal Template, Appraisal ([H-RECRUIT-PERF-286](/kb/rules/h-recruit-perf-3/#h-recruit-perf-286), [H-RECRUIT-PERF-305](/kb/rules/h-recruit-perf-3/#h-recruit-perf-305)) |
| Goal | Target in a tree | Goal ([H-RECRUIT-PERF-338](/kb/rules/h-recruit-perf-3/#h-recruit-perf-338)) |
| Performance feedback | One reviewer's ratings | Employee Performance Feedback ([H-RECRUIT-PERF-325](/kb/rules/h-recruit-perf-3/#h-recruit-perf-325)) |
| Training event, feedback, result | Sessions and outcomes | Training Event, Training Feedback, Training Result ([H-RECRUIT-PERF-453](/kb/rules/h-recruit-perf-4/#h-recruit-perf-453), [H-RECRUIT-PERF-456](/kb/rules/h-recruit-perf-4/#h-recruit-perf-456), [H-RECRUIT-PERF-458](/kb/rules/h-recruit-perf-4/#h-recruit-perf-458)) |
| Grievance | A complaint | Employee Grievance ([H-RECRUIT-PERF-040](/kb/rules/h-recruit-perf-1/#h-recruit-perf-040)) |
| Employee document and type | Documents held for an employee | Employee Document, Employee Document Type ([H-RECRUIT-PERF-030](/kb/rules/h-recruit-perf-1/#h-recruit-perf-030), [H-RECRUIT-PERF-032](/kb/rules/h-recruit-perf-1/#h-recruit-perf-032)) |
| Notification | Mobile message | PWA Notification ([H-RECRUIT-PERF-442](/kb/rules/h-recruit-perf-4/#h-recruit-perf-442)) |

~~~mermaid
flowchart LR
  P[Staffing plan] --> Q[Requisition] --> O[Opening] --> A[Applicant] --> I[Interview] --> F[Offer] --> E[Employee]
  F --> L[Appointment letter]
~~~

## Lifecycles

| Record | Statuses | Transitions |
|---|---|---|
| Requisition | Pending, Open and Approved, Rejected, Filled, On Hold, Cancelled | Set by users; closing a linked opening sets Filled ([H-RECRUIT-PERF-119](/kb/rules/h-recruit-perf-1/#h-recruit-perf-119), [H-RECRUIT-PERF-430](/kb/rules/h-recruit-perf-4/#h-recruit-perf-430)) |
| Opening | Open, Closed | User or daily close after closing date ([H-RECRUIT-PERF-425](/kb/rules/h-recruit-perf-4/#h-recruit-perf-425), [H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432)) |
| Applicant | Open, Replied, Shortlisted, Rejected, Hold, Accepted | Actions, interview outcome on request, offer decision ([H-RECRUIT-PERF-361](/kb/rules/h-recruit-perf-4/#h-recruit-perf-361), [H-RECRUIT-PERF-405](/kb/rules/h-recruit-perf-4/#h-recruit-perf-405)) |
| Referral | Pending, In Process, Accepted, Rejected, Cancelled | Applicant creation and status copy ([H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335), [H-RECRUIT-PERF-389](/kb/rules/h-recruit-perf-4/#h-recruit-perf-389)) |
| Interview | Pending, Under Review, Cleared, Rejected, Cancelled | Only Cleared or Rejected submits ([H-RECRUIT-PERF-360](/kb/rules/h-recruit-perf-3/#h-recruit-perf-360)) |
| Offer | Draft, Ready to Send, Awaiting Response, Accepted, Rejected, Cancelled | See diagram ([H-RECRUIT-PERF-398](/kb/rules/h-recruit-perf-4/#h-recruit-perf-398), [H-RECRUIT-PERF-399](/kb/rules/h-recruit-perf-4/#h-recruit-perf-399), [H-RECRUIT-PERF-406](/kb/rules/h-recruit-perf-4/#h-recruit-perf-406)) |
| Appraisal cycle | Not Started, In Progress, Completed | Started, completed with no draft appraisals, reopened ([H-RECRUIT-PERF-171](/kb/rules/h-recruit-perf-2/#h-recruit-perf-171), [H-RECRUIT-PERF-310](/kb/rules/h-recruit-perf-3/#h-recruit-perf-310)) |
| Goal | Pending, In Progress, Completed, Archived, Closed | Derived from progress unless Archived or Closed ([H-RECRUIT-PERF-341](/kb/rules/h-recruit-perf-3/#h-recruit-perf-341)) |
| Grievance | Open, Investigated, Resolved, Invalid, Cancelled | Only Invalid or Resolved submits ([H-RECRUIT-PERF-323](/kb/rules/h-recruit-perf-3/#h-recruit-perf-323)) |
| Training event | Scheduled, Completed, Cancelled | A submitted result completes it ([H-RECRUIT-PERF-460](/kb/rules/h-recruit-perf-4/#h-recruit-perf-460)) |
| Training attendee | Open, Invited, Completed, Feedback Submitted | Event status and feedback ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455), [H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457)) |

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> ReadyToSend: submit
  ReadyToSend --> AwaitingResponse: email sent to applicant
  AwaitingResponse --> Accepted
  AwaitingResponse --> Rejected
  Draft --> Cancelled: discard
~~~

## Requirements

### Planning and vacancies

### HR-R-301 Staffing plan [single pass]
A plan must have ordered dates. Each row's positions are vacancies plus active employees of the designation; row cost is vacancies times cost per position; the budget is their sum. A row must be refused if a submitted plan of the company has the same designation in an overlapping period, if it exceeds the parent company plan (alone or with other subsidiaries), or if it is below the sum of subsidiary plans. Design decision: run these checks on recomputed figures, because the source checks old ones. ([H-RECRUIT-PERF-443](/kb/rules/h-recruit-perf-4/#h-recruit-perf-443), [H-RECRUIT-PERF-444](/kb/rules/h-recruit-perf-4/#h-recruit-perf-444), [H-RECRUIT-PERF-445](/kb/rules/h-recruit-perf-4/#h-recruit-perf-445), [H-RECRUIT-PERF-446](/kb/rules/h-recruit-perf-4/#h-recruit-perf-446), [H-RECRUIT-PERF-447](/kb/rules/h-recruit-perf-4/#h-recruit-perf-447), [H-RECRUIT-PERF-448](/kb/rules/h-recruit-perf-4/#h-recruit-perf-448), [H-RECRUIT-PERF-449](/kb/rules/h-recruit-perf-4/#h-recruit-perf-449), [H-RECRUIT-PERF-451](/kb/rules/h-recruit-perf-4/#h-recruit-perf-451), [H-RECRUIT-PERF-452](/kb/rules/h-recruit-perf-4/#h-recruit-perf-452))

### HR-R-302 Requisition [single pass]
A requisition records designation, positions, expected pay and requester. A similar open requisition gives a warning only. An opening can be created from it or linked to it, and time to fill runs from posting to completion. ([H-RECRUIT-PERF-119](/kb/rules/h-recruit-perf-1/#h-recruit-perf-119), [H-RECRUIT-PERF-120](/kb/rules/h-recruit-perf-1/#h-recruit-perf-120), [H-RECRUIT-PERF-434](/kb/rules/h-recruit-perf-4/#h-recruit-perf-434), [H-RECRUIT-PERF-435](/kb/rules/h-recruit-perf-4/#h-recruit-perf-435), [H-RECRUIT-PERF-436](/kb/rules/h-recruit-perf-4/#h-recruit-perf-436), [H-RECRUIT-PERF-437](/kb/rules/h-recruit-perf-4/#h-recruit-perf-437), [H-RECRUIT-PERF-438](/kb/rules/h-recruit-perf-4/#h-recruit-perf-438))
- Negative positions or expected pay are refused, and a Filled requisition requires a completion date. ([H-RECRUIT-PERF-119](/kb/rules/h-recruit-perf-1/#h-recruit-perf-119), [H-RECRUIT-PERF-120](/kb/rules/h-recruit-perf-1/#h-recruit-perf-120))

### HR-R-303 Opening [single pass]
An opening that is not Closed and names no staffing plan must attach the one active today, if any; with a plan and planned vacancies it is refused when the planned positions are no more than active employees plus other open openings. Closing clears the closing date and records when it closed; reopening clears that. Closing dates must not precede posting. A daily job closes expired openings. Closing marks a linked requisition Filled. Publishing gives a public page with a route. ([H-RECRUIT-PERF-424](/kb/rules/h-recruit-perf-4/#h-recruit-perf-424), [H-RECRUIT-PERF-425](/kb/rules/h-recruit-perf-4/#h-recruit-perf-425), [H-RECRUIT-PERF-426](/kb/rules/h-recruit-perf-4/#h-recruit-perf-426), [H-RECRUIT-PERF-428](/kb/rules/h-recruit-perf-4/#h-recruit-perf-428), [H-RECRUIT-PERF-429](/kb/rules/h-recruit-perf-4/#h-recruit-perf-429), [H-RECRUIT-PERF-430](/kb/rules/h-recruit-perf-4/#h-recruit-perf-430), [H-RECRUIT-PERF-431](/kb/rules/h-recruit-perf-4/#h-recruit-perf-431), [H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432), [H-RECRUIT-PERF-270](/kb/rules/h-recruit-perf-3/#h-recruit-perf-270))

### Applicants, referrals and interviews

### HR-R-310 Applicant [single pass]
An applicant needs a valid email when given. A web application naming an opening needs it to exist, be published and be open; a closed opening refuses all; an opening may refuse a second application from the same email. A web applicant defaults to the website source. ([H-RECRUIT-PERF-386](/kb/rules/h-recruit-perf-4/#h-recruit-perf-386), [H-RECRUIT-PERF-387](/kb/rules/h-recruit-perf-4/#h-recruit-perf-387), [H-RECRUIT-PERF-388](/kb/rules/h-recruit-perf-4/#h-recruit-perf-388))

### HR-R-311 Referral [single pass]
The referrer must be active and the candidate email unique among live referrals. Saving sets Pending; creating an applicant sets In Process; the applicant's status then updates it (Accepted and Rejected are copied; Open, Replied and Hold give In Process; Shortlisted changes nothing). An accepted, bonus-eligible referral may draft one additional earning for the referrer. Design decision: keep the status stable on later saves and refuse a second applicant, because the source resets to Pending and checks neither. ([H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185), [H-RECRUIT-PERF-331](/kb/rules/h-recruit-perf-3/#h-recruit-perf-331), [H-RECRUIT-PERF-332](/kb/rules/h-recruit-perf-3/#h-recruit-perf-332), [H-RECRUIT-PERF-333](/kb/rules/h-recruit-perf-3/#h-recruit-perf-333), [H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335), [H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336), [H-RECRUIT-PERF-389](/kb/rules/h-recruit-perf-4/#h-recruit-perf-389))

### HR-R-312 Interview [single pass]
An interview must match the applicant's designation and must not repeat a submitted interview of the same applicant and type. Only Cleared or Rejected submits, and the applicant status update is offered. A draft may be rescheduled with mail to interviewers and applicant. ([H-RECRUIT-PERF-358](/kb/rules/h-recruit-perf-3/#h-recruit-perf-358), [H-RECRUIT-PERF-359](/kb/rules/h-recruit-perf-3/#h-recruit-perf-359), [H-RECRUIT-PERF-360](/kb/rules/h-recruit-perf-3/#h-recruit-perf-360), [H-RECRUIT-PERF-361](/kb/rules/h-recruit-perf-4/#h-recruit-perf-361), [H-RECRUIT-PERF-362](/kb/rules/h-recruit-perf-4/#h-recruit-perf-362), [H-RECRUIT-PERF-363](/kb/rules/h-recruit-perf-4/#h-recruit-perf-363), [H-RECRUIT-PERF-392](/kb/rules/h-recruit-perf-4/#h-recruit-perf-392), [H-RECRUIT-PERF-393](/kb/rules/h-recruit-perf-4/#h-recruit-perf-393))

### HR-R-313 Feedback [single pass]
Only a listed interviewer may give feedback, one submitted per interviewer and interview, submitted not before the interview date; the call that submits feedback from the interview accepts only the signed-in interviewer. The interview average is the mean of submitted feedback averages. ([H-RECRUIT-PERF-373](/kb/rules/h-recruit-perf-4/#h-recruit-perf-373), [H-RECRUIT-PERF-376](/kb/rules/h-recruit-perf-4/#h-recruit-perf-376), [H-RECRUIT-PERF-377](/kb/rules/h-recruit-perf-4/#h-recruit-perf-377), [H-RECRUIT-PERF-378](/kb/rules/h-recruit-perf-4/#h-recruit-perf-378), [H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379), [H-RECRUIT-PERF-380](/kb/rules/h-recruit-perf-4/#h-recruit-perf-380))
- A feedback average divides by all skill rows, including unrated ones. ([H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379))

### HR-R-314 Reminders [single pass]
When enabled, the system must mail interviewers and applicant before pending interviews and remind interviewers daily of missing feedback for interviews under review. ([H-RECRUIT-PERF-366](/kb/rules/h-recruit-perf-4/#h-recruit-perf-366), [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370), [H-RECRUIT-PERF-371](/kb/rules/h-recruit-perf-4/#h-recruit-perf-371))

### Offers and letters

### HR-R-320 Offer checks [single pass]
There must be one live offer per applicant email. When the vacancy check is on and a submitted plan of the company for the designation covers the offer date, refuse if its vacancies are used up by submitted offers of that designation and company dated within the plan period. Design decision: do not count rejected or cancelled offers against vacancies, because the source counts all. ([H-RECRUIT-PERF-397](/kb/rules/h-recruit-perf-4/#h-recruit-perf-397), [H-RECRUIT-PERF-402](/kb/rules/h-recruit-perf-4/#h-recruit-perf-402), [H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403), [H-RECRUIT-PERF-404](/kb/rules/h-recruit-perf-4/#h-recruit-perf-404))

### HR-R-321 Offer pay breakup [single pass]
With a salary structure and a basis, pay must be simulated for a would-be employee: solve the base for a target cost, or derive cost and gross from the base. Recompute only when inputs change, so a saved breakup keeps its figures. Gross is annual earnings over pay periods. ([H-RECRUIT-PERF-408](/kb/rules/h-recruit-perf-4/#h-recruit-perf-408), [H-RECRUIT-PERF-409](/kb/rules/h-recruit-perf-4/#h-recruit-perf-409), [H-RECRUIT-PERF-410](/kb/rules/h-recruit-perf-4/#h-recruit-perf-410), [H-RECRUIT-PERF-411](/kb/rules/h-recruit-perf-4/#h-recruit-perf-411), [H-RECRUIT-PERF-412](/kb/rules/h-recruit-perf-4/#h-recruit-perf-412), [H-RECRUIT-PERF-414](/kb/rules/h-recruit-perf-4/#h-recruit-perf-414), [H-RECRUIT-PERF-415](/kb/rules/h-recruit-perf-4/#h-recruit-perf-415), [H-RECRUIT-PERF-416](/kb/rules/h-recruit-perf-4/#h-recruit-perf-416), [H-RECRUIT-PERF-417](/kb/rules/h-recruit-perf-4/#h-recruit-perf-417), [H-RECRUIT-PERF-418](/kb/rules/h-recruit-perf-4/#h-recruit-perf-418))
- Without a structure or basis, gross is zero and the breakup empty; cost is also zeroed when a structure is chosen without a basis. ([H-RECRUIT-PERF-408](/kb/rules/h-recruit-perf-4/#h-recruit-perf-408))

### HR-R-322 Offer terms and response [single pass]
Leave allocations come from the leave policy without unpaid types; weekly offs and holiday count from the holiday calendar, kept if typed by hand unless the calendar changes. A sent email to the applicant, by a user with email permission on the offer, moves a submitted Ready to Send offer to Awaiting Response. Accepted or Rejected copies to the applicant. An employee record can be prepared from an offer or applicant. Design decision: require Accepted for that, because the source checks no status. ([H-RECRUIT-PERF-398](/kb/rules/h-recruit-perf-4/#h-recruit-perf-398), [H-RECRUIT-PERF-399](/kb/rules/h-recruit-perf-4/#h-recruit-perf-399), [H-RECRUIT-PERF-400](/kb/rules/h-recruit-perf-4/#h-recruit-perf-400), [H-RECRUIT-PERF-401](/kb/rules/h-recruit-perf-4/#h-recruit-perf-401), [H-RECRUIT-PERF-405](/kb/rules/h-recruit-perf-4/#h-recruit-perf-405), [H-RECRUIT-PERF-390](/kb/rules/h-recruit-perf-4/#h-recruit-perf-390), [H-RECRUIT-PERF-407](/kb/rules/h-recruit-perf-4/#h-recruit-perf-407), [H-RECRUIT-PERF-421](/kb/rules/h-recruit-perf-4/#h-recruit-perf-421), [H-RECRUIT-PERF-422](/kb/rules/h-recruit-perf-4/#h-recruit-perf-422))

### HR-R-323 Appointment letter [single pass]
A letter takes its body from the chosen or default template (only one default), its shift from the latest Active submitted assignment covering the appointment date or else the default shift, and working hours as the clock difference modulo 24 hours to 2 decimals (on save only when empty or zero). Placeholders are filled in the printed copy only, escaped. ([H-RECRUIT-PERF-271](/kb/rules/h-recruit-perf-3/#h-recruit-perf-271), [H-RECRUIT-PERF-273](/kb/rules/h-recruit-perf-3/#h-recruit-perf-273), [H-RECRUIT-PERF-274](/kb/rules/h-recruit-perf-3/#h-recruit-perf-274), [H-RECRUIT-PERF-275](/kb/rules/h-recruit-perf-3/#h-recruit-perf-275), [H-RECRUIT-PERF-276](/kb/rules/h-recruit-perf-3/#h-recruit-perf-276), [H-RECRUIT-PERF-277](/kb/rules/h-recruit-perf-3/#h-recruit-perf-277), [H-RECRUIT-PERF-278](/kb/rules/h-recruit-perf-3/#h-recruit-perf-278), [H-RECRUIT-PERF-283](/kb/rules/h-recruit-perf-3/#h-recruit-perf-283))

### Performance

### HR-R-330 Cycle [single pass]
A cycle selects active employees by department, branch and designation with each designation's template, creates one draft appraisal each (in the background above 30), cannot change its scoring method once appraisals exist, and completes only when none is draft. A completed cycle blocks appraisals, feedback and goals. ([H-RECRUIT-PERF-305](/kb/rules/h-recruit-perf-3/#h-recruit-perf-305), [H-RECRUIT-PERF-306](/kb/rules/h-recruit-perf-3/#h-recruit-perf-306), [H-RECRUIT-PERF-307](/kb/rules/h-recruit-perf-3/#h-recruit-perf-307), [H-RECRUIT-PERF-308](/kb/rules/h-recruit-perf-3/#h-recruit-perf-308), [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309), [H-RECRUIT-PERF-310](/kb/rules/h-recruit-perf-3/#h-recruit-perf-310), [H-RECRUIT-PERF-311](/kb/rules/h-recruit-perf-3/#h-recruit-perf-311))
- A cycle ending before it starts is refused. Creating appraisals is refused with no appraisees or when one has no template; an employee whose appraisal is a duplicate is skipped. ([H-RECRUIT-PERF-305](/kb/rules/h-recruit-perf-3/#h-recruit-perf-305), [H-RECRUIT-PERF-308](/kb/rules/h-recruit-perf-3/#h-recruit-perf-308), [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309))

### HR-R-331 Appraisal [single pass]
One live appraisal per employee per cycle or overlapping period, not for an Inactive employee, and each non-empty weight table must total 100 after rounding to 2 decimals. Scores are in "Calculations in full". ([H-RECRUIT-PERF-286](/kb/rules/h-recruit-perf-3/#h-recruit-perf-286), [H-RECRUIT-PERF-287](/kb/rules/h-recruit-perf-3/#h-recruit-perf-287), [H-RECRUIT-PERF-288](/kb/rules/h-recruit-perf-3/#h-recruit-perf-288), [H-RECRUIT-PERF-289](/kb/rules/h-recruit-perf-3/#h-recruit-perf-289), [H-RECRUIT-PERF-292](/kb/rules/h-recruit-perf-3/#h-recruit-perf-292), [H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293), [H-RECRUIT-PERF-294](/kb/rules/h-recruit-perf-3/#h-recruit-perf-294), [H-RECRUIT-PERF-295](/kb/rules/h-recruit-perf-3/#h-recruit-perf-295), [H-RECRUIT-PERF-296](/kb/rules/h-recruit-perf-3/#h-recruit-perf-296), [H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297), [H-RECRUIT-PERF-315](/kb/rules/h-recruit-perf-3/#h-recruit-perf-315))
- A manual goal score above the number of rating stars is refused. ([H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293))

### HR-R-332 Goals [single pass]
A child goal must share employee, key result area and cycle with its parent; end not before start; progress at most 100 (Design decision: also at least 0). Parent progress is the mean of non-archived children and rolls up the tree and into the appraisal. Only System Manager, HR Manager and HR User may change others' goals. Design decision: do not rewrite submitted appraisals, because the source does. ([H-RECRUIT-PERF-266](/kb/rules/h-recruit-perf-3/#h-recruit-perf-266), [H-RECRUIT-PERF-337](/kb/rules/h-recruit-perf-3/#h-recruit-perf-337), [H-RECRUIT-PERF-338](/kb/rules/h-recruit-perf-3/#h-recruit-perf-338), [H-RECRUIT-PERF-339](/kb/rules/h-recruit-perf-3/#h-recruit-perf-339), [H-RECRUIT-PERF-340](/kb/rules/h-recruit-perf-3/#h-recruit-perf-340), [H-RECRUIT-PERF-341](/kb/rules/h-recruit-perf-3/#h-recruit-perf-341), [H-RECRUIT-PERF-342](/kb/rules/h-recruit-perf-3/#h-recruit-perf-342), [H-RECRUIT-PERF-343](/kb/rules/h-recruit-perf-3/#h-recruit-perf-343), [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344), [H-RECRUIT-PERF-345](/kb/rules/h-recruit-perf-3/#h-recruit-perf-345), [H-RECRUIT-PERF-348](/kb/rules/h-recruit-perf-3/#h-recruit-perf-348), [H-RECRUIT-PERF-300](/kb/rules/h-recruit-perf-3/#h-recruit-perf-300))
- Saving is refused for an Inactive employee or a goal on a Completed cycle. ([H-RECRUIT-PERF-338](/kb/rules/h-recruit-perf-3/#h-recruit-perf-338))

### HR-R-333 Performance feedback [single pass]
A reviewer must be the signed-in employee unless authorised, must not review themselves, and both must be active. Feedback submission and cancellation update the appraisal's average and final score. ([H-RECRUIT-PERF-325](/kb/rules/h-recruit-perf-3/#h-recruit-perf-325), [H-RECRUIT-PERF-326](/kb/rules/h-recruit-perf-3/#h-recruit-perf-326), [H-RECRUIT-PERF-327](/kb/rules/h-recruit-perf-3/#h-recruit-perf-327), [H-RECRUIT-PERF-328](/kb/rules/h-recruit-perf-3/#h-recruit-perf-328), [H-RECRUIT-PERF-329](/kb/rules/h-recruit-perf-3/#h-recruit-perf-329), [H-RECRUIT-PERF-298](/kb/rules/h-recruit-perf-3/#h-recruit-perf-298), [H-RECRUIT-PERF-301](/kb/rules/h-recruit-perf-3/#h-recruit-perf-301))
- Feedback is refused when the appraisal belongs to another employee, the rating weightages do not total 100, or the cycle is Completed. ([H-RECRUIT-PERF-325](/kb/rules/h-recruit-perf-3/#h-recruit-perf-325), [H-RECRUIT-PERF-327](/kb/rules/h-recruit-perf-3/#h-recruit-perf-327))

### Training

### HR-R-340 Event and feedback [single pass]
An event must end after it starts. Only an attendee of a submitted event who was not absent may give feedback; submitting marks the attendee Feedback Submitted. ([H-RECRUIT-PERF-453](/kb/rules/h-recruit-perf-4/#h-recruit-perf-453), [H-RECRUIT-PERF-454](/kb/rules/h-recruit-perf-4/#h-recruit-perf-454), [H-RECRUIT-PERF-456](/kb/rules/h-recruit-perf-4/#h-recruit-perf-456), [H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457))
- Cancelling feedback sets the attendee to Completed, whatever the status was before. ([H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457))

### HR-R-341 Result [single pass]
One live result per submitted event. Submitting completes the event, which completes present attendees who have not submitted feedback; rescheduling returns them to Open. Design decision: refuse duplicate feedback per attendee, because the source does not check. ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455), [H-RECRUIT-PERF-458](/kb/rules/h-recruit-perf-4/#h-recruit-perf-458), [H-RECRUIT-PERF-459](/kb/rules/h-recruit-perf-4/#h-recruit-perf-459), [H-RECRUIT-PERF-460](/kb/rules/h-recruit-perf-4/#h-recruit-perf-460), [H-RECRUIT-PERF-461](/kb/rules/h-recruit-perf-4/#h-recruit-perf-461))

### Actions offered by the forms

The source enforces the rules below only in the form. Design decision: enforce each on the server too, because a direct call bypasses a form.

### HR-R-345 Recruitment actions [single pass]
A pending submitted referral may be rejected or turned into an applicant. A referral bonus may be drafted only for an Accepted, bonus-eligible referral with no submitted additional earning. An Open applicant may be shortlisted or rejected, and any applicant not Rejected or Accepted may be scheduled for interview, excluding Rejected applicants from interview choice. A listed interviewer without feedback may give it, with a mandatory skill table and a result of Cleared or Rejected. The offer email is offered only on a submitted offer that is Ready to Send or Awaiting Response, and employee creation only on an Accepted offer with no linked employee. An approved requisition may create or be linked to an opening. ([H-RECRUIT-PERF-184](/kb/rules/h-recruit-perf-2/#h-recruit-perf-184), [H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185), [H-RECRUIT-PERF-199](/kb/rules/h-recruit-perf-2/#h-recruit-perf-199), [H-RECRUIT-PERF-202](/kb/rules/h-recruit-perf-2/#h-recruit-perf-202), [H-RECRUIT-PERF-203](/kb/rules/h-recruit-perf-2/#h-recruit-perf-203), [H-RECRUIT-PERF-215](/kb/rules/h-recruit-perf-2/#h-recruit-perf-215), [H-RECRUIT-PERF-224](/kb/rules/h-recruit-perf-2/#h-recruit-perf-224), [H-RECRUIT-PERF-225](/kb/rules/h-recruit-perf-2/#h-recruit-perf-225), [H-RECRUIT-PERF-249](/kb/rules/h-recruit-perf-3/#h-recruit-perf-249))

### HR-R-346 Entry limits and defaults [single pass]
A manual goal score above 5 must be refused. Staffing vacancies must not be set below current openings. A new offer takes the latest holiday calendar and leave policy, and a letter the default template. Opening templates copy their fields into an opening. ([H-RECRUIT-PERF-158](/kb/rules/h-recruit-perf-2/#h-recruit-perf-158), [H-RECRUIT-PERF-168](/kb/rules/h-recruit-perf-2/#h-recruit-perf-168), [H-RECRUIT-PERF-228](/kb/rules/h-recruit-perf-2/#h-recruit-perf-228), [H-RECRUIT-PERF-245](/kb/rules/h-recruit-perf-3/#h-recruit-perf-245), [H-RECRUIT-PERF-255](/kb/rules/h-recruit-perf-3/#h-recruit-perf-255))

### HR-R-347 Cycle and goal actions [single pass]
Appraisals can be created on any cycle not Completed; a cycle can be started, completed after confirmation, and reopened from Completed. Goals that are not Completed can be archived, closed, reopened and unarchived. Bulk actions skip group goals and accept only allowed current statuses. ([H-RECRUIT-PERF-171](/kb/rules/h-recruit-perf-2/#h-recruit-perf-171), [H-RECRUIT-PERF-173](/kb/rules/h-recruit-perf-2/#h-recruit-perf-173), [H-RECRUIT-PERF-188](/kb/rules/h-recruit-perf-2/#h-recruit-perf-188), [H-RECRUIT-PERF-192](/kb/rules/h-recruit-perf-2/#h-recruit-perf-192), [H-RECRUIT-PERF-193](/kb/rules/h-recruit-perf-2/#h-recruit-perf-193))

### Grievances, documents, notices and settings

### HR-R-350 Grievance [single pass]
A user may raise for another only with an authorised role. Cause is required when Investigated or Resolved; resolver, detail and date when Resolved. Only Invalid or Resolved submits. The grievance may be against a company, department, employee group, grade or employee, and not against the person raising it. ([H-RECRUIT-PERF-040](/kb/rules/h-recruit-perf-1/#h-recruit-perf-040), [H-RECRUIT-PERF-041](/kb/rules/h-recruit-perf-1/#h-recruit-perf-041), [H-RECRUIT-PERF-178](/kb/rules/h-recruit-perf-2/#h-recruit-perf-178), [H-RECRUIT-PERF-322](/kb/rules/h-recruit-perf-3/#h-recruit-perf-322), [H-RECRUIT-PERF-323](/kb/rules/h-recruit-perf-3/#h-recruit-perf-323))

### HR-R-351 Employee documents [single pass]
A document holds type, number, expiry, due and verification dates and a status of Pending, Submitted, Verified or Rejected. Types state whether they are required, numbered or expiring. ([H-RECRUIT-PERF-029](/kb/rules/h-recruit-perf-1/#h-recruit-perf-029), [H-RECRUIT-PERF-030](/kb/rules/h-recruit-perf-1/#h-recruit-perf-030), [H-RECRUIT-PERF-032](/kb/rules/h-recruit-perf-1/#h-recruit-perf-032))

### HR-R-352 Notices and approver search [single pass]
Notifications are visible only to their recipient (and System Managers) and are pushed to the device without blocking on failure. Approver search offers the employee's approver (when enabled) and department and ancestor approvers, in no guaranteed order, to permitted users. ([H-RECRUIT-PERF-316](/kb/rules/h-recruit-perf-3/#h-recruit-perf-316), [H-RECRUIT-PERF-317](/kb/rules/h-recruit-perf-3/#h-recruit-perf-317), [H-RECRUIT-PERF-318](/kb/rules/h-recruit-perf-3/#h-recruit-perf-318), [H-RECRUIT-PERF-319](/kb/rules/h-recruit-perf-3/#h-recruit-perf-319), [H-RECRUIT-PERF-320](/kb/rules/h-recruit-perf-3/#h-recruit-perf-320), [H-RECRUIT-PERF-321](/kb/rules/h-recruit-perf-3/#h-recruit-perf-321), [H-RECRUIT-PERF-439](/kb/rules/h-recruit-perf-4/#h-recruit-perf-439), [H-RECRUIT-PERF-440](/kb/rules/h-recruit-perf-4/#h-recruit-perf-440), [H-RECRUIT-PERF-442](/kb/rules/h-recruit-perf-4/#h-recruit-perf-442))
- The approver search is refused when no approver is found. ([H-RECRUIT-PERF-321](/kb/rules/h-recruit-perf-3/#h-recruit-perf-321))

### HR-R-353 Settings checks [single pass]
Retirement age must not exceed 100. A reminder frequency change that would leave a gap must be stopped with a warning until confirmed. ([H-RECRUIT-PERF-354](/kb/rules/h-recruit-perf-3/#h-recruit-perf-354), [H-RECRUIT-PERF-355](/kb/rules/h-recruit-perf-3/#h-recruit-perf-355), [H-RECRUIT-PERF-356](/kb/rules/h-recruit-perf-3/#h-recruit-perf-356))

## Calculations in full

### Appraisal ([H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293) to [H-RECRUIT-PERF-299](/kb/rules/h-recruit-perf-3/#h-recruit-perf-299)) [single pass]

| Quantity | Formula |
|---|---|
| Goal completion | mean progress of the employee's top-level, non-archived goals for the key result area and cycle |
| Goal score | completion x weight / 100, rounded |
| Total score (automated) | sum of goal scores / 20 |
| Total score (manual) | sum of score x weight / 100; score must not exceed the star count |
| Self score | sum of rating x stars x weight / 100 |
| Feedback score | sum of rating x 5 x weight / 100, averaged over submitted feedback |
| Final score | (total + feedback average + self) / 3, or the cycle's formula |

Example ([H-RECRUIT-PERF-294](/kb/rules/h-recruit-perf-3/#h-recruit-perf-294), [H-RECRUIT-PERF-295](/kb/rules/h-recruit-perf-3/#h-recruit-perf-295), [H-RECRUIT-PERF-296](/kb/rules/h-recruit-perf-3/#h-recruit-perf-296), [H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297), [H-RECRUIT-PERF-299](/kb/rules/h-recruit-perf-3/#h-recruit-perf-299), [H-RECRUIT-PERF-328](/kb/rules/h-recruit-perf-3/#h-recruit-perf-328)). Two areas weighted 60 and 40 with completion 80 and 50: scores 48 and 20, percentage 68, total 3.4. Self ratings 0.8 and 0.6 (fractions of 5 stars) weighted 50 each: 2.0 + 1.5 = 3.5. One feedback with the same ratings 1.0 and 0.6: 2.5 + 1.5 = 4.0. Final = (3.4 + 4.0 + 3.5) / 3 = 3.63.

### Offer base solver ([H-RECRUIT-PERF-416](/kb/rules/h-recruit-perf-4/#h-recruit-perf-416), [H-RECRUIT-PERF-417](/kb/rules/h-recruit-perf-4/#h-recruit-perf-417)) [single pass]

Bases are rounded to 2 decimals with tolerance 0.01. Trial bases are the target over periods per year and half of it; solve a straight line, else bisect (up to 20 doublings and 60 halvings). Periods: Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365. Example: if cost is 1.12 x base x 12 and the target is 600,000, the trials are 50,000 and 25,000, the line gives 44,642.86, whose cost 600,000.04 is outside 0.01, so bisection follows. It returns the upper end and the offer is flagged as adjusted if the achieved cost still differs by more than 0.01 ([H-RECRUIT-PERF-414](/kb/rules/h-recruit-perf-4/#h-recruit-perf-414)).

## Settings

| Setting (ERPNext) | Effect | Default | Rules |
|---|---|---|---|
| check_vacancies | Offer vacancy check | off | [H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403), [H-RECRUIT-PERF-070](/kb/rules/h-recruit-perf-1/#h-recruit-perf-070) |
| send_interview_reminder, remind_before, interview_reminder_template | Pre-interview mail | off; 00:15:00 declared, 01:00:00 fallback when empty | [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370), [H-RECRUIT-PERF-068](/kb/rules/h-recruit-perf-1/#h-recruit-perf-068), [H-RECRUIT-PERF-069](/kb/rules/h-recruit-perf-1/#h-recruit-perf-069) |
| send_interview_feedback_reminder | Daily feedback reminder | off | [H-RECRUIT-PERF-371](/kb/rules/h-recruit-perf-4/#h-recruit-perf-371), [H-RECRUIT-PERF-069](/kb/rules/h-recruit-perf-1/#h-recruit-perf-069) |
| emp_created_by | Employee naming | Naming Series | [H-RECRUIT-PERF-353](/kb/rules/h-recruit-perf-3/#h-recruit-perf-353), [H-RECRUIT-PERF-067](/kb/rules/h-recruit-perf-1/#h-recruit-perf-067) |
| retirement_age | Printed in letters, capped at 100 | none | [H-RECRUIT-PERF-278](/kb/rules/h-recruit-perf-3/#h-recruit-perf-278), [H-RECRUIT-PERF-354](/kb/rules/h-recruit-perf-3/#h-recruit-perf-354) |
| kra_evaluation_method, calculate_final_score_based_on_formula | Scoring method | per cycle | [H-RECRUIT-PERF-290](/kb/rules/h-recruit-perf-3/#h-recruit-perf-290), [H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297) |
| publish, prevent_duplicate_applicant | Public opening behaviour | per opening | [H-RECRUIT-PERF-270](/kb/rules/h-recruit-perf-3/#h-recruit-perf-270), [H-RECRUIT-PERF-387](/kb/rules/h-recruit-perf-4/#h-recruit-perf-387) |

## Architecture-neutral requirements

- Architecture-neutral requirement: uniqueness and limit checks (appraisal, offer, feedback, result, staffing limits, vacancies) must be atomic; the source reads then writes. ([H-RECRUIT-PERF-289](/kb/rules/h-recruit-perf-3/#h-recruit-perf-289), [H-RECRUIT-PERF-378](/kb/rules/h-recruit-perf-4/#h-recruit-perf-378), [H-RECRUIT-PERF-402](/kb/rules/h-recruit-perf-4/#h-recruit-perf-402), [H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403), [H-RECRUIT-PERF-446](/kb/rules/h-recruit-perf-4/#h-recruit-perf-446), [H-RECRUIT-PERF-459](/kb/rules/h-recruit-perf-4/#h-recruit-perf-459))
- Architecture-neutral requirement: roll-ups (goal to parent to appraisal, feedback to appraisal and interview) must be consistent and must not change submitted records silently. ([H-RECRUIT-PERF-300](/kb/rules/h-recruit-perf-3/#h-recruit-perf-300), [H-RECRUIT-PERF-343](/kb/rules/h-recruit-perf-3/#h-recruit-perf-343), [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344), [H-RECRUIT-PERF-380](/kb/rules/h-recruit-perf-4/#h-recruit-perf-380))
- Status changes written directly in the source must be explicit audited transitions. ([H-RECRUIT-PERF-362](/kb/rules/h-recruit-perf-4/#h-recruit-perf-362), [H-RECRUIT-PERF-389](/kb/rules/h-recruit-perf-4/#h-recruit-perf-389), [H-RECRUIT-PERF-436](/kb/rules/h-recruit-perf-4/#h-recruit-perf-436), [H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455))
- One-time flags must be per request, not shared process state. ([H-RECRUIT-PERF-269](/kb/rules/h-recruit-perf-3/#h-recruit-perf-269), [H-RECRUIT-PERF-357](/kb/rules/h-recruit-perf-3/#h-recruit-perf-357))

## India

No India-specific behaviour was found in these rules; the offer breakup only passes regional fields and offers a hook to hide components ([H-RECRUIT-PERF-412](/kb/rules/h-recruit-perf-4/#h-recruit-perf-412), [H-RECRUIT-PERF-413](/kb/rules/h-recruit-perf-4/#h-recruit-perf-413)). [India] The research files read for this page contain no confirmed claim on Indian recruitment or appraisal practice that the page relies on.

## Competing products and user pain points

| Observation | Claim |
|---|---|
| Preboarding covers offer rollout, checks, document collection | claim 14-007 |
| Variable pay can depend on performance targets | claim 14-089 |
| Confirmation workflows include reviewer tasks and attachments | claim 14-028 |

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Vacancy check counts offers of every status; plan picked in no defined order | Wrong refusals | [H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403), [H-RECRUIT-PERF-404](/kb/rules/h-recruit-perf-4/#h-recruit-perf-404) |
| Goal roll-up writes submitted appraisals | Alters finalised review | [H-RECRUIT-PERF-300](/kb/rules/h-recruit-perf-3/#h-recruit-perf-300), [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344) |
| Feedback fixes 5 stars while self rating reads the field; browser limit 5 | Scales disagree | [H-RECRUIT-PERF-295](/kb/rules/h-recruit-perf-3/#h-recruit-perf-295), [H-RECRUIT-PERF-328](/kb/rules/h-recruit-perf-3/#h-recruit-perf-328), [H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293) |
| Interview average counts unrated skill rows as zero | Skews down | [H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379) |
| Referral save resets status to Pending | Loses state | [H-RECRUIT-PERF-331](/kb/rules/h-recruit-perf-3/#h-recruit-perf-331) |
| Referral-to-applicant checks no status or earlier applicant | Duplicates | [H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335) |
| Interview Round callable without such a record; no permission check | Dead and unsafe | [H-RECRUIT-PERF-382](/kb/rules/h-recruit-perf-4/#h-recruit-perf-382) |
| Frequency-warning flag is shared in one process; setter has no permission check | Unreliable | [H-RECRUIT-PERF-269](/kb/rules/h-recruit-perf-3/#h-recruit-perf-269), [H-RECRUIT-PERF-357](/kb/rules/h-recruit-perf-3/#h-recruit-perf-357) |
| Appraisal creation stops midway on any other error | Partial batch | [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309) |
| Attendee statuses overwritten on feedback cancel and reschedule | Loses history | [H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455), [H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457) |
| Staffing checks use pre-recalculation costs | Stale | [H-RECRUIT-PERF-443](/kb/rules/h-recruit-perf-4/#h-recruit-perf-443) |

## Open questions

1. Appraisal start and end dates are not filled here, so the period overlap check may rarely apply. ([H-RECRUIT-PERF-289](/kb/rules/h-recruit-perf-3/#h-recruit-perf-289))
2. What should a ticked formula with an empty formula do? ([H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297))
3. Which date does the letter's shift lookup use when the appointment date is empty? ([H-RECRUIT-PERF-274](/kb/rules/h-recruit-perf-3/#h-recruit-perf-274))
4. Can saving an applicant fail when a referral status is not an applicant status? ([H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335))
5. Reminder time default is 00:15:00 in settings but 01:00:00 in the job fallback; which applies? ([H-RECRUIT-PERF-068](/kb/rules/h-recruit-perf-1/#h-recruit-perf-068), [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370))
6. Candidate data retention and consent are not in the rules.

## Not covered in this part

Form presentation only (list colours, previews, email wording, calendar views, pay recalculation triggers) among [H-RECRUIT-PERF-157](/kb/rules/h-recruit-perf-2/#h-recruit-perf-157) to [H-RECRUIT-PERF-265](/kb/rules/h-recruit-perf-3/#h-recruit-perf-265); dashboard figures ([H-RECRUIT-PERF-395](/kb/rules/h-recruit-perf-4/#h-recruit-perf-395), [H-RECRUIT-PERF-420](/kb/rules/h-recruit-perf-4/#h-recruit-perf-420)), kanban board and calendar views ([H-RECRUIT-PERF-375](/kb/rules/h-recruit-perf-4/#h-recruit-perf-375), [H-RECRUIT-PERF-391](/kb/rules/h-recruit-perf-4/#h-recruit-perf-391)), tree queries ([H-RECRUIT-PERF-346](/kb/rules/h-recruit-perf-3/#h-recruit-perf-346), [H-RECRUIT-PERF-347](/kb/rules/h-recruit-perf-3/#h-recruit-perf-347)), master records that are only a name (grade, employment type, interest, travel purpose, health insurance), telemetry milestones ([H-RECRUIT-PERF-073](/kb/rules/h-recruit-perf-1/#h-recruit-perf-073), [H-RECRUIT-PERF-074](/kb/rules/h-recruit-perf-1/#h-recruit-perf-074)), naming series and per-role permission grants.

## Traceability
| Requirement | Rules | Test hint |
|---|---|---|
| HR-R-301 | [H-RECRUIT-PERF-443](/kb/rules/h-recruit-perf-4/#h-recruit-perf-443), [H-RECRUIT-PERF-444](/kb/rules/h-recruit-perf-4/#h-recruit-perf-444), [H-RECRUIT-PERF-445](/kb/rules/h-recruit-perf-4/#h-recruit-perf-445), [H-RECRUIT-PERF-446](/kb/rules/h-recruit-perf-4/#h-recruit-perf-446), [H-RECRUIT-PERF-447](/kb/rules/h-recruit-perf-4/#h-recruit-perf-447), [H-RECRUIT-PERF-448](/kb/rules/h-recruit-perf-4/#h-recruit-perf-448), [H-RECRUIT-PERF-449](/kb/rules/h-recruit-perf-4/#h-recruit-perf-449), [H-RECRUIT-PERF-451](/kb/rules/h-recruit-perf-4/#h-recruit-perf-451), [H-RECRUIT-PERF-452](/kb/rules/h-recruit-perf-4/#h-recruit-perf-452) | Overlapping designation refused; over parent limit refused. |
| HR-R-302 | [H-RECRUIT-PERF-119](/kb/rules/h-recruit-perf-1/#h-recruit-perf-119), [H-RECRUIT-PERF-120](/kb/rules/h-recruit-perf-1/#h-recruit-perf-120), [H-RECRUIT-PERF-434](/kb/rules/h-recruit-perf-4/#h-recruit-perf-434), [H-RECRUIT-PERF-435](/kb/rules/h-recruit-perf-4/#h-recruit-perf-435), [H-RECRUIT-PERF-436](/kb/rules/h-recruit-perf-4/#h-recruit-perf-436), [H-RECRUIT-PERF-437](/kb/rules/h-recruit-perf-4/#h-recruit-perf-437), [H-RECRUIT-PERF-438](/kb/rules/h-recruit-perf-4/#h-recruit-perf-438) | Duplicate warns and saves. |
| HR-R-303 | [H-RECRUIT-PERF-424](/kb/rules/h-recruit-perf-4/#h-recruit-perf-424), [H-RECRUIT-PERF-425](/kb/rules/h-recruit-perf-4/#h-recruit-perf-425), [H-RECRUIT-PERF-426](/kb/rules/h-recruit-perf-4/#h-recruit-perf-426), [H-RECRUIT-PERF-428](/kb/rules/h-recruit-perf-4/#h-recruit-perf-428), [H-RECRUIT-PERF-429](/kb/rules/h-recruit-perf-4/#h-recruit-perf-429), [H-RECRUIT-PERF-430](/kb/rules/h-recruit-perf-4/#h-recruit-perf-430), [H-RECRUIT-PERF-431](/kb/rules/h-recruit-perf-4/#h-recruit-perf-431), [H-RECRUIT-PERF-432](/kb/rules/h-recruit-perf-4/#h-recruit-perf-432), [H-RECRUIT-PERF-270](/kb/rules/h-recruit-perf-3/#h-recruit-perf-270) | Positions full: save refused. |
| HR-R-310 | [H-RECRUIT-PERF-386](/kb/rules/h-recruit-perf-4/#h-recruit-perf-386), [H-RECRUIT-PERF-387](/kb/rules/h-recruit-perf-4/#h-recruit-perf-387), [H-RECRUIT-PERF-388](/kb/rules/h-recruit-perf-4/#h-recruit-perf-388) | Apply to a closed opening refused. |
| HR-R-311 | [H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185), [H-RECRUIT-PERF-331](/kb/rules/h-recruit-perf-3/#h-recruit-perf-331), [H-RECRUIT-PERF-332](/kb/rules/h-recruit-perf-3/#h-recruit-perf-332), [H-RECRUIT-PERF-333](/kb/rules/h-recruit-perf-3/#h-recruit-perf-333), [H-RECRUIT-PERF-335](/kb/rules/h-recruit-perf-3/#h-recruit-perf-335), [H-RECRUIT-PERF-336](/kb/rules/h-recruit-perf-3/#h-recruit-perf-336), [H-RECRUIT-PERF-389](/kb/rules/h-recruit-perf-4/#h-recruit-perf-389) | Second referral with same email refused. |
| HR-R-312 | [H-RECRUIT-PERF-358](/kb/rules/h-recruit-perf-3/#h-recruit-perf-358), [H-RECRUIT-PERF-359](/kb/rules/h-recruit-perf-3/#h-recruit-perf-359), [H-RECRUIT-PERF-360](/kb/rules/h-recruit-perf-3/#h-recruit-perf-360), [H-RECRUIT-PERF-361](/kb/rules/h-recruit-perf-4/#h-recruit-perf-361), [H-RECRUIT-PERF-362](/kb/rules/h-recruit-perf-4/#h-recruit-perf-362), [H-RECRUIT-PERF-363](/kb/rules/h-recruit-perf-4/#h-recruit-perf-363), [H-RECRUIT-PERF-392](/kb/rules/h-recruit-perf-4/#h-recruit-perf-392), [H-RECRUIT-PERF-393](/kb/rules/h-recruit-perf-4/#h-recruit-perf-393) | Submit a Pending interview refused. |
| HR-R-313 | [H-RECRUIT-PERF-373](/kb/rules/h-recruit-perf-4/#h-recruit-perf-373), [H-RECRUIT-PERF-376](/kb/rules/h-recruit-perf-4/#h-recruit-perf-376), [H-RECRUIT-PERF-377](/kb/rules/h-recruit-perf-4/#h-recruit-perf-377), [H-RECRUIT-PERF-378](/kb/rules/h-recruit-perf-4/#h-recruit-perf-378), [H-RECRUIT-PERF-379](/kb/rules/h-recruit-perf-4/#h-recruit-perf-379), [H-RECRUIT-PERF-380](/kb/rules/h-recruit-perf-4/#h-recruit-perf-380) | Feedback before the date cannot be submitted. |
| HR-R-314 | [H-RECRUIT-PERF-366](/kb/rules/h-recruit-perf-4/#h-recruit-perf-366), [H-RECRUIT-PERF-370](/kb/rules/h-recruit-perf-4/#h-recruit-perf-370), [H-RECRUIT-PERF-371](/kb/rules/h-recruit-perf-4/#h-recruit-perf-371) | Reminder sent once per interview. |
| HR-R-320 | [H-RECRUIT-PERF-397](/kb/rules/h-recruit-perf-4/#h-recruit-perf-397), [H-RECRUIT-PERF-402](/kb/rules/h-recruit-perf-4/#h-recruit-perf-402), [H-RECRUIT-PERF-403](/kb/rules/h-recruit-perf-4/#h-recruit-perf-403), [H-RECRUIT-PERF-404](/kb/rules/h-recruit-perf-4/#h-recruit-perf-404) | Second live offer refused. |
| HR-R-321 | [H-RECRUIT-PERF-408](/kb/rules/h-recruit-perf-4/#h-recruit-perf-408), [H-RECRUIT-PERF-409](/kb/rules/h-recruit-perf-4/#h-recruit-perf-409), [H-RECRUIT-PERF-410](/kb/rules/h-recruit-perf-4/#h-recruit-perf-410), [H-RECRUIT-PERF-411](/kb/rules/h-recruit-perf-4/#h-recruit-perf-411), [H-RECRUIT-PERF-412](/kb/rules/h-recruit-perf-4/#h-recruit-perf-412), [H-RECRUIT-PERF-414](/kb/rules/h-recruit-perf-4/#h-recruit-perf-414), [H-RECRUIT-PERF-415](/kb/rules/h-recruit-perf-4/#h-recruit-perf-415), [H-RECRUIT-PERF-416](/kb/rules/h-recruit-perf-4/#h-recruit-perf-416), [H-RECRUIT-PERF-417](/kb/rules/h-recruit-perf-4/#h-recruit-perf-417), [H-RECRUIT-PERF-418](/kb/rules/h-recruit-perf-4/#h-recruit-perf-418) | Saved offer unchanged after the structure changes. |
| HR-R-322 | [H-RECRUIT-PERF-398](/kb/rules/h-recruit-perf-4/#h-recruit-perf-398), [H-RECRUIT-PERF-399](/kb/rules/h-recruit-perf-4/#h-recruit-perf-399), [H-RECRUIT-PERF-400](/kb/rules/h-recruit-perf-4/#h-recruit-perf-400), [H-RECRUIT-PERF-401](/kb/rules/h-recruit-perf-4/#h-recruit-perf-401), [H-RECRUIT-PERF-405](/kb/rules/h-recruit-perf-4/#h-recruit-perf-405), [H-RECRUIT-PERF-390](/kb/rules/h-recruit-perf-4/#h-recruit-perf-390), [H-RECRUIT-PERF-407](/kb/rules/h-recruit-perf-4/#h-recruit-perf-407), [H-RECRUIT-PERF-421](/kb/rules/h-recruit-perf-4/#h-recruit-perf-421), [H-RECRUIT-PERF-422](/kb/rules/h-recruit-perf-4/#h-recruit-perf-422) | Accepted offer marks applicant Accepted. |
| HR-R-323 | [H-RECRUIT-PERF-271](/kb/rules/h-recruit-perf-3/#h-recruit-perf-271), [H-RECRUIT-PERF-273](/kb/rules/h-recruit-perf-3/#h-recruit-perf-273), [H-RECRUIT-PERF-274](/kb/rules/h-recruit-perf-3/#h-recruit-perf-274), [H-RECRUIT-PERF-275](/kb/rules/h-recruit-perf-3/#h-recruit-perf-275), [H-RECRUIT-PERF-276](/kb/rules/h-recruit-perf-3/#h-recruit-perf-276), [H-RECRUIT-PERF-277](/kb/rules/h-recruit-perf-3/#h-recruit-perf-277), [H-RECRUIT-PERF-278](/kb/rules/h-recruit-perf-3/#h-recruit-perf-278), [H-RECRUIT-PERF-283](/kb/rules/h-recruit-perf-3/#h-recruit-perf-283) | 22:00 to 06:00 gives 8.00 hours. |
| HR-R-330 | [H-RECRUIT-PERF-305](/kb/rules/h-recruit-perf-3/#h-recruit-perf-305), [H-RECRUIT-PERF-306](/kb/rules/h-recruit-perf-3/#h-recruit-perf-306), [H-RECRUIT-PERF-307](/kb/rules/h-recruit-perf-3/#h-recruit-perf-307), [H-RECRUIT-PERF-308](/kb/rules/h-recruit-perf-3/#h-recruit-perf-308), [H-RECRUIT-PERF-309](/kb/rules/h-recruit-perf-3/#h-recruit-perf-309), [H-RECRUIT-PERF-310](/kb/rules/h-recruit-perf-3/#h-recruit-perf-310), [H-RECRUIT-PERF-311](/kb/rules/h-recruit-perf-3/#h-recruit-perf-311) | Complete with a draft appraisal refused. |
| HR-R-331 | [H-RECRUIT-PERF-286](/kb/rules/h-recruit-perf-3/#h-recruit-perf-286), [H-RECRUIT-PERF-287](/kb/rules/h-recruit-perf-3/#h-recruit-perf-287), [H-RECRUIT-PERF-288](/kb/rules/h-recruit-perf-3/#h-recruit-perf-288), [H-RECRUIT-PERF-289](/kb/rules/h-recruit-perf-3/#h-recruit-perf-289), [H-RECRUIT-PERF-292](/kb/rules/h-recruit-perf-3/#h-recruit-perf-292), [H-RECRUIT-PERF-293](/kb/rules/h-recruit-perf-3/#h-recruit-perf-293), [H-RECRUIT-PERF-294](/kb/rules/h-recruit-perf-3/#h-recruit-perf-294), [H-RECRUIT-PERF-295](/kb/rules/h-recruit-perf-3/#h-recruit-perf-295), [H-RECRUIT-PERF-296](/kb/rules/h-recruit-perf-3/#h-recruit-perf-296), [H-RECRUIT-PERF-297](/kb/rules/h-recruit-perf-3/#h-recruit-perf-297), [H-RECRUIT-PERF-315](/kb/rules/h-recruit-perf-3/#h-recruit-perf-315) | Weights of 99.99 refused. |
| HR-R-332 | [H-RECRUIT-PERF-266](/kb/rules/h-recruit-perf-3/#h-recruit-perf-266), [H-RECRUIT-PERF-337](/kb/rules/h-recruit-perf-3/#h-recruit-perf-337), [H-RECRUIT-PERF-338](/kb/rules/h-recruit-perf-3/#h-recruit-perf-338), [H-RECRUIT-PERF-339](/kb/rules/h-recruit-perf-3/#h-recruit-perf-339), [H-RECRUIT-PERF-340](/kb/rules/h-recruit-perf-3/#h-recruit-perf-340), [H-RECRUIT-PERF-341](/kb/rules/h-recruit-perf-3/#h-recruit-perf-341), [H-RECRUIT-PERF-342](/kb/rules/h-recruit-perf-3/#h-recruit-perf-342), [H-RECRUIT-PERF-343](/kb/rules/h-recruit-perf-3/#h-recruit-perf-343), [H-RECRUIT-PERF-344](/kb/rules/h-recruit-perf-3/#h-recruit-perf-344), [H-RECRUIT-PERF-345](/kb/rules/h-recruit-perf-3/#h-recruit-perf-345), [H-RECRUIT-PERF-348](/kb/rules/h-recruit-perf-3/#h-recruit-perf-348), [H-RECRUIT-PERF-300](/kb/rules/h-recruit-perf-3/#h-recruit-perf-300) | Children 50 and 100 give parent 75. |
| HR-R-333 | [H-RECRUIT-PERF-325](/kb/rules/h-recruit-perf-3/#h-recruit-perf-325), [H-RECRUIT-PERF-326](/kb/rules/h-recruit-perf-3/#h-recruit-perf-326), [H-RECRUIT-PERF-327](/kb/rules/h-recruit-perf-3/#h-recruit-perf-327), [H-RECRUIT-PERF-328](/kb/rules/h-recruit-perf-3/#h-recruit-perf-328), [H-RECRUIT-PERF-329](/kb/rules/h-recruit-perf-3/#h-recruit-perf-329), [H-RECRUIT-PERF-298](/kb/rules/h-recruit-perf-3/#h-recruit-perf-298), [H-RECRUIT-PERF-301](/kb/rules/h-recruit-perf-3/#h-recruit-perf-301) | Self review refused. |
| HR-R-340 | [H-RECRUIT-PERF-453](/kb/rules/h-recruit-perf-4/#h-recruit-perf-453), [H-RECRUIT-PERF-454](/kb/rules/h-recruit-perf-4/#h-recruit-perf-454), [H-RECRUIT-PERF-456](/kb/rules/h-recruit-perf-4/#h-recruit-perf-456), [H-RECRUIT-PERF-457](/kb/rules/h-recruit-perf-4/#h-recruit-perf-457) | Absent attendee refused. |
| HR-R-341 | [H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455), [H-RECRUIT-PERF-458](/kb/rules/h-recruit-perf-4/#h-recruit-perf-458), [H-RECRUIT-PERF-459](/kb/rules/h-recruit-perf-4/#h-recruit-perf-459), [H-RECRUIT-PERF-460](/kb/rules/h-recruit-perf-4/#h-recruit-perf-460), [H-RECRUIT-PERF-461](/kb/rules/h-recruit-perf-4/#h-recruit-perf-461) | Second result refused. |
| HR-R-345 | [H-RECRUIT-PERF-184](/kb/rules/h-recruit-perf-2/#h-recruit-perf-184), [H-RECRUIT-PERF-185](/kb/rules/h-recruit-perf-2/#h-recruit-perf-185), [H-RECRUIT-PERF-199](/kb/rules/h-recruit-perf-2/#h-recruit-perf-199), [H-RECRUIT-PERF-202](/kb/rules/h-recruit-perf-2/#h-recruit-perf-202), [H-RECRUIT-PERF-203](/kb/rules/h-recruit-perf-2/#h-recruit-perf-203), [H-RECRUIT-PERF-215](/kb/rules/h-recruit-perf-2/#h-recruit-perf-215), [H-RECRUIT-PERF-224](/kb/rules/h-recruit-perf-2/#h-recruit-perf-224), [H-RECRUIT-PERF-225](/kb/rules/h-recruit-perf-2/#h-recruit-perf-225), [H-RECRUIT-PERF-249](/kb/rules/h-recruit-perf-3/#h-recruit-perf-249) | Bonus draft for a Pending referral refused. |
| HR-R-346 | [H-RECRUIT-PERF-158](/kb/rules/h-recruit-perf-2/#h-recruit-perf-158), [H-RECRUIT-PERF-168](/kb/rules/h-recruit-perf-2/#h-recruit-perf-168), [H-RECRUIT-PERF-228](/kb/rules/h-recruit-perf-2/#h-recruit-perf-228), [H-RECRUIT-PERF-245](/kb/rules/h-recruit-perf-3/#h-recruit-perf-245), [H-RECRUIT-PERF-255](/kb/rules/h-recruit-perf-3/#h-recruit-perf-255) | Score of 6 rejected. |
| HR-R-347 | [H-RECRUIT-PERF-171](/kb/rules/h-recruit-perf-2/#h-recruit-perf-171), [H-RECRUIT-PERF-173](/kb/rules/h-recruit-perf-2/#h-recruit-perf-173), [H-RECRUIT-PERF-188](/kb/rules/h-recruit-perf-2/#h-recruit-perf-188), [H-RECRUIT-PERF-192](/kb/rules/h-recruit-perf-2/#h-recruit-perf-192), [H-RECRUIT-PERF-193](/kb/rules/h-recruit-perf-2/#h-recruit-perf-193) | Bulk complete skips a group goal. |
| HR-R-350 | [H-RECRUIT-PERF-040](/kb/rules/h-recruit-perf-1/#h-recruit-perf-040), [H-RECRUIT-PERF-041](/kb/rules/h-recruit-perf-1/#h-recruit-perf-041), [H-RECRUIT-PERF-178](/kb/rules/h-recruit-perf-2/#h-recruit-perf-178), [H-RECRUIT-PERF-322](/kb/rules/h-recruit-perf-3/#h-recruit-perf-322), [H-RECRUIT-PERF-323](/kb/rules/h-recruit-perf-3/#h-recruit-perf-323) | Submit an Open grievance refused. |
| HR-R-351 | [H-RECRUIT-PERF-029](/kb/rules/h-recruit-perf-1/#h-recruit-perf-029), [H-RECRUIT-PERF-030](/kb/rules/h-recruit-perf-1/#h-recruit-perf-030), [H-RECRUIT-PERF-032](/kb/rules/h-recruit-perf-1/#h-recruit-perf-032) | Document without type refused. |
| HR-R-352 | [H-RECRUIT-PERF-316](/kb/rules/h-recruit-perf-3/#h-recruit-perf-316), [H-RECRUIT-PERF-317](/kb/rules/h-recruit-perf-3/#h-recruit-perf-317), [H-RECRUIT-PERF-318](/kb/rules/h-recruit-perf-3/#h-recruit-perf-318), [H-RECRUIT-PERF-319](/kb/rules/h-recruit-perf-3/#h-recruit-perf-319), [H-RECRUIT-PERF-320](/kb/rules/h-recruit-perf-3/#h-recruit-perf-320), [H-RECRUIT-PERF-321](/kb/rules/h-recruit-perf-3/#h-recruit-perf-321), [H-RECRUIT-PERF-439](/kb/rules/h-recruit-perf-4/#h-recruit-perf-439), [H-RECRUIT-PERF-440](/kb/rules/h-recruit-perf-4/#h-recruit-perf-440), [H-RECRUIT-PERF-442](/kb/rules/h-recruit-perf-4/#h-recruit-perf-442) | Another user cannot read a notice. |
| HR-R-353 | [H-RECRUIT-PERF-354](/kb/rules/h-recruit-perf-3/#h-recruit-perf-354), [H-RECRUIT-PERF-355](/kb/rules/h-recruit-perf-3/#h-recruit-perf-355), [H-RECRUIT-PERF-356](/kb/rules/h-recruit-perf-3/#h-recruit-perf-356) | Age 101 refused. |
