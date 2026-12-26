---
title: "H-RECRUIT-PERF: rules 364 to 468"
description: "Rule catalogue for Recruitment, appraisal, training and remaining HR documents, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Recruitment, appraisal, training and remaining HR documents](/kb/hr/h-recruit-perf/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-recruit-perf-364"></a>

### H-RECRUIT-PERF-364 · Interview: discarding a draft

`state` · trigger `on_discard` · applies to Interview · confidence high

Discarding a draft interview writes `status` Cancelled directly to the record.

**Evidence** [interview.py L161–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L161-L162) `Interview.on_discard`

---

<a id="h-recruit-perf-365"></a>

### H-RECRUIT-PERF-365 · Interview: interviewers of a type

`permission` · trigger `api:get_interviewers` · applies to Interview · confidence high

With read permission on the Interview Type, returns the `user` of each Interviewer row of that type, named `interviewer`.

**Evidence** [interview.py L166–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L166-L168) `get_interviewers`

---

<a id="h-recruit-perf-366"></a>

### H-RECRUIT-PERF-366 · Interview: who receives mail

`calculation` · trigger `called-by:send_interview_reminder, send_daily_feedback_reminder, reschedule_interview` · applies to Interview · confidence high

Recipients are the interviewers listed on the interview. For feedback reminders, interviewers who already have a submitted Interview Feedback for it are removed. For other mail the applicant's `email_id` is added.

**Evidence** [interview.py L171–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L171-L184) `get_recipients`

---

<a id="h-recruit-perf-367"></a>

### H-RECRUIT-PERF-367 · Interview: submitted feedback list

`report` · trigger `api:get_feedback` · applies to Interview · confidence high

Needs read permission on the interview and on Interview Feedback. Returns submitted feedback of the interview, oldest first, with the text, the average rating multiplied by 5 as `total_score`, and the reviewer name and designation from the Employee whose user is the interviewer, when there is one.

**Edge cases**

- `added_on` is the last modification time of the feedback, not its creation time. More than one Employee linked to the same user repeats the feedback row.

**Evidence** [interview.py L188–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L188-L210) `get_feedback`

---

<a id="h-recruit-perf-368"></a>

### H-RECRUIT-PERF-368 · Interview: average rating per skill

`calculation` · trigger `api:get_skill_wise_average_rating` · applies to Interview · confidence high

With read permission on the interview, the ratings of the skill rows of submitted feedback are averaged per `skill`, ordered by row position.

**Evidence** [interview.py L214–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L214-L229) `get_skill_wise_average_rating`

---

<a id="h-recruit-perf-369"></a>

### H-RECRUIT-PERF-369 · Interview: setting the applicant status

`state` · trigger `api:update_job_applicant_status` · applies to Interview · confidence high

The given status is set on the Job Applicant and saved, so the applicant validations and referral sync run. A missing applicant or any other error is logged and reported as a failure message rather than raised. The save applies the normal write permission and validations of the applicant.

**Refused when**

- No job applicant is given; the refusal is caught inside the method and shown as a failure.

**Edge cases**

- The method does not roll back after a caught failure, so a write made before the failure, such as the referral status set during applicant validation, can be kept by the request.

**Evidence** [interview.py L233–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L233-L253) `update_job_applicant_status`; [job_applicant.py L75–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L75-L76) `JobApplicant.validate`; [job_applicant.py L116–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L116-L118) `JobApplicant.set_status_for_employee_referral`

---

<a id="h-recruit-perf-370"></a>

### H-RECRUIT-PERF-370 · Interview: reminder before an interview

`automation` · trigger `scheduler:all` · applies to Interview · confidence high

On every scheduler tick, when `send_interview_reminder` is on, the job takes the interviews that are Pending, not yet `reminded`, not cancelled and whose `scheduled_on` lies between now and now plus `remind_before`. Because `scheduled_on` is a date field, both bounds are cut to dates, so every such interview dated from today up to the date of the upper bound qualifies, whatever its start time. Each gets one email rendered from `interview_reminder_template`, sent from `hiring_sender_email` to the interviewers and the applicant, and is marked `reminded`.

**Settings**

- HR Settings `send_interview_reminder` (default off) switches the job on.
- HR Settings `remind_before` has the default 00:15:00 in the settings definition; an empty value is read as 01:00:00 by the job.
- HR Settings `interview_reminder_template` and `hiring_sender_email` give the message and the sender.

**Refused when**

- The job fails when the reminder is on and the named email template cannot be loaded.

**Evidence** [interview.py L256–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L256-L300) `send_interview_reminder`; [hooks.py L262–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L262-L265) `<module>`; [query.py L115–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L115-L127) `_apply_date_field_filter_conversion`; [hr_settings.json L146–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L146-L150) `<module>`

---

<a id="h-recruit-perf-371"></a>

### H-RECRUIT-PERF-371 · Interview: daily feedback reminder

`automation` · trigger `scheduler:daily` · applies to Interview · confidence high

Once a day, if `send_interview_feedback_reminder` is on, each interview with status Under Review, not cancelled, `scheduled_on` today or earlier and `to_time` not later than the current time of day sends the `feedback_reminder_notification_template` email to interviewers who have not submitted feedback, if any.

**Settings**

- HR Settings `send_interview_feedback_reminder`, `feedback_reminder_notification_template`, `hiring_sender_email`.

**Refused when**

- The job fails when the reminder is on and the named email template cannot be loaded, even if no interview qualifies.

**Edge cases**

- The time of day test also applies to interviews of earlier days.
- No flag records that a reminder was sent, so an interview that stays Under Review is reminded again on every daily run. Because the job runs once a day, an interview whose `to_time` is later than the time of day of the run is not picked up.

**Evidence** [interview.py L303–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L303-L349) `send_daily_feedback_reminder`; [hooks.py L270–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L270-L278) `<module>`

---

<a id="h-recruit-perf-372"></a>

### H-RECRUIT-PERF-372 · Interview: expected skills of a type

`defaulting` · trigger `api:get_expected_skill_set` · applies to Interview · confidence high

With read permission on the Interview Type, returns its expected skills in row order.

**Evidence** [interview.py L353–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L353-L357) `get_expected_skill_set`

---

<a id="h-recruit-perf-373"></a>

### H-RECRUIT-PERF-373 · Interview: submitting feedback from the interview

`automation` · trigger `api:create_interview_feedback` · applies to Interview · confidence high

The signed in user must equal the given interviewer. An Interview Feedback is created with the interview, interviewer, job applicant, skill rows, comment and result, saved and submitted at once. Saving and submitting use the normal permissions, and in the shipped definition only the Interviewer role can create and submit Interview Feedback; the validations of the feedback document apply.

**Refused when**

- The signed in user is not the named interviewer.
- The user lacks permission to create or submit Interview Feedback.

**Evidence** [interview.py L361–389](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L361-L389) `create_interview_feedback`; [interview_feedback.json L145–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.json#L145-L158) `<module>`

---

<a id="h-recruit-perf-374"></a>

### H-RECRUIT-PERF-374 · Interview: interviewer user search

`permission` · trigger `api:get_interviewer_list` · applies to Interview · confidence medium

With read permission on Interview, this search lists users holding the role written in lower case as interviewer whose identifier contains the typed text, paged by start and page length. The filter list is appended to itself, which repeats the same conditions. No caller was found.

**Edge cases**

- Filters passed by the caller are discarded, because the variable is reassigned before use. Whether the lower case role name matches the role Interviewer depends on how the database compares text.

**Evidence** [interview.py L394–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L394-L414) `get_interviewer_list`

---

<a id="h-recruit-perf-375"></a>

### H-RECRUIT-PERF-375 · Interview: calendar events

`report` · trigger `api:get_events` · applies to Interview · confidence high

Returns distinct non-cancelled interviews with `scheduled_on` between start and end, restricted by the framework event conditions. Start and end of each event are the date with `from_time` and `to_time`, midnight when empty. The subject is the name, applicant and type on separate lines; the colour depends on status, with a default for other values.

**Refused when**

- A user without permission on Interview is refused.

**Evidence** [interview.py L418–483](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L418-L483) `get_events`; [calendar.py L28–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/calendar.py#L28-L31) `get_event_conditions`

---

<a id="h-recruit-perf-376"></a>

### H-RECRUIT-PERF-376 · Interview Feedback: only listed interviewers

`validation` · trigger `validate` · applies to Interview Feedback · confidence high

The `interviewer` must be one of the interviewers on the interview.

**Refused when**

- The interviewer is not listed on the interview.
- The signed in user lacks read permission on the interview, which the interviewer lookup requires.

**Evidence** [interview_feedback.py L34–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L34-L38) `InterviewFeedback.validate`; [interview_feedback.py L46–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L46-L53) `InterviewFeedback.validate_interviewer`; [interview_feedback.py L104–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L104-L106) `get_applicable_interviewers`

---

<a id="h-recruit-perf-377"></a>

### H-RECRUIT-PERF-377 · Interview Feedback: not before the interview date

`validation` · trigger `before_submit` · applies to Interview Feedback · confidence high

Submitting is refused when today is earlier than the interview `scheduled_on`. Drafts may be saved earlier.

**Refused when**

- Feedback is submitted before the scheduled date.

**Evidence** [interview_feedback.py L55–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L55-L63) `InterviewFeedback.validate_interview_date`

---

<a id="h-recruit-perf-378"></a>

### H-RECRUIT-PERF-378 · Interview Feedback: one submitted feedback per interviewer

`validation` · trigger `validate` · applies to Interview Feedback · confidence high

Saving is refused when a submitted feedback already exists for the same interviewer and interview; it has to be cancelled first.

**Refused when**

- A submitted feedback exists for the interviewer and interview.

**Evidence** [interview_feedback.py L65–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L65-L76) `InterviewFeedback.validate_duplicate`

---

<a id="h-recruit-perf-379"></a>

### H-RECRUIT-PERF-379 · Interview Feedback: average of skill ratings

`calculation` · trigger `validate` · applies to Interview Feedback · confidence high

`average_rating` is the sum of the filled ratings of the skill rows divided by the number of rows, including rows without a rating; with no rows it is 0.

**Formula**

average_rating = sum(rating) / number of skill rows

**Evidence** [interview_feedback.py L78–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L78-L86) `InterviewFeedback.calculate_average_rating`

---

<a id="h-recruit-perf-380"></a>

### H-RECRUIT-PERF-380 · Interview Feedback: interview average refreshed

`state` · trigger `on_submit, on_cancel` · applies to Interview Feedback · confidence high

On submit and cancel the interview `average_rating` is set to the average of the average ratings of its submitted feedback, written directly, and the interview is notified as updated. With none left the average is empty.

**Evidence** [interview_feedback.py L40–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L40-L41) `InterviewFeedback.on_submit`; [interview_feedback.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L43-L44) `InterviewFeedback.on_cancel`; [interview_feedback.py L88–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L88-L100) `InterviewFeedback.update_interview_average_rating`

---

<a id="h-recruit-perf-381"></a>

### H-RECRUIT-PERF-381 · Interview Feedback: applicable interviewers

`permission` · trigger `api:get_applicable_interviewers` · applies to Interview Feedback · confidence high

With read permission on the interview, returns the interviewers listed in its detail rows.

**Evidence** [interview_feedback.py L104–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L104-L106) `get_applicable_interviewers`

---

<a id="h-recruit-perf-382"></a>

### H-RECRUIT-PERF-382 · Interview Round: create interview (left over)

`automation` · trigger `api:create_interview` · applies to Interview Round · confidence medium

This callable reads an Interview Round and returns an unsaved Interview with its designation and interviewers. The package defines no Interview Round document type and no permission check is made. It sets `interview_round` on the new record and does not set an interview type.

**Evidence** [interview_round.py L16–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_round/interview_round.py#L16-L28) `create_interview`

---

<a id="h-recruit-perf-383"></a>

### H-RECRUIT-PERF-383 · Interview Type: create interview

`automation` · trigger `api:create_interview` · applies to Interview Type · confidence high

The user needs create permission on Interview and read permission on the type. An unsaved Interview is returned with the type, its designation and its interviewers.

**Evidence** [interview_type.py L16–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.py#L16-L31) `create_interview`

---

<a id="h-recruit-perf-384"></a>

### H-RECRUIT-PERF-384 · Job Applicant: linked offer and employee on the form

`state` · trigger `onload` · applies to Job Applicant · confidence high

The form receives the first Job Offer of the applicant that is not cancelled, if any, and the Employee linked to the applicant, or empty text.

**Evidence** [job_applicant.py L52–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L52-L58) `JobApplicant.onload`

---

<a id="h-recruit-perf-385"></a>

### H-RECRUIT-PERF-385 · Job Applicant: record name

`naming` · trigger `autoname` · applies to Job Applicant · confidence high

From a web form the name is the email, a hyphen and a random code of length 5. Otherwise the name is the email address, with a number appended when an applicant with that name already exists. The appended number follows a hyphen and continues from the highest existing number, starting at 1.

**Evidence** [job_applicant.py L60–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L60-L69) `JobApplicant.autoname`; [naming.py L542–559](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L542-L559) `append_number_if_name_exists`

---

<a id="h-recruit-perf-386"></a>

### H-RECRUIT-PERF-386 · Job Applicant: email, referral sync and name

`validation` · trigger `validate` · applies to Job Applicant · confidence high

A filled `email_id` must be a valid address. A linked referral is synchronised with the status. An empty `applicant_name` is derived from the part of the email before the at sign, split at dots with each piece capitalised.

**Refused when**

- The email address is invalid (raised by the framework check).

**Evidence** [job_applicant.py L71–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L71-L80) `JobApplicant.validate`

---

<a id="h-recruit-perf-387"></a>

### H-RECRUIT-PERF-387 · Job Applicant: applying against a job opening

`validation` · trigger `before_insert` · applies to Job Applicant · confidence high

With a `job_title`: a web form application is refused unless the opening exists, is published and is Open. If the opening does not exist nothing further is done. A Closed opening refuses any applicant. When the opening prevents duplicates, a second applicant with the same email for that opening is refused.

**Refused when**

- A web application is made to an opening that is not accepting applications.
- The opening is Closed.
- The same email already applied to an opening that prevents duplicates.

**Edge cases**

- These checks run only when the applicant is first inserted; changing `job_title` later is not checked here.

**Evidence** [job_applicant.py L82–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L82-L113) `JobApplicant.before_insert`

---

<a id="h-recruit-perf-388"></a>

### H-RECRUIT-PERF-388 · Job Applicant: source of web applications

`defaulting` · trigger `before_insert` · applies to Job Applicant · confidence high

An applicant created from a web form without a `source` gets the source Website Listing. A web form application that names a job opening which cannot be found never reaches this step, because it is refused first; applications not made through a web form are left without a default source.

**Refused when**

- A web form application names a job opening that does not exist, is not published or is not Open.

**Evidence** [job_applicant.py L83–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L83-L93) `JobApplicant.before_insert`; [job_applicant.py L112–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L112-L113) `JobApplicant.before_insert`

---

<a id="h-recruit-perf-389"></a>

### H-RECRUIT-PERF-389 · Job Applicant: referral status follows the applicant

`state` · trigger `validate` · applies to Job Applicant · confidence high

When the applicant is linked to a referral: statuses Open, Replied and Hold set the referral to In Process; Accepted and Rejected are copied to it; Shortlisted changes nothing. The referral is written directly.

**Edge cases**

- The sync runs only in applicant validation. Creating an employee sets the applicant to Accepted by a direct value write, which leaves the referral status unchanged.

**Evidence** [job_applicant.py L115–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L115-L120) `JobApplicant.set_status_for_employee_referral`; [employee_master.py L114–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L114-L115) `update_job_applicant_and_offer`; [job_applicant.py L75–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L75-L76) `JobApplicant.validate`

---

<a id="h-recruit-perf-390"></a>

### H-RECRUIT-PERF-390 · Job Applicant: employee from applicant

`integration` · trigger `api:make_employee` · applies to Job Applicant, Employee · confidence high

An unsaved Employee is mapped from the applicant: name into `first_name` and `employee_name`, email into `personal_email`, phone into `cell_number`, currency into `salary_currency`; status is not copied. When the applicant has a job opening, its company, department and employment type are copied where filled. The user needs read permission on the applicant and permission to create an Employee.

**Refused when**

- The user may not read the applicant or may not create an Employee.

**Evidence** [job_applicant.py L132–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L132-L172) `make_employee`; [job_applicant.py L133–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L133-L153) `make_employee.set_missing_values`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`

---

<a id="h-recruit-perf-391"></a>

### H-RECRUIT-PERF-391 · Job Applicant: creating the hiring board

`automation` · trigger `api:create_kanban_board` · applies to Job Applicant · confidence high

With read permission on Job Applicant, an existing board of that name is returned. Otherwise a shared board on `status` is created showing designation and rating, with the columns Open, Replied, Shortlisted and Accepted, ignoring permissions.

**Edge cases**

- The statuses Rejected and Hold have no column on the created board.

**Evidence** [job_applicant.py L176–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L176-L197) `create_kanban_board`; [job_applicant.py L123–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L123-L128) `<module>`

---

<a id="h-recruit-perf-392"></a>

### H-RECRUIT-PERF-392 · Job Applicant: unsaved interview for an applicant

`automation` · trigger `api:create_interview` · applies to Job Applicant · confidence high

Needs create permission on Interview and read on the applicant. Refused when both the type and the applicant have a designation and they differ. Returns an unsaved Interview with type, applicant, designation, resume link, job opening and the interviewers of the type. No form of this package calls it. Reading the interviewers also needs read permission on the Interview Type.

**Refused when**

- The interview type designation does not match the applicant designation.
- The user lacks read permission on the interview type.

**Evidence** [job_applicant.py L201–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L201-L227) `create_interview`; [interview.py L166–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L166-L168) `get_interviewers`

---

<a id="h-recruit-perf-393"></a>

### H-RECRUIT-PERF-393 · Job Applicant: scheduling an interview

`automation` · trigger `api:schedule_interview` · applies to Job Applicant · confidence high

Needs create permission on Interview and read on the applicant, and refuses a designation mismatch. A draft Interview is filled with type, applicant, designation, resume link, opening, date and times, plus each passed interviewer that has a value, and inserted ignoring permissions so that the Interview validations still run. Its name is returned.

**Refused when**

- The interview type designation does not match the applicant designation.
- On insert, the interview validations refuse a designation that differs from the applicant designation.

**Edge cases**

- The interview `designation` is declared as fetched from the interview type, so the framework replaces the applicant value on insert. When the type has a designation and the applicant has none, the method check passes but the insert is refused by the designation validation of the interview.

**Evidence** [job_applicant.py L231–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L231-L271) `schedule_interview`; [interview.json L115–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.json#L115-L121) `<module>`; [document.py L732–741](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L732-L741) `Document.insert`; [interview.py L74–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L74-L83) `Interview.validate_designation`

---

<a id="h-recruit-perf-394"></a>

### H-RECRUIT-PERF-394 · Job Applicant: interview summary

`report` · trigger `api:get_interview_details` · applies to Job Applicant · confidence high

With read permission on the applicant, returns the non-cancelled interviews keyed by name with type, date, status and the average rating multiplied by the number of stars (the rating field options, else 5), 0 when unrated. With no interviews nothing is returned.

**Evidence** [job_applicant.py L275–294](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L275-L294) `get_interview_details`

---

<a id="h-recruit-perf-395"></a>

### H-RECRUIT-PERF-395 · Job Applicant: applicant to hire percentage

`report` · trigger `api:get_applicant_to_hire_percentage` · applies to Job Applicant · confidence high

A dashboard number card shows the share of all job applicants whose status is Accepted, as a percentage, and 0 when there are no applicants. Permission on Job Applicant is required. No date or company filter applies.

**Formula**

accepted / total * 100

**Evidence** [job_applicant.py L297–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L297-L307) `get_applicant_to_hire_percentage`; [applicant_to_hire_percentage.json L1–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/number_card/applicant_to_hire_percentage/applicant_to_hire_percentage.json#L1-L20) `<module>`

---

<a id="h-recruit-perf-396"></a>

### H-RECRUIT-PERF-396 · Job Offer: linked employee on the form

`state` · trigger `onload` · applies to Job Offer · confidence high

The form receives the Employee whose `job_offer` is this offer, or empty text when there is none.

**Evidence** [job_offer.py L27–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L27-L29) `JobOffer.onload`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-397"></a>

### H-RECRUIT-PERF-397 · Job Offer: order of validation

`validation` · trigger `validate` · applies to Job Offer · confidence high

Saving an offer sets the status, checks staffing plan vacancies, checks for a duplicate offer, computes the pay breakup and then fills leave and holiday details.

**Evidence** [job_offer.py L31–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L31-L36) `JobOffer.validate`

---

<a id="h-recruit-perf-398"></a>

### H-RECRUIT-PERF-398 · Job Offer: status on draft and on submission

`state` · trigger `validate` · applies to Job Offer · confidence high

A draft offer whose `status` is empty, Ready to Send or Awaiting Response is set to Draft. A submitted offer whose `status` is empty or Draft is set to Ready to Send. Every other status is left as it is.

**Evidence** [job_offer.py L38–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L38-L42) `JobOffer.set_status`

---

<a id="h-recruit-perf-399"></a>

### H-RECRUIT-PERF-399 · Job Offer: sending the offer moves it to awaiting response

`state` · trigger `on_communication_update` · applies to Job Offer · confidence high

When a communication on the offer is saved, the status becomes Awaiting Response if the offer is submitted and Ready to Send, the message is a sent Communication, one of its recipient addresses equals `applicant_email` ignoring case, and the user has email permission on the offer. It is written directly. The standard parent update for communications then always runs.

**Evidence** [job_offer.py L44–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L44-L55) `JobOffer.on_communication_update`; [job_offer.py L57–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L57-L59) `JobOffer.is_addressed_to_applicant`

---

<a id="h-recruit-perf-400"></a>

### H-RECRUIT-PERF-400 · Job Offer: leave allocations and holiday figures

`defaulting` · trigger `validate` · applies to Job Offer · confidence high

On each save `leave_allocations` is replaced by the allocations of the `leave_policy` (empty without one). Only when the offer is new or its `holiday_list` changed are `weekly_off_days` and `total_public_holidays` refilled from the list; otherwise values typed by hand are kept.

**Edge cases**

- On a new offer without a `holiday_list`, both holiday figures are refilled too, so values typed by hand are replaced by blank off days and 0 holidays.

**Evidence** [job_offer.py L61–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L61-L69) `JobOffer.set_leave_details`; [job_offer.py L413–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L413-L414) `get_holiday_summary`

---

<a id="h-recruit-perf-401"></a>

### H-RECRUIT-PERF-401 · Job Offer: comparing with the stored offer

`state` · trigger `called-by:JobOffer.set_leave_details` · applies to Job Offer · confidence high

The previous version of the offer is taken from the save context, and loaded if not yet present. The holiday list counts as changed when there is no previous version or its `holiday_list` differs.

**Evidence** [job_offer.py L71–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L71-L74) `JobOffer.holiday_list_changed`; [job_offer.py L124–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L124-L130) `JobOffer.doc_before_save`

---

<a id="h-recruit-perf-402"></a>

### H-RECRUIT-PERF-402 · Job Offer: one open offer per applicant email

`validation` · trigger `validate` · applies to Job Offer · confidence high

Another offer with the same `applicant_email` that is not cancelled and whose `status` is neither Rejected nor Cancelled blocks saving.

**Refused when**

- An open offer already exists for the email address.

**Evidence** [job_offer.py L76–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L76-L91) `JobOffer.validate_duplicate_job_offer`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-403"></a>

### H-RECRUIT-PERF-403 · Job Offer: vacancies under the staffing plan

`validation` · trigger `validate` · applies to Job Offer · confidence high

If a submitted staffing plan covers the designation, company and `offer_date`, and HR Settings `check_vacancies` is on, the submitted offers of that designation and company dated within the plan period are counted. Saving is refused when the plan has no vacancies or vacancies minus that count is 0 or less. Offers of every status are counted.

**Settings**

- HR Settings `check_vacancies`.

**Refused when**

- The staffing plan has no vacancy left.

**Evidence** [job_offer.py L132–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L132-L142) `JobOffer.validate_vacancies`; [job_offer.py L147–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L147-L158) `JobOffer.get_job_offer`

---

<a id="h-recruit-perf-404"></a>

### H-RECRUIT-PERF-404 · Job Offer: which staffing plan applies

`calculation` · trigger `called-by:JobOffer.validate_vacancies` · applies to Job Offer · confidence high

Submitted staffing plans of the company that have the designation and whose `from_date` to `to_date` include the offer date are grouped per plan with vacancies summed. The first group is used, in no defined order; with none there is no plan.

**Edge cases**

- Only the company of the offer is searched; there is no fallback to a parent company, unlike the plan lookup made for job openings.

**Evidence** [job_offer.py L169–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L169-L196) `get_staffing_plan_detail`

---

<a id="h-recruit-perf-405"></a>

### H-RECRUIT-PERF-405 · Job Offer: applicant status follows the offer

`state` · trigger `on_change` · applies to Job Offer · confidence high

On every change, when the offer has a `job_applicant` and its status is Accepted or Rejected, the same status is set on the Job Applicant. The applicant is saved through the normal document save, so its validations and the write permission of the current user apply and a failure is raised to the offer save.

**Refused when**

- Saving the applicant fails on its validations or on missing write permission.

**Evidence** [job_offer.py L144–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L144-L145) `JobOffer.on_change`; [job_offer.py L164–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L164-L166) `update_job_applicant`; [__init__.py L745–749](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L745-L749) `set_value`; [client.py L239–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/client.py#L239-L241) `set_value`

---

<a id="h-recruit-perf-406"></a>

### H-RECRUIT-PERF-406 · Job Offer: discarding a draft

`state` · trigger `on_discard` · applies to Job Offer · confidence high

Discarding a draft offer writes `status` Cancelled directly.

**Evidence** [job_offer.py L160–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L160-L161) `JobOffer.on_discard`

---

<a id="h-recruit-perf-407"></a>

### H-RECRUIT-PERF-407 · Job Offer: employee from the offer

`integration` · trigger `api:make_employee` · applies to Job Offer, Employee · confidence high

An unsaved Employee is mapped from the offer: `applicant_name` into `employee_name` and `first_name`, `applicant_email` into `personal_email`, `offer_date` into `scheduled_confirmation_date`, and the offer into `job_offer`. The method itself does not check the offer status. The user needs read permission on the offer and permission to create an Employee.

**Refused when**

- The user may not read the offer or may not create an Employee.

**Evidence** [job_offer.py L200–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L200-L218) `make_employee`; [job_offer.py L201–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L201-L204) `make_employee.set_missing_values`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`

---

<a id="h-recruit-perf-408"></a>

### H-RECRUIT-PERF-408 · Job Offer: when pay figures are cleared

`calculation` · trigger `validate` · applies to Job Offer · confidence high

Without a `salary_structure` or without `calculate_component_amount_from`, `gross` becomes 0 and `ctc_breakup` is emptied; `ctc` is also set to 0 when a structure is chosen but no basis. Without a structure `ctc` is left as typed.

**Evidence** [job_offer.py L93–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L93-L109) `JobOffer.set_compensation`

---

<a id="h-recruit-perf-409"></a>

### H-RECRUIT-PERF-409 · Job Offer: pay figures recomputed only when inputs change

`calculation` · trigger `validate` · applies to Job Offer · confidence high

With structure and basis, nothing is recomputed while the inputs are unchanged, so a submitted or saved breakup keeps its figures. Otherwise `base`, `ctc`, `gross` and `ctc_breakup` are all replaced with the computed result.

**Evidence** [job_offer.py L93–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L93-L109) `JobOffer.set_compensation`

---

<a id="h-recruit-perf-410"></a>

### H-RECRUIT-PERF-410 · Job Offer: what counts as a changed input

`calculation` · trigger `validate` · applies to Job Offer · confidence high

Inputs count as changed when there is no breakup or no previous version. Otherwise `salary_structure`, `calculate_component_amount_from`, `variable`, `company`, `grade`, `branch`, `employment_type`, `department`, `designation`, `date_of_joining`, `offer_date`, the driving amount (`ctc` for the CTC basis, else `base`) and the shared regional fields are compared. Values are compared as numbers if either is numeric, else as text with empty treated as blank.

**Evidence** [job_offer.py L111–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L111-L122) `JobOffer.compensation_inputs_changed`; [job_offer.py L250–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L250-L254) `_same_input`; [job_offer.py L257–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L257-L269) `<module>`

---

<a id="h-recruit-perf-411"></a>

### H-RECRUIT-PERF-411 · Job Offer: simulated salary assignment

`calculation` · trigger `called-by:compute_compensation` · applies to Job Offer · confidence high

Pay is evaluated on an unsaved Salary Structure Assignment for an unsaved employee carrying the offer company, department, designation, grade, branch and employment type. Its start date is `date_of_joining`, else `offer_date`, else today. Currency is the offer currency, else that of the structure; `variable` is the offer variable as a number; regional fields are copied.

**Evidence** [job_offer.py L221–247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L221-L247) `build_prospective_assignment`

---

<a id="h-recruit-perf-412"></a>

### H-RECRUIT-PERF-412 · Job Offer: regional custom fields passed to the assignment

`integration` · trigger `called-by:build_prospective_assignment` · applies to Job Offer · confidence high

Custom fields of Salary Structure Assignment that hold values and also exist on the offer are copied from the offer to the simulated assignment.

**Evidence** [job_offer.py L272–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L272-L279) `shared_regional_fieldnames`; [job_offer.py L282–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L282-L284) `copy_regional_config`

---

<a id="h-recruit-perf-413"></a>

### H-RECRUIT-PERF-413 · Job Offer: components hidden from the letter

`integration` · trigger `called-by:compute_compensation` · applies to Job Offer · confidence high

A regional extension point names salary components to leave out of the printed breakup. By default none are left out.

**Porting notes**

- Regional applications may override this function; no override was found in the package.

**Evidence** [job_offer.py L288–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L288-L289) `get_components_left_out_of_offer`

---

<a id="h-recruit-perf-414"></a>

### H-RECRUIT-PERF-414 · Job Offer: computing pay from CTC or from base

`calculation` · trigger `called-by:JobOffer.set_compensation, get_compensation_details` · applies to Job Offer · confidence high

Without structure or basis the result is the typed base with zero CTC and gross and no rows. On the CTC basis a target `ctc` of 0 or less gives the same empty result; otherwise the base is found for the target and `ctc_adjusted` is true when the achieved CTC differs from the target by more than the solver tolerance. On the base basis a zero `base` gives the empty result; otherwise CTC and gross are evaluated from the base. `gross` is the annual gross earning divided by the pay periods per year.

**Formula**

gross = annual_gross_earning / periods

**Evidence** [job_offer.py L292–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L292-L336) `compute_compensation`

---

<a id="h-recruit-perf-415"></a>

### H-RECRUIT-PERF-415 · Job Offer: keeping the current base

`calculation` · trigger `called-by:compute_compensation` · applies to Job Offer · confidence high

When a non-zero base already produces a CTC within the solver tolerance of the target, it is kept. Otherwise the base is solved for.

**Evidence** [job_offer.py L339–348](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L339-L348) `_resolve_base_for_target`

---

<a id="h-recruit-perf-416"></a>

### H-RECRUIT-PERF-416 · Job Offer: solving the base for a target CTC

`calculation` · trigger `called-by:_resolve_base_for_target` · applies to Job Offer · confidence high

The solver returns a base and the CTC evaluated at that base. A target of 0 or less gives a base of 0 and a CTC of 0. Every trial and returned base is rounded to 2 decimals and the tolerance is 0.01. The scale is the target divided by the periods per year of the payroll frequency (12 when the frequency is not listed), and the two trial bases are half the scale and the scale. If CTC is higher at the upper trial than at the lower one, a straight line through the two is solved, and bisection is used when that solution is not accepted. Otherwise bisection runs first. If the CTC it reaches is within 0.01 of the CTC at the upper trial, the lower trial base is returned, whether or not it meets the target. If not, a second straight line is solved through half the bisected base and the bisected base, and the bisected base is returned when that solution is not accepted.

**Steps**

1. A straight-line solution is rejected when the slope between its two points is 0 or less, when the solved base is negative, or when the CTC at the solved base differs from the target by more than the tolerance.
2. Bisection starts with a lower bound of 0 and an upper bound equal to the scale (1 when the scale is 0).
3. Up to 20 times, bisection stops expanding if CTC at the upper bound reaches the target; otherwise the upper bound becomes the lower bound and is doubled.
4. It then halves the interval for at most 60 steps, stopping early once the interval is 0.01 wide or less. A midpoint whose CTC is below the target becomes the lower bound, otherwise the upper bound.
5. Bisection returns the upper bound and its CTC.

**Edge cases**

- If all 20 expansions are used up, the last doubled upper bound is returned without halving, even when it misses the target.

**Formula**

candidate = low_base + (target - low_ctc) / ((high_ctc - low_ctc) / (high_base - low_base))

**Evidence** [utils.py L181–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L257) `solve_base_for_ctc`; [job_offer.py L339–348](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L339-L348) `_resolve_base_for_target`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="h-recruit-perf-417"></a>

### H-RECRUIT-PERF-417 · Job Offer: rows of the pay breakup

`calculation` · trigger `called-by:compute_compensation` · applies to Job Offer · confidence high

Periods per year are 12 for Monthly, 26 Fortnightly, 24 Bimonthly, 52 Weekly, 365 Daily, else 12. Only non statistical components with a non-zero amount are used. The rows are each earning, a gross pay summary (annual gross divided by periods), the employer contributions not left out, a cost to company summary (total CTC divided by periods, labelled differently when some contribution is hidden) and a take home summary of gross less the deductions counted in the total. Each row holds the per cycle amount, that amount times periods as yearly, and the currency. With no earnings or contributions there are no rows.

**Formula**

yearly = per_cycle * periods; take home = gross - deductions

**Evidence** [utils.py L269–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L269-L309) `get_breakup_rows`; [utils.py L260–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L260-L266) `get_periods_per_year`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`; [job_offer.py L292–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L292-L336) `compute_compensation`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-418"></a>

### H-RECRUIT-PERF-418 · Job Offer: CTC and annual gross of a base

`calculation` · trigger `called-by:compute_compensation` · applies to Job Offer · confidence high

Without a base or structure both are 0. Otherwise annual gross is the per period `gross_pay` times the periods per year, and CTC is per period gross plus earnings excluded from the total plus employer contributions, leaving out statistical ones, times the periods; each is rounded to its field precision.

**Formula**

ctc = (gross_pay + non_payable_earnings + employer_contributions) * periods

**Evidence** [salary_structure_assignment.py L317–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L317-L350) `SalaryStructureAssignment.calculate_ctc_and_gross`; [job_offer.py L292–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L292-L336) `compute_compensation`

---

<a id="h-recruit-perf-419"></a>

### H-RECRUIT-PERF-419 · Job Offer: preview of pay figures

`permission` · trigger `api:get_compensation_details` · applies to Job Offer · confidence high

Needs Job Offer permission and, when a structure is given, permission on that Salary Structure. It computes the pay for the unsaved offer data sent by the form without saving anything.

**Evidence** [job_offer.py L352–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L352-L361) `get_compensation_details`

---

<a id="h-recruit-perf-420"></a>

### H-RECRUIT-PERF-420 · Job Offer: acceptance rate card

`report` · trigger `api:get_offer_acceptance_rate` · applies to Job Offer · confidence high

Among submitted offers the user may list, filtered by company and department when given, the share with status Accepted as a percentage, 0 when there are none.

**Formula**

accepted / offers * 100

**Evidence** [job_offer.py L365–382](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L365-L382) `get_offer_acceptance_rate`; [job_offer_acceptance_rate.json L1–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/number_card/job_offer_acceptance_rate/job_offer_acceptance_rate.json#L1-L20) `<module>`

---

<a id="h-recruit-perf-421"></a>

### H-RECRUIT-PERF-421 · Job Offer: leave shown for a leave policy

`calculation` · trigger `api:get_leave_allocations` · applies to Job Offer · confidence high

Needs Job Offer permission. Without a policy the list is empty. Otherwise it gives the `leave_type` and `annual_allocation` of the policy rows whose leave type is not leave without pay (`is_lwp` 0), in row order.

**Evidence** [job_offer.py L386–406](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L386-L406) `get_leave_allocations`

---

<a id="h-recruit-perf-422"></a>

### H-RECRUIT-PERF-422 · Job Offer: weekly offs and public holidays

`calculation` · trigger `api:get_holiday_summary` · applies to Job Offer · confidence high

Needs Job Offer permission. Without a list the offs are blank and the count 0. Otherwise the weekday names of holidays marked `weekly_off` are listed once each in week order, joined by commas, and the other holidays are counted as public holidays, across the whole list.

**Evidence** [job_offer.py L410–427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L410-L427) `get_holiday_summary`

---

<a id="h-recruit-perf-423"></a>

### H-RECRUIT-PERF-423 · Job Opening: naming

`naming` · trigger `autoname` · applies to Job Opening · confidence high

The record name is produced from the naming pattern of the Job Opening definition. The shipped pattern is HR-OPN-.YYYY.-.####.

**Evidence** [job_opening.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L26-L27) `JobOpening.autoname`; [job_opening.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L5-L5) `<module>`

---

<a id="h-recruit-perf-424"></a>

### H-RECRUIT-PERF-424 · Job Opening: route and order of validation

`defaulting` · trigger `validate` · applies to Job Opening · confidence high

An empty `route` is set to the text jobs, the company and the job title, joined by slashes, whether or not the opening is published. Both names are made lower case with spaces and hyphens turned into underscores; in the job title part the underscores are then turned into hyphens, while the company part keeps them. After the route, the closing dates are adjusted, the dates are checked and the vacancies are checked.

**Edge cases**

- `route` is declared unique, so two openings of one company with the same job title collide unless a route is typed.

**Evidence** [job_opening.py L29–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L29-L34) `JobOpening.validate`; [job_opening.json L122–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L122-L130) `<module>`

---

<a id="h-recruit-perf-425"></a>

### H-RECRUIT-PERF-425 · Job Opening: dates on closing and reopening

`state` · trigger `validate` · applies to Job Opening · confidence high

For a saved opening, a change from Open to Closed empties `closes_on` and sets `closed_on` to today when empty. A change from Closed to Open empties `closed_on`. New openings are not adjusted.

**Evidence** [job_opening.py L39–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L39-L50) `JobOpening.update_closing_date`

---

<a id="h-recruit-perf-426"></a>

### H-RECRUIT-PERF-426 · Job Opening: date order

`validation` · trigger `validate` · applies to Job Opening · confidence high

For an Open opening `closes_on` may not be before `posted_on`; for a Closed one `closed_on` may not be before `posted_on`.

**Evidence** [job_opening.py L52–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L52-L56) `JobOpening.validate_dates`

---

<a id="h-recruit-perf-427"></a>

### H-RECRUIT-PERF-427 · Job Opening: warning before closing

`validation` · trigger `api:get_close_warning` · applies to Job Opening · confidence high

A warning is returned only for a saved opening being changed to Closed while the stored status is Open and that has a `staffing_plan`; otherwise nothing.

**Evidence** [job_opening.py L59–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L59-L72) `JobOpening.get_close_warning`; [job_opening.py L110–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L110-L114) `JobOpening.is_opening_being_closed`

---

<a id="h-recruit-perf-428"></a>

### H-RECRUIT-PERF-428 · Job Opening: staffing plan and planned vacancies

`defaulting` · trigger `validate` · applies to Job Opening · confidence high

The step is skipped for Closed openings. Without a `staffing_plan`, the lookup `get_active_staffing_plan_details` searches submitted plans of the company that have the designation and cover today; when there is none it repeats the search on the parent company, level by level. The first plan found is attached and its vacancies become `planned_vacancies`. With a plan but no planned count, the count is read from the plan row of the designation.

**Refused when**

- The user saving the opening lacks read permission on Staffing Plan or select permission on the company.
- The company or the designation is missing when the plan is looked up.

**Edge cases**

- Because the lookup checks permissions, saving an open opening without a plan can fail for a user who may not read staffing plans.

**Evidence** [job_opening.py L74–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L74-L89) `JobOpening.validate_current_vacancies`; [staffing_plan.py L264–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L264-L297) `get_active_staffing_plan_details`

---

<a id="h-recruit-perf-429"></a>

### H-RECRUIT-PERF-429 · Job Opening: no opening beyond the planned positions

`validation` · trigger `validate` · applies to Job Opening · confidence high

When a plan and planned vacancies exist, active employees plus other Open openings of the designation are counted. If the plan row `number_of_positions` is less than or equal to that count, saving is refused. Both counts cover the company of the opening and all its descendant companies, and the opening itself is left out of the Open openings.

**Refused when**

- The planned positions of the designation are already filled or open.
- The user lacks read permission on both Staffing Plan and Job Opening, or select permission on the company.

**Edge cases**

- When the attached plan has no row for the designation, `number_of_positions` is empty and the comparison itself fails.

**Evidence** [job_opening.py L74–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L74-L108) `JobOpening.validate_current_vacancies`; [staffing_plan.py L237–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L237-L254) `get_designation_counts`

---

<a id="h-recruit-perf-430"></a>

### H-RECRUIT-PERF-430 · Job Opening: closing fills the requisition

`state` · trigger `on_update` · applies to Job Opening · confidence high

Each save of a Closed opening that has a `job_requisition` sets the requisition to Filled, with `completed_on` as the opening `closed_on`, else its existing value, else today, ignoring permissions and mandatory fields.

**Edge cases**

- Saving the requisition recalculates `time_to_fill`. The earlier requisition status, including Cancelled or Rejected, is not checked.

**Evidence** [job_opening.py L36–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L36-L37) `JobOpening.on_update`; [job_opening.py L116–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L116-L123) `JobOpening.update_job_requisition_status`; [job_requisition.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L15-L17) `JobRequisition.set_time_to_fill`

---

<a id="h-recruit-perf-431"></a>

### H-RECRUIT-PERF-431 · Job Opening: public page data

`report` · trigger `called-by:Job Opening website page` · applies to Job Opening · confidence high

The public page is given the number of applicants of the opening, a parent link to the list of all jobs and the posting time in relative wording.

**Evidence** [job_opening.py L125–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L125-L128) `JobOpening.get_context`

---

<a id="h-recruit-perf-432"></a>

### H-RECRUIT-PERF-432 · Job Opening: automatic closing

`automation` · trigger `scheduler:daily` · applies to Job Opening · confidence high

Once a day every Open opening whose `closes_on` is before today is set to Closed and saved, ignoring permissions and mandatory fields, so the closing logic of a normal save runs.

**Edge cases**

- The openings are saved one after another without error handling, so a validation failure on one stops the run for the rest.

**Evidence** [job_opening.py L131–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L131-L146) `close_expired_job_openings`; [hooks.py L270–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L270-L278) `<module>`

---

<a id="h-recruit-perf-433"></a>

### H-RECRUIT-PERF-433 · Job Opening Template: draft opening from a template

`automation` · trigger `api:create_job_opening_from_template` · applies to Job Opening Template · confidence high

A new unsaved Job Opening receives the template fields of the same name, and its `job_title` is the template designation. The user needs read permission on the template and permission to create a Job Opening.

**Refused when**

- The user may not read the template or may not create a Job Opening.

**Porting notes**

- The field map sits outside the document entry of the mapping table, so it has no effect; the framework mapper copies same named fields and fills the empty template link because it points to the source type.

**Evidence** [job_opening_template.py L14–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.py#L14-L32) `create_job_opening_from_template`; [job_opening_template.py L17–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.py#L17-L18) `create_job_opening_from_template.set_missing_values`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L214–217](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L214-L217) `map_fields`

---

<a id="h-recruit-perf-434"></a>

### H-RECRUIT-PERF-434 · Job Requisition: time to fill

`calculation` · trigger `validate` · applies to Job Requisition · confidence high

When `status` is Filled and `completed_on` is set, `time_to_fill` is the number of seconds from `posting_date` to `completed_on`. Otherwise it is left unchanged.

**Edge cases**

- A `completed_on` earlier than `posting_date` gives a negative duration; these lines do not refuse it.

**Formula**

time_to_fill = completed_on - posting_date (seconds)

**Evidence** [job_requisition.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L12-L13) `JobRequisition.validate`; [job_requisition.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L15-L17) `JobRequisition.set_time_to_fill`

---

<a id="h-recruit-perf-435"></a>

### H-RECRUIT-PERF-435 · Job Requisition: duplicate check

`validation` · trigger `api:check_duplicate_job_requisition` · applies to Job Requisition · confidence high

Returns another requisition with the same `designation`, `department` and `requested_by` whose status is not Cancelled or Filled. It only informs; saving is not blocked on the server.

**Evidence** [job_requisition.py L20–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L20-L30) `JobRequisition.check_duplicate_job_requisition`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-436"></a>

### H-RECRUIT-PERF-436 · Job Requisition: linking an existing opening

`state` · trigger `api:associate_job_opening` · applies to Job Requisition · confidence high

With write permission on the opening, its `job_requisition` and `vacancies` (from `no_of_positions`) are written directly without running its validation.

**Edge cases**

- Only write permission on the opening is checked here; the company, designation and status of the two records are not compared.

**Evidence** [job_requisition.py L33–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L33-L43) `JobRequisition.associate_job_opening`

---

<a id="h-recruit-perf-437"></a>

### H-RECRUIT-PERF-437 · Job Requisition: opening from a requisition

`automation` · trigger `api:make_job_opening` · applies to Job Requisition, Job Opening · confidence high

An unsaved Job Opening is mapped from the requisition: `job_title` from `designation`, status Open, currency the company default, `lower_range` from `expected_compensation` and the description. Same named fields are copied by the framework.

**Porting notes**

- The listed field map sits outside the document entry and so is not applied as written. The requisition link is still filled by framework mapping of link fields, and vacancies is fetched from the requisition positions by the Job Opening definition.

**Evidence** [job_requisition.py L47–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L47-L71) `make_job_opening`; [job_requisition.py L48–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L48-L53) `make_job_opening.set_missing_values`; [mapper.py L214–217](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L214-L217) `map_fields`

---

<a id="h-recruit-perf-438"></a>

### H-RECRUIT-PERF-438 · Job Requisition: average time to fill card

`report` · trigger `api:get_avg_time_to_fill` · applies to Job Requisition · confidence high

The average `time_to_fill` of Filled requisitions the user may list, filtered by company, department and designation when given, formatted as a duration, or 0.

**Evidence** [job_requisition.py L75–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L75-L92) `get_avg_time_to_fill`; [time_to_fill.json L1–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/number_card/time_to_fill/time_to_fill.json#L1-L20) `<module>`

---

<a id="h-recruit-perf-439"></a>

### H-RECRUIT-PERF-439 · PWA Notification: live refresh

`integration` · trigger `on_update` · applies to PWA Notification · confidence high

Each save tells the recipient (`to_user`) client to reload its notification list.

**Evidence** [pwa_notification.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L10-L11) `PWANotification.on_update`

---

<a id="h-recruit-perf-440"></a>

### H-RECRUIT-PERF-440 · PWA Notification: push message

`integration` · trigger `after_insert` · applies to PWA Notification · confidence high

A new notification is pushed through the framework push service for the application, if enabled, to `to_user`, titled by the reference document type, with the message, a link and an icon. A framework without push support is ignored silently and any other error is logged without failing the insert.

**Evidence** [pwa_notification.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L13-L14) `PWANotification.after_insert`; [pwa_notification.py L16–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L16-L33) `PWANotification.send_push_notification`

---

<a id="h-recruit-perf-441"></a>

### H-RECRUIT-PERF-441 · PWA Notification: link target

`integration` · trigger `called-by:send_push_notification` · applies to PWA Notification · confidence high

The link points to the leave application or expense claim page of the mobile app for those document types, using the reference name, and to the app home otherwise.

**Evidence** [pwa_notification.py L35–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L35-L43) `PWANotification.get_notification_link`

---

<a id="h-recruit-perf-442"></a>

### H-RECRUIT-PERF-442 · PWA Notification: recipients see only their own

`permission` · trigger `permission query and permission check on PWA Notification` · applies to PWA Notification · confidence high

Users with the System Manager role see all notifications. Every other user sees in lists, and may access, only those whose `to_user` is that user.

**Evidence** [pwa_notification.py L46–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L46-L50) `get_permission_query_conditions`; [pwa_notification.py L53–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L53-L55) `has_permission`; [hooks.py L155–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L155-L161) `<module>`

---

<a id="h-recruit-perf-443"></a>

### H-RECRUIT-PERF-443 · Staffing Plan: order of validation

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

The period is checked, then each row is checked for overlap, against subsidiary plans and against parent plans, and only then are row counts, costs and the budget recomputed.

**Porting notes**

- The parent and subsidiary checks therefore use the row costs as they were before this save recomputed them.

**Evidence** [staffing_plan.py L23–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L23-L26) `StaffingPlan.validate`; [staffing_plan.py L33–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L33-L37) `StaffingPlan.validate_details`

---

<a id="h-recruit-perf-444"></a>

### H-RECRUIT-PERF-444 · Staffing Plan: period order

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

On save of a Staffing Plan, when both the period start `from_date` and the period end `to_date` are filled and the start is later than the end, the plan is refused. Equal dates are accepted. When either date is missing, this check does nothing.

**Conditions**

- Both `from_date` and `to_date` are filled.

**Refused when**

- The start date is after the end date.

**Evidence** [staffing_plan.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L28-L31) `StaffingPlan.validate_period`

---

<a id="h-recruit-perf-445"></a>

### H-RECRUIT-PERF-445 · Staffing Plan: row counts, cost and budget

`calculation` · trigger `validate` · applies to Staffing Plan · confidence high

On save, the total estimated budget `total_estimated_budget` is reset to 0 and each row of `staffing_details` is recomputed. `current_count` and `current_openings` are overwritten with the counts for the row designation and the plan company from `get_designation_counts`, and `number_of_positions` is overwritten with the integer of `vacancies` plus the integer of `current_count`, whatever value was entered. `total_estimated_cost` is set to 0 and becomes the integer of `vacancies` times `estimated_cost_per_position` only when `number_of_positions` is above 0 and both of those two values are non-zero. Each row cost is added to `total_estimated_budget`; the code applies no explicit rounding.

**Conditions**

- `number_of_positions` above 0 and non-zero `vacancies` and `estimated_cost_per_position` for a non-zero row cost.

**Steps**

1. Set `total_estimated_budget` to 0.
2. For each row in `staffing_details`, refresh `current_count` and `current_openings`.
3. Set `number_of_positions`.
4. Set `total_estimated_cost` and add it to `total_estimated_budget`.

**Refused when**

- The count lookup refuses the save when the user may read neither staffing plans nor job openings.
- The count lookup refuses the save when the user lacks select permission on the company.

**Edge cases**

- A row with no vacancies or no cost per position gets a cost of 0 even if a cost had been entered or supplied.
- Because the counts come from `get_designation_counts`, saving a plan also needs the permissions that function checks.

**Formula**

number_of_positions = cint(vacancies) + cint(current_count); total_estimated_cost = cint(vacancies) * flt(estimated_cost_per_position), else 0; total_estimated_budget = sum of total_estimated_cost

**Evidence** [staffing_plan.py L39–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L39-L55) `StaffingPlan.set_total_estimated_budget`; [staffing_plan.py L57–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L57-L58) `StaffingPlan.set_number_of_positions`; [staffing_plan.py L237–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L237-L254) `get_designation_counts`

**Tests cited** `TestStaffingPlan.test_staffing_plan`

---

<a id="h-recruit-perf-446"></a>

### H-RECRUIT-PERF-446 · Staffing Plan: one plan per designation and period

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

For every row of a plan, the submitted Staffing Plans (`docstatus` 1) of the same `company` are searched for a row with the same `designation` whose period overlaps, meaning their `to_date` is on or after this `from_date` and their `from_date` is on or before this `to_date`. If any is found the save is refused, naming the first plan returned (no ordering is applied) and the designation.

**Conditions**

- Draft and cancelled plans are ignored.
- The `department` of either plan is not considered.

**Refused when**

- A submitted plan already covers the designation in the period.

**Edge cases**

- A row with zero vacancies in a submitted plan still blocks the designation.
- Plans that only share a boundary day count as overlapping.
- The query compares only with submitted plans, so two rows for the same designation inside one new plan are not detected by it.

**Evidence** [staffing_plan.py L60–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L60-L83) `StaffingPlan.validate_overlap`

---

<a id="h-recruit-perf-447"></a>

### H-RECRUIT-PERF-447 · Staffing Plan: limit of the parent company plan

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

When the plan company has a `parent_company`, `get_active_staffing_plan_details` is asked for the plan of this designation and period, starting with the company itself and climbing the parents until a submitted plan is found. The first returned row is the reference (no ordering is applied) and the company owning that plan is read from it. The save is refused when the integer of the row `vacancies` is greater than the reference vacancies, or the row `total_estimated_cost` is greater than the reference cost. Equal values are accepted.

**Conditions**

- The plan company has a `parent_company`; otherwise nothing is checked.
- A plan is found for the designation and period; otherwise nothing is checked.

**Refused when**

- The row asks for more vacancies or more estimated cost than the reference plan row allows; the message states the allowed vacancies and budget, the designation, the reference plan and its company.

**Edge cases**

- The cost compared is the value the row holds at this moment, before the save recomputes it (see [H-RECRUIT-PERF-466](/kb/rules/h-recruit-perf-4/#h-recruit-perf-466)).
- The lookup needs the read and select permissions of `get_active_staffing_plan_details` ([H-RECRUIT-PERF-452](/kb/rules/h-recruit-perf-4/#h-recruit-perf-452)), for each company it visits.

**Porting notes**

- The refusal uses the error class `ParentCompanyError`.

**Evidence** [staffing_plan.py L85–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L85-L113) `StaffingPlan.validate_with_parent_plan`; [staffing_plan.py L291–294](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L291-L294) `get_active_staffing_plan_details`

**Tests cited** `TestStaffingPlan.test_staffing_plan_parent_company`

---

<a id="h-recruit-perf-448"></a>

### H-RECRUIT-PERF-448 · Staffing Plan: combined limit across subsidiaries of the parent

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

After the direct comparison with the reference plan ([H-RECRUIT-PERF-447](/kb/rules/h-recruit-perf-4/#h-recruit-perf-447)), the `vacancies` and `total_estimated_cost` of this designation are summed over all submitted, period-overlapping plan rows of every company strictly inside the tree (`lft` and `rgt`) of the company that owns the reference plan. The save is refused when the reference vacancies are less than the row vacancies plus that sum, or the reference cost is less than the row cost plus that sum. Missing sums count as 0 and equality is accepted.

**Conditions**

- The plan company has a `parent_company` and a reference plan was found.

**Refused when**

- The row together with the plans already submitted lower in the tree exceeds the reference plan in vacancies or cost; the message states the summed figures, the allowed figures, the reference plan and its company.

**Edge cases**

- The company of the reference plan itself is excluded from the sum.
- The sum covers the whole subtree, including plans of companies below the company being planned, which are added on top of the row although the row must already cover its direct subsidiaries ([H-RECRUIT-PERF-449](/kb/rules/h-recruit-perf-4/#h-recruit-perf-449)).

**Evidence** [staffing_plan.py L115–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L115-L161) `StaffingPlan.validate_with_parent_plan`; [staffing_plan.py L86–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L86-L97) `StaffingPlan.validate_with_parent_plan`

---

<a id="h-recruit-perf-449"></a>

### H-RECRUIT-PERF-449 · Staffing Plan: must cover plans of direct subsidiaries

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

For every row, the `vacancies` and `total_estimated_cost` of the same designation are summed over the submitted, period-overlapping plan rows of the direct subsidiaries only (companies whose `parent_company` is the plan company). The save is refused when the integer of the row `vacancies` is less than the summed vacancies, or the row `total_estimated_cost` is less than the summed cost. Missing sums count as 0 and equality is accepted.

**Refused when**

- The direct subsidiaries have already planned more vacancies or more cost than this row allows; the message states their summed vacancies and budget and the designation.

**Edge cases**

- Plans of indirect subsidiaries are not included in this sum.
- The row cost is compared before the save recomputes it ([H-RECRUIT-PERF-466](/kb/rules/h-recruit-perf-4/#h-recruit-perf-466)), so a row still holding 0 cost is refused whenever a subsidiary has a positive cost.

**Porting notes**

- The refusal uses the error class `SubsidiaryCompanyError`.

**Evidence** [staffing_plan.py L163–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L163-L205) `StaffingPlan.validate_with_subsidiary_plans`

**Tests cited** `TestStaffingPlan.test_staffing_plan_subsidiary_company`

---

<a id="h-recruit-perf-450"></a>

### H-RECRUIT-PERF-450 · Staffing Plan: rows from job requisitions

`automation` · trigger `api:set_job_requisitions` · applies to Staffing Plan · confidence high

The callable document method `set_job_requisitions` receives a list of requisition names. When the list is not empty, the matching Job Requisitions are read with a permission-filtered list query (no ordering given), all existing rows of `staffing_details` are removed, and one row is added per requisition: `designation`, `vacancies` from `no_of_positions`, `estimated_cost_per_position` from `expected_compensation`, and `number_of_positions` as the integer of the current active employee count plus the integer of `no_of_positions`. The changed document is returned to the caller and is not saved here.

**Conditions**

- The list of names is not empty; otherwise the document is returned unchanged.

**Refused when**

- Refused by `get_designation_counts` when the user may read neither staffing plans nor job openings, or lacks select permission on the company ([H-RECRUIT-PERF-451](/kb/rules/h-recruit-perf-4/#h-recruit-perf-451)).

**Edge cases**

- The method does not check the requisition status, company or department; the browser dialog applies those filters ([H-RECRUIT-PERF-253](/kb/rules/h-recruit-perf-3/#h-recruit-perf-253)).
- Two requisitions for the same designation give two rows; they are not merged.
- The new rows get no `current_count`, `current_openings` or `total_estimated_cost` until the plan is saved.
- If the query returns nothing, the plan is left with no rows.

**Evidence** [staffing_plan.py L208–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L208-L229) `StaffingPlan.set_job_requisitions`; [staffing_plan.py L237–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L237-L254) `get_designation_counts`; [staffing_plan.py L43–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L43-L53) `StaffingPlan.set_total_estimated_budget`

**Tests cited** `TestStaffingPlan.test_staffing_details_from_job_requisition`

---

<a id="h-recruit-perf-451"></a>

### H-RECRUIT-PERF-451 · Staffing Plan: employees and openings of a designation

`calculation` · trigger `api:get_designation_counts; called-by: StaffingPlan.set_total_estimated_budget, StaffingPlan.set_job_requisitions, Job Opening vacancy check, client` · applies to Staffing Plan · confidence high

`get_designation_counts` returns false when no designation is given. Otherwise the user needs read permission on Staffing Plan or on Job Opening, and select permission on the given company. It returns `employee_count`, the number of Employees with the designation and status Active in the company or its descendants, and `job_openings`, the number of Job Openings with the designation and status Open in the same companies, leaving out the one named by `job_opening` when given.

**Conditions**

- A designation is given.

**Refused when**

- The user has read permission on neither Staffing Plan nor Job Opening.
- The user lacks select permission on the company.

**Edge cases**

- A company with no descendants in the tree counts only itself.
- The descendant companies come from a list query that applies the user's own record permissions, so companies the user cannot list are left out of both counts.

**Evidence** [staffing_plan.py L233–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L233-L254) `get_designation_counts`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

---

<a id="h-recruit-perf-452"></a>

### H-RECRUIT-PERF-452 · Staffing Plan: active plan for a designation

`calculation` · trigger `api:get_active_staffing_plan_details; called-by: StaffingPlan.validate_with_parent_plan, Job Opening staffing plan lookup, client` · applies to Staffing Plan · confidence high

`get_active_staffing_plan_details` first requires read permission on Staffing Plan and select permission on the company; a `from_date` or `to_date` that is not supplied becomes today; then both company and designation must be present. It returns the plan name, `vacancies` and `total_estimated_cost` of every submitted plan row of that company and designation whose period overlaps the two dates. When the company has none, the same search, with the same permission checks, is repeated for its `parent_company` and so on up the chain. When nothing is found it returns nothing.

**Refused when**

- The user lacks read permission on Staffing Plan.
- The user lacks select permission on the company (checked again for each parent visited).
- The company or the designation is empty.

**Edge cases**

- Several plans may be returned in no defined order; the code does not itself enforce a single one.

**Evidence** [staffing_plan.py L258–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L258-L297) `get_active_staffing_plan_details`

---

<a id="h-recruit-perf-453"></a>

### H-RECRUIT-PERF-453 · Training Event: attendee email list

`defaulting` · trigger `validate` · applies to Training Event · confidence high

Each time a Training Event is validated, `employee_emails` is replaced by the comma separated addresses of the employees in the `employees` table. For each row with an employee, the address is `user_id`, else `company_email`, else `personal_email`; rows without an employee and employees with no address are skipped. Repeated employees give repeated addresses.

**Edge cases**

- The field is rebuilt only by validation; changes made to the table after submission run only the status update ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455)) and leave the list as it was.

**Evidence** [training_event.py L14–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L14-L16) `TrainingEvent.validate`; [training_event.py L21–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L21-L22) `TrainingEvent.set_employee_emails`; [employee.py L554–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L554-L566) `get_employee_emails`; [training_event.py L18–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L18-L19) `TrainingEvent.on_update_after_submit`

---

<a id="h-recruit-perf-454"></a>

### H-RECRUIT-PERF-454 · Training Event: times

`validation` · trigger `validate` · applies to Training Event · confidence high

When a Training Event is validated, the seconds from `start_time` to `end_time` must be above 0. An end equal to or earlier than the start refuses the save.

**Refused when**

- The end time is equal to or earlier than the start time.

**Evidence** [training_event.py L24–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L24-L26) `TrainingEvent.validate_period`

---

<a id="h-recruit-perf-455"></a>

### H-RECRUIT-PERF-455 · Training Event: attendee status follows the event

`state` · trigger `on_update_after_submit` · applies to Training Event · confidence high

After a change is saved on a submitted Training Event, attendee statuses follow `event_status`. When it is Completed, each row with `attendance` Present whose `status` is not Feedback Submitted becomes Completed; other rows are left as they are. When it is Scheduled, every row returns to Open, including rows with Feedback Submitted. Any other value changes nothing. The event and its rows are then written with `db_update_all`.

**Edge cases**

- Rows with `attendance` Absent or empty are not changed on completion.
- The update is tied to the after-submit event only, so it does not run at submission itself.
- The rows are updated again on every later saved change while the status is Completed or Scheduled.

**Porting notes**

- `db_update_all` writes directly, without validation or document events.

**Evidence** [training_event.py L18–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L18-L19) `TrainingEvent.on_update_after_submit`; [training_event.py L28–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L28-L38) `TrainingEvent.set_status_for_attendees`

**Tests cited** `TestTrainingEvent.test_training_event_status_update`, `TestTrainingResult.test_submit_completes_training_event`

---

<a id="h-recruit-perf-456"></a>

### H-RECRUIT-PERF-456 · Training Feedback: who may give it

`validation` · trigger `validate` · applies to Training Feedback · confidence high

A Training Feedback is valid only when its `training_event` is submitted (`docstatus` 1), its `employee` has a row in that event's attendee table, and the `attendance` of that row is not Absent. An empty attendance is accepted.

**Refused when**

- The event is not submitted.
- The employee is not an attendee.
- The attendee was absent.

**Edge cases**

- The completion status of the event is not checked, so feedback may be given while it is still scheduled.
- No check for an earlier feedback by the same employee is made here, and no check that the user giving it is that employee.

**Evidence** [training_feedback.py L11–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.py#L11-L31) `TrainingFeedback.validate`

**Tests cited** `TestTrainingFeedback.test_employee_validations_for_feedback`

---

<a id="h-recruit-perf-457"></a>

### H-RECRUIT-PERF-457 · Training Feedback: attendee marked

`state` · trigger `on_submit, on_cancel` · applies to Training Feedback · confidence high

Submitting a Training Feedback finds the attendee row of that employee in the event and sets its `status` to Feedback Submitted. Cancelling the feedback sets that row's `status` to Completed, whatever the status, attendance or event status was before. When no row is found, nothing is written.

**Edge cases**

- Only one row is updated if the employee is listed more than once.
- Cancelling one of two feedbacks of the same employee still sets the row to Completed.

**Porting notes**

- The child row is written directly; the Training Event is not saved, so its own events do not run.

**Evidence** [training_feedback.py L33–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.py#L33-L39) `TrainingFeedback.on_submit`; [training_feedback.py L41–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.py#L41-L47) `TrainingFeedback.on_cancel`

**Tests cited** `TestTrainingFeedback.test_training_feedback_status`

---

<a id="h-recruit-perf-458"></a>

### H-RECRUIT-PERF-458 · Training Result: submitted event required

`validation` · trigger `validate` · applies to Training Result · confidence high

A Training Result is refused unless its `training_event` is submitted (`docstatus` 1). After the duplicate check, `employee_emails` is replaced by the comma separated addresses of the employees in the result table, using `user_id`, else `company_email`, else `personal_email`, and skipping empty rows and employees without an address.

**Refused when**

- The training event is not submitted.

**Edge cases**

- The result employees are not checked against the attendees of the event, and repeated employees are not refused here.

**Evidence** [training_result.py L14–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L14-L20) `TrainingResult.validate`; [employee.py L554–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L554-L566) `get_employee_emails`

---

<a id="h-recruit-perf-459"></a>

### H-RECRUIT-PERF-459 · Training Result: one result per event

`validation` · trigger `validate` · applies to Training Result · confidence high

Only one Training Result that is not cancelled (`docstatus` other than 2) may exist for a training event, so a draft blocks a second one just as a submitted one does. The record being saved is excluded from the search. The refusal names the existing result and the event.

**Refused when**

- Another draft or submitted result already exists for the same event.

**Edge cases**

- After a result is cancelled, a new or amended result for the same event is accepted.

**Porting notes**

- The check is a read before write in application code; two concurrent saves could both pass it.

**Evidence** [training_result.py L22–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L22-L32) `TrainingResult.validate_duplicate_result`

**Tests cited** `TestTrainingResult.test_duplicate_active_training_result`, `TestTrainingResult.test_amend_cancelled_training_result`

---

<a id="h-recruit-perf-460"></a>

### H-RECRUIT-PERF-460 · Training Result: event completed

`state` · trigger `on_submit` · applies to Training Result · confidence high

Submitting a Training Result loads the event, sets its `event_status` to Completed whatever it was (also Cancelled) and saves it through a normal save. That save runs the event's after-submit update, which marks Present attendees without feedback as Completed ([H-RECRUIT-PERF-455](/kb/rules/h-recruit-perf-4/#h-recruit-perf-455)).

**Edge cases**

- The class shown defines nothing for cancellation, so cancelling the result leaves the event and attendee statuses as they are.

**Porting notes**

- The save is subject to the submitting user's rights on Training Event.

**Evidence** [training_result.py L34–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L34-L37) `TrainingResult.on_submit`; [training_result.py L13–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L13-L37) `TrainingResult`; [training_event.py L18–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L18-L19) `TrainingEvent.on_update_after_submit`; [training_event.py L28–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L28-L38) `TrainingEvent.set_status_for_attendees`

**Tests cited** `TestTrainingResult.test_submit_completes_training_event`

---

<a id="h-recruit-perf-461"></a>

### H-RECRUIT-PERF-461 · Training Result: attendees of the event

`permission` · trigger `api:get_employees` · applies to Training Result · confidence high

The callable `get_employees` requires read permission on the named Training Event and then returns all rows of its `employees` table, without filtering by attendance, status or document state.

**Refused when**

- The user may not read the training event.

**Evidence** [training_result.py L41–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L41-L43) `get_employees`

---

<a id="h-recruit-perf-462"></a>

### H-RECRUIT-PERF-462 · HR Settings: guided tour of the settings form

`data-model` · trigger `guided tour of the form` · applies to HR Settings · confidence high

The HR Settings form defines a guided tour with three stops: the choice of how employees are named (`emp_created_by`, by an assigned employee ID or a naming series), the standard working hours of a normal work day (`standard_working_hours`, described as used by reports such as employee hours utilisation and project profitability), and the leave and expense claim settings (`leave_and_expense_claim_settings`).

**Settings**

- emp_created_by
- standard_working_hours

**Evidence** [hr_settings.js L43–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.js#L43-L66) `<module>`

---

<a id="h-recruit-perf-463"></a>

### H-RECRUIT-PERF-463 · Goal: tree structure checks on save

`validation` · trigger `validate, on_update` · applies to Goal · confidence high

Goals form a tree through `parent_goal`. When the parent of a goal is new or has changed, the parent must not be the goal itself or one of its descendants, and it must be a group goal (`is_group`). After saving, a goal that is not a group may not have child goals that are not cancelled.

**Conditions**

- The parent checks run only when `parent_goal` is filled and its value changed.

**Refused when**

- The chosen parent is the goal itself or one of its descendants.
- The chosen parent is not a group goal.
- A goal that is not a group still has child goals.

**Evidence** [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `<module>`; [goal.py L33–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L33-L34) `Goal.on_update`; [nestedset.py L304–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L304-L323) `NestedSet.validate_nsm_parent`; [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`; [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`

---

<a id="h-recruit-perf-465"></a>

### H-RECRUIT-PERF-465 · Job Applicant: hire percentage ignores record permissions

`report` · trigger `api:get_applicant_to_hire_percentage` · applies to Job Applicant · confidence high

This refines [H-RECRUIT-PERF-395](/kb/rules/h-recruit-perf-4/#h-recruit-perf-395). After the permission check on Job Applicant, both counts are taken directly on the whole table, so applicants that the user could not list are included.

**Evidence** [job_applicant.py L298–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L298-L307) `get_applicant_to_hire_percentage`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-466"></a>

### H-RECRUIT-PERF-466 · Staffing Plan: company-tree checks see the row cost before recalculation

`validation` · trigger `validate` · applies to Staffing Plan · confidence high

During validation the overlap, subsidiary and parent checks of every row run before `set_total_estimated_budget`. The cost comparisons with subsidiary and parent plans therefore use the `total_estimated_cost` that the row arrived with (entered by the browser, supplied by a caller or stored by the previous save), not the value computed from the current `vacancies` and cost per position. A new plan created without row costs passes the upper limit on cost and fails the lower limit whenever direct subsidiaries have planned a positive cost.

**Steps**

1. Check the period.
2. For each row check overlap, subsidiary plans and parent plan.
3. Recompute row counts, row costs and the budget.

**Evidence** [staffing_plan.py L23–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L23-L37) `StaffingPlan`; [staffing_plan.py L99–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L99-L101) `StaffingPlan.validate_with_parent_plan`; [staffing_plan.py L190–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L190-L194) `StaffingPlan.validate_with_subsidiary_plans`; [staffing_plan.py L33–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L33-L37) `StaffingPlan.validate_details`

**Tests cited** `TestStaffingPlan.test_staffing_plan_parent_company`, `TestStaffingPlan.test_staffing_plan_subsidiary_company`

---

<a id="h-recruit-perf-467"></a>

### H-RECRUIT-PERF-467 · Training Event: scheduling email to attendees

`integration` · trigger `on_submit` · applies to Training Event · confidence high

The standard notification Training Scheduled is enabled by default and sends an email when a Training Event is submitted. The recipients are taken from the `employee_emails` field of the event, and the subject names the event.

**Conditions**

- The notification record is enabled.

**Settings**

- The Notification record Training Scheduled (`enabled` 1 as shipped) switches the email off when disabled.

**Edge cases**

- Attendees without any address are absent from `employee_emails` and receive nothing.

**Evidence** [training_scheduled.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/notification/training_scheduled/training_scheduled.json#L1-L28) `<module>`; [training_event.py L21–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L21-L22) `TrainingEvent.set_employee_emails`

---

<a id="h-recruit-perf-468"></a>

### H-RECRUIT-PERF-468 · Training Result: feedback request email

`integration` · trigger `on_submit` · applies to Training Result · confidence high

The standard notification named Training Feedback is enabled by default and sends an email when a Training Result is submitted. It goes to the addresses in the result's `employee_emails`, asks the attendees to record feedback for the `training_event` and links to it.

**Conditions**

- The notification record is enabled.

**Settings**

- The Notification record Training Feedback (`enabled` 1 as shipped) switches the email off when disabled.

**Evidence** [training_feedback.json L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/notification/training_feedback/training_feedback.json#L1-L26) `<module>`; [training_result.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L20-L20) `TrainingResult.validate`

**Tests cited** `TestTrainingResult.test_training_feedback_notification`

---
