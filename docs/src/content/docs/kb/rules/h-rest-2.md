---
title: "H-REST: rules 121 to 220"
description: "Rule catalogue for India payroll rules, APIs, setup and hooks, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [India payroll rules, APIs, setup and hooks](/kb/hr/h-rest/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-rest-121"></a>

### H-REST-121 · Search published vacancies

`report` · trigger `called-by:get_context` · applies to Job Opening · confidence high

Left join Job Applicant by its job title link to opening name. Require Open and published, intersect supplied field membership filters and optionally match a contains pattern against title or description. Group by opening name and count matching applicant title links without applicant status filters. Sort posting date descending except for `asc`, apply limit and offset (defaults 20 and zero), then replace posting date with relative text. Return identifier, status, title, description, application count, both publication flags, pay bounds, currency and pay interval, application and page routes, location, department, employment type, company and closing date.

**Conditions**

- Only published open records matching all filters qualify. No closing-date test is applied.

**Steps**

1. For a missing posting time show empty text. Otherwise parse string times, subtract the current system date and time from the posting time and use a long localized duration with direction. Replace language tag hyphens with underscores when a local language exists.

**Edge cases**

- Direct calls need a filter mapping, even if empty, because the routine iterates the argument without replacing a null default.
- Percent and underscore characters in the search text are not escaped and act as pattern wildcards.
- Openings with the same posting date have no tie-breaking order.

**Evidence** [index.py L25–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L25-L71) `get_job_openings`; [data.py L1862–1881](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1862-L1881) `pretty_date`

---

<a id="h-rest-122"></a>

### H-REST-122 · Count vacancy pages

`calculation` · trigger `called-by:get_context` · applies to Job Opening · confidence high

The jobs page counts the Job Opening records whose `status` is `Open` and whose `publish` flag is 1, and that satisfy every selected field filter (a record must match one of the chosen values of each filtered field). When the search text is non-empty, the record's `job_title` or `description` must also contain it. The number of pages is the count divided by the page length, rounded up to a whole number, so no matches gives zero pages. Job applicants are not joined into this count, and the closing date is not tested.

**Conditions**

- All supplied field filters apply together.
- The search condition is skipped when the search text is empty.

**Edge cases**

- A direct call that leaves `filters` at its null default fails, because the routine iterates over it.
- The search text is placed inside a `like` pattern without escaping, so `%` or `_` typed by the visitor act as wildcards.
- The page number and offset do not influence the count.

**Open questions**

- Whether the text match ignores letter case depends on the database collation, which the code does not set.

**Formula**

pages = ceiling(matching openings / page length); page length defaults to 20, which is also what the jobs page passes.

**Evidence** [index.py L74–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L74-L91) `get_no_of_pages`; [index.py L17–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L17-L20) `get_context`

---

<a id="h-rest-123"></a>

### H-REST-123 · Build vacancy choices

`report` · trigger `called-by:get_context` · applies to Job Opening · confidence high

The jobs page builds its filter choices from `company`, `department`, `employment_type` and `location` of all Job Opening records that are published (`publish` = 1) and `Open`, read without permission checks and without a record limit. Every non-empty `company` value is offered. A non-empty value of another field is offered only when no company is selected or the opening's company is one of the selected ones. Each field's values are de-duplicated and returned in ascending sorted order; a field with no values is left out altogether. The search text and the other selected filters do not narrow these choices.

**Conditions**

- Only the company selection restricts the choices of the other fields.

**Steps**

1. Read the four fields of every published open opening, oldest first by creation (the Job Opening default ordering).
2. Collect the non-empty values per field, applying the company restriction.
3. Sort each set of values and pass the mapping to the page, which shows one checkbox group per field, both in the desktop sidebar and in the mobile drawer, titled with the field name in title case with underscores as spaces.

**Edge cases**

- A direct call that leaves `filters` at its null default fails, because the routine reads the selected companies from it.
- The order of the checkbox groups follows the order in which each field first receives a value while the openings are read, so it can differ from the field list when early openings leave a field blank.
- If the selected companies have no published open opening, only the company group remains.
- Checkbox element ids are built from the value alone, not the field, so two fields sharing a value produce duplicate ids, which affects label clicks and restoring checks from the URL.

**Evidence** [index.py L94–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L94-L109) `get_all_filters`; [index.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L21-L21) `get_context`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [job_opening.json L335–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L335-L336) `<module>`; [query.py L1345–1383](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1383) `Engine._apply_default_order_by`; [index.html L24–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.html#L24-L50) `<module>`; [index.html L321–347](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.html#L321-L347) `<module>`; [index.js L83–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.js#L83-L90) `<module>`

---

<a id="h-rest-124"></a>

### H-REST-124 · Restore and apply job filters

`integration` · trigger `client` · applies to Job Opening · confidence high

Restore search text and escaped desktop and mobile checks for allowed single or multiple URL filter values. Desktop changes, mobile apply and search (including Enter) navigate to /jobs with the corresponding serialized form and existing sort, using desktop for search. Clearing sends no parameters. Scroll to top before navigation and wait for an open drawer’s closing transition. Opening the drawer locks page scrolling and shows the overlay.

**Conditions**

- The drawer path requires its bottom at zero for deferred navigation.

**Steps**

1. The close action attempts to move the drawer below the viewport, hide the overlay and restore automatic scrolling and height.

**Porting notes**

- The selector used to register the close action lacks its closing bracket. A selector parser that rejects it can prevent registration of later handlers. Replacing apostrophes before parsing the available choices also assumes compatible quoting.

**Evidence** [index.js L1–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.js#L1-L45) `<module>`; [index.js L75–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.js#L75-L138) `<module>`

---

<a id="h-rest-125"></a>

### H-REST-125 · Navigate job results

`integration` · trigger `client` · applies to Job Opening · confidence high

Sort toggles between appended ascending order and the desktop form alone. Card clicks follow the card identifier. Page clicks append the selected identifier to desktop filters. Previous and next adjust numeric page (fallback one) by one without explicitly retaining sort. For an explicit page disable next on equality to page count, otherwise disable previous above the count or at or below one.

**Conditions**

- The equality check takes precedence even on a single page.

**Evidence** [index.js L47–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.js#L47-L73) `<module>`; [index.js L96–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.js#L96-L104) `<module>`

---

<a id="h-rest-126"></a>

### H-REST-126 · Choose bank payment types

`defaulting` · trigger `client` · applies to Bank Transaction · confidence high

Return Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice and Expense Claim in that order for the bank transaction payment type request.

**Evidence** [bank_transaction.js L4–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/bank_transaction.js#L4-L14) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`

---

<a id="h-rest-127"></a>

### H-REST-127 · Filter company account links

`validation` · trigger `client` · applies to Company · confidence high

On refresh require company-owned non-group accounts for all three defaults. Expense payable adds no type restriction. Employee advances require an Asset root and Receivable type. Payroll payable requires a Liability root.

**Conditions**

- The company name must match and `is_group` must be zero.

**Evidence** [company.js L4–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/company.js#L4-L35) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`

---

<a id="h-rest-128"></a>

### H-REST-128 · Limit HRA selection

`validation` · trigger `client` · applies to Company · India-specific · confidence high

Restrict the Company HRA component lookup to salary components of type Earning. No other filter is supplied by this lookup.

**Conditions**

- The component type must be Earning.

**Evidence** [company.js L36–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/company.js#L36-L42) `<module>`

---

<a id="h-rest-129"></a>

### H-REST-129 · Create a delivery expense claim

`integration` · trigger `client` · applies to Delivery Trip · confidence high

On refresh offer claim creation for a submitted trip with an employee. Clicking opens a mapped Expense Claim with trip name mapped to `delivery_trip`. Otherwise omit this action.

**Conditions**

- Document status is 1 and employee is present.

**Refused when**

- The server refuses the mapping when the user may not read the trip or, without strict user permissions, may not create the claim.

**Edge cases**

- Fields of the trip with the same name as a claim field are also copied, except fields marked no-copy, table fields and empty values.
- The browser checks submission and the employee. The server mapping does not check either; it checks read permission on the trip and, unless `apply_strict_user_permissions` is enabled, create permission on the claim.

**Evidence** [delivery_trip.js L4–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/delivery_trip.js#L4-L19) `<module>`; [expense_claim.py L979–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L979-L989) `make_expense_claim_for_delivery_trip`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`; [mapper.py L68–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L68-L105) `get_mapped_doc`; [mapper.py L193–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L234) `map_fields`

---

<a id="h-rest-130"></a>

### H-REST-130 · Filter department links

`validation` · trigger `client` · applies to Department · confidence high

On refresh restrict payroll cost centers to non-group records in the department company. In leave, expense and shift request approval tables restrict approvers to System User.

**Conditions**

- The cost center must belong to the company. Approvers must have the specified user type.

**Evidence** [department.js L4–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/department.js#L4-L25) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`

---

<a id="h-rest-131"></a>

### H-REST-131 · Configure employee form links and panels

`defaulting` · trigger `client` · applies to Employee · confidence high

On refresh restrict payroll cost center to non-group cost centers belonging to the employee’s company. With a salary currency on the employee, restrict the `employee_advance_account` lookup to non-group company Asset accounts of Receivable type in that currency. Hide holiday list and show naming series only if HR Settings selects Naming Series. On refresh and tab changes hide sidebar and footer only on the saved employee profile, using active tab or first visible tab.

**Conditions**

- The advance query requires salary currency. Profile hiding requires a saved employee and the profile tab.

**Settings**

- HR Settings `emp_created_by` controls `naming_series` visibility.

**Evidence** [employee.js L219–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L219-L252) `<module>`; [employee.js L285–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L285-L295) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`

---

<a id="h-rest-132"></a>

### H-REST-132 · Infer retirement date

`calculation` · trigger `client` · applies to Employee · confidence high

On birth-date change ask the server to add integer retirement years to the parsed birth date and return year-month-day text. Write the retirement date only for a truthy response. Missing birth date or a caught value error leaves it unchanged.

**Conditions**

- A birth date and a returned date are required.

**Settings**

- HR Settings `retirement_age` falls back to 60 before integer conversion.

**Formula**

Retirement date = birth date plus configured age in calendar years.

**Evidence** [employee.js L271–280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L271-L280) `<module>`; [employee_master.py L245–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L245-L253) `get_retirement_date`

---

<a id="h-rest-133"></a>

### H-REST-133 · Gate assignment actions

`permission` · trigger `client` · applies to Employee · confidence high

For saved Active employees offer only assignments the user can create. Holiday List Assignment and Shift Assignment need no master check. Leave Policy, Salary Structure and Shift Schedule require select permission and a visible submitted master (one result suffices). Salary Structure also requires active Yes and this company. Cache the lookup promise per company, deleting it and using an empty map on failure.

**Conditions**

- Employee must be saved and Active. Each action requires create permission and any applicable master.

**Evidence** [employee.js L6–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L6-L73) `<module>`; [employee.js L254–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L254-L269) `<module>`; [employee_master.py L229–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L229-L241) `get_assignable_masters`

---

<a id="h-rest-134"></a>

### H-REST-134 · Open employee assignments

`integration` · trigger `client` · applies to Employee · confidence high

Open full Salary Structure, Shift and Shift Schedule assignments with employee and company. For holidays use quick entry with Employee applicability, employee identifier, name and company, hiding naming series. For leave policy prefill employee, allow submitted policies and active company periods. Apply queries and available field handlers and allow opening the full form.

**Conditions**

- The action passed [H-REST-133](/kb/rules/h-rest-2/#h-rest-133). Save requires valid dialog values and no insert in progress.

**Steps**

1. Guard quick-entry insertion with a working flag cleared on completion even on failure.
2. On creation hide quick entry and show a green assignment link with master type from field metadata.

**Evidence** [employee.js L6–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L6-L60) `<module>`; [employee.js L75–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L75-L124) `<module>`; [employee.js L205–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L205-L217) `<module>`

---

<a id="h-rest-135"></a>

### H-REST-135 · Default and warn on holiday start

`defaulting` · trigger `client` · applies to Holiday List Assignment · confidence high

On list change clear the remembered range. For a selected list read both dates, retaining the range only with a start, and fill an empty assignment start from it. Recheck on list or start change. Replace any old hint with a formatted boundary warning only when the date is strictly outside the range.

**Conditions**

- Missing range or date removes the hint. Equal boundaries pass.

**Edge cases**

- This hint does not block saving.

**Evidence** [employee.js L19–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L19-L22) `<module>`; [employee.js L126–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L126-L152) `<module>`; [employee.js L185–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L185-L203) `<module>`

---

<a id="h-rest-136"></a>

### H-REST-136 · Default policy dates

`defaulting` · trigger `client` · applies to Leave Policy Assignment · confidence high

On assignment basis or period change clear both effective dates for a blank basis. Joining Date sets start to employee joining and end to that date plus 12 months. For any other basis copy the selected Leave Period endpoints when returned. Otherwise retain existing dates.

**Conditions**

- Period lookup requires a nonblank non-joining basis and a selected period.

**Evidence** [employee.js L34–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L34-L37) `<module>`; [employee.js L154–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L154-L183) `<module>`

---

<a id="h-rest-137"></a>

### H-REST-137 · Exclude payroll links from bulk cancellation

`state` · trigger `client` · applies to Journal Entry · confidence high

On setup add Salary Withholding to the types skipped by cancel-all. Also skip Salary Slip only for Bank Entry vouchers.

**Conditions**

- The extra exclusion requires Bank Entry.

**Evidence** [journal_entry.js L4–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/journal_entry.js#L4-L11) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`

---

<a id="h-rest-138"></a>

### H-REST-138 · Select HR journal references

`validation` · trigger `client` · applies to Journal Entry · confidence high

Restrict Expense Claim references to submitted claims with positive sanctioned total and status other than Paid. Employee Advance requires submission only. Payroll Entry searches permitted submitted names containing the search text in name order with requested limit and offset. Exclude names linked as Payroll Entry on any Journal Entry Account without a parent status test.

**Conditions**

- These three reference types return before common party filtering.

**Evidence** [journal_entry.js L13–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/journal_entry.js#L13-L40) `<module>`; [payroll_entry.py L1862–1886](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1862-L1886) `get_payroll_entries_for_jv`

---

<a id="h-rest-139"></a>

### H-REST-139 · Select a journal against another journal

`validation` · trigger `client` · applies to Journal Entry · confidence high

Require the row account and pass it with party. An unknown search column returns no matches. Search permitted submitted journals by contains pattern on that column with a matching account row lacking reference type and matching party or an unset party if omitted. Group by name descending and return name, posting date and remark with requested offset and page size.

**Conditions**

- The reference type is Journal Entry.

**Refused when**

- Prompt for account if missing.
- Reject a truthy account or party that is not text as an invalid filter.

**Evidence** [journal_entry.js L43–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/journal_entry.js#L43-L52) `<module>`; [model.js L833–841](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L833-L841) `<module>`; [journal_entry.py L1612–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1612-L1648) `get_against_jv`

---

<a id="h-rest-140"></a>

### H-REST-140 · Filter remaining journal references

`validation` · trigger `client` · applies to Journal Entry · confidence high

Require submission for other references. Sales and Purchase Invoices require nonzero outstanding and the row account as `debit_to` or `credit_to` respectively. When a cost center exists accept blank or matching invoice centers. Sales and Purchase Orders require billing below 100 percent and both party fields. With both fields present restrict any Sales-prefixed type to that customer and Purchase-prefixed type to that supplier.

**Conditions**

- Invoice filters require an invoice reference. Order filters require an order. The party match needs both party type and party.

**Refused when**

- For either invoice prompt for a missing account.
- For either order prompt for a missing party type.
- For either order prompt for a missing party.

**Evidence** [journal_entry.js L54–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/journal_entry.js#L54-L98) `<module>`; [model.js L833–841](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L833-L841) `<module>`

---

<a id="h-rest-141"></a>

### H-REST-141 · Choose payment reference types

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Always allow Journal Entry. For Customer add Sales Order, Sales Invoice and Dunning. For Supplier add Purchase Order and Purchase Invoice. For Employee add Expense Claim, Employee Advance and Leave Encashment. Include Expense Claim in both the sales and purchase order classification and the sales and purchase invoice classification.

**Conditions**

- Other party types receive only Journal Entry.

**Evidence** [payment_entry.js L4–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L4-L28) `<module>`; [payment_entry.js L64–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L64-L71) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`

---

<a id="h-rest-142"></a>

### H-REST-142 · Filter payment references

`validation` · trigger `client` · applies to Payment Entry · confidence high

Require submitted records in the payment company. For sales and purchase invoices and orders, Expense Claim, Leave Encashment and Dunning match the lowercased party type field to party. Require `is_paid` zero for claims, Unpaid for leave encashments and Unpaid or Partially Paid for advances.

**Conditions**

- The advance and journal filters omit the party equality test.

**Evidence** [payment_entry.js L29–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L29-L61) `<module>`

---

<a id="h-rest-143"></a>

### H-REST-143 · Allocate a selected payment reference

`calculation` · trigger `client` · applies to Payment Entry · confidence high

When a reference name changes with type and name present, request details using party and party type and the paid-from account currency for Receive or paid-to currency otherwise. The server checks reference read access, using employee details for claims, advances, gratuities and leave encashments and standard details otherwise. For a truthy reply set every returned child field before allocating and refreshing. A missing reply leaves the row untouched.

**Conditions**

- Reference type and name, read permission and a truthy response are required.

**Steps**

1. For standard references use [H-REST-203](/kb/rules/h-rest-2/#h-rest-203) and [H-REST-204](/kb/rules/h-rest-2/#h-rest-204).

**Refused when**

- Reject the detail request if the reference cannot be read.

**Formula**

Set `allocated_amount` to `outstanding_amount` if `unallocated_amount` is greater, otherwise to `unallocated_amount`, without clamping or rounding.

**Evidence** [payment_entry.js L73–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L73-L108) `<module>`; [employee_payment_entry.py L249–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L249-L262) `get_payment_reference_details`

---

<a id="h-rest-144"></a>

### H-REST-144 · Compute employee reference amounts

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Return due date and floating total, outstanding and rate. Claim total adds sanctioned and taxes. Advance uses advance amount and its rate, multiplying total and outstanding by rate when party currency differs from advance currency. Set advance rate to one when both equal company currency. Gratuity uses amount and leave uses encashment amount. Use document company currency or its company default.

**Conditions**

- A readable employee reference is selected. A falsey total or rate triggers fallback.

**Steps**

1. If total is falsey use base grand total and rate one for company currency or grand total otherwise.
2. For a falsey rate prefer conversion rate then the party-to-company rate on reference posting date. Use that resolved rate on advance outstanding. No additional precision is requested.
3. A missing rate is looked up through `get_exchange_rate`: equal currencies give 1; otherwise the stored rate for the date is used (limited to `stale_days` back unless `allow_stale` is set), then the inverse of the opposite pair; if `Currency Exchange Settings` is `disabled` the result is 0; otherwise a pegged rate or an external provider is used, and a failed fetch shows a message and yields 0.

**Settings**

- Accounts Settings `allow_stale`, `stale_days` and `allow_pegged_currencies_exchange_rates` and Currency Exchange Settings `disabled` control a missing-rate lookup.

**Refused when**

- Employee detail lookup denies a reference lacking read access.
- A user who is not a system user is refused when the rate has to be fetched from the external provider.

**Edge cases**

- Claim, gratuity and leave encashment totals and outstanding amounts are returned in the document amounts even when the party account currency differs; only advance amounts are multiplied by the rate.

**Formula**

Outstanding = original total less paid for advances, gratuities and leave, applying advance conversion afterward. Claim outstanding = sanctioned + taxes − reimbursed − advances, rounded at grand total precision under [H-REST-025](/kb/rules/h-rest-1/#h-rest-025).

**Evidence** [payment_entry.js L73–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L73-L103) `<module>`; [employee_payment_entry.py L266–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L266-L303) `get_reference_details_for_employee`; [employee_payment_entry.py L306–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L306-L337) `get_total_amount_and_exchange_rate`; [expense_claim.py L667–690](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L667-L690) `get_outstanding_amount_for_claim`; [utils.py L109–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L109-L156) `get_exchange_rate`; [utils.py L195–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L195-L210) `get_exchange_rate`

---

<a id="h-rest-145"></a>

### H-REST-145 · Start a slip from a timesheet

`integration` · trigger `client` · applies to Timesheet · confidence high

Offer creation on a submitted timesheet only with Salary Slip create rights, employee and no linked slip. Create a fresh timesheet-based slip with employee and name, dates, modification time as posting date, total hours and a timesheet row carrying name and hours. Select the latest submitted assignment by start for that employee joined to a submitted active structure starting via assignment by slip start, end or joining date. Use no frequency restriction. Populate employee and working-day details and return the slip.

**Conditions**

- The action requires all four display checks and the mapper requires timesheet read access.

**Refused when**

- Deny mapping without Timesheet read permission.
- If no structure qualifies clear the link and refuse for missing active structure.
- Reject missing configuration or a structure without timesheet pay.
- Reject a structure without a timesheet salary component.

**Edge cases**

- The server method checks only read permission on the Timesheet. The submitted state, the absence of a linked slip and the right to create a Salary Slip are checked only by the browser before it shows the button.
- Posting date is the last modification time of the timesheet, not the current date.

**Evidence** [timesheet.js L4–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/timesheet.js#L4-L21) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`; [salary_slip.py L2709–2740](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2709-L2740) `make_salary_slip_from_timesheet`; [salary_slip.py L2743–2752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2743-L2752) `set_missing_values`; [salary_slip.py L411–450](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L411-L450) `SalarySlip.check_sal_struct`

---

<a id="h-rest-146"></a>

### H-REST-146 · Initialize the overview lazily

`state` · trigger `client` · applies to Employee · confidence high

Skip forms lacking the overview field. On new employees clear any existing overview, invalidate outstanding loads, destroy the trend and refresh sections if cleared. On saved refresh mark stale and on refresh or tab change load chart assets only for an active stale overview, rechecking both conditions afterward. Rebuild only for a different employee, resetting recent type to All and restoring a valid browser period or Current Fiscal Year.

**Conditions**

- Ignore unchanged period selections. Save changed periods locally and reload the summary. Ignore storage failures.

**Evidence** [employee_overview.js L12–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L12-L115) `<module>`; [employee_overview.js L117–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L117-L159) `<module>`; [hooks.py L54–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L54-L54) `<module>`

---

<a id="h-rest-147"></a>

### H-REST-147 · Check visible activity

`permission` · trigger `client` · applies to Employee · confidence high

Require Employee read and test for at least one permitted noncancelled salary slip, leave application, expense claim, advance, attendance or leave allocation for that employee, checking type read and limit one per type. Ignore obsolete employee or activity tokens. With activity load summary and refresh a ready list. Without activity hide the body and offer only creatable leave applications and expense claims prefilled with employee. On activity failure allow retry.

**Conditions**

- Only the latest matching activity response can enable loading.

**Refused when**

- Deny the activity or overview lookup when the employee cannot be read.

**Evidence** [employee_overview.js L162–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L162-L253) `<module>`; [employee_overview.py L58–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L58-L61) `check_access`; [employee_overview.py L379–385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L379-L385) `has_activity`; [employee_overview.py L15–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L15-L18) `<module>`

---

<a id="h-rest-148"></a>

### H-REST-148 · Resolve dashboard dates

`defaulting` · trigger `client` · applies to Employee · confidence high

Load the employee and selected period only when ready, discarding obsolete sequence numbers. Use company currency. Last 12 Months starts on the first of this month shifted back 11 months and This Quarter on the first of the calendar quarter, both through today. For fiscal choices use current company fiscal start through the earlier of today and year end, except Last Fiscal Year uses the entire year covering the day before current start when available.

**Conditions**

- Unknown periods use Current Fiscal Year. With no current year use today minus 12 months through today.

**Edge cases**

- Each failing server section is logged, set null and marked erroneous. A failed overall request renders error states.
- The current fiscal year is searched among enabled fiscal years that are either restricted to this company or restricted to no company; a year restricted to the company is taken before an unrestricted one, then the later start date first, and the first year containing the date is used.

**Evidence** [employee_overview.js L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L29-L30) `<module>`; [employee_overview.js L192–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L192-L218) `<module>`; [employee_overview.js L277–285](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L277-L285) `<module>`; [employee_overview.py L22–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L22-L55) `get_employee_overview`; [customer_overview.py L132–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L132-L151) `resolve_period`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [utils.py L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L121-L131) `get_fiscal_years`

---

<a id="h-rest-149"></a>

### H-REST-149 · Round browser dashboard values

`calculation` · trigger `client` · applies to Employee · confidence high

Read null and empty values as zero. For strings starting with a nonnumeric space-delimited token take the last token, strip format grouping, normalize decimal punctuation and parse a floating prefix or zero. For precision rounding scale magnitude by ten to the precision, round to nearest integer, divide back and restore sign. Legacy first fixes eight decimals and takes exact halves to even at zero precision, upward in magnitude otherwise.

**Conditions**

- Use a supplied precision when present. Currency display without precision takes system currency precision or format precision.

**Steps**

1. Modern banker rounding takes even ties within strictly less than epsilon of half when epsilon is below half, otherwise on exact halves only.
2. Commercial rounding adds epsilon if below a quarter before rounding halves up in magnitude. Both methods return zero for zero.

**Settings**

- Boot `rounding_method` defaults to legacy banker rounding. `currency_precision` supplies the preferred currency display precision.

**Refused when**

- Reject an unknown method with a rounding configuration error.

**Formula**

For nonzero scaled magnitude, epsilon = 2 raised to (binary logarithm of magnitude − 52).

**Evidence** [employee_overview.js L263–268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L263-L268) `<module>`; [employee_overview.js L343–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L343-L355) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L90–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L90-L109) `<module>`; [number_format.js L145–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L145-L163) `<module>`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `<module>`

---

<a id="h-rest-150"></a>

### H-REST-150 · Abbreviate Indian dashboard money

`calculation` · trigger `client` · applies to Employee · India-specific · confidence high

When the currency format contains the Indian grouping marker `,##,`, select the Indian abbreviation scale, otherwise use the default. Prefix the currency symbol and prepend minus for negative values. Keep magnitudes with fewer than four digits unchanged. Otherwise round magnitude to an integer for threshold checks, showing it directly if now shorter than four digits.

**Conditions**

- Compact formatting uses absolute magnitude and falls back to zero for blank output.

**Steps**

1. Test Indian divisors in order of crore, lakh and thousand with symbols Cr, L and K. The default order is trillion, billion, million and thousand with symbols T, B, M and K.

**Edge cases**

- The four-digit test counts every digit of the unrounded value, including decimal places, so a small value with decimals can pass it and is then shown as its rounded integer.
- When the boot default `hide_currency_symbol` is 1 or Yes, the symbol lookup returns nothing and the compact text is built with the literal word null in front of the number.

**Formula**

Divide original magnitude by the first qualifying scale divisor, fixing to one decimal if more are present, and append the scale symbol. Without a qualifying divisor use the same decimal limit on the original magnitude.

**Evidence** [employee_overview.js L263–275](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L263-L275) `<module>`; [utils.js L1711–1756](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/utils.js#L1711-L1756) `<module>`; [utils.js L1344–1352](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/utils.js#L1344-L1352) `<module>`; [number_systems.js L1–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_systems.js#L1-L33) `<module>`; [number_format.js L165–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L165-L175) `<module>`

---

<a id="h-rest-151"></a>

### H-REST-151 · Compare monthly pay

`calculation` · trigger `client` · applies to Employee · confidence high

For permitted submitted slips of the employee and company starting inside the inclusive period sum base gross and net, defaulting missing sums to zero, and count slips. Repeat 12 months earlier for changes. Combine start-date groups by month and fill missing months with zeros. Show whole currency gross, slip count, gross change if available and whole net, with compact gross minus net only for nonzero gross. Link to submitted employee slips by start range and Salary Register by company, employee, submitted status and range.

**Conditions**

- Hide absent pay when slip read is unavailable. Show an empty trend if every gross and net point is zero. Only nonzero net months including negative ones enter the average.

**Formula**

Change = 100 × (current − prior) / absolute prior rounded to one place under [H-REST-025](/kb/rules/h-rest-1/#h-rest-025) or null for zero prior. Average = sum of nonzero net points / their count when nonempty, displayed at zero decimals under [H-REST-149](/kb/rules/h-rest-2/#h-rest-149).

**Evidence** [employee_overview.js L286–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L286-L341) `<module>`; [employee_overview.js L388–439](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L388-L439) `<module>`; [employee_overview.js L765–772](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L765-L772) `<module>`; [employee_overview.js L783–793](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L783-L793) `<module>`; [employee_overview.py L64–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L64-L65) `payroll_access`; [employee_overview.py L68–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L68-L79) `slip_totals`; [employee_overview.py L82–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L82-L89) `slip_filters`; [employee_overview.py L92–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L92-L136) `pay`; [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="h-rest-152"></a>

### H-REST-152 · Measure marked attendance

`calculation` · trigger `client` · applies to Employee · confidence high

Group permitted submitted employee records from period start through the earlier of today and period end by status and half-day status. Count Present, Work From Home, Half Day, On Leave and Absent. Chart positive counts around their sum or show no marks for zero. Show rate at one decimal with nonzero absent and leave counts or worked days if neither. Link to submitted employee attendance by period date range.

**Conditions**

- Attendance read is required. With zero working days the rate is null.

**Formula**

Worked = present + home + 0.5 × (half days − half days marked absent). Rate = 100 × worked / (present + home + half days + absent), rounded to one decimal by [H-REST-025](/kb/rules/h-rest-1/#h-rest-025) then displayed under [H-REST-149](/kb/rules/h-rest-2/#h-rest-149).

**Evidence** [employee_overview.js L343–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L343-L364) `<module>`; [employee_overview.js L441–496](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L441-L496) `<module>`; [employee_overview.js L774–781](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L774-L781) `<module>`; [employee_overview.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L15-L15) `<module>`; [employee_overview.py L42–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L42-L46) `get_employee_overview`; [employee_overview.py L139–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L139-L169) `attendance`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="h-rest-153"></a>

### H-REST-153 · Show current leave distribution

`calculation` · trigger `client` · applies to Employee · confidence high

With Leave Allocation read, use today’s leave details under [H-REST-052](/kb/rules/h-rest-1/#h-rest-052) through [H-REST-054](/kb/rules/h-rest-1/#h-rest-054), sorting types by descending remaining days. Stack remaining and taken by type and total taken separately. Show total pending if nonzero or type count otherwise. An empty type set shows no balance. Open Employee Leave Balance with company and employee only.

**Conditions**

- Use current allocations irrespective of selected period. Pending applications must be Open and have either endpoint within the allocation.

**Settings**

- System Settings `float_precision` sets the rounding of each leave figure, default 2.

**Formula**

Taken negates signed usage. Pending sums full requested days of matching employee and type or zero. Round per type to the system `float_precision` (2 when unset or zero) before summing remaining, taken and pending separately.

**Evidence** [employee_overview.js L366–381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L366-L381) `<module>`; [employee_overview.js L503–543](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L503-L543) `<module>`; [employee_overview.js L795–801](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L795-L801) `<module>`; [employee_overview.py L172–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L172-L194) `leave_balances`; [leave_application.py L1017–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1017-L1043) `get_leave_details`; [leave_application.py L1186–1199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1186-L1199) `get_leaves_pending_approval_for_period`

---

<a id="h-rest-154"></a>

### H-REST-154 · Count pending leave and claims

`calculation` · trigger `client` · applies to Employee · confidence high

Show available readable tiles outside period filtering. Count employee Open draft leave applications, sum requested days and count starts on or before today. Count company employee draft claims with Draft approval separately from submitted Approved claims that are Unpaid or Partially Paid. Use zero for missing sums. Link by employee and corresponding draft or submitted filters, omitting company and omitting the approval constraint on the submitted link.

**Conditions**

- Each tile requires type read access and data after loading. Empty counts use empty captions.

**Formula**

Awaiting = sum of claimed × exchange rate. Unpaid = sum of (grand total − reimbursed) × exchange rate. Round each sum to two decimals under [H-REST-025](/kb/rules/h-rest-1/#h-rest-025) then display whole currency under [H-REST-149](/kb/rules/h-rest-2/#h-rest-149).

**Evidence** [employee_overview.js L545–613](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L545-L613) `<module>`; [employee_overview.py L197–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L197-L205) `pipeline`; [employee_overview.py L217–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L217-L228) `open_leave_requests`; [employee_overview.py L231–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L231-L258) `claim_tiles`; [employee_overview.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L16-L16) `<module>`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="h-rest-155"></a>

### H-REST-155 · Total outstanding advances

`calculation` · trigger `client` · applies to Employee · confidence high

For readable submitted employee advances in the company use rate one in company currency. Otherwise use base paid divided by paid if both are nonzero or the posting-date exchange rate into company currency. Count unique identifiers contributing to either sum. Show whole settlement value and nonzero amount still payable in compact form. Link to submitted employee advances without a company or status restriction.

**Conditions**

- Include only positive unsettled values for settlement. Include every Unpaid or Partially Paid row for payment.

**Edge cases**

- When the rate has to be looked up and none is found, the lookup returns 0: that advance then adds nothing to either total but is still counted.

**Formula**

Settlement sums (paid − claimed − returned) × rate. Payment sums (advance − paid) × rate. Round both totals to two decimals using [H-REST-025](/kb/rules/h-rest-1/#h-rest-025).

**Evidence** [employee_overview.js L613–628](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L613-L628) `<module>`; [employee_overview.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L17-L17) `<module>`; [employee_overview.py L197–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L197-L205) `pipeline`; [employee_overview.py L208–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L208-L214) `advance_rate`; [employee_overview.py L261–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L261-L288) `advance_tile`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [utils.py L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L203-L210) `get_exchange_rate`

---

<a id="h-rest-156"></a>

### H-REST-156 · List recent employee transactions

`report` · trigger `client` · applies to Employee · confidence high

When ready request 10 rows without period or company filters, all four types by default or the selected type. For each readable type take up to 10 employee rows by descending date then creation, merge by descending date then name and truncate to 10. Use submitted salary slips and advances, noncancelled applications and claims. Link each name and show type, date, status, amount or days and positive outstanding only.

**Conditions**

- Type changes refresh only the list. Leave uses start and total days, slips use start and base net pay, claims and advances use posting date.

**Steps**

1. For claims show claimed amount and, only on submission, grand total less reimbursed. Multiply both by rate or one when falsey.
2. Show advance amount and paid less claimed and returned in advance currency. Other monetary rows use company currency. Hide null and nonpositive outstanding.

**Edge cases**

- Called directly, the transaction method takes a `limit` that defaults to 20 (also when zero or not numeric) and is capped at 100; the browser passes 10.

**Evidence** [employee_overview.js L29–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L29-L51) `<module>`; [employee_overview.js L651–734](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L651-L734) `<module>`; [employee_overview.py L292–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L292-L304) `get_employee_transactions`; [employee_overview.py L307–351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L307-L351) `transaction_rows`; [employee_overview.py L354–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L354-L357) `row_currency`; [employee_overview.py L360–367](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L360-L367) `row_amount`; [employee_overview.py L370–375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L370-L375) `row_outstanding`

---

<a id="h-rest-157"></a>

### H-REST-157 · Show appraisal history

`report` · trigger `client` · applies to Appraisal · confidence high

Clear prior feedback and fetch permitted submitted reviews for this employee and appraisal by descending addition time, including reviewer identity, designation, text, timestamp and score. Render with the stored appraisal average and rating percentages. Enable creation only if a session-linked Employee exists without status filtering and Employee Performance Feedback creation is permitted.

**Conditions**

- Appraisal read is required. The creation control requires both checks.

**Steps**

1. For each integer from one through five count all submitted reviews of this employee and appraisal scoring from that integer through it plus 0.99 inclusive.
2. Divide by all submitted reviews for the pair and multiply by 100. Round to zero places under [H-REST-025](/kb/rules/h-rest-1/#h-rest-025) or use zero for no reviews.

**Refused when**

- Reject history access if the appraisal cannot be read.

**Evidence** [performance_feedback.js L9–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/performance/performance_feedback.js#L9-L63) `<module>`; [performance_feedback.js L175–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/performance/performance_feedback.js#L175-L181) `<module>`; [appraisal.py L272–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L272-L322) `get_feedback_history`

---

<a id="h-rest-158"></a>

### H-REST-158 · Submit feedback from a template

`state` · trigger `client` · applies to Appraisal · confidence high

Load template rating criteria in order with percentage weights. Require rich feedback with mentions enabled and a criterion link per row, allow weight and rating and disallow adding rows. Freeze during the document call. Submit a new Employee Performance Feedback with appraisal, employee, current timestamp, text, session-linked reviewer and copied criterion, rating and weight rows. On success refresh fields then feedback and announce the returned name. Hide the dialog on callback.

**Conditions**

- The user invokes the feedback action. Refresh requires no response exception.

**Refused when**

- Missing mandatory feedback or criteria prevent valid dialog values.

**Evidence** [performance_feedback.js L65–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/performance/performance_feedback.js#L65-L173) `<module>`; [appraisal.py L213–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L213-L237) `Appraisal.add_feedback`

---

<a id="h-rest-159"></a>

### H-REST-159 · Initialize payroll report filters

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

Require company, month and year. Default to user company and current calendar month numbered 1 through 12. Allow optional department and branch. On load request distinct slip end years descending without company or status filters, falling back to current year for no rows. Set the newline-separated options and first year default, refresh and select it.

**Edge cases**

- The year options are the end-date years of all slips, drafts and cancelled ones included, while the reports that use these filters match the chosen month and year against the slip start date. A slip that starts in one year and ends in the next is therefore selected under its start year.
- The year-list method itself makes no permission check.

**Evidence** [salary_slip_deductions_report_filters.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L1-L65) `<module>`; [utils.py L348–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L348-L360) `get_years`; [utils.py L337–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L337-L340) `get_conditions`

---

<a id="h-rest-160"></a>

### H-REST-160 · Collect HR setup preferences

`defaulting` · trigger `client` · applies to Setup Wizard · confidence high

Before wizard load on HR-only sites with incomplete HRMS setup, restrict intro apps to HRMS and replace the persona slide in place or add it if absent. Require audience (own business, employer or client), company size, industry and existing system, each initially blank. Industries cover manufacturing, retail, wholesale or distribution, e-commerce, services or consulting, construction or real estate, technology or software, healthcare, education, agriculture, food and beverage, nonprofit and other. Systems include Keka, GreytHR, Zoho People, Darwinbox, BambooHR, Workday, SAP SuccessFactors, spreadsheets, none and other. Offer four optional module checks.

**Conditions**

- Skip if completed apps includes hrms or `hr_only_setup` is falsey.

**Evidence** [setup_wizard.js L1–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/setup_wizard.js#L1-L110) `<module>`; [hooks.py L107–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L107-L107) `<module>`

---

<a id="h-rest-161"></a>

### H-REST-161 · Reset modules on size changes

`defaulting` · trigger `client` · applies to Setup Wizard · confidence high

Bind on load and overwrite all four checks on company size change. Enable leave and attendance and payroll for every selection. For 1–10 or unknown size clear both remaining checks. For 11–50 add recruitment only. For 51–200, 201 through one thousand and the one-thousand-plus band also enable performance alongside recruitment.

**Conditions**

- A size change must fire. Binding alone does not apply defaults.

**Evidence** [setup_wizard.js L112–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/setup_wizard.js#L112-L148) `<module>`

---

<a id="h-rest-162"></a>

### H-REST-162 · Assemble employee quick entry

`defaulting` · trigger `client` · applies to Employee · confidence high

Use first name, gender, designation and joining date in one column and last name, birth date, department and company in the other. Append other required visible editable value fields with falsey document values to the first column in metadata order. Drop absent fields and omit duplicates from optional sections, removing empty sections. Default blank joining date to today.

**Conditions**

- Additional essentials must be required, visible, editable, value-bearing, unfilled and absent from the base set.

**Evidence** [employee_quick_entry.js L3–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/employee_quick_entry.js#L3-L32) `<module>`; [employee_quick_entry.js L50–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/employee_quick_entry.js#L50-L121) `<module>`

---

<a id="h-rest-163"></a>

### H-REST-163 · Merge optional employee sections

`state` · trigger `client` · applies to Employee · confidence high

Offer personal email, portal login and phone, manager, employment type and branch, cost to company, salary mode and currency and bank details, leave and expense approvers, and emergency contact, relation and number. Create sections lazily, removing dependency and description from the optional automatic login check. Reset removed section controls to their defaults or empty text for null defaults. Merge values only from constructed sections still selected after validating base values.

**Conditions**

- Return base failure unchanged. Any selected section failing validation returns null.

**Refused when**

- Invalid base or included section values prevent collection of a valid employee payload.

**Evidence** [employee_quick_entry.js L8–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/employee_quick_entry.js#L8-L40) `<module>`; [employee_quick_entry.js L112–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/employee_quick_entry.js#L112-L158) `<module>`

---

<a id="h-rest-164"></a>

### H-REST-164 · Confirm reminder frequency changes

`state` · trigger `client` · applies to HR Settings · confidence high

Hide the dialog and invoke the server confirmation which sets the module-level frequency-change flag true. Save the current form in the callback.

**Conditions**

- The user proceeds with the change.

**Porting notes**

- The flag resides in process memory and the save is a separate request.

**Evidence** [index.js L4–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L4-L13) `<module>`; [hr_settings.py L105–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L105-L108) `set_proceed_with_frequency_change`

---

<a id="h-rest-165"></a>

### H-REST-165 · Clear timesheet payroll frequency

`defaulting` · trigger `client` · applies to Salary Structure, Salary Slip · confidence high

Clear payroll frequency to an empty string when the timesheet salary flag converts to a nonzero integer. Leave frequency untouched otherwise.

**Conditions**

- The `salary_slip_based_on_timesheet` value must convert to a truthy integer.

**Evidence** [index.js L15–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L15-L19) `<module>`

---

<a id="h-rest-166"></a>

### H-REST-166 · Resolve browser employee

`integration` · trigger `client` · applies to Employee · confidence high

Read one Employee name by session `user_id` without an active-status restriction. Missing response data yields an undefined result.

**Evidence** [index.js L21–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L21-L27) `<module>`

---

<a id="h-rest-167"></a>

### H-REST-167 · Validate bulk form inputs

`validation` · trigger `client` · applies to HRMS · confidence high

Gather labels of required controls with falsey document values except `__newname`. Report missing fields before checking selected rows. The item description defaults to employees.

**Conditions**

- Proceed only with all mandatory values and at least one selected row.

**Refused when**

- Reject missing required values with a list of labels.
- Reject empty selection and prompt for one or more rows.

**Evidence** [index.js L29–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L29-L50) `<module>`

---

<a id="h-rest-168"></a>

### H-REST-168 · Rebuild employee filters and selection

`state` · trigger `client` · applies to HRMS · confidence high

Clear the filter container and load Employee metadata before building a filter group. On changes retain field, operator and value only for truthy values and trigger employee retrieval. Keep both filter sections expanded. Reusing a table clears checked rows, replaces the empty message and refreshes rows and columns. New tables enable checkboxes and inline filters, supplied editor and events and disable column reordering.

**Conditions**

- Only existing tables use the reset path.

**Edge cases**

- Numeric zero and false filters are discarded.

**Evidence** [index.js L51–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L51-L113) `<module>`

---

<a id="h-rest-169"></a>

### H-REST-169 · Report bulk results

`automation` · trigger `client` · applies to HRMS · confidence high

Replace prior listeners for the event. Use processing language when the processing flag is set, otherwise creation and submission. Failures list employees and link to the type-filtered Error Log. Successes list employee and document pairs. Show green success without failures, red for failures alone and orange for mixed results. Refresh the form on a truthy success payload.

**Conditions**

- Failure and success counts determine feedback. Refresh tests payload truthiness, so even an empty array is truthy.

**Evidence** [index.js L115–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L115-L180) `<module>`

---

<a id="h-rest-170"></a>

### H-REST-170 · Capture browser location

`integration` · trigger `client` · applies to HRMS · confidence high

Freeze the page and request current coordinates with a 10000 millisecond timeout. Set latitude then longitude then call `set_geolocation`, awaiting each. Always unfreeze. Hide the geolocation field only for unsupported browsers.

**Conditions**

- Coordinate writes require a successful browser response.

**Refused when**

- If unsupported, explain the browser limitation.
- For error code 1 ask the user to grant location access and retry.
- For other errors show code and escaped message, or generic location failure if no error object exists.

**Evidence** [index.js L182–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L182-L242) `<module>`

---

<a id="h-rest-171"></a>

### H-REST-171 · Open shift tools

`defaulting` · trigger `client` · applies to Shift Assignment Tool · confidence high

Both list and form actions offer roster navigation to /hr/roster and create a new Shift Assignment Tool. From lists use the supplied action or Assign Shift by default. From forms copy supplied fields. Finally force the default company and Active status before opening the tool.

**Evidence** [index.js L261–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L261-L302) `<module>`

---

<a id="h-rest-172"></a>

### H-REST-172 · Navigate to leave reports

`integration` · trigger `client` · applies to leave transactions · confidence high

For saved submitted documents offer Leave Ledger filtered by start, end, company, source type and name. For saved documents with employee offer Employee Leave Balance with both dates, company and employee regardless of submission. Omit both for local records.

**Conditions**

- Ledger requires submission. Balance requires employee. Both require saved records.

**Evidence** [leave_utils.js L1–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L1-L30) `<module>`

---

<a id="h-rest-173"></a>

### H-REST-173 · Suggest payroll expressions

`defaulting` · trigger `client` · applies to Salary Component, Salary Structure · confidence high

Collect value-bearing metadata field names from Employee, Salary Structure, Salary Structure Assignment and Salary Slip with score 8. Append the abbreviations of the Salary Components returned by a list request with no explicit limit (20 rows by default) at 9 and base and variable at 10. Install suggestions for both condition and formula. With a child row target its table and row and refresh that table, otherwise update parent fields.

**Conditions**

- Child targeting requires a truthy row.

**Edge cases**

- Components beyond the first 20 returned by the list request are not suggested.

**Evidence** [index.js L244–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L244-L259) `<module>`; [payroll_utils.js L1–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/payroll_utils.js#L1-L57) `<module>`; [db.js L13–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/db.js#L13-L15) `<module>`

---

<a id="h-rest-174"></a>

### H-REST-174 · Compose and preview document prints

`integration` · trigger `client` · applies to HRMS · confidence high

Open a non-focusing composer with the form and document and print attachment enabled, letting caller options override defaults. For previews increment a per-field sequence, clearing the container for absent format. Request HTML and styles with current document and letterhead, suppressing letterhead when missing. Ignore stale or empty replies. Show complete HTML directly or wrap fragments with print stylesheet and returned style with closing delimiters escaped, inside a same-origin sandbox frame under the field label.

**Conditions**

- Only the latest nonempty reply for the field renders.

**Evidence** [print_utils.js L1–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/print_utils.js#L1-L47) `<module>`

---

<a id="h-rest-175"></a>

### H-REST-175 · Open cloud settings

`integration` · trigger `client` · applies to HRMS · confidence high

Open cloud settings with boot cloud context by default. Merge optional caller parameters last so they can override that context.

**Evidence** [cloud_settings.bundle.js L1–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/cloud_settings.bundle.js#L1-L6) `<module>`

---

<a id="h-rest-176"></a>

### H-REST-176 · Classify HR desk navigation

`integration` · trigger `client` · applies to HRMS · confidence high

Only when telemetry is enabled at app readiness, wait for Ajax completion, record landing, classify the initial route and subscribe to route changes. Record `viewed_workspace` by last segment for HR, HR Setup, Leaves, Shift &amp; Attendance, Expenses, Performance, Recruitment, Tenure and Payroll. For tracked types emit `viewed_list` with type and view (default List), or `started_creating` for string form names beginning new- and `viewed_form` otherwise with type only. Recheck telemetry on each capture and swallow capture exceptions.

**Conditions**

- Tracked types are Employee, Employee Checkin, Attendance, Attendance Request, Leave Application, Leave Allocation, Leave Type, Leave Policy, Shift Type, Shift Assignment, Shift Request, Expense Claim, Salary Structure, Salary Structure Assignment, Salary Slip, Payroll Entry, Payroll Period, Job Opening, Job Applicant, Job Offer, Interview, Appraisal, Appraisal Cycle, Appraisal Template, Employee Onboarding and Employee Separation.

**Edge cases**

- Landing uses `landed_on_desk` with route head or empty text, a classification boolean and any classified properties. Skip after the session marker is stored. Storage failure allows capture.

**Evidence** [telemetry.js L4–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L4-L45) `<module>`; [telemetry.js L77–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L77-L115) `<module>`; [telemetry.js L171–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L171-L211) `<module>`

---

<a id="h-rest-177"></a>

### H-REST-177 · Scope HR report telemetry

`integration` · trigger `client` · applies to HRMS · confidence high

For report and query-report routes emit `viewed_report` with report name only for the approved set. Ignore unrecognized reports.

**Conditions**

- Telemetry is enabled. The set contains Monthly Attendance Sheet, Shift Attendance, Employees working on a holiday, Employee Leave Balance, Employee Leave Balance Summary, Leave Ledger, Employee Analytics, Employee Information, Employee Birthday, Employee Exits, Employee Advance Summary, Employee Hours Utilization Based On Timesheet, Recruitment Analytics, Appraisal Overview, Unpaid Expense Claim, Vehicle Expenses, Project Profitability, Salary Register, Salary Payments Based On Payment Mode, Salary Payments via ECS, Bank Remittance, Employee CTC Break-up, Accrued Earnings Report, Income Tax Computation and Income Tax Deductions.

**Evidence** [telemetry.js L49–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L49-L84) `<module>`; [telemetry.js L116–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L116-L121) `<module>`

---

<a id="h-rest-178"></a>

### H-REST-178 · Count abandoned HR drafts

`automation` · trigger `client` · applies to HRMS · confidence high

Before classifying a new route resolve the previously remembered new HR form unless staying on the same form. If still in local records under the temporary name, capture `creation_abandoned` with type and count of value-bearing metadata fields other than undefined, null or empty string. Count false and zero as filled. Use null for unavailable metadata or counting errors. Clear the old reference and remember only the current tracked new form.

**Conditions**

- Telemetry must be enabled and the tracked form name must start with new-. Page hide also resolves a pending draft against an empty route.

**Evidence** [telemetry.js L77–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L77-L84) `<module>`; [telemetry.js L123–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L123-L179) `<module>`; [telemetry.js L198–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/telemetry.js#L198-L211) `<module>`

---

<a id="h-rest-179"></a>

### H-REST-179 · Expose the HR desk application

`permission` · trigger `called-by:hooks` · applies to HRMS · confidence high

Require ERPNext. Register HRMS as a module and documentation brand, HR Setup as code-only under HR and the application at /desk/hr-setup in sequence 2. Always show it to Administrator, hide it for Website User and otherwise require Employee read access.

**Conditions**

- Only Administrator bypasses both checks.

**Evidence** [hooks.py L1–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L1-L34) `<module>`; [utils.py L1066–1080](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1066-L1080) `check_app_permission`; [desktop.py L4–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/config/desktop.py#L4-L5) `get_data`; [docs.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/config/docs.py#L10-L11) `get_context`

---

<a id="h-rest-180"></a>

### H-REST-180 · Load desk and form extensions

`integration` · trigger `client` · applies to HRMS · confidence high

Load the HRMS script, styles and module icons on Desk. The main script includes attendance and feedback templates, general, payroll, leave and print helpers, employee quick entry, telemetry and deduction filters. Register scripts for Employee including its overview, Company, Department, Timesheet, Payment Entry, Journal Entry, Delivery Trip and Bank Transaction. Separate interview and performance bundles load their templates and the latter loads feedback logic.

**Evidence** [hooks.py L29–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L29-L34) `<module>`; [hooks.py L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L53-L62) `<module>`; [hrms.bundle.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/hrms.bundle.js#L1-L11) `<module>`; [interview.bundle.js L1–2](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/interview.bundle.js#L1-L2) `<module>`; [performance.bundle.js L1–2](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/performance.bundle.js#L1-L2) `<module>`

---

<a id="h-rest-181"></a>

### H-REST-181 · Register framework extensions

`integration` · trigger `called-by:hooks` · applies to HRMS · confidence high

Enable Leave Application calendars and Job Opening website generation. Delegate Employee upload access to ERPNext and PWA Notification query and document permissions to its controller, ignoring notification links during deletion. Replace Employee, Timesheet, Payment Entry and Project controllers with the HRMS master, timesheet, payment and project classes. Replace dashboards for Employee, Holiday List, Task and Project (shared project provider), Timesheet and Bank Account. Register the HRMS employee holiday resolver and require typed APIs and exported annotations.

**Evidence** [hooks.py L78–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L78-L89) `<module>`; [hooks.py L153–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L153-L172) `<module>`; [hooks.py L347–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L347-L360) `<module>`; [hooks.py L416–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L419) `<module>`

---

<a id="h-rest-182"></a>

### H-REST-182 · Register financial document roles

`integration` · trigger `called-by:hooks` · applies to HRMS · confidence high

Register Leave Encashment, Gratuity and Employee Advance as advance payment payables. Classify Expense Claim for invoicing, bank reconciliation and reposting, use HR matching queries and register Payroll Entry for period closing. Apply dimensions to Expense Claim, Expense Claim Detail, Expense Taxes and Charges, Payroll Entry and Leave Encashment. Enable audit trails for Expense Claim, Payroll Entry, Salary Slip, Leave Encashment and Gratuity.

**Evidence** [hooks.py L288–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L304) `<module>`; [hooks.py L314–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L314-L315) `<module>`; [hooks.py L419–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L419-L419) `<module>`

---

<a id="h-rest-183"></a>

### H-REST-183 · Index HR records and declare company exclusions

`integration` · trigger `called-by:hooks` · applies to HRMS · confidence high

Assign default search positions 19, 20 and 21 to Salary Slip, Leave Application and Expense Claim respectively, then 37 to Employee Grade and 39 through 43 to Job Opening, Job Applicant, Job Offer, Salary Structure Assignment and Appraisal in order. Mark Salary Component Account, Expense Claim Account, Salary Structure, Salary Structure Assignment, Payroll Period, Income Tax Slab, Leave Period, Leave Policy Assignment and both employee onboarding and separation templates for company data exclusion. Exclude framework and ERPNext strings from app translations.

**Evidence** [hooks.py L326–338](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L326-L338) `<module>`; [hooks.py L401–415](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L401-L415) `<module>`

---

<a id="h-rest-184"></a>

### H-REST-184 · Route master and project lifecycle events

`integration` · trigger `called-by:doc_events` · applies to User, Company, Holiday List, Timesheet, Loan, Employee, Project, Task · confidence high

On User validation update approver roles. Company validates default accounts, runs fixtures then default HR accounts then expense type accounts on update and handles linked records on trash. Holiday List update and trash invalidate cache. Timesheet validates active employee and Loan validates salary repayment. Employee validates onboarding, updates approver role then publishes on update, updates applicant and offer then records milestone and offer origin after insert, updates transfer on trash and publishes after delete. Project validation updates boarding status and Task update calls the boarding task handler.

**Conditions**

- The respective controller event must fire.

**Evidence** [hooks.py L178–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L178-L195) `<module>`; [hooks.py L219–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L219-L235) `<module>`

---

<a id="h-rest-185"></a>

### H-REST-185 · Route accounting document events

`integration` · trigger `called-by:doc_events` · applies to Journal Entry, Payment Entry, Unreconcile Payment · confidence high

Invoke the claim payment handler on submission, cancellation and post-submit update of Payment Entry and Journal Entry and on submission of Unreconcile Payment. Journal Entry also validates claim references. On journal submission and cancellation follow the claim handler with final settlement and salary withholding status handlers in that order. On cancellation alone unlink the Salary Slip reference immediately after the claim handler.

**Conditions**

- Only the listed events invoke these external handlers.

**Evidence** [hooks.py L196–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L196-L218) `<module>`

---

<a id="h-rest-186"></a>

### H-REST-186 · Route usage and activation events

`automation` · trigger `called-by:doc_events` · applies to HRMS · confidence high

Dispatch usage telemetry on submission of Leave Application, Expense Claim, Attendance Request, Shift Request, Payroll Entry, Job Offer, Appraisal and Interview, on Job Offer change and after Employee Checkin insert. Dispatch activation telemetry after insert for Employee, Shift Type, Leave Type, Salary Structure, Job Opening, Appraisal Cycle and Employee Onboarding and on Salary Slip submission. Employee insertion also reports job offer origin.

**Evidence** [hooks.py L226–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L226-L230) `<module>`; [hooks.py L236–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L236-L257) `<module>`

---

<a id="h-rest-187"></a>

### H-REST-187 · Register recurring interview jobs

`automation` · trigger `scheduler:all` · applies to HRMS · confidence high

Run interview reminders on every scheduler cycle. No other handler is registered here for that frequency.

**Conditions**

- The scheduler dispatches the configured frequency.

**Evidence** [hooks.py L262–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L262-L265) `<module>`

---

<a id="h-rest-188"></a>

### H-REST-188 · Register hourly shift jobs

`automation` · trigger `scheduler:hourly_long` · applies to HRMS · confidence high

Update last check-in synchronization for shift types, process automatic attendance across shifts and then invoke automatic shift creation from schedule assignments.

**Conditions**

- The scheduler dispatches the configured frequency.

**Evidence** [hooks.py L266–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L266-L270) `<module>`

---

<a id="h-rest-189"></a>

### H-REST-189 · Register daily HR jobs

`automation` · trigger `scheduler:daily` · applies to HRMS · confidence high

Dispatch birthday and anniversary reminders, daily interview feedback reminders, expired shift assignment deactivation, expired job closure and daily attendance telemetry in registration order.

**Conditions**

- The scheduler dispatches the configured frequency.

**Evidence** [hooks.py L271–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L271-L278) `<module>`

---

<a id="h-rest-190"></a>

### H-REST-190 · Register daily leave jobs

`automation` · trigger `scheduler:daily_long` · applies to HRMS · confidence high

Process expired leave allocations, generate leave encashments and allocate earned leave in registration order.

**Conditions**

- The scheduler dispatches the configured frequency.

**Evidence** [hooks.py L279–283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L279-L283) `<module>`

---

<a id="h-rest-191"></a>

### H-REST-191 · Register weekly advance jobs

`automation` · trigger `scheduler:weekly` · applies to HRMS · confidence high

Invoke the employee reminder controller for advance reminders on the weekly schedule.

**Conditions**

- The scheduler dispatches the configured frequency.

**Evidence** [hooks.py L284–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L284-L284) `<module>`

---

<a id="h-rest-192"></a>

### H-REST-192 · Register monthly advance jobs

`automation` · trigger `scheduler:monthly` · applies to HRMS · confidence high

Invoke the employee reminder controller for advance reminders on the monthly schedule.

**Conditions**

- The scheduler dispatches the configured frequency.

**Evidence** [hooks.py L285–285](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L285-L285) `<module>`

---

<a id="h-rest-193"></a>

### H-REST-193 · Check the relief document before rent

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Before rent calculations both controllers check employee status when an employee is supplied. Reject only Inactive at this step. Next scan declaration or proof rows in order, remembering each exemption subcategory. Stop at the first repeated value.

**Conditions**

- These checks precede rent handling even when no rent is present.

**Refused when**

- Refuse a transaction for an Inactive employee and identify the employee.
- Reject a repeated exemption subcategory and identify the duplicate.

**Evidence** [utils.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L11-L14) `calculate_annual_eligible_hra_exemption`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`; [employee_tax_exemption_declaration.py L20–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L20-L28) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L18–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L18-L26) `EmployeeTaxExemptionProofSubmission.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [utils.py L284–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L284-L289) `validate_tax_declaration`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_duplicate_category_in_declaration`, `TestEmployeeTaxExemptionProofSubmission.test_duplicate_category_in_proof_submission`

---

<a id="h-rest-194"></a>

### H-REST-194 · Enforce one current document of each kind

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Before declaration totals but after proof rent calculations, look for another document of the same type with this employee and period. Exclude the current name and require document status below 2. Thus a draft can block another proof even when the submitted-proof endpoint test in [H-REST-021](/kb/rules/h-rest-1/#h-rest-021) passes.

**Conditions**

- The check runs regardless of rent. Cancelled rows do not match.

**Refused when**

- If a different matching record exists refuse and identify the duplicate type, employee and period.

**Evidence** [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`; [employee_tax_exemption_declaration.py L20–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L20-L28) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L18–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L18-L26) `EmployeeTaxExemptionProofSubmission.validate`; [utils.py L267–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L267-L281) `validate_duplicate_exemption_for_payroll_period`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_duplicate_entry_for_payroll_period`

---

<a id="h-rest-195"></a>

### H-REST-195 · Calculate ordinary exemptions before adding rent

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Sum declared rows from zero or proof rows starting with rent paid for the actual amount. Separately refresh each row’s category and maximum from its subcategory when found. Accumulate by category in row order, reading the category limit whenever the cached one is falsey. Cap a row only if a truthy row maximum is exceeded and cap each running subtotal only if a truthy category maximum is exceeded. Sum category totals and round to the destination field precision before [H-REST-024](/kb/rules/h-rest-1/#h-rest-024).

**Conditions**

- These ordinary totals run before rent relief. Without a matching subcategory keep existing row fields.

**Edge cases**

- Zero maxima do not cap. Later negative rows can lower a previously capped subtotal.

**Formula**

For each category start at zero and repeatedly add the capped row then apply the category ceiling. Use [H-REST-025](/kb/rules/h-rest-1/#h-rest-025) float coercion without intermediate rounding.

**Evidence** [utils.py L70–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L70-L76) `calculate_annual_eligible_hra_exemption`; [employee_tax_exemption_declaration.py L30–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L30-L38) `EmployeeTaxExemptionDeclaration.set_total_declared_amount`; [employee_tax_exemption_proof_submission.py L28–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L28-L36) `EmployeeTaxExemptionProofSubmission.set_total_actual_amount`; [utils.py L292–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L292-L325) `get_total_exemption_amount`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_exemption_amount`

---

<a id="h-rest-196"></a>

### H-REST-196 · Apply API list limits and ordering

`report` · trigger `called-by:get_list` · applies to Shift Request, Attendance Request, Leave Application, Expense Claim, Expense Claim Type, Company, File, Employee · confidence high

Use permission-aware lists from offset zero. Cast the limit to integer, trying float then truncation if direct integer conversion fails and taking zero on failure or null. Zero leaves results unlimited. Without explicit ordering use metadata sort field and direction, defaulting to creation descending, always creation descending for core or missing types. For multiple sort fields use per-field direction when present. PostgreSQL skips ordering for grouped or distinct selections, including the grouped expense list.

**Conditions**

- Only a truthy limit adds a limit clause. The ordering exception requires a grouped or distinct PostgreSQL select.

**Refused when**

- Reject a negative or non-integer effective limit and require a nonnegative integer.

**Evidence** [__init__.py L206–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L206-L212) `get_shift_requests`; [__init__.py L553–560](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L553-L560) `get_expense_claims`; [__init__.py L64–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L64-L79) `get_all_employees`; [__init__.py L624–625](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L624-L625) `get_expense_claim_types`; [__init__.py L691–698](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L691-L698) `get_company_currencies`; [__init__.py L744–748](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L744-L748) `get_attachments`; [__init__.py L1404–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1404-L1404) `get_list`; [qb_query.py L26–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L41) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`; [data.py L1166–1193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1193) `cint`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `Engine.get_query`; [query.py L365–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L365-L371) `Engine.get_query`; [query.py L1336–1343](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1343) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L133) `get_doctype_sort_info`

---

<a id="h-rest-197"></a>

### H-REST-197 · Restrict hosted workspaces after setup

`automation` · trigger `setup_wizard_complete` · applies to Setup Wizard · confidence high

For URLs ending in .frappehr.com make Home, Assets, Accounting, Buying, CRM, Manufacturing, Quality, Selling, Stock and Support workspaces nonpublic. Ignore link and validation checks, clearing messages on individual failures. Disable ERPNext-only roles ignoring link checks and individual save errors. Set the navbar logo to the HR asset. Other URLs return unchanged.

**Conditions**

- Only the host suffix controls this callback.

**Steps**

1. Collect roles from metadata permissions for all document types in each app’s modules. Subtract HRMS roles from ERPNext roles.
2. Also preserve Administrator, All, Guest, Accounts Manager, Accounts User, Projects User, Projects Manager, Blogger, Dashboard Manager, Inbox User, Newsletter Manager, Prepared Report User, Report Manager, Script Manager, System Manager, Website Manager and Workspace Manager.

**Edge cases**

- The workspace and role routine takes a required `user_input` argument. The `subscription_updated` method (POST, for app hrms or erpnext with a plan) calls it without that argument, so that route fails with an argument error instead of applying the restrictions.

**Evidence** [hooks.py L109–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L109-L109) `<module>`; [subscription_utils.py L82–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L82-L93) `update_erpnext_access`; [subscription_utils.py L96–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L96-L118) `update_erpnext_workspaces`; [subscription_utils.py L121–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L121-L130) `update_erpnext_roles`; [subscription_utils.py L133–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L133-L134) `set_app_logo`; [subscription_utils.py L137–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L137-L140) `get_erpnext_roles`; [subscription_utils.py L143–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L143-L148) `get_roles_for_app`; [subscription_utils.py L151–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L151-L152) `get_modules_by_app`; [subscription_utils.py L155–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L155-L156) `get_doctypes_by_modules`; [subscription_utils.py L159–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L159-L167) `roles_by_doctype`; [subscription_utils.py L6–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L6-L28) `<module>`; [subscription_utils.py L67–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L67-L70) `subscription_updated`

---

<a id="h-rest-198"></a>

### H-REST-198 · Match salary and loan company currencies

`validation` · trigger `validate` · applies to Loan · confidence high

For salary repayment with Employee applicant type require applicant then company. Require Employee read, retrieve the latest submitted assignment currency ordered by descending start without a date cutoff and compare to the cached company default currency. Skip these checks for other applicant types or disabled salary repayment.

**Conditions**

- Applicant type is Employee and `repay_from_salary` is enabled.

**Refused when**

- Ask for an applicant if missing.
- Ask for a company if missing.
- Deny access if the employee is unreadable.
- Require a salary structure assignment when no currency is found.
- Reject salary repayment if currencies differ, identifying employee and salary currency.

**Evidence** [hooks.py L219–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L219-L219) `<module>`; [utils.py L871–890](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L871-L890) `validate_loan_repay_from_salary`; [salary_structure_assignment.py L591–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L591-L605) `get_employee_currency`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

---

<a id="h-rest-199"></a>

### H-REST-199 · Limit salary deductions to term loans

`validation` · trigger `validate` · applies to Loan · confidence high

After employee-specific checks reject salary repayment for any non-term loan. A term loan or an unselected salary repayment flag passes this check.

**Conditions**

- Salary repayment is checked and the term flag is falsey.

**Refused when**

- Explain that salary repayment is restricted to term loans.

**Evidence** [hooks.py L219–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L219-L219) `<module>`; [utils.py L892–893](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L892-L893) `validate_loan_repay_from_salary`

---

<a id="h-rest-200"></a>

### H-REST-200 · List individual tax deductions

`report` · trigger `report:Income Tax Deductions` · applies to Salary Slip · India-specific · confidence high

Income Tax Deductions uses the shared filters in [H-REST-159](/kb/rules/h-rest-2/#h-rest-159). Return one row per matching deduction, with employee identifier and name, component, detail amount, repeated slip gross pay and posting date. If the selected company resolves to India, also show PAN. No conversion, rounding, sorting or limit is specified.

**Conditions**

- Only submitted slips accessible to the reader qualify.
- Apply each truthy department, branch and company as equality on the slip and each truthy month and year to its start date.
- The detail must have the slip name as parent, Salary Slip as parent type, deductions as parent field and a flagged component.

**Steps**

1. Read all Salary Component names with `is_income_tax_component` equal to 1. Return no rows if there are none.
2. Join qualifying slips and details on the parent identifier. For India and a nonempty result, read employee identifiers and PAN values together for the distinct employees and look up each PAN by identifier. A missing match yields null.

**Edge cases**

- Both money columns reference a currency field absent from the returned rows.

**Evidence** [salary_slip_deductions_report_filters.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L1-L65) `<module>`; [income_tax_deductions.js L5–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.js#L5-L8) `<module>`; [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [income_tax_deductions.py L22–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L22-L63) `get_columns`; [income_tax_deductions.py L66–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L66-L96) `get_data`; [income_tax_deductions.py L99–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L99-L145) `get_income_tax_deductions`

**Tests cited** `TestIncomeTaxDeductions.test_report`, `TestIncomeTaxDeductions.test_report_shows_only_permitted_salary_slips`

---

<a id="h-rest-201"></a>

### H-REST-201 · Show employee disbursement instructions

`report` · trigger `report:Salary Payments via ECS` · applies to Salary Slip · India-specific · confidence high

Salary Payments via ECS extends the shared filters in [H-REST-159](/kb/rules/h-rest-2/#h-rest-159) with a blank, Bank, Cash or Cheque choice. For each qualifying submitted slip show the employee master branch, slip employee name and identifier and unchanged gross and net pay. Bank mode supplies bank name and account number. When the region resolved without a company argument is India, add IFSC and MICR columns and populate them for bank payments, using null for falsey codes. Other modes put the salary mode in the account number column.

**Conditions**

- Apply truthy department, branch and company to the slip by equality and compare its start month and year to integer values of any supplied truthy month and year.
- Keep the row only if the type filter is falsey or matches the employee salary mode.

**Steps**

1. Index the permitted employee list by employee identifier, retaining the first occurrence.
2. Read submitted slips directly without a slip permission subquery or explicit ordering or limit. Resolve master data before testing the type filter.

**Edge cases**

- A missing permitted employee causes a lookup failure. The currency column reference has no corresponding data field.

**Porting notes**

- The shallow copy shares the filter array. Appending a choice can change other consumers in the same browser session.

**Evidence** [salary_slip_deductions_report_filters.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L1-L65) `<module>`; [salary_payments_via_ecs.js L5–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.js#L5-L15) `<module>`; [salary_payments_via_ecs.py L13–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L13-L17) `execute`; [salary_payments_via_ecs.py L20–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L20-L66) `get_columns`; [salary_payments_via_ecs.py L69–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L69-L84) `get_conditions`; [salary_payments_via_ecs.py L87–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L87-L149) `get_data`

---

<a id="h-rest-202"></a>

### H-REST-202 · Summarize salary by branch and payment mode

`report` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Slip · confidence high

Salary Payments Based On Payment Mode takes the shared filters in [H-REST-159](/kb/rules/h-rest-2/#h-rest-159). Discover distinct modes across all submitted slips before applying permissions or filters. Return empty columns and data if none exist. Otherwise show branch, a money column per mode and a total. No explicit ordering, conversion or rounding applies.

**Conditions**

- Use permitted submitted slips. Require equality for each truthy department, branch, company and payment mode and compare start month and year to integer values of truthy month and year filters.
- Append totals and summary only when there are branch rows.

**Steps**

1. Sum gross and net by branch and mode. Accumulate gross across all groups. Query distinct branches under the same restrictions and fill only truthy net cells, including negatives.
2. Sum each branch across modes and each mode across populated branches. Draw a bar per mode using the mode sums even when all sums are zero.
3. With data append the total row, a spacer and gross, deductions and net under the first mode. Summarize these in company currency with green, red and blue indicators respectively. The browser bolds the formatted cell at column index 1 when the branch contains Total.

**Edge cases**

- The mode list includes an empty value when a submitted slip has no `mode_of_payment`, giving a column and chart bar without a mode name.
- The mode columns come from all submitted slips, so a mode with no slip in the filtered set still appears as an empty column.

**Formula**

Grand net = sum of mode totals. Deductions = aggregate gross − grand net.

**Evidence** [salary_slip_deductions_report_filters.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L1-L65) `<module>`; [salary_payments_based_on_payment_mode.js L5–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L5-L17) `<module>`; [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_based_on_payment_mode.py L27–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L27-L43) `get_columns`; [salary_payments_based_on_payment_mode.py L46–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L46-L55) `get_payment_modes`; [salary_payments_based_on_payment_mode.py L58–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L69) `prepare_data`; [salary_payments_based_on_payment_mode.py L72–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L72-L136) `get_data`; [salary_payments_based_on_payment_mode.py L139–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L139-L148) `get_total_based_on_mode_of_payment`; [salary_payments_based_on_payment_mode.py L151–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L151-L174) `get_report_summary`; [salary_payments_based_on_payment_mode.py L177–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L177-L188) `get_chart`; [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-rest-203"></a>

### H-REST-203 · Resolve standard payment references

`integration` · trigger `called-by:get_payment_reference_details` · applies to Payment Entry · confidence high

For readable references outside the employee cases in [H-REST-143](/kb/rules/h-rest-2/#h-rest-143) return due date, bill number, floating total, outstanding and exchange rate, account and payment types initially null and the account only when truthy. Dunning uses the dunning amount for both amounts and unit rate. Journal entries follow [H-REST-204](/kb/rules/h-rest-2/#h-rest-204). A reverse Payment Entry uses the first row by exact name, returning its payment type and the Party Type account type. Use its source rate for Receive or target rate otherwise, falling back to unity, with both amounts unset before numeric coercion.

**Conditions**

- Exclude Expense Claim, Employee Advance, Gratuity and Leave Encashment.
- Only other types outside Dunning, Journal Entry and Payment Entry use the general total fallback.

**Steps**

1. Use the reference company currency or its company default. For matching party currency take the first truthy base rounded, rounded, base grand or grand total and unit rate. Otherwise prefer rounded over grand total and conversion rate over a posting-date party-to-company rate.
2. Sales Invoice and Purchase Invoice return their outstanding amount and respectively the debit or credit account. For other general references subtract floating advance paid from floating total. Sales Order and Purchase Order also resolve the company party account for their customer or supplier respectively.

**Refused when**

- Deny access if the reference cannot be read.

**Evidence** [payment_entry.js L73–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L73-L108) `<module>`; [employee_payment_entry.py L249–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L249-L262) `get_payment_reference_details`; [payment_entry.py L3076–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3170) `get_reference_details`

---

<a id="h-rest-204"></a>

### H-REST-204 · Resolve journal balances and booked rate

`calculation` · trigger `called-by:get_payment_reference_details` · applies to Payment Entry · confidence high

For a submitted Journal Entry sum linked Payment Ledger Entry amounts in account currency for the party type and party, counting only entries whose `delinked` flag is 0; a missing sum becomes 0 in the response. Match the journal as voucher for total and as opposing voucher for outstanding. Use a unit rate for a single currency. For an unsubmitted or cancelled journal leave both amounts unset before floating conversion and request the posting-date party-to-company rate.

**Conditions**

- The readable reference is a Journal Entry.
- Only a submitted multi-currency journal uses the booked rate calculation.

**Steps**

1. For the booked rate read journal account rows matching parent, party type, party and account currency. A supplied party account also restricts account, but the HR wrapper supplies none.
2. Keep rows with unset reference type or a type in the combined receivable and payable advance hooks. Missing hook lists contribute nothing.

**Refused when**

- If reference read permission fails, deny the detail request.
- If the additional journal read check fails, deny the booked rate lookup.

**Formula**

Booked rate = sum of debit less credit divided by sum of account-currency debit less credit. A zero denominator gives 1.

**Evidence** [payment_entry.js L73–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L73-L108) `<module>`; [employee_payment_entry.py L249–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L249-L262) `get_payment_reference_details`; [payment_entry.py L3076–3100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3100) `get_reference_details`; [payment_entry.py L3153–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3153-L3170) `get_reference_details`; [payment_entry.py L3018–3040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3018-L3040) `get_journal_entry_exchange_rate`; [payment_entry.py L3043–3072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3072) `get_outstanding_on_journal_entry`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [payment_entry.py L3157–3163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3157-L3163) `get_reference_details`

---

<a id="h-rest-205"></a>

### H-REST-205 · Calculate slab tax before the regional cap

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Income Tax Slab · confidence high

Above the relief threshold start tax at zero, set annual taxable earnings in the local evaluation context and visit slabs in ascending numeric lower bound order. Skip a nonblank trimmed condition that evaluates false, leaving the preceding upper bound unchanged. Evaluate with the supplied globals or the default integer, floating point, rounding and date helpers and with the supplied locals or a fresh mapping.

**Conditions**

- Annual taxable earnings exceed the relief limit.
- Only earnings strictly above the adjusted lower bound contribute.

**Steps**

1. If the numeric lower bound equals the previous retained upper bound plus one, move the lower bound down to that upper bound. A falsey numeric upper bound uses annual taxable earnings for the calculation.
2. After each retained slab remember the numeric upper field if the original field was truthy or clear the remembered bound. Apply [H-REST-023](/kb/rules/h-rest-1/#h-rest-023) to the accumulated tax.

**Refused when**

- On an unknown name, reject the condition and point to a potentially missing field.
- On malformed syntax, refuse with the slab condition syntax error.
- On any other evaluation failure, reject the formula or condition with its underlying error.

**Formula**

Add (the lesser of earnings and effective upper bound − adjusted lower bound) × numeric deduction percentage × 0.01 without intermediate rounding.

**Evidence** [utils.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L207-L222) `calculate_tax_with_marginal_relief`; [income_tax_slab.py L22–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L22-L43) `calculate_tax_by_tax_slab`; [income_tax_slab.py L46–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L46-L66) `calculate_base_tax_from_tax_slabs`; [income_tax_slab.py L84–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L84-L109) `eval_tax_slab_condition`

**Tests cited** `TestIncomeTaxSlab.test_shared_boundaries_do_not_tax_the_boundary_twice`, `TestIncomeTaxSlab.test_plus_one_boundaries_match_shared_boundaries`, `TestIncomeTaxSlab.test_fractional_income_is_taxed_in_plus_one_gap`, `TestIncomeTaxSlab.test_slabs_are_applied_in_amount_order_after_conditions`

---

<a id="h-rest-206"></a>

### H-REST-206 · Compound charges after relief

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Income Tax Slab · confidence high

After marginal relief, the default regional surcharge handler keeps tax unchanged and returns zero surcharge. Process other charges in stored order against the running tax including prior charges. Return the final tax together with surcharge plus accumulated other charges.

**Conditions**

- Earnings exceed the relief limit.
- Skip a row only when a truthy numeric minimum exceeds earnings or a truthy numeric maximum is below earnings. Equality qualifies.

**Formula**

Each charge = current tax × numeric percentage divided by 100. Add that amount to both current tax and the running charge total without rounding.

**Evidence** [utils.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L207-L222) `calculate_tax_with_marginal_relief`; [income_tax_slab.py L22–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L22-L43) `calculate_tax_by_tax_slab`; [income_tax_slab.py L69–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L69-L81) `calculate_other_charges`; [income_tax_slab.py L112–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L112-L116) `apply_surcharge_with_marginal_relief`

**Tests cited** `TestIncomeTaxSlab.test_other_charges_applied_as_flat_rate`, `TestIncomeTaxSlab.test_other_charges_skipped_outside_income_range`, `TestIncomeTaxSlab.test_cess_computed_on_base_tax`

---

<a id="h-rest-207"></a>

### H-REST-207 · Respect vacancy publication choices

`report` · trigger `called-by:get_context` · applies to Job Opening · confidence high

Show the count of openings on the returned page. Each card uses the opening route and shows title, company and relative posting time. Show employment type on larger screens when present and include location and department independently when present. Only show the applicant count when its publication flag is enabled. Show a supplied closing date with day, abbreviated month and year.

**Conditions**

- The opening passes [H-REST-121](/kb/rules/h-rest-2/#h-rest-121).
- Only a truthy `publish_salary_range` exposes compensation. The application count requires `publish_applications_received`.

**Steps**

1. For published pay, float-convert each truthy endpoint and pass it to the formatter with the opening currency. Separate the bounds only when both are present. Append the lowercased pay interval even if neither bound is shown.

**Edge cases**

- A zero pay bound is hidden. The underlying query still selects both bounds and the application count regardless of publication choices.
- When pay is published the template assumes a pay interval (`salary_per`) is stored; a missing one makes the lower-casing step fail.

**Evidence** [index.py L25–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L25-L71) `get_job_openings`; [index.html L117–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.html#L117-L204) `<module>`; [index.html L206–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.html#L206-L248) `<module>`

---

<a id="h-rest-208"></a>

### H-REST-208 · Choose vacancy page buttons

`calculation` · trigger `called-by:get_context` · applies to Job Opening · confidence high

The jobs page shows the pagination bar, with a previous button, numbered buttons and a next button, only when there is more than one page. For drawing the buttons, the current page is taken as 1 when the `page` parameter is absent or its integer value is below 1 or above the page count; this substitution does not change the query offset. The numbered buttons run consecutively from a calculated starting number, and the button whose number, as text, equals the current page text is highlighted. The first numbered button shows an ellipsis instead of its number when it is not page 1, and the last one shows an ellipsis when it is not the final page; both still lead to their own page number.

**Conditions**

- The total page count exceeds 1.

**Edge cases**

- When the page count minus the starting number is exactly 5, six buttons are drawn; when it is larger, five are drawn.
- A `page` value written in a non-canonical way, such as with a leading zero, passes the range test but highlights no button.

**Formula**

start = 1 when the current page is 1, otherwise 3 × floor(page / 3 + 0.5) − 2. Buttons drawn = 5 if page count − start &gt; 5, else page count − start + 1.

**Evidence** [index.py L74–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L74-L91) `get_no_of_pages`; [index.html L254–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.html#L254-L303) `<module>`; [index.js L58–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.js#L58-L73) `<module>`

---

<a id="h-rest-209"></a>

### H-REST-209 · Add Indian fields to existing India sites by patch

`automation` · trigger `called-by:migration patches create_marginal_relief_field_for_india_localisation (v14_0 and v15_0)` · applies to Company, Salary Component, Employee, Income Tax Slab · India-specific · confidence high

When either of the two marginal relief data patches runs and at least one Company has country India, create or update the whole set of Indian custom fields (not only the marginal relief threshold) and then reload the Income Tax Slab definition. When no India company exists the patch does nothing. These patches do not create the report role assignment or the gratuity rule.

**Conditions**

- At least one Company record has `country` equal to India.

**Porting notes**

- A patch runs once per site as part of migration, outside the company country-change path.

**Evidence** [create_marginal_relief_field_for_india_localisation.py L9–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v14_0/create_marginal_relief_field_for_india_localisation.py#L9-L16) `execute`; [create_marginal_relief_field_for_india_localisation.py L9–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v15_0/create_marginal_relief_field_for_india_localisation.py#L9-L16) `execute`; [setup.py L22–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L22-L24) `make_custom_fields`

---

<a id="h-rest-210"></a>

### H-REST-210 · Bulk mark-read skips notification events

`state` · trigger `api:hrms.api.mark_all_notifications_as_read (called by the mobile Notifications page)` · applies to PWA Notification · confidence high

The bulk marking of [H-REST-033](/kb/rules/h-rest-1/#h-rest-033) is a direct database update of all matching rows, so the PWA Notification `on_update` handler does not run and no `hrms:notifications` refetch event is published for it. The mobile page compensates by reloading its notification list after success.

**Conditions**

- Applies to the bulk call only; saving a single notification runs `on_update`.

**Porting notes**

- Other open sessions of the same user are not told by this call that the notifications were read.

**Evidence** [__init__.py L123–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L123-L130) `mark_all_notifications_as_read`; [pwa_notification.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L10-L11) `PWANotification.on_update`; [Notifications.vue L127–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/frontend/src/views/Notifications.vue#L127-L132) `<module>`

---

<a id="h-rest-211"></a>

### H-REST-211 · File delete permission still applies to attachments

`permission` · trigger `api:hrms.api.delete_attachment (called by the mobile attachment helper)` · applies to File · confidence high

In addition to the target write check of [H-REST-069](/kb/rules/h-rest-1/#h-rest-069), the deletion itself is an ordinary document deletion that does not ignore permissions. A user other than Administrator therefore also needs delete permission on the File record, whether or not it is linked to a target.

**Conditions**

- The delete call passes no option to ignore permissions.

**Refused when**

- The deletion is refused when the user lacks delete permission on the File record.
- The call is refused when the File is linked to a target the user may not write.

**Evidence** [__init__.py L797–802](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L797-L802) `delete_attachment`; [delete_doc.py L306–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L306-L312) `check_permission_and_not_submitted`

---

<a id="h-rest-213"></a>

### H-REST-213 · Mobile login hides the password form by default

`defaulting` · trigger `client` · applies to System Settings · confidence high

The mobile login page asks for the password login switch ([H-REST-072](/kb/rules/h-rest-1/#h-rest-072)) on load and treats it as on until an answer arrives. The email and password form, including the forgotten password link, is shown only when the returned value is falsey. While the request is still running the form is hidden.

**Conditions**

- The page starts with the initial value 1.

**Settings**

- System Settings `disable_user_pass_login` hides the password form when set.

**Edge cases**

- The hiding is done in the browser; this endpoint only reports the setting and does not itself block a password login.

**Open questions**

- What the client resource library keeps as the value after a failed request was not established.

**Evidence** [Login.vue L43–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/frontend/src/views/Login.vue#L43-L74) `<module>`; [Login.vue L184–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/frontend/src/views/Login.vue#L184-L189) `<module>`; [system_settings.py L5–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/system_settings.py#L5-L6) `get_user_pass_login_disabled`

---

<a id="h-rest-214"></a>

### H-REST-214 · Reapplying custom fields updates existing ones

`state` · trigger `called-by:after_install, after_app_install and the profile patches` · applies to all transactions · confidence high

When the application applies its custom field definitions, a field that does not yet exist on the document type is created as a system-generated field owned by Administrator. A field that already exists is updated with the listed properties and saved only if this changes it, so a site's edits to those properties are overwritten while unlisted properties stay. A duplicate-entry error on creation is ignored. Each changed document type then has its cache cleared and its database table updated.

**Porting notes**

- These callers pass `ignore_validate`, so the custom field controller's own validation is skipped.

**Evidence** [setup.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L17-L17) `after_install`; [setup.py L176–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L176-L177) `after_app_install`; [custom_field.py L346–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L346-L390) `create_custom_fields`; [custom_field.py L305–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L305-L323) `create_custom_field`; [add_employee_profile_fields.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/add_employee_profile_fields.py#L16-L19) `execute`

---

<a id="h-rest-215"></a>

### H-REST-215 · Saving a user type rewrites its role permissions

`permission` · trigger `on_update of a non-standard User Type (reached from installation, the lending integration and migration)` · applies to User Type · confidence high

Saving a non-standard User Type writes the role's permission rules from the user type. Each listed document type gets a level-zero custom permission rule for the role whose read, write, create, submit, cancel, amend, delete, print, email and share flags are set to the row's values, zero where absent. Link targets of the listed document types and of their child tables that are not themselves listed are collected as select-only types: the role gets select on them with read, create and write off; the same applies to the custom select rows. The role also gets read, create and write on File. Finally every custom permission of that role on any other document type is deleted.

**Settings**

- The `ignore_select_perm` flag, when set, keeps the existing select list instead of rebuilding it.

**Evidence** [setup.py L902–903](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L902-L903) `create_user_type`; [user_type.py L47–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L47-L55) `UserType.on_update`; [user_type.py L37–39](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L37-L39) `UserType.validate`; [user_type.py L97–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L97-L103) `UserType.add_role_permissions_for_user_doctypes`; [user_type.py L105–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L105-L137) `UserType.add_select_perm_doctypes`; [user_type.py L139–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L139-L164) `UserType.add_role_permissions_for_file`

---

<a id="h-rest-216"></a>

### H-REST-216 · Saving a user type resets its users

`permission` · trigger `on_update of a non-standard User Type` · applies to User Type, User · confidence high

Saving a non-standard User Type also resets every user of that type: the user's roles are replaced by the user type's role alone, and the blocked modules are set to all modules outside those of the listed document types (the module list is rebuilt from those document types during validation). Any other role given to such a user by hand is removed.

**Edge cases**

- When no module would be blocked, the user's existing blocked list is left unchanged.

**Evidence** [setup.py L902–903](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L902-L903) `create_user_type`; [user_type.py L47–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L47-L55) `UserType.on_update`; [user_type.py L61–95](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_type/user_type.py#L61-L95) `UserType.set_modules`

---

<a id="h-rest-217"></a>

### H-REST-217 · Failed IP lookups are cached and a missing key is not detected

`integration` · trigger `api:hrms.utils.get_country` · applies to all transactions · confidence high

This adds to [H-REST-110](/kb/rules/h-rest-1/#h-rest-110). The lookup does not check that the `ip-api-key` site setting exists or look at the HTTP status: a missing key is not left out of the request but formatted into the address as the textual form of an empty (null) value, and any reply that parses as JSON, including an error reply, is cached for that IP address. A reply that does not parse is cached as an empty mapping. The cache lives in the worker process, so such a result is served until that process ends.

**Evidence** [__init__.py L9–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L9-L30) `get_country`

---

<a id="h-rest-218"></a>

### H-REST-218 · The mobile shell creates the session token and builds its own page data

`integration` · trigger `called-by:website route of the mobile app page` · applies to all transactions · confidence high

This adds to [H-REST-115](/kb/rules/h-rest-1/#h-rest-115). Asking the framework for the CSRF token generates one and saves it into the session when the session has none, which is why the page handler commits before returning. The handler does not use the context it was given: it returns a new mapping holding only `csrf_token`, `boot` and `site_name`, which the website renderer merges into its existing page context through `update`.

**Evidence** [hrms.py L8–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L8-L15) `get_context`; [sessions.py L233–237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/sessions.py#L233-L237) `get_csrf_token`; [template_page.py L161–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/page_renderers/template_page.py#L161-L164) `TemplatePage.update_context`

---

<a id="h-rest-219"></a>

### H-REST-219 · Development builds of the mobile app fetch boot data themselves

`integration` · trigger `client; api:hrms.www.hrms.get_context_for_dev` · applies to all transactions · confidence high

This adds to [H-REST-116](/kb/rules/h-rest-1/#h-rest-116). Only a development build of the mobile front end calls `get_context_for_dev`, once the router is ready and before the application is mounted, and stores the reply as `window.frappe.boot`. The reply is the boot mapping alone: unlike the served page, it carries no CSRF token or separate site context. When developer mode is off the call is refused.

**Refused when**

- The request is refused when developer mode is off.

**Evidence** [main.js L97–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/frontend/src/main.js#L97-L110) `<module>`; [hrms.py L18–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L18-L22) `get_context_for_dev`

---

<a id="h-rest-220"></a>

### H-REST-220 · Caching of the roster page HTML

`integration` · trigger `called-by:website route` · applies to HRMS · confidence medium

The roster page handler sets no no-cache marker, unlike the handler of the mobile page. The framework can therefore store the rendered roster HTML, which may carry a CSRF token, under a key made of the page path and the language, not the user or session, for 30 minutes. A request through the nested `/hr` route is not cached, because matching a route that captures a path argument marks the request as not cacheable. A direct request for the `roster` page without such an argument is eligible for caching.

**Conditions**

- Caching is off when `developer_mode` or `disable_website_cache` is set or the request has a query string, unless the `force_website_cache` flag overrides these. A request that asks for no caching skips reading the cached copy, but the freshly rendered page can still be stored.
- The request is already marked as not cacheable when a dynamic route captured arguments.

**Settings**

- Site configuration `developer_mode` and `disable_website_cache` switch this page cache off.

**Edge cases**

- When a cached copy is served, the roster page handler does not run, so no token is generated and no commit is made for that request.

**Porting notes**

- Do not cache HTML that embeds a session-bound token under a key shared between users; serve the roster page as uncached, as the mobile page is.

**Open questions**

- The built roster template is not in the source tree, so it was inferred from the front-end entry page that the rendered HTML contains the token. Whether another layer of a deployment prevents caching of `/roster` could not be established.

**Evidence** [roster.py L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/roster.py#L4-L9) `get_context`; [hrms.py L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L5-L5) `<module>`; [hooks.py L86–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L86-L89) `<module>`; [utils.py L51–60](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/utils.py#L51-L60) `can_cache`; [utils.py L556–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/utils.py#L556-L580) `cache_html`; [template_page.py L86–87](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/page_renderers/template_page.py#L86-L87) `TemplatePage.get_html`; [router.py L70–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/router.py#L70-L75) `evaluate_dynamic_routes`

---
