---
title: "E-PROJECTS: rules 124 to 243"
description: "Rule catalogue for Projects and timesheets, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Projects and timesheets](/kb/assets-projects/e-projects/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-projects-124"></a>

### E-PROJECTS-124 · Project budgets listing

`report` · trigger `api:erpnext.projects.doctype.project.costing.project_budgets.get_project_budgets` · applies to Budget, Project · confidence high

After checking read permission on the project, every Budget against the project that the user may list is returned, newest created first, in every document status and without a company filter, together with the default currency of the project's company. Each row has the budget name, the account and its `account_name`, the amount (missing as 0), the from and to fiscal years, the distribution frequency, the strongest rule and its label, and the status Draft, Active or Cancelled for `docstatus` 0, 1 or 2.

**Refused when**

- Refused when the user may not read the project.
- Refused by the framework's list query when the user may not read Budget.

**Evidence** [project_budgets.py L84–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L84-L99) `get_project_budgets`; [project_budgets.py L102–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L102-L115) `budget_row`; [project_overview.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L45-L47) `check_access`

**Tests cited** `TestProjectAccounts.test_budgets_tab_lists_every_status`

---

<a id="e-projects-125"></a>

### E-PROJECTS-125 · Costing tab data: access and assembly

`report` · trigger `api:erpnext.projects.doctype.project.costing.project_costing.get_project_costing` · applies to Project · confidence high

The GET method `get_project_costing` requires read permission on the project and computes cost, billing and contract figures from the booked documents, not from the totals stored on the Project (the status, percent complete and estimate are read from the Project). It returns the project, the company's default currency, the consumption voucher types, the user's access flags, an `errors` map and the sections named in `SECTIONS`. Each section is built separately: one that raises is logged, returned as an empty value and flagged with 1 in `errors`, and the others are still returned.

**Refused when**

- Refused with a permission error when the user may not read the project.

**Porting notes**

- A section failure is swallowed and logged, so the response is partial rather than an error.

**Evidence** [project_costing.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L35-L43) `get_project_costing`; [project_costing.py L64–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L64-L68) `ProjectCosting.__init__`; [project_costing.py L70–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L70-L86) `ProjectCosting.build`; [project_costing.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L62-L62) `ProjectCosting`; [project_overview.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L45-L47) `check_access`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-126"></a>

### E-PROJECTS-126 · Costing summary and hours

`report` · trigger `called-by:ProjectCosting.build` · applies to Project · confidence high

The summary is computed from the per-source totals (each the sum of its monthly amounts) and the contract value taken from the sales order amount, with `hours` added as the sum of the monthly logged hours.

**Evidence** [project_costing.py L88–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L88-L91) `ProjectCosting.summary`; [project_costing.py L139–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L139-L140) `ProjectCosting.totals`; [project_costing.py L143–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L143-L144) `ProjectCosting.contract`; [project_costing.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L135-L136) `ProjectCosting.monthly_hours`

---

<a id="e-projects-127"></a>

### E-PROJECTS-127 · Cost sources and billing by month

`calculation` · trigger `called-by:ProjectCosting` · applies to Project · confidence high

Cost is split into labour, purchases and materials, plus expenses only when the `hrms` application is installed; billing is added as a further series. Each is taken by month from the cost queries.

**Evidence** [project_costing.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L120-L132) `ProjectCosting.monthly_amounts`; [project_costing.py L165–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L165-L167) `has_hrms`

---

<a id="e-projects-128"></a>

### E-PROJECTS-128 · Monthly costing rows

`report` · trigger `called-by:ProjectCosting.build` · applies to Project · confidence high

The monthly series has one row per calendar month from the first month with any value to the last, including empty months in between, each holding every series including hours, with missing values as 0. It is empty when no series has a month.

**Evidence** [project_costing.py L93–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L93-L94) `ProjectCosting.monthly`; [project_costing.py L286–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L286-L295) `monthly_rows`; [project_costing.py L298–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L298-L305) `month_range`

**Tests cited** `TestProjectCosting.test_monthly_rows_fill_the_months_between`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-129"></a>

### E-PROJECTS-129 · Billing, driver and rate gap sections

`report` · trigger `called-by:ProjectCosting.build` · applies to Project · confidence high

The billing section is the billing card for the project under the user's access; the drivers and rate gap sections come from one shared cost driver calculation.

**Evidence** [project_costing.py L96–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L96-L97) `ProjectCosting.billing`; [project_costing.py L99–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L99-L100) `ProjectCosting.drivers`; [project_costing.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L102-L103) `ProjectCosting.rate_gaps`; [project_costing.py L116–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L116-L118) `ProjectCosting.cost_drivers`

---

<a id="e-projects-130"></a>

### E-PROJECTS-130 · Dashboard reports offered on the Costing tab

`permission` · trigger `called-by:ProjectCosting.build` · applies to Project · confidence high

The reports offered are all those listed in the report groups of the Project dashboard definition (the base definition lists Timesheet Billing Summary; other applications may add more). A report is kept, in that order, only when it is enabled (`disabled` 0) and the user may open it: the report it derives from is not disabled, its roles permit the user, and the user has report permission on its reference document type. Each is returned with a filter on the dashboard's field name (`project` by default), or the report's non-standard field name when one is defined, set to this project.

**Evidence** [project_costing.py L105–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L105-L114) `ProjectCosting.reports`; [project_costing.py L170–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L170-L175) `permitted_reports`; [project_costing.py L178–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L178-L186) `can_open_report`; [project_dashboard.py L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_dashboard.py#L4-L20) `get_data`

**Tests cited** `TestProjectCosting.test_reports_come_from_the_dashboard_and_keep_to_those_that_open`

---

<a id="e-projects-131"></a>

### E-PROJECTS-131 · Costing tab access flags

`permission` · trigger `called-by:get_project_costing` · applies to Project · confidence high

The access flags tell which documents behind the totals the user may open; the totals themselves are not filtered by them. `timesheets`, `purchases`, `invoices` and `sales_orders` follow read permission on the matching type in `SOURCE_DOCTYPES`. `labour` is decided by the labour cost rule, `materials` needs read permission on both Stock Entry and Stock Ledger Entry, `expenses` needs `hrms` installed and read permission on Expense Claim, `ledger` needs read permission on GL Entry, and `create` holds one flag for create permission on each of `NEW_DOCTYPES`.

**Evidence** [project_costing.py L147–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L147-L162) `get_costing_access`; [project_costing.py L25–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L25-L32) `<module>`; [project_costing.py L165–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L165-L167) `has_hrms`

**Tests cited** `TestProjectCosting.test_viewers_see_the_totals_and_only_what_they_may_read`

---

<a id="e-projects-132"></a>

### E-PROJECTS-132 · Who may see labour cost

`permission` · trigger `called-by:get_costing_access` · applies to Timesheet Detail · confidence high

Labour cost amounts are visible only when the user can read Timesheet and either is Administrator or has `costing_rate` among the readable fields of Timesheet Detail (the costing rate sits at a higher permission level than hours).

**Evidence** [project_costing.py L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L201-L208) `can_read_labour_cost`; [project_costing.py L189–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L189-L190) `can_read`

---

<a id="e-projects-133"></a>

### E-PROJECTS-133 · Cost, contract and billed headline figures

`calculation` · trigger `called-by:ProjectCosting.summary` · applies to Project · confidence high

Cost is the sum of all sources other than billed. The estimate is `estimated_costing`. The summary returns status, `percent_complete` rounded to 1 decimal, cost by source, estimate and contract (empty when zero), used percent (cost over estimate) and billed percent (billed over contract) each to 1 decimal or empty when the divisor is zero, forecast, variance (forecast less estimate, only with an estimate), health, billed, margins and an internal flag. The forecast ([E-PROJECTS-134](/kb/rules/e-projects-2/#e-projects-134)) is computed from the unrounded `percent_complete` of the project, not from the 1-decimal figure returned, and is not itself rounded.

**Formula**

used_percent = round(cost * 100 / estimate, 1); variance = forecast - estimate

**Evidence** [project_costing.py L218–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L218-L224) `CostingSummary.__init__`; [project_costing.py L226–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L226-L242) `CostingSummary.build`; [project_costing.py L281–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L281-L283) `CostingSummary.percent_of`; [project_costing.py L249–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L249-L252) `CostingSummary.forecast`

---

<a id="e-projects-134"></a>

### E-PROJECTS-134 · Cost forecast at completion

`calculation` · trigger `called-by:CostingSummary.build` · applies to Project · confidence high

For a project whose status is in `RUNNING_STATUSES` (Open, On hold) and whose percent complete is strictly between 0 and 100, the forecast is cost times 100 divided by percent complete. In every other case the forecast equals the cost to date.

**Formula**

forecast = cost * 100 / percent_complete

**Evidence** [project_costing.py L244–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L244-L252) `CostingSummary.forecast`; [project_costing.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L22-L23) `<module>`

**Tests cited** `TestProjectCosting.test_summary_health_forecast_and_margins`

---

<a id="e-projects-135"></a>

### E-PROJECTS-135 · Budget health of a project

`state` · trigger `called-by:CostingSummary.build` · applies to Project · confidence high

Health is evaluated in this order: empty when there is neither cost nor billing; none when there is no estimate; over when cost exceeds the estimate; risk when the forecast exceeds the estimate times (100 plus `FORECAST_TOLERANCE`) over 100, the tolerance being 5; otherwise ok.

**Evidence** [project_costing.py L254–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L254-L265) `CostingSummary.health`; [project_costing.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L22-L22) `<module>`

---

<a id="e-projects-136"></a>

### E-PROJECTS-136 · Margins and internal projects

`calculation` · trigger `called-by:CostingSummary.build` · applies to Project · confidence high

Margin is billed less cost, and margin percent is that over billed (empty when nothing is billed). Planned margin is contract less estimate and is empty unless both are non-zero. A project with no `customer`, no contract value and nothing billed is flagged internal.

**Formula**

margin = billed - cost; planned_margin = contract - estimate

**Evidence** [project_costing.py L267–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L267-L275) `CostingSummary.margins`; [project_costing.py L277–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L277-L279) `CostingSummary.is_internal`

---

<a id="e-projects-137"></a>

### E-PROJECTS-137 · Cost driver lists and their visibility

`report` · trigger `called-by:ProjectCosting.drivers` · applies to Project · confidence high

Driver queries count only documents the user may read. The activities and employees lists need the `timesheets` access flag, suppliers needs `purchases` and items needs `materials`; a list the user may not open is returned as an empty value (null), not as an empty list. Each list holds at most 5 groups (`DRIVER_LIMIT`), largest first. Activities are computed for every activity type and only then cut to 5, because the rate gap figures need them all.

**Evidence** [drivers.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L30-L32) `CostDrivers.__init__`; [drivers.py L34–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L34-L44) `CostDrivers.build`; [drivers.py L49–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L49-L52) `CostDrivers.activities`; [drivers.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L16-L16) `<module>`; [drivers.py L92–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L92-L97) `grouped_rows`

**Tests cited** `TestProjectCosting.test_lists_keep_to_the_documents_the_user_may_read`

---

<a id="e-projects-138"></a>

### E-PROJECTS-138 · Labour cost by activity or employee

`calculation` · trigger `called-by:CostDrivers.build` · applies to Timesheet · confidence high

Submitted time log rows that name the project, on Timesheets the user may read, are joined to their Timesheet and grouped by activity type or by employee, summing `hours`; an employee group is labelled with an `employee_name`. Users who may see labour cost also get the sum of `base_costing_amount` and the hours logged on rows whose `costing_rate` equals 0, and the list is ordered by amount descending; other users get hours only, ordered by hours descending. No second sort key breaks ties, nothing is rounded, and rows with the group unset form a group without a name.

**Evidence** [drivers.py L54–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L54-L66) `CostDrivers.labour_by`; [drivers.py L84–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L84-L97) `grouped_rows`; [queries.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L101-L104) `ProjectCostQueries.time_logs`; [drivers.py L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L39-L39) `CostDrivers.build`

---

<a id="e-projects-139"></a>

### E-PROJECTS-139 · Top suppliers and consumed items

`calculation` · trigger `called-by:CostDrivers.build` · applies to Purchase Invoice, Stock Ledger Entry · confidence high

Suppliers are ranked by the sum of `base_net_amount` of the project's never-stocked Purchase Invoice rows on invoices the user may read, each with the supplier name and the number of distinct invoices. Items are ranked by the negated sum of `stock_value_difference` of the project's consumption stock ledger entries that the user may read. Both are ordered largest first and limited to 5 (`DRIVER_LIMIT`). Landed cost is not subtracted from supplier amounts, and costs capitalised on stock entry rows are not added to item amounts, so the lists need not add up to the cost totals.

**Evidence** [drivers.py L68–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L68-L76) `CostDrivers.suppliers`; [drivers.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L78-L81) `CostDrivers.items`; [drivers.py L84–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L84-L97) `grouped_rows`; [drivers.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L16-L16) `<module>`; [queries.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L125-L136) `ProjectCostQueries.non_stock_purchase_items`; [queries.py L167–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L167-L174) `ProjectCostQueries.stock_consumption_entries`

---

<a id="e-projects-140"></a>

### E-PROJECTS-140 · Hours logged without a costing rate

`calculation` · trigger `called-by:CostDrivers.rate_gaps` · applies to Timesheet · confidence high

Rate gap figures are produced only for users who may see labour cost (otherwise an empty value) and use only time logs on Timesheets the user may read. Hours at a zero costing rate are summed over all activity types; priced hours are all hours less these; the average rate is the total costing amount divided by priced hours, or 0 when there are none. The share is unpriced hours times 100 divided by all hours, rounded to 1 decimal (0 when there are no hours). The estimate is unpriced hours times the average rate, not rounded, and empty when the rate is 0. Labour cost is flagged understated when the rounded share is at least 5 (`UNDERSTATED_LABOUR_SHARE`).

**Formula**

estimate = unpriced_hours * average_rate

**Evidence** [drivers.py L100–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L100-L113) `summarise_rate_gaps`; [drivers.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L46-L47) `CostDrivers.rate_gaps`; [drivers.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L18-L18) `<module>`; [drivers.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L30-L32) `CostDrivers.__init__`

**Tests cited** `TestProjectCosting.test_rate_gaps_flag_understated_labour`

---

<a id="e-projects-141"></a>

### E-PROJECTS-141 · Totals count all documents, driver lists only readable ones

`permission` · trigger `called-by:ProjectCostQueries` · applies to Project · confidence high

Cost queries count every document, whatever the user may read, for totals. Only a query object built with `readable_only` (the cost driver lists) limits its time log queries to Timesheets, its never-stocked purchase queries to Purchase Invoices and its consumption queries to Stock Ledger Entry records that the user may read under the framework's permission rules, including User Permissions and permission hooks. The other queries are never limited.

**Evidence** [queries.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L34-L38) `ProjectCostQueries.__init__`; [queries.py L219–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L219-L227) `ProjectCostQueries.keep_readable`; [queries.py L104–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L104-L104) `ProjectCostQueries.time_logs`; [queries.py L136–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L136-L136) `ProjectCostQueries.non_stock_purchase_items`; [queries.py L174–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L174-L174) `ProjectCostQueries.stock_consumption_entries`

**Tests cited** `TestProjectCosting.test_lists_keep_to_the_documents_the_user_may_read`

---

<a id="e-projects-142"></a>

### E-PROJECTS-142 · Project labour cost and hours

`calculation` · trigger `called-by:ProjectCosting.monthly_amounts and monthly_hours` · applies to Timesheet, Project · confidence high

For the Costing tab, labour cost is the sum of `base_costing_amount` (company currency) and labour hours the sum of `hours` over Timesheet Detail rows that name the project and are submitted (`docstatus` 1). A row's date, used for the monthly split, is that of `from_time`, or of `to_time` when there is no start. The totals stored on the Project are computed by a separate query (see [E-PROJECTS-169](/kb/rules/e-projects-2/#e-projects-169)).

**Evidence** [queries.py L40–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L40-L43) `ProjectCostQueries.labour_cost`; [queries.py L45–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L45-L48) `ProjectCostQueries.labour_hours`; [queries.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L101-L104) `ProjectCostQueries.time_logs`; [queries.py L236–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L236-L239) `work_date`; [project_costing.py L124–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L124-L126) `ProjectCosting.monthly_amounts`

---

<a id="e-projects-143"></a>

### E-PROJECTS-143 · Purchase cost of a project

`calculation` · trigger `called-by:Project.update_purchase_costing and ProjectCosting.monthly_amounts` · applies to Purchase Invoice, Project · confidence high

Purchase cost is the sum of `base_net_amount` of the project's never-stocked Purchase Invoice rows, minus the landed cost on the project's receipt rows: the sum of `landed_cost_voucher_amount` over submitted rows naming the project of the four receipt kinds in `LANDED_COST_RECEIPTS`, joined to their parent. The first part is dated by the invoice's `posting_date` and the second by the receipt's. The subtraction applies whether or not the goods have been consumed, and the result, in total or for a month, can be negative.

**Formula**

purchase_cost = sum(base_net_amount of never-stocked rows) - sum(landed_cost_voucher_amount of receipt rows)

**Evidence** [queries.py L50–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L50-L57) `ProjectCostQueries.purchase_cost`; [queries.py L106–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L106-L110) `ProjectCostQueries.non_stock_purchase_cost`; [queries.py L138–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L138-L152) `ProjectCostQueries.capitalised_landed_cost`; [queries.py L12–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L20) `<module>`; [project.py L417–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L417-L418) `Project.update_purchase_costing`

**Tests cited** `TestProject.test_drop_shipped_stock_is_purchase_cost`, `TestProject.test_landed_cost_on_manufactured_stock_is_counted_once`

---

<a id="e-projects-144"></a>

### E-PROJECTS-144 · Which purchase invoice rows never enter stock

`calculation` · trigger `called-by:ProjectCostQueries.purchase_cost` · applies to Purchase Invoice · confidence high

A Purchase Invoice item row counts as purchase cost when the row itself names the project, the row is submitted, and either its item is not a stock item (or no item record matches) or `delivered_by_supplier` is 1, provided the linked Purchase Order is not a subcontracting one (`is_subcontracted` empty or 0, also when there is no order). The invoice header's project is not considered. Negative rows such as those of returns are summed with their sign. Other stock items count only when consumed.

**Evidence** [queries.py L112–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L112-L136) `ProjectCostQueries.non_stock_purchase_items`

**Tests cited** `TestProject.test_drop_shipped_stock_is_purchase_cost`, `TestProject.test_stock_bought_for_the_project_is_counted_when_issued`

---

<a id="e-projects-145"></a>

### E-PROJECTS-145 · Material cost of a project

`calculation` · trigger `called-by:Project.set_consumed_material_cost, CostDrivers and ProjectCosting.monthly_amounts` · applies to Stock Ledger Entry, Stock Entry, Project · confidence high

Material cost is consumed stock value plus costs capitalised on stock entries. Consumed value is the negated sum of `stock_value_difference` of non-cancelled stock ledger entries that name the project and come from the voucher types in `CONSUMPTION_VOUCHER_TYPES`, excluding stock entries whose purpose is Material Receipt; it is dated by the ledger `posting_date`. Capitalised cost is `additional_cost` plus `landed_cost_voucher_amount` of submitted stock entry rows that name the project, on stock entries whose purpose is not Material Receipt, dated by the stock entry's `posting_date`. Nothing is rounded.

**Edge cases**

- Stock returned into a warehouse carries a positive value difference and therefore reduces the cost.
- For a transfer whose two ledger sides both name the project, the value differences offset, while capitalised row costs still count.

**Evidence** [queries.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L59-L61) `ProjectCostQueries.material_cost`; [queries.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L154-L157) `ProjectCostQueries.stock_value_consumed`; [queries.py L159–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L159-L174) `ProjectCostQueries.stock_consumption_entries`; [queries.py L176–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L176-L190) `ProjectCostQueries.stock_entry_capitalised_cost`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`

**Tests cited** `TestProject.test_stock_delivered_for_the_project_is_consumed_material`, `TestProject.test_manufactured_stock_is_counted_once`

---

<a id="e-projects-146"></a>

### E-PROJECTS-146 · Billed amount of a project

`calculation` · trigger `called-by:Project.update_costing and costing tab` · applies to Sales Invoice, Project · confidence high

The billed amount is the sum of `base_net_amount` of Sales Invoice item rows of two kinds: submitted rows that name the project themselves, and rows whose project is null or an empty string on submitted invoices whose header names the project. Returns are included with their sign, amounts are in company currency and net of tax, and the monthly split uses the invoice's `posting_date`.

**Evidence** [queries.py L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L63-L71) `ProjectCostQueries.billed_amount`; [queries.py L192–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L192-L204) `ProjectCostQueries.billed_items`

**Tests cited** `TestProjectCosting.test_costing_matches_the_stored_totals`

---

<a id="e-projects-147"></a>

### E-PROJECTS-147 · Sales order value of a project

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Sales Order, Project · confidence high

The contract value is the sum of `base_net_amount` of submitted Sales Order item rows that name the project, plus rows whose project is null or an empty string on submitted orders whose header names it. No order status is excluded and nothing is rounded.

**Evidence** [queries.py L80–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L80-L84) `ProjectCostQueries.sales_order_amount`; [queries.py L86–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L86-L99) `ProjectCostQueries.ordered_items`

**Tests cited** `TestProject.test_sales_amount_follows_sales_order_row_project`

---

<a id="e-projects-148"></a>

### E-PROJECTS-148 · Expense claim cost of a project

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Expense Claim, Project · confidence high

With the HR application installed, expense cost is the sum of `sanctioned_amount` of rows of submitted Expense Claims whose own project, or the claim's project when the row's is empty, is this project.

**Evidence** [queries.py L73–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L73-L78) `ProjectCostQueries.expense_claim_cost`; [queries.py L206–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L206-L217) `ProjectCostQueries.expense_claim_rows`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-149"></a>

### E-PROJECTS-149 · Summing by month

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Project · confidence high

An amount is summed either as one total (0 when nothing matches) or grouped by year and month of the posting date into keys of the form year-month. Two such results are added or, with sign -1, subtracted month by month, a month missing from one side counting as 0.

**Evidence** [queries.py L242–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L242-L256) `sum_amount`; [queries.py L259–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L259-L269) `combine`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-150"></a>

### E-PROJECTS-150 · Project activity summary on load and print

`report` · trigger `called-by:Project.onload and before_print` · applies to Project · confidence high

When a Project is loaded into the form, and again before it is printed, the `hours` of its Timesheet Detail rows are summed per `activity_type`, ordered by total hours descending, and attached to the document as `activity_summary`. Draft and submitted rows count (`docstatus` below 2). The query applies no Timesheet permission filtering.

**Open questions**

- No consumer of `activity_summary` was found in this application's scripts; a print format could use it.

**Evidence** [project.py L96–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L96-L107) `Project.onload`; [project.py L109–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L109-L110) `Project.before_print`

---

<a id="e-projects-151"></a>

### E-PROJECTS-151 · Project validation sequence and date order

`validation` · trigger `validate` · applies to Project · confidence medium

Validating a Project, on creation and on every later save, first checks the template, then (only for an already saved project) adjusts user access, then sends welcome emails, recalculates the costing totals and then percent complete and status, and finally checks that `expected_end_date` is not earlier than `expected_start_date` and `actual_end_date` not earlier than `actual_start_date`. Each date check is skipped when either date is empty, and equal dates are accepted. A new project gets its user access after insertion instead. The actual dates checked are the ones the costing step has just recalculated from time logs.

**Refused when**

- The save is refused when the expected end date is earlier than the expected start date.
- The save is refused when the actual end date is earlier than the actual start date.

**Porting notes**

- When the HR application is installed it replaces the costing and margin steps and adds a further validate hook on Project (see the H-CLAIMS-LIFECYCLE rules).

**Evidence** [project.py L112–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L112-L120) `Project.validate`; [document.py L2272–2296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2296) `Document.validate_from_to_dates`

---

<a id="e-projects-152"></a>

### E-PROJECTS-152 · Disabled project template is refused

`validation` · trigger `validate` · applies to Project · confidence high

When `project_template` is set and has changed, and that template is `disabled`, the save is refused. An unchanged template that was disabled later is accepted.

**Refused when**

- Refused when a newly chosen project template is disabled.

**Evidence** [project.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L122-L128) `Project.validate_project_template`

**Tests cited** `TestProjectTemplate.test_disabled_template_is_refused_for_projects`

---

<a id="e-projects-153"></a>

### E-PROJECTS-153 · Creating tasks from a project template

`automation` · trigger `called-by:Project.after_insert` · applies to Project, Task, Project Template · confidence medium

Right after a project is inserted, tasks are generated only when it has a `project_template` and no Task of any status yet names the project. A missing `expected_start_date` becomes today and a missing `project_type` is taken from the template. These two values are only assigned to the in-memory document: the method does not write them to the database, and the insert has already stored the row. One task is created for each template task row, in row order, then parent links and dependencies are mapped and tasks moved by holidays are rescheduled.

**Open questions**

- The defaulted `expected_start_date` and `project_type` appear not to be persisted unless the caller saves the project again; no later write was found.

**Evidence** [project.py L130–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L130-L155) `Project.copy_from_template`; [project.py L272–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L272-L273) `Project.after_insert`; [document.py L750–765](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L750-L765) `Document.insert`

**Tests cited** `TestProject.test_project_from_template_without_holiday_list`, `TestProject.test_deleted_template_tasks_are_not_recreated_on_save`

---

<a id="e-projects-154"></a>

### E-PROJECTS-154 · Fields of a task created from a template

`defaulting` · trigger `called-by:Project.copy_from_template` · applies to Task · confidence high

Each new task is inserted as a normal Task, with the user's permissions and the Task's own validations and update events, with status Open, the project, the template task's `subject`, `description`, `task_weight`, `type`, `issue`, `is_group`, `color`, `priority`, `expected_time` and `is_milestone`, `template_task` naming its source, and computed expected start and end dates. Parent and dependency links are not set at this point.

**Evidence** [project.py L157–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L157-L175) `Project.create_task_from_template`

**Tests cited** `TestProject.test_template_task_copies_expected_time_and_milestone`

---

<a id="e-projects-155"></a>

### E-PROJECTS-155 · Template task dates and holidays

`calculation` · trigger `called-by:Project.create_task_from_template` · applies to Task, Project · confidence high

A task's expected start is the project's `expected_start_date` plus the template task's `start` days, and its expected end is that holiday-adjusted start plus `duration` days. Each of the two dates is moved forward one day at a time while it is a full-day holiday in the project's `holiday_list`, or else in the company's `default_holiday_list`. Half-day holidays do not move a date, and with neither list no date moves. Days inside the duration are counted as calendar days.

**Formula**

start = first non-holiday on or after expected_start_date + start; end = first non-holiday on or after start + duration

**Evidence** [project.py L177–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L177-L180) `Project.calculate_start_date`; [project.py L182–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L182-L184) `Project.calculate_end_date`; [project.py L186–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L186-L192) `Project.update_if_holiday`; [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`

**Tests cited** `TestProject.test_holiday_on_template_task_moves_its_dependent`, `TestProject.test_project_from_template_without_holiday_list`

---

<a id="e-projects-156"></a>

### E-PROJECTS-156 · Template parents before dependencies

`automation` · trigger `called-by:Project.copy_from_template` · applies to Task · confidence high

All parent links are set before any dependency, so saving a dependency never moves a task's own group. For a created task whose template task has a `parent_task` and which has no parent yet, the copy made from that template parent is looked up; the group is first extended to cover the child's `exp_end_date`, then the child is reloaded, given the copy as `parent_task` and saved. When the template parent was not itself copied, the task is left without a parent.

**Evidence** [project.py L194–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L194-L199) `Project.dependency_mapping`; [project.py L233–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L233-L241) `Project.check_for_parent_tasks`

**Tests cited** `TestProject.test_project_template_having_parent_child_tasks`, `TestProject.test_child_task_dependency_does_not_move_its_group`

---

<a id="e-projects-157"></a>

### E-PROJECTS-157 · Extending a group task to cover a child

`calculation` · trigger `called-by:Project.check_for_parent_tasks` · applies to Task · confidence high

When the child's end date and the group's `exp_end_date` are both present and the child's is later (compared as dates), the group is reloaded, its own parent among the newly created tasks is extended first (recursively), and then the group's `exp_end_date` is set to the child's end date and the group is saved. Otherwise nothing changes.

**Evidence** [project.py L243–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L243-L254) `Project.extend_group_to_cover`

**Tests cited** `TestProject.test_holiday_under_child_task_extends_its_groups`, `TestProject.test_nested_group_after_its_child_keeps_its_dependency`

---

<a id="e-projects-158"></a>

### E-PROJECTS-158 · Copying template dependencies

`automation` · trigger `called-by:Project.dependency_mapping` · applies to Task · confidence high

For a template task with dependencies, each predecessor that was also copied from the template is added to the new task's `depends_on` unless already present; predecessors without a copy are skipped. The task is saved only when a row was added.

**Evidence** [project.py L216–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L216-L231) `Project.check_depends_on_value`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-159"></a>

### E-PROJECTS-159 · Rescheduling successors of holiday-shifted tasks

`automation` · trigger `called-by:Project.copy_from_template` · applies to Task · confidence high

After all links are mapped, each created task's expected start and end are compared with the plain template arithmetic (project expected start plus `start` days, then plus `duration` days, ignoring holidays). When either differs, whatever moved it (a holiday shift or a group extension), the task is reloaded and its dependent tasks are rescheduled by the Task's own rescheduling.

**Evidence** [project.py L201–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L201-L211) `Project.reschedule_tasks_moved_by_holidays`

**Tests cited** `TestProject.test_holiday_on_template_task_moves_its_dependent`

---

<a id="e-projects-160"></a>

### E-PROJECTS-160 · Actions after a project is created

`automation` · trigger `called-by:after_insert` · applies to Project, Sales Order · confidence high

After a project is inserted, the template tasks are created first. If the project names a `sales_order`, that order's header `project` is then written directly to this project, replacing any earlier value and without the order's validations; the project's `total_sales_amount` is recalculated from the submitted order rows counting toward it and stored. Finally every listed user is given access to the project. Changing `sales_order` on a later save does not run these steps.

**Evidence** [project.py L272–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L272-L278) `Project.after_insert`; [project.py L420–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L420-L421) `Project.update_sales_amount`; [queries.py L94–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L94-L99) `ProjectCostQueries.ordered_items`

**Tests cited** `TestProject.test_project_from_sales_order_has_its_sales_amount`, `TestProject.test_project_linking_with_sales_order`

---

<a id="e-projects-161"></a>

### E-PROJECTS-161 · Deleting a project unlinks sales orders

`state` · trigger `on_trash` · applies to Project, Sales Order · confidence high

Deleting a project writes an empty `project` into the header of every Sales Order that names it, whatever the order's status, directly and without the order's validations. Project values on Sales Order item rows are not changed by this step.

**Evidence** [project.py L280–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L280-L281) `Project.on_trash`

---

<a id="e-projects-162"></a>

### E-PROJECTS-162 · Renaming a duplicated project

`naming` · trigger `called-by:after_rename` · applies to Project · confidence high

After a Project is renamed, when its old name equals the value of `copied_from`, that field is rewritten to the new name directly in the database. Otherwise nothing happens. Projects that merely point to the renamed project through `copied_from` are not updated by this method.

**Open questions**

- No code that fills `copied_from` was found in the package.

**Evidence** [project.py L426–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L426-L428) `Project.after_rename`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-163"></a>

### E-PROJECTS-163 · Completing a project without tasks and manual percent

`state` · trigger `validate; called-by:Project.update_project` · applies to Project · confidence high

Percent complete is derived first by a special rule: a project whose status is Completed and that has no Task of any kind is switched to the Manual method with 100 percent. With the Manual method, a Completed project gets 100 percent, and otherwise a value below 0 or above 100 is refused. A manual project then stops there, so its status is never changed automatically and the hand-set completion check does not apply to it.

**Refused when**

- Refused when a manual percent complete is below 0 or above 100.

**Evidence** [project.py L283–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L283-L296) `Project.update_percent_complete`; [project.py L118–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L118-L118) `Project.validate`; [project.py L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L268-L268) `Project.update_project`

**Tests cited** `TestProject.test_project_having_no_tasks_complete`, `TestProject.test_percent_complete_manual`

---

<a id="e-projects-164"></a>

### E-PROJECTS-164 · Percent complete from tasks

`calculation` · trigger `validate` · applies to Project, Task · confidence high

For a non-manual project the value is 0 when no Task names the project. With the Task Completion method (or an empty method) it is the number of the project's tasks with status Completed or Cancelled over all its tasks, times 100. With Task Progress or Task Weight it is the weighted average progress. The result is exactly 100 when nothing counted is unfinished, and otherwise the value rounded to 2 decimals and capped at 99.99. The percentage is recalculated even for a project that is Cancelled or On hold.

**Formula**

percent = finished / total * 100; unfinished result = min(round(percent, 2), 99.99)

**Evidence** [project.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L298-L317) `Project.update_percent_complete`; [project.py L481–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L481-L486) `round_percent_complete`

**Tests cited** `TestProject.test_percent_complete_counts_cancelled_tasks_and_zero_weights`, `TestProject.test_unfinished_task_does_not_round_project_to_completed`

---

<a id="e-projects-165"></a>

### E-PROJECTS-165 · Weighted task progress

`calculation` · trigger `called-by:update_percent_complete` · applies to Task · confidence high

This applies under the Task Progress and Task Weight methods, when the project has at least one task. Completed and Cancelled tasks count as progress 100 and others use their `progress` (missing as 0). Weights are each task's `task_weight` (missing as 0) only for the Task Weight method when the weights do not total zero; otherwise every task weighs 1. A task counts as unfinished when its weight is non-zero and its progress is below 100, so an open task with progress 100 counts as finished and an unfinished task of zero weight does not hold the project open.

**Formula**

weighted progress = sum(progress * weight) / sum(weight)

**Evidence** [project.py L340–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L340-L361) `Project.get_task_progress`; [project.py L315–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L315-L317) `Project.update_percent_complete`

**Tests cited** `TestProject.test_percent_complete_counts_cancelled_tasks_and_zero_weights`

---

<a id="e-projects-166"></a>

### E-PROJECTS-166 · Automatic project status

`state` · trigger `validate` · applies to Project · confidence high

For a non-manual project whose status is not Cancelled or On hold, after the hand-set completion check the status becomes Completed when percent complete equals 100 and Open otherwise. A project that was already Completed therefore reopens when its tasks are no longer all done. A new project saved as Completed with unfinished tasks is not refused but silently set to Open.

**Evidence** [project.py L319–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L319-L324) `Project.update_percent_complete`; [project.py L328–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L328-L330) `Project.validate_completed_status`

**Tests cited** `TestProject.test_on_hold_project_keeps_status`

---

<a id="e-projects-167"></a>

### E-PROJECTS-167 · Manual completion with unfinished tasks is refused

`validation` · trigger `validate` · applies to Project · confidence high

When an already saved, non-manual project whose stored status is not Completed is saved with status Completed while its recalculated percent complete is below 100, the save is refused. A new project, or one that was already Completed, is not checked.

**Conditions**

- The project exists and was not Completed before this save.
- The percent complete method is not Manual.

**Refused when**

- Refused when tasks are not all done; the user is told to complete or cancel them first.

**Evidence** [project.py L326–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L326-L338) `Project.validate_completed_status`; [project.py L291–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L291-L292) `Project.update_percent_complete`

**Tests cited** `TestProject.test_completed_status_is_refused_until_tasks_are_done`

---

<a id="e-projects-168"></a>

### E-PROJECTS-168 · Recalculation triggered by tasks and timesheets

`automation` · trigger `called-by:Task.update_project, Task.update_previous_project and Timesheet.update_task_and_project` · applies to Project · confidence high

The refresh called from tasks and timesheets recalculates percent complete (and with it the automatic status) and then the costing totals, and writes the project row directly, without running project validation. A Task triggers it for its project unless the task is flagged `from_project`, and also for its previous project when the project of the task has changed. A Timesheet calls it on each affected project and then also saves that project ignoring permissions, which runs validation. The refresh does not recalculate the consumed material cost; the margin uses the stored value.

**Evidence** [project.py L266–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L266-L270) `Project.update_project`; [task.py L424–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L424-L426) `Task.update_project`; [task.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L428-L431) `Task.update_previous_project`; [timesheet.py L259–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L259-L262) `Timesheet.update_task_and_project`; [project.py L388–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L388-L391) `Project.update_costing`; [project.py L397–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L397-L397) `Project.calculate_gross_margin`

---

<a id="e-projects-169"></a>

### E-PROJECTS-169 · Time and billing totals stored on a project

`calculation` · trigger `validate; called-by:Project.update_project and update_costing_and_billing` · applies to Project, Timesheet · confidence high

From submitted (`docstatus` 1) Timesheet Detail rows that name the project: `actual_start_date` becomes the earliest `from_time`, `actual_end_date` the latest `to_time`, `actual_time` the sum of `hours`, `total_costing_amount` the sum of `base_costing_amount` and `total_billable_amount` the sum of `base_billing_amount`. With no such rows these five fields are written as empty, and nothing is rounded. Purchase cost, sales amount and billed amount are then recalculated, followed by gross margin; consumed material cost is not recalculated by this step.

**Porting notes**

- The HR application overrides this method (see H-CLAIMS-LIFECYCLE rules).

**Evidence** [project.py L363–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L363-L391) `Project.update_costing`; [project.py L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L117-L117) `Project.validate`; [project.py L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L269-L269) `Project.update_project`; [project.py L1094–1094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1094-L1094) `update_costing_and_billing`

**Tests cited** `TestProject.test_project_total_costing_and_billing_amount`

---

<a id="e-projects-170"></a>

### E-PROJECTS-170 · Purchase, sales, billed and material totals

`calculation` · trigger `called-by:Project.update_costing, Project.after_insert, update_purchase_cost, update_consumed_material_cost, update_costing_and_billing and Sales Invoice or Sales Order project refresh` · applies to Project · confidence high

`total_purchase_cost`, `total_sales_amount`, `total_billed_amount` and `total_consumed_material_cost` are each replaced by the result of the corresponding project cost query (purchase cost, sales order amount, billed amount and material cost), computed afresh from the booked documents and not adjusted incrementally. Each method only sets the field in memory; the caller decides how it is stored.

**Evidence** [project.py L417–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L417-L418) `Project.update_purchase_costing`; [project.py L420–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L420-L421) `Project.update_sales_amount`; [project.py L423–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L423-L424) `Project.update_billed_amount`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`

---

<a id="e-projects-171"></a>

### E-PROJECTS-171 · Gross margin of a project

`calculation` · trigger `called-by:Project.update_costing, Project.db_set_cost and Sales Invoice project refresh` · applies to Project · confidence high

Gross margin is billed amount less the sum of timesheet costing, purchase cost and consumed material cost, each missing value as 0. The margin percentage is margin over billed amount times 100 when billed amount is non-zero (including a negative one), and 0 otherwise. Neither figure is rounded here, and expense claims are not part of this calculation.

**Porting notes**

- The HR application overrides this calculation to add expense claims (see H-CLAIMS-LIFECYCLE rules).

**Formula**

gross_margin = total_billed_amount - (total_costing_amount + total_purchase_cost + total_consumed_material_cost)

**Evidence** [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`

---

<a id="e-projects-172"></a>

### E-PROJECTS-172 · Welcome email to new project users

`integration` · trigger `validate` · applies to Project · confidence high

On every validation, each project user row whose `welcome_email_sent` equals 0 and whose User is enabled and has an email address is sent an invitation linking to the project (labelled with `project_name` and the project name), at the email stored on the User, and the row flag is set to 1, to be stored with the save. Users that are disabled or have no email keep the flag at 0 and are tried again on the next save.

**Evidence** [project.py L430–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L430-L450) `Project.send_welcome_email`; [project.py L116–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L116-L116) `Project.validate`

---

<a id="e-projects-173"></a>

### E-PROJECTS-173 · Sharing the project with its users

`permission` · trigger `validate` · applies to Project · confidence high

After a project is inserted, every user listed in `users` gets a document share. On later saves (during validation), users removed from the list have their share removed when they hold one, and newly added users get one; users who stay are not touched, so a share removed by hand is not restored. A share added this way grants read only. The framework requires the saving user to be allowed to share the project, or the grant is refused.

**Porting notes**

- Shares are changed during validation of an existing project, before the row is written.

**Evidence** [project.py L465–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L465-L478) `Project.control_access_for_project_users`; [project.py L453–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L453-L459) `Project.control_access_for_project_users.revoke_access_for_project_users`; [project.py L461–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L461-L463) `Project.control_access_for_project_users.grant_access_for_project_users`; [project.py L278–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L278-L278) `Project.after_insert`; [project.py L114–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L114-L115) `Project.validate`; [share.py L60–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L60-L81) `add_docshare`

**Tests cited** `TestProject.test_new_project_grants_access_to_its_users`, `TestProject.test_adding_and_removing_project_user_updates_access`

---

<a id="e-projects-174"></a>

### E-PROJECTS-174 · Timeline data for a project

`report` · trigger `api:framework timeline data (get_timeline_data)` · applies to Project · confidence high

The activity heatmap takes the draft and submitted Timesheet Detail rows of the project (`docstatus` below 2) whose `from_time` is later than one year before today, groups them by calendar day, and returns for each day a row count keyed by the Unix timestamp of a `from_time` in that day. No Timesheet permission filtering is applied.

**Evidence** [project.py L489–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L489-L502) `get_timeline_data`; [notifications.py L308–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/notifications.py#L308-L309) `_get_linked_document_counts`

---

<a id="e-projects-175"></a>

### E-PROJECTS-175 · Website portal project list

`permission` · trigger `called-by:website project list (get_list_context)` · applies to Project · confidence high

The portal list returns distinct projects with the `PORTAL_LIST_FIELDS`, paged (20 by default) and ordered by creation. For a website user other than Guest who is linked to customers, a filter on those customers is added and record permissions are ignored; all other users get the normal permission-filtered list. A search text is matched with OR against those search fields of Project that are the name or of type Data, Text, Small Text or Text Editor, which in practice excludes its Link and Select search fields; when the document type has no search fields the name is matched instead. The portal context turns on sidebar and search, hides breadcrumbs, sets the title and uses this function as its list source.

**Porting notes**

- Customer filtering skips permission checks; the access rule is the customer link itself.

**Evidence** [project.py L505–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L505-L548) `get_project_list`; [project.py L551–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L551-L567) `get_list_context`; [project.json L706–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L706-L706) `<module>`; [hooks.py L258–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L258-L258) `<module>`; [hooks.py L275–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L275-L275) `<module>`; [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-176"></a>

### E-PROJECTS-176 · User search for project members

`permission` · trigger `api:erpnext.projects.doctype.project.project.get_users_for_project` · applies to Project User · confidence high

The user picker for project members returns enabled users other than Guest and Administrator whose search field or full name contains the typed text, subject to the user's match conditions and any filters passed by the caller, with paging. Each row carries the User name and the first, middle and last names joined by spaces. Rows are ordered by the position of the text in the name, then by its position in the full name, then by `idx` descending, name and full name. For this ranking percent signs are removed from the typed text, and a name (or full name) that does not contain it ranks as position 99999, after every match.

**Evidence** [project.py L570–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L570-L595) `get_users_for_project`; [project.py L574–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L574-L594) `get_users_for_project`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-177"></a>

### E-PROJECTS-177 · Project cost center lookup

`permission` · trigger `api:erpnext.projects.doctype.project.project.get_cost_center_name` · applies to Project · confidence high

Returns the project's `cost_center` to users with select permission on that project; others are refused.

**Refused when**

- Refused without select permission on the project.

**Evidence** [project.py L598–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L598-L601) `get_cost_center_name`

---

<a id="e-projects-178"></a>

### E-PROJECTS-178 · Projects that collect progress

`report` · trigger `called-by:progress reminders` · applies to Project · confidence high

Reminder jobs consider only projects with `collect_progress` 1, status Open and the frequency being processed.

**Evidence** [project.py L719–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L719-L726) `get_projects_for_collect_progress`

---

<a id="e-projects-179"></a>

### E-PROJECTS-179 · Hourly progress request

`automation` · trigger `scheduler:hourly` · applies to Project · confidence high

Every hour, each Open project that collects progress with Hourly frequency is sent an update request when the current time lies in its window from `from_time` to `to_time`. Both ends are inclusive, and a window whose start is after its end wraps past midnight. There is no check for requests already sent, so every hourly run inside the window creates a new request.

**Open questions**

- How an empty `from_time` or `to_time` is read depends on the framework's time conversion.

**Evidence** [project.py L604–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L604-L610) `hourly_reminder`; [project.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L613-L618) `is_now_between`; [hooks.py L552–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L552-L555) `<module>`; [project.py L719–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L719-L726) `get_projects_for_collect_progress`

**Tests cited** `TestProject.test_hourly_reminder_is_sent_only_within_the_time_window`

---

<a id="e-projects-180"></a>

### E-PROJECTS-180 · Daily, twice daily and weekly progress requests

`automation` · trigger `scheduler:hourly_maintenance` · applies to Project · confidence high

The hourly maintenance job runs the daily, twice daily and weekly reminders in that order. A Daily project gets one request when at least one is due for `daily_time_to_send`. A Twice Daily project gets as many requests as are due for `first_email` and `second_email`, so two can be sent in one run. A Weekly project is considered only when today's weekday name equals `day_to_send`, and gets one request when one is due for `weekly_time_to_send`.

**Evidence** [project.py L621–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L621-L624) `project_status_update_reminder`; [project.py L627–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L627-L633) `daily_reminder`; [project.py L636–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L636-L641) `twice_daily_reminder`; [project.py L644–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L644-L654) `weekly_reminder`; [hooks.py L557–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L565) `<module>`

**Tests cited** `TestProject.test_twice_daily_reminder_waits_for_the_second_time`, `TestProject.test_twice_daily_reminder_sends_both_overdue_updates`

---

<a id="e-projects-181"></a>

### E-PROJECTS-181 · How many requests are due today

`calculation` · trigger `called-by:progress reminders` · applies to Project Update · confidence high

The number of requests due is the count of the given send times that are at or before the current time, minus the number of Project Update records of the project dated today (of any status and however they were created), never below 0.

**Formula**

due = max(times already passed - updates today, 0)

**Evidence** [project.py L657–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L657-L661) `get_due_project_updates`

---

<a id="e-projects-182"></a>

### E-PROJECTS-182 · Sending a progress request

`integration` · trigger `called-by:progress reminders` · applies to Project Update, Project · confidence high

Nothing happens when today is a full-day holiday in the project's own `holiday_list` (no company default is consulted) or the project has no user rows. Otherwise a Project Update is inserted with the project, today's date, the current time, `sent` 0 and its own naming series. Each user row whose User is enabled then gets a copy at the row's `email`, with replies directed to the default incoming email account. The Project Update is created even when no user is enabled.

**Evidence** [project.py L729–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L729-L751) `send_project_update_email_to_users`; [project.py L1052–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1052-L1053) `get_users_email`; [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`

---

<a id="e-projects-183"></a>

### E-PROJECTS-183 · One copy of a request per recipient

`integration` · trigger `called-by:send_project_update_email_to_users` · applies to Project Update · confidence high

For each recipient a sent Communication with the project's `subject` and `message` is created ignoring permissions, its links are removed so it stays off the timeline, and an email referencing the Project Update is sent with that message id, so a reply can be matched to the recipient.

**Evidence** [project.py L754–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L754-L784) `send_project_update_copy`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-184"></a>

### E-PROJECTS-184 · Collecting replies into the project update

`automation` · trigger `scheduler:hourly_maintenance` · applies to Project Update · confidence high

For every Project Update dated today with `sent` 0, the replies not yet listed are appended to its `users` rows, and the document is saved ignoring permissions only when there are new ones. A reply is new when the count of identical user and status text pairs exceeds what is already stored. Updates dated earlier are no longer scanned, so a reply that arrives after that day is not collected.

**Evidence** [project.py L787–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L787-L794) `collect_project_status`; [project.py L797–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L797-L806) `get_uncollected_replies`; [hooks.py L557–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L565) `<module>`

**Tests cited** `TestProjectUpdate.test_replies_are_collected_once`

---

<a id="e-projects-185"></a>

### E-PROJECTS-185 · Which replies count and their content

`validation` · trigger `called-by:get_uncollected_replies` · applies to Project Update · confidence high

Received emails of type Communication linked to the update are read oldest first. Per-recipient copies are found from queued emails of the update whose Communication has no reference document. When such copies exist, only a direct reply (`in_reply_to`) to a copy, sent from that copy's recipient address ignoring case, is credited; when none exist the sender is credited. The author must match the email of a User who is listed on the project. The stored row holds the user, full name, image and the reply part of the text (or the full content when that is empty), converted from markdown, sanitised and with links made clickable.

**Evidence** [project.py L809–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L809-L848) `get_project_update_replies`; [project.py L851–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L851-L872) `get_sent_copies`; [project.py L875–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L875-L883) `get_reply_author`

**Tests cited** `TestProjectUpdate.test_reply_from_someone_other_than_the_copy_recipient_is_skipped`, `TestProjectUpdate.test_reply_to_an_earlier_reply_is_skipped`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-186"></a>

### E-PROJECTS-186 · Daily project summary email

`automation` · trigger `scheduler:daily_maintenance` · applies to Project Update · confidence high

Each day, for every Project Update dated yesterday with `sent` 0, the rows collected in `users` are emailed with the daily summary template to the enabled project users, and the update is then marked `sent` 1. The email goes out even when no reply was collected, and no holiday check is made.

**Evidence** [project.py L886–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L886-L905) `send_project_status_email_to_users`; [project.py L1052–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1052-L1053) `get_users_email`; [hooks.py L568–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L568-L582) `<module>`

---

<a id="e-projects-187"></a>

### E-PROJECTS-187 · Periodic refresh of project totals

`automation` · trigger `scheduler:daily_maintenance` · applies to Project · confidence high

The daily job does nothing when Selling Settings `sales_update_frequency` is Each Transaction, or when it is Monthly and today is not day 1; for Daily (the default) it runs every day. It loads and saves every project whose status is not Cancelled, which reruns validation: costing totals, percent complete, automatic status and unsent welcome emails. Consumed material cost is not recalculated by that save. No error handling isolates one project from the next, so a refusal on one stops the rest.

**Settings**

- Selling Settings `sales_update_frequency` (default Daily; options Monthly, Each Transaction, Daily).

**Evidence** [project.py L908–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L908-L917) `update_project_sales_billing`; [hooks.py L568–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L568-L582) `<module>`; [selling_settings.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L122-L128) `<module>`; [project.py L116–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L116-L118) `Project.validate`

---

<a id="e-projects-188"></a>

### E-PROJECTS-188 · Duplicating a project

`automation` · trigger `api:erpnext.projects.doctype.project.project.create_duplicate_project` · applies to Project · confidence high

The POST method `create_duplicate_project` copies a saved project under a new name supplied by the caller. The user must be able to read the source project. The document sent by the caller is copied with all field values kept, including those marked not to be copied such as status, percent complete, customer and `sales_order`. The supplied name becomes `project_name`; it does not remain the record name, because inserting assigns a new name from the naming series. The copy is inserted with `project_template` blank so that no template tasks are created, the source tasks are then copied, and the template link is written back directly. Because `sales_order` is carried over, the insert also links that Sales Order to the copy ([E-PROJECTS-160](/kb/rules/e-projects-2/#e-projects-160)).

**Refused when**

- Refused when the sent project has no record name, that is, it was never saved.
- Refused when the user may not read the source project.
- Refused when the new name equals the source project's record name.

**Evidence** [project.py L664–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L664-L690) `create_duplicate_project`; [project.py L665–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L665-L690) `create_duplicate_project`; [document.py L4044–4081](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4044-L4081) `copy_doc`; [naming.py L159–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L159-L160) `set_new_name`; [project.py L274–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L274-L275) `Project.after_insert`; [project.json L114–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L114-L124) `<module>`; [project.json L153–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L153-L159) `<module>`; [project.json L215–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L215-L228) `<module>`; [project.json L234–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L234-L239) `<module>`

**Tests cited** `TestProject.test_create_duplicate_project_links_tasks_to_their_copies`

---

<a id="e-projects-189"></a>

### E-PROJECTS-189 · Copying tasks to a duplicated project

`automation` · trigger `called-by:create_duplicate_project` · applies to Task · confidence high

The source project's tasks are loaded in tree order (`lft`) and each is copied into the new project with all field values kept, including those marked not to be copied such as status, progress and actual figures. Each copy's parent is the copy of the source parent, or empty when that parent is not among the source tasks, and its dependencies are cleared before insertion. In a second pass each copy whose source had dependencies gets them again, pointing to the copy where one exists and to the original task otherwise, and is saved. Inserts and saves use the user's permissions and the Task validations.

**Evidence** [project.py L693–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L693-L716) `copy_tasks`; [document.py L4044–4081](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4044-L4081) `copy_doc`

**Tests cited** `TestProject.test_create_duplicate_project_links_tasks_to_their_copies`, `TestProject.test_create_duplicate_project_detaches_parents_outside_the_project`

---

<a id="e-projects-190"></a>

### E-PROJECTS-190 · Creating a project Kanban board

`automation` · trigger `api:erpnext.projects.doctype.project.project.create_kanban_board_if_not_exists` · applies to Project, Task · confidence high

With read permission on the project, the first Task Kanban Board the user may list whose filters contain `project` equal to this project is returned. Otherwise a new board is created, named after `project_name` with a numeric suffix if that name is taken, with one column for each option of the Task `status` field and filtered to the project; saving it is subject to the framework's permission checks.

**Refused when**

- Refused when the user may not read the project.

**Evidence** [project.py L920–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L920-L932) `create_kanban_board_if_not_exists`; [project.py L935–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L935-L941) `get_project_kanban_board`; [kanban_board.py L695–723](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/kanban_board/kanban_board.py#L695-L723) `quick_kanban_board`

**Tests cited** `TestProject.test_kanban_board_needs_project_read`, `TestProject.test_kanban_board_is_found_by_project_not_by_name`, `TestProject.test_kanban_board_skips_another_users_private_board`

---

<a id="e-projects-191"></a>

### E-PROJECTS-191 · Project task list: access and sort validation

`permission` · trigger `api:erpnext.projects.doctype.project.project.get_project_tasks` · applies to Task, Project · confidence high

The method requires read permission on the project and refuses a `sort_by` that is not a permitted Task field or a `sort_order` other than asc or desc. Defaults are creation ascending, start 0 and 50 rows.

**Refused when**

- Refused without read permission on the project.
- Refused for an unsortable field or an invalid direction.

**Evidence** [project.py L944–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L944-L963) `get_project_tasks`

---

<a id="e-projects-192"></a>

### E-PROJECTS-192 · Project task list: ordering and search

`report` · trigger `api:erpnext.projects.doctype.project.project.get_project_tasks` · applies to Task · confidence high

Only tasks of the project that the user may read are returned (templates included), with name, subject, status, priority, assignees, expected dates and progress. Rows with an empty sort value (null, or an empty string for fields that are not numeric or date-time) come last in both directions. A Select field sorts by the position of its option. Ties follow creation order, and a search text matches part of the subject or name. The page is given by `start` and `page_length`. The sortable fields are the Task fields the user is permitted to read, less the framework's optional system fields; both this check and the project read check come before the query (see [E-PROJECTS-191](/kb/rules/e-projects-2/#e-projects-191)).

**Refused when**

- Refused when the user may not read the project.
- Refused when `sort_by` is not a permitted Task field or `sort_order` is neither asc nor desc.

**Evidence** [project.py L965–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L965-L1001) `get_project_tasks`; [project.py L959–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L959-L963) `get_project_tasks`

**Tests cited** `TestProject.test_tasks_tab_sorts_priority_and_status_by_their_options`

---

<a id="e-projects-193"></a>

### E-PROJECTS-193 · Setting the status of a project and its tasks

`state` · trigger `api:erpnext.projects.doctype.project.project.set_project_status` · applies to Project, Task · confidence high

The POST method accepts only Completed or Cancelled and requires write permission on the project. Every task not already in that status is set to it, predecessors first, saved ignoring permissions with rescheduling suppressed, and then the project itself is saved with the status.

**Refused when**

- Refused for any other status.
- Refused without write permission.

**Evidence** [project.py L1004–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1004-L1022) `set_project_status`

**Tests cited** `TestProject.test_set_project_status_completes_tasks_in_dependency_order`

---

<a id="e-projects-194"></a>

### E-PROJECTS-194 · Task order for bulk status changes

`calculation` · trigger `called-by:set_project_status` · applies to Task · confidence high

The tasks of the project whose status differs from the target status are ordered topologically so that each comes after the tasks it depends on; predecessors outside that set impose no place in the result. A circular dependency makes the sort raise an error, so the status change fails.

**Porting notes**

- A dependency cycle makes the topological sort raise.

**Open questions**

- The cycle error comes from the standard library sorter and is not turned into a user message here.

**Evidence** [project.py L1025–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1025-L1037) `get_tasks_in_dependency_order`; [project.py L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L5-L5) `<module>`

---

<a id="e-projects-195"></a>

### E-PROJECTS-195 · Default holiday list of a company

`defaulting` · trigger `called-by:no caller found in erpnext or hrms` · applies to Company · confidence high

The holiday list of a company is its `default_holiday_list`. Without a company argument the default company, else the first company, is used. A company without a default list is refused; the message names the default company even when another company was asked for.

**Refused when**

- Refused when the company has no default holiday list.

**Open questions**

- No caller of this function was found.

**Evidence** [project.py L1040–1049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1040-L1049) `get_holiday_list`

---

<a id="e-projects-196"></a>

### E-PROJECTS-196 · Refreshing purchase cost after purchases

`posting` · trigger `called-by:Purchase Invoice and Landed Cost Voucher` · applies to Project, Purchase Invoice, Landed Cost Voucher · confidence high

For each affected project, loaded with a row lock, the purchase cost is recalculated and stored together with the gross margin and margin percentage, without changing the modification time and without validating the project. Purchase Invoices do this on submit and cancel for the projects on their item rows, and Landed Cost Vouchers on submit and cancel for the projects of their receipt rows, only when Buying Settings `project_update_frequency` is Each Transaction (the default).

**Settings**

- Buying Settings `project_update_frequency`

**Evidence** [project.py L1056–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1056-L1060) `update_purchase_cost`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`; [purchase_invoice.py L2156–2157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2156-L2157) `PurchaseInvoice.update_project`; [purchase_invoice.py L1021–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1021-L1022) `PurchaseInvoice.on_submit`; [landed_cost_voucher.py L469–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L469-L475) `LandedCostVoucher.update_project_purchase_cost`; [buying_settings.json L215–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L215-L221) `<module>`; [purchase_invoice.py L2132–2133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2132-L2133) `PurchaseInvoice.on_cancel`; [landed_cost_voucher.py L464–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L464-L467) `LandedCostVoucher.on_cancel`

---

<a id="e-projects-197"></a>

### E-PROJECTS-197 · Refreshing consumed material cost after stock movements

`posting` · trigger `called-by:stock controller and repost` · applies to Project, Stock Ledger Entry · confidence high

Stock Entries and Delivery Notes on submit and cancel, and Sales Invoices that update stock on submit and cancel, refresh the consumed material cost and gross margin of every project named on their header or item rows, with no settings gate. Each project is loaded with a row lock and stored without validation or a change of modification time. After a valuation repost, the projects of the reposted voucher numbers are read from stock ledger entries of the consumption voucher types (in batches of 1000 numbers) and refreshed the same way.

**Evidence** [project.py L1063–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1063-L1067) `update_consumed_material_cost`; [project.py L1070–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1070-L1086) `update_consumed_material_cost_for_vouchers`; [stock_controller.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2471) `StockController.update_project_consumed_material_cost`; [repost_item_valuation.py L685–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L685-L687) `repost`; [stock_entry.py L837–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L837-L837) `StockEntry.on_submit`; [delivery_note.py L539–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L539-L539) `DeliveryNote.on_submit`; [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`

---

<a id="e-projects-198"></a>

### E-PROJECTS-198 · Manual refresh of costing and billing

`automation` · trigger `api:erpnext.projects.doctype.project.project.update_costing_and_billing` · applies to Project · confidence high

With write permission on the project, consumed material cost and all costing totals are recalculated and written directly to the database. Percent complete and status are not recalculated.

**Evidence** [project.py L1089–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1089-L1095) `update_costing_and_billing`

---

<a id="e-projects-199"></a>

### E-PROJECTS-199 · Overview tab data: access, assembly and section errors

`report` · trigger `api:erpnext.projects.doctype.project.project_overview.get_project_overview` · applies to Project · confidence high

`get_project_overview` requires read permission on the project and returns the project name, today's date and one entry per section. A section that raises is logged, returned empty and flagged in `errors` without stopping the others.

**Refused when**

- Refused with a permission error without read access to the project.

**Evidence** [project_overview.py L38–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L38-L42) `get_project_overview`; [project_overview.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L45-L47) `check_access`; [project_overview.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L85-L94) `ProjectOverview.build`; [project_overview.py L57–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L57-L57) `ProjectOverview`

---

<a id="e-projects-200"></a>

### E-PROJECTS-200 · Overview: fields hidden by permission level

`permission` · trigger `called-by:get_project_overview` · applies to Project · confidence high

For users other than Administrator, each of the project fields read for the overview (`PROJECT_FIELDS`) that their permission levels do not allow them to read is blanked before any section is computed, so every section that depends on it behaves as if it were empty. The due-soon horizon is today plus `DUE_SOON_DAYS`.

**Evidence** [project_overview.py L73–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L73-L83) `ProjectOverview.__init__`; [project_overview.py L22–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L22-L34) `<module>`

---

<a id="e-projects-201"></a>

### E-PROJECTS-201 · Overview: which tasks are read

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

The overview reads, without a row limit and respecting user permissions, every task of the project that is not a template (`is_template` 0 and status not Template). The due date is the date of `exp_end_date`, assignees come from `_assign`, a task is closed when Completed or Cancelled, and open tasks are the rest.

**Evidence** [project_overview.py L372–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L372-L401) `ProjectOverview.tasks`; [project_overview.py L368–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L368-L370) `ProjectOverview.open_tasks`

---

<a id="e-projects-202"></a>

### E-PROJECTS-202 · Overview: summary and next milestone

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

The summary says whether the user can read any task of the project, whether there are tasks and all of them are Cancelled, and how many there are. The next milestone is the open task marked `is_milestone` that is due first, undated ones last; it is returned with its subject, due date and days left, which are due date minus today (negative when past, empty without a date). All milestones are met when at least one milestone exists and none is open, so cancelled milestones count as met. The tasks are those of [E-PROJECTS-201](/kb/rules/e-projects-2/#e-projects-201), read in one unpaged query with no explicit order, so milestones tied on due date keep the framework's default list order.

**Evidence** [project_overview.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L96-L102) `ProjectOverview.summary`; [project_overview.py L104–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L104-L114) `ProjectOverview.milestone`; [project_overview.py L228–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L228-L234) `ProjectOverview.milestone_details`; [project_overview.py L375–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L375-L400) `ProjectOverview.tasks`

---

<a id="e-projects-203"></a>

### E-PROJECTS-203 · Overview: overdue and due soon

`state` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

A task is overdue when its due date is before today, except a Pending Review task whose `review_date` is after today. It is due soon when its due date lies from today to the due-soon date, both included. Undated tasks are neither. Days late is today minus the due date.

**Evidence** [project_overview.py L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L303-L309) `ProjectOverview.is_overdue`; [project_overview.py L311–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L311-L312) `ProjectOverview.is_due_soon`; [project_overview.py L330–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L330-L331) `ProjectOverview.days_late`

---

<a id="e-projects-204"></a>

### E-PROJECTS-204 · Overview: blocked tasks

`state` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

An open task is blocked when it depends on a task that is not Completed or Cancelled, ignoring dependencies on its own subtasks (predecessors whose `parent_task` is the task itself).

**Evidence** [project_overview.py L333–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L333-L366) `ProjectOverview.blocked_tasks`

---

<a id="e-projects-205"></a>

### E-PROJECTS-205 · Overview: attention reason and status of open tasks

`state` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

An open task's single attention reason is, in order of priority, Overdue, Blocked, Unassigned (no assignee, group tasks excepted) or Due Soon; otherwise none. Its workflow status shows a stored Overdue as Open, and its displayed open status is Overdue only when the date test says so. Whether a task is blocked follows [E-PROJECTS-204](/kb/rules/e-projects-2/#e-projects-204); the predecessors' status is read without the user's permission filter and whatever project they belong to.

**Evidence** [project_overview.py L264–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L264-L278) `ProjectOverview.attention_reason`; [project_overview.py L290–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L290-L292) `ProjectOverview.open_status`; [project_overview.py L294–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L294-L296) `ProjectOverview.workflow_status`; [project_overview.py L340–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L340-L366) `ProjectOverview.blocked_tasks`

---

<a id="e-projects-206"></a>

### E-PROJECTS-206 · Overview: needs attention list

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

Flagged open tasks are sorted by reason in the order of `ATTENTION_REASONS`, then priority (Urgent, High, Medium, Low, then none), then due date with undated last, then name. The total and the first 10 rows are returned with subject, reason, assignees, due date and days late (0 unless overdue).

**Evidence** [project_overview.py L185–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L185-L205) `ProjectOverview.needs_attention`; [project_overview.py L298–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L298-L301) `ProjectOverview.priority_rank`; [project_overview.py L280–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L280-L288) `ProjectOverview.attention_row`; [project_overview.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L19-L21) `<module>`

---

<a id="e-projects-207"></a>

### E-PROJECTS-207 · Overview: open task, overdue and hours statistics

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

Statistics give the number of open and due-soon tasks, the overdue tasks with the largest days late (0 if none), and hours: logged `actual_time` of the project against the sum of `expected_time` of tasks that are neither Cancelled nor groups. Hours are omitted when `actual_time` is hidden from the user.

**Evidence** [project_overview.py L150–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L150-L155) `ProjectOverview.stats`; [project_overview.py L236–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L236-L241) `ProjectOverview.open_task_stats`; [project_overview.py L243–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L243-L249) `ProjectOverview.overdue_stats`; [project_overview.py L251–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L251-L262) `ProjectOverview.hours_stats`

---

<a id="e-projects-208"></a>

### E-PROJECTS-208 · Overview: delivery result of a finished project

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

Only for a Completed or Cancelled project. It finished on the latest completion date of its Completed tasks (`completed_on`, else the date of last modification), empty when there are none. Days late is that date minus `expected_end_date` (negative when early), empty if either is missing. It reports the status, percent complete rounded to 1 decimal, the counts of total, completed, cancelled and open tasks, the number of completed tasks having both a due date and `completed_on`, and how many of those finished after the due date.

**Evidence** [project_overview.py L157–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L157-L183) `ProjectOverview.delivery`; [project_overview.py L314–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L314-L317) `ProjectOverview.is_closed`; [project_overview.py L319–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L319-L321) `ProjectOverview.can_be_late`; [project_overview.py L323–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L323-L324) `ProjectOverview.finished_late`; [project_overview.py L326–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L326-L328) `ProjectOverview.completed_date`

---

<a id="e-projects-209"></a>

### E-PROJECTS-209 · Overview: loose ends of a finished project

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

For a Completed or Cancelled project, the tasks still open are sorted by priority rank, then due date (undated last), then name. The total and the first `ATTENTION_LIMIT` rows are returned. Each row is labelled with the task's own status (a stored Overdue shown as Open) rather than by the date test, while its days late is still given when the date test says it is overdue.

**Evidence** [project_overview.py L207–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L207-L226) `ProjectOverview.loose_ends`; [project_overview.py L287–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L287-L287) `ProjectOverview.attention_row`; [project_overview.py L296–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L296-L296) `ProjectOverview.workflow_status`

---

<a id="e-projects-210"></a>

### E-PROJECTS-210 · Overview: profitability card

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Project · confidence high

The card uses the stored `total_billed_amount` and `gross_margin` (missing as 0), in the company's default currency. Cost is billed less margin, and the margin percent is `per_gross_margin` rounded to 1 decimal, empty when nothing is billed. The whole card is omitted when any of `MARGIN_FIELDS` is hidden from the user.

**Formula**

cost = total_billed_amount - gross_margin

**Evidence** [project_overview.py L134–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L134-L148) `ProjectOverview.profitability`; [project_overview.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L35-L35) `<module>`

---

<a id="e-projects-211"></a>

### E-PROJECTS-211 · Overview: sections delegated to helpers

`report` · trigger `called-by:ProjectOverview.build` · applies to Project · confidence high

The overview adds the planned-against-completed chart, tasks by status, workload by assignee and unbilled time; the delivery outcome and completed-by-assignee breakdowns are produced only for closed projects and are empty otherwise.

**Evidence** [project_overview.py L116–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L116-L117) `ProjectOverview.planned_vs_completed`; [project_overview.py L119–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L119-L120) `ProjectOverview.tasks_by_status`; [project_overview.py L122–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L122-L123) `ProjectOverview.workload`; [project_overview.py L125–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L125-L126) `ProjectOverview.tasks_by_delivery`; [project_overview.py L128–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L128-L129) `ProjectOverview.completed_by_assignee`; [project_overview.py L131–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L131-L132) `ProjectOverview.unbilled`

---

<a id="e-projects-212"></a>

### E-PROJECTS-212 · Tasks by status breakdown

`report` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

Each task is counted under its stored status when closed, otherwise under its open status with overdue decided by date. Statuses follow the order of `TASK_STATUSES`, custom ones after them alphabetically, only those that occur, each with count and task names, plus the total.

**Evidence** [project_overview_breakdown.py L23–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L23-L24) `TaskBreakdown.__init__`; [project_overview_breakdown.py L26–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L26-L41) `TaskBreakdown.by_status`; [project_overview_breakdown.py L128–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L128-L129) `TaskBreakdown.status`; [project_overview_breakdown.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L12-L12) `<module>`

---

<a id="e-projects-213"></a>

### E-PROJECTS-213 · Open workload by assignee

`report` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

Open non-group tasks are counted per assignee, a shared task once for each, unassigned tasks under no user, with the number overdue. Rows are ordered by open count then overdue count descending, unassigned last.

**Evidence** [project_overview_breakdown.py L43–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L43-L61) `TaskBreakdown.by_assignee`; [project_overview_breakdown.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L131-L133) `TaskBreakdown.workload_tasks`

---

<a id="e-projects-214"></a>

### E-PROJECTS-214 · Tasks by delivery outcome

`report` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

For a Completed or Cancelled project only, each task of the overview (the non-template tasks the user can read, [E-PROJECTS-201](/kb/rules/e-projects-2/#e-projects-201)), group tasks included, gets one outcome: Cancelled; Still Open when not Completed; No Due Date when it lacks a due date or `completed_on`; otherwise Late when completed after the due date and On Time if not. Only outcomes that occur are listed, in the fixed order of `DELIVERY_OUTCOMES`, with counts and task names, plus the total. For any other project status the breakdown is empty ([E-PROJECTS-211](/kb/rules/e-projects-2/#e-projects-211)).

**Evidence** [project_overview_breakdown.py L63–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L63-L77) `TaskBreakdown.by_delivery`; [project_overview_breakdown.py L119–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L119-L126) `TaskBreakdown.outcome`; [project_overview.py L321–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L321-L321) `ProjectOverview.can_be_late`; [project_overview_breakdown.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L13-L13) `<module>`; [project_overview.py L125–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L125-L126) `ProjectOverview.tasks_by_delivery`; [project_overview.py L315–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L315-L317) `ProjectOverview.is_closed`; [project_overview.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L17-L17) `<module>`; [project_overview.py L372–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L372-L401) `ProjectOverview.tasks`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-projects-215"></a>

### E-PROJECTS-215 · Completed tasks by the people who did them

`report` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

For a Completed or Cancelled project only ([E-PROJECTS-211](/kb/rules/e-projects-2/#e-projects-211)), the overview's Completed non-group tasks (from the non-template tasks the user can read, [E-PROJECTS-201](/kb/rules/e-projects-2/#e-projects-201)) are counted per person. The people are the current assignees plus those on all ToDos for the task that are not Cancelled (completion empties the assignment field). A task with nobody counts under no user. Rows order by completed descending then late ascending, unassigned last.

**Evidence** [project_overview_breakdown.py L79–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L79-L100) `TaskBreakdown.by_completer`; [project_overview_breakdown.py L102–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L102-L117) `TaskBreakdown.assignees`; [project_overview.py L128–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L128-L129) `ProjectOverview.completed_by_assignee`; [project_overview.py L315–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L315-L317) `ProjectOverview.is_closed`; [project_overview.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L17-L17) `<module>`; [project_overview.py L372–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L372-L401) `ProjectOverview.tasks`

---

<a id="e-projects-216"></a>

### E-PROJECTS-216 · Planned against completed: when the chart is empty

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

Only the method and an empty list of points are returned when `percent_complete_method` is Manual, the project status is Cancelled, or every task is Cancelled (which includes having no tasks).

**Evidence** [project_overview_progress.py L27–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L27-L31) `PlannedVsCompleted.__init__`; [project_overview_progress.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L33-L40) `PlannedVsCompleted.build`

---

<a id="e-projects-217"></a>

### E-PROJECTS-217 · Planned against completed: series and summary

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

Each axis date gets a planned percentage (only when there is a plan) and, up to today, a completed percentage; the latest point not after today is evaluated as of today including open progress. The result also has the today index, the counts of undated tasks and of Completed tasks without `completed_on`, the total, and for a Completed project with a plan the worst gap.

**Edge cases**

- None of this is computed when the chart returns no points ([E-PROJECTS-216](/kb/rules/e-projects-2/#e-projects-216)).

**Evidence** [project_overview_progress.py L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L42-L55) `PlannedVsCompleted.build`; [project_overview_progress.py L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L83-L92) `PlannedVsCompleted.point`; [project_overview_progress.py L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L35-L40) `PlannedVsCompleted.build`

---

<a id="e-projects-218"></a>

### E-PROJECTS-218 · Planned and completed weights

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Task, Project · confidence high

Each task weighs its `task_weight` under the Task Weight method when the weights do not total zero, else 1. The planned weight at a date sums tasks planned on or before it. The completed weight sums closed tasks (Cancelled included) closed on or before it and, at the latest point, adds each open task's weight times `progress` over 100 unless the method is Task Completion. Percentages are over the total weight, rounded to 1 decimal, 0 with no weight.

**Edge cases**

- With an empty method, open task progress is counted here, although the project's own percent complete treats an empty method as Task Completion.
- None of this is computed when the chart returns no points ([E-PROJECTS-216](/kb/rules/e-projects-2/#e-projects-216)).

**Evidence** [project_overview_progress.py L194–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L194-L199) `PlannedVsCompleted.weights`; [project_overview_progress.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L94-L95) `PlannedVsCompleted.planned_weight`; [project_overview_progress.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L97-L101) `PlannedVsCompleted.completed_weight`; [project_overview_progress.py L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L103-L110) `PlannedVsCompleted.open_progress`; [project_overview_progress.py L112–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L112-L114) `PlannedVsCompleted.percent`; [project.py L303–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L303-L305) `Project.update_percent_complete`; [project_overview_progress.py L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L35-L40) `PlannedVsCompleted.build`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-projects-219"></a>

### E-PROJECTS-219 · Planned and closed dates of a task

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

A task is planned on its due date, else the project's `expected_end_date`, else the chart end. A closed task closes on `completed_on`, else its last modification; for a Cancelled task no later than the chart end. There is a plan when at least half the tasks have a due date.

**Edge cases**

- None of this is computed when the chart returns no points ([E-PROJECTS-216](/kb/rules/e-projects-2/#e-projects-216)).

**Evidence** [project_overview_progress.py L179–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L179-L185) `PlannedVsCompleted.planned_date`; [project_overview_progress.py L187–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L187-L192) `PlannedVsCompleted.closed_date`; [project_overview_progress.py L173–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L173-L177) `PlannedVsCompleted.has_plan`; [project_overview_progress.py L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L35-L40) `PlannedVsCompleted.build`

---

<a id="e-projects-220"></a>

### E-PROJECTS-220 · Planned against completed: time axis

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Project · confidence high

The axis starts at the earliest of the expected start (or, without one, all task dates), the closing dates of Completed tasks, and today while the project is neither Completed nor Cancelled. It ends at the latest of every task's due date and expected start date, the closing dates of Completed tasks, the axis start, `expected_end_date`, and today while open. The step between points is 7 days times the larger of 1 and the ceiling of the span in days over 7 times 60 (`STEP_DAYS`, `MAX_POINTS`). Points are laid out from an anchor, today for an open project whose range contains it and otherwise the start, with whole steps outward, so the first and last points can fall outside the range. The today marker is absent for a closed project or when today is not a point.

**Edge cases**

- None of this is computed when the chart returns no points ([E-PROJECTS-216](/kb/rules/e-projects-2/#e-projects-216)).

**Formula**

step = 7 * max(1, ceil(span / (7 * 60)))

**Evidence** [project_overview_progress.py L141–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L141-L152) `PlannedVsCompleted.axis_start`; [project_overview_progress.py L154–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L154-L162) `PlannedVsCompleted.axis_end`; [project_overview_progress.py L164–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L164-L171) `PlannedVsCompleted.task_dates`; [project_overview_progress.py L122–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L122-L139) `PlannedVsCompleted.axis_dates`; [project_overview_progress.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L116-L120) `PlannedVsCompleted.today_index`; [project_overview_progress.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L13-L15) `<module>`; [project_overview_progress.py L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L35-L40) `PlannedVsCompleted.build`

---

<a id="e-projects-221"></a>

### E-PROJECTS-221 · Worst gap between planned and completed

`calculation` · trigger `called-by:PlannedVsCompleted.build` · applies to Task · confidence high

The worst gap is worked out only for a Completed project that has a plan ([E-PROJECTS-217](/kb/rules/e-projects-2/#e-projects-217)). Over every planned date up to today, the gap is planned weight minus weight closed by that date, as a percentage of total weight. The largest positive gap, rounded to 1 decimal, and its date are returned; with no positive gap the date is empty.

**Edge cases**

- None of this is computed when the chart returns no points ([E-PROJECTS-216](/kb/rules/e-projects-2/#e-projects-216)).

**Formula**

gap = (planned - completed) / total * 100

**Evidence** [project_overview_progress.py L57–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L57-L81) `PlannedVsCompleted.worst_gap`; [project_overview_progress.py L35–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L35-L54) `PlannedVsCompleted.build`

---

<a id="e-projects-222"></a>

### E-PROJECTS-222 · Unbilled billable time of a project

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Timesheet, Project · confidence high

The card is omitted unless the user can read Timesheet and the field `base_billing_amount` of its rows. It sums `base_billing_amount` and, if permitted, `billing_hours` (otherwise empty) over the unbilled rows, and labels the amount with the global default `currency`.

**Edge cases**

- A Timesheet with a `company` converts its base amounts into that company's currency, not the global default, so the label can be wrong and amounts of companies with different currencies are added together.
- With no unbilled rows the amount and permitted hours are 0.

**Evidence** [project_overview_unbilled.py L9–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_unbilled.py#L9-L27) `get_unbilled_time`; [timesheet.py L116–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L116-L119) `Timesheet.get_company_currency`

---

<a id="e-projects-223"></a>

### E-PROJECTS-223 · Which time logs are unbilled

`report` · trigger `called-by:get_unbilled_time` · applies to Timesheet · confidence high

Submitted Timesheets the user may list that have a row for the project are taken, and from them the rows naming the project with `is_billable` 1 and no `sales_invoice`.

**Evidence** [project_overview_unbilled.py L30–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_unbilled.py#L30-L52) `unbilled_time_logs`

---

<a id="e-projects-224"></a>

### E-PROJECTS-224 · Template tasks must include all dependencies

`validation` · trigger `validate` · applies to Project Template · confidence high

Every task that a listed task depends on must itself be in the template; the first missing one refuses the save.

**Refused when**

- Refused when a dependency of a template task is missing from the template.

**Evidence** [project_template.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L29-L31) `ProjectTemplate.validate`; [project_template.py L59–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L59-L71) `ProjectTemplate.validate_dependencies`; [project_template.py L73–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L73-L77) `ProjectTemplate.check_dependent_task_presence`

---

<a id="e-projects-225"></a>

### E-PROJECTS-225 · The External project type cannot be deleted

`validation` · trigger `on_trash` · applies to Project Type · confidence high

Deleting the Project Type whose name is External is refused with a message that it cannot be deleted. Every other Project Type passes this check; whether linked records block its deletion is left to the framework.

**Refused when**

- Refused when the project type External is deleted.

**Evidence** [project_type.py L23–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_type/project_type.py#L23-L25) `ProjectType.on_trash`

---

<a id="e-projects-226"></a>

### E-PROJECTS-226 · Project template tasks must be template tasks that end within their parent

`validation` · trigger `validate` · applies to Project Template · confidence high

Each row of a project template must name a task flagged `is_template`. When that task's `parent_task` is also listed in the template, the task's `start` plus `duration` must not be greater than the parent's `start` plus `duration`. A parent that is not listed is not checked.

**Conditions**

- The end comparison applies only when the parent is in the template.

**Refused when**

- Refused when a listed task is not a template task, naming the row.
- Refused when a task ends after its parent task, naming the row and both tasks.

**Evidence** [project_template.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L29-L31) `ProjectTemplate.validate`; [project_template.py L33–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L33-L57) `ProjectTemplate.validate_template_tasks`

**Tests cited** `TestProjectTemplate.test_template_tasks_are_validated`

---

<a id="e-projects-227"></a>

### E-PROJECTS-227 · Project update reminder email: who may run it and what it gathers

`permission` · trigger `api:erpnext.projects.doctype.project_update.project_update.daily_reminder` · applies to Project Update, Project · confidence high

The whitelisted method is restricted to the Projects Manager role. It processes every project with no limit. It checks once whether any Holiday record is dated today, and for each project counts its draft Project Updates (`docstatus` 0, any date) and reads the name, date and time of its Project Updates dated yesterday, in any state, then calls the email routine. The call is made regardless of the project's frequency, status or whether any update exists; the email routine sends nothing when a holiday is dated today. This `daily_reminder` is a whitelisted method of the Project Update module, separate from the function of the same name in the Project module that collects progress.

**Open questions**

- No scheduler entry or caller for this method was found in the pinned sources.

**Evidence** [project_update.py L33–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L33-L80) `daily_reminder`; [project_update.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L132-L142) `email_sending`; [project_update.py L33–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L33-L36) `daily_reminder`

**Tests cited** `TestProjectUpdate.test_daily_reminder_runs_and_finds_yesterdays_update`

---

<a id="e-projects-228"></a>

### E-PROJECTS-228 · Project update reminder email: content and recipients

`integration` · trigger `called-by:daily_reminder` · applies to Project Update, Project User · confidence high

The email states the project name, frequency, expected start date (labelled Update Reminder), expected end date, percent progress, the number of yesterday's updates and the number of drafts, and tables each update's name, date and time. Unless any Holiday record is dated today, it is sent separately to every Project User row of the project without a limit, with a subject made from the project name. It is sent for every project the run reads, whatever its status, even with no update; users are not filtered further.

**Edge cases**

- The holiday test ignores which Holiday List the date belongs to and the project's company.

**Evidence** [project_update.py L83–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L83-L142) `email_sending`; [project_update.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L39-L52) `daily_reminder`; [project_update.py L53–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L53-L80) `daily_reminder`

---

<a id="e-projects-229"></a>

### E-PROJECTS-229 · Project dashboard links and heatmap

`report` · trigger `called-by:framework dashboard` · applies to Project · confidence high

The Project dashboard shows a time sheet heatmap and links Task, Timesheet, Issue, Project Update, material, sales, purchase and Work Order documents through `project`, and offers the Timesheet Billing Summary report. When the HR application is installed it adds a Claims group with Expense Claim.

**Evidence** [project_dashboard.py L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_dashboard.py#L4-L20) `get_data`; [dashboard_overrides.py L103–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L103-L108) `get_dashboard_for_project`; [hooks.py L351–351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L351-L351) `<module>`

---

<a id="e-projects-230"></a>

### E-PROJECTS-230 · Project Template dashboard link

`report` · trigger `called-by:framework dashboard` · applies to Project Template · confidence high

The Project Template dashboard lists the projects that reference it through `project_template`.

**Evidence** [project_template_dashboard.py L1–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template_dashboard.py#L1-L2) `get_data`

---

<a id="e-projects-231"></a>

### E-PROJECTS-231 · Activity Cost title and uniqueness

`validation` · trigger `validate` · applies to Activity Cost · confidence high

Saving an Activity Cost sets `title` to the employee name and activity type, or the activity type alone when there is no employee. Only one record may exist per employee and `activity_type`, and only one default record (no employee) per activity type.

**Refused when**

- Refused as a duplicate when the employee already has a cost for the activity type.
- Refused as a duplicate when a default cost already exists for the activity type.

**Evidence** [activity_cost.py L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.py#L32-L34) `ActivityCost.validate`; [activity_cost.py L36–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.py#L36-L40) `ActivityCost.set_title`; [activity_cost.py L42–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.py#L42-L66) `ActivityCost.check_unique`

**Tests cited** `TestActivityCost.test_duplication`, `TestActivityCost.test_duplication_is_checked_per_employee`

---

<a id="e-projects-232"></a>

### E-PROJECTS-232 · Customer name lookup for a task

`report` · trigger `called-by:client or template` · applies to Task · confidence low

The helper returns the `customer_name` of the task's `customer` when that customer exists, as an empty string if blank, and nothing otherwise.

**Open questions**

- The Task definition has no customer field and no caller was established.

**Evidence** [task.py L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L91-L95) `Task.get_customer_details`

---

<a id="e-projects-233"></a>

### E-PROJECTS-233 · Task validation order

`validation` · trigger `validate` · applies to Task · confidence high

Saving a task runs, in this order: project inherited from the parent task, refusal of a project change that would leave child tasks behind, the group-conversion check, default end date, date checks, progress check, status rules, clearing completion on reopening, dependency list update, template dependency checks, completion date check, default weight, parent-is-group check, completed-parent check, web form project permission and project access.

**Evidence** [task.py L97–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L97-L113) `Task.validate`

---

<a id="e-projects-234"></a>

### E-PROJECTS-234 · Task date checks

`validation` · trigger `validate` · applies to Task · confidence medium

On every save the expected pair and the actual pair of start and end are checked: when both are set, an end whose date is before the start date is refused as an invalid date. An end earlier in the same day passes. These two checks apply even to old values and during a reschedule. The parent task, child task and project date checks follow.

**Refused when**

- Refused when the expected end date is before the expected start date.
- Refused when the actual end date is before the actual start date.

**Evidence** [task.py L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L115-L120) `Task.validate_dates`; [document.py L2272–2296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2296) `Document.validate_from_to_dates`

---

<a id="e-projects-235"></a>

### E-PROJECTS-235 · Default task weight from its type

`defaulting` · trigger `validate` · applies to Task, Task Type · confidence high

When the task has a `type` and either `task_weight` is missing, or on a saved task the type changed while the weight did not, the weight is copied from the Task Type `weight`. On a new task only a missing weight is filled, and an entered weight of 0 is kept.

**Evidence** [task.py L122–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L122-L125) `Task.set_default_weight`

**Tests cited** `TestTaskType.test_type_change_fetches_weight_unless_weight_changes`, `TestTaskType.test_zero_task_weight_is_kept`

---

<a id="e-projects-236"></a>

### E-PROJECTS-236 · Default expected end from expected hours

`defaulting` · trigger `validate` · applies to Task · confidence high

With an expected start and a non-zero `expected_time` but no expected end, `exp_end_date` is the start plus that many hours, counted as clock hours.

**Evidence** [task.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L127-L129) `Task.set_default_end_date_if_missing`

---

<a id="e-projects-237"></a>

### E-PROJECTS-237 · Task may not end after its parent

`validation` · trigger `validate` · applies to Task · confidence high

When both the task and its `parent_task` have `exp_end_date`, the task's end date (date part) later than the parent's is a date conflict on `exp_end_date` and `parent_task`.

**Refused when**

- Refused or warned when the task ends after its parent.

**Evidence** [task.py L131–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L131-L146) `Task.validate_parent_expected_end_date`

---

<a id="e-projects-238"></a>

### E-PROJECTS-238 · Group task may not end before its children

`validation` · trigger `validate` · applies to Task · confidence high

For an existing task whose `exp_end_date` changed, any child task not Cancelled that ends at least one day later is a date conflict naming those children.

**Refused when**

- Refused or warned when children end after the new end date.

**Evidence** [task.py L148–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L148-L167) `Task.validate_children_expected_end_date`

**Tests cited** `TestTask.test_group_cannot_end_before_its_child`

---

<a id="e-projects-239"></a>

### E-PROJECTS-239 · Task dates must lie within the project dates

`validation` · trigger `validate` · applies to Task, Project · confidence high

For a task with a project, each of `exp_start_date` and `exp_end_date` that is set must not be after the project's `expected_end_date` nor before its `expected_start_date`, comparing dates and skipping missing project dates. The check is skipped while automated tests run.

**Refused when**

- A task date after the project expected end is a date conflict.
- A task date before the project expected start is a date conflict.

**Evidence** [task.py L169–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L169-L203) `Task.validate_parent_project_dates`

---

<a id="e-projects-240"></a>

### E-PROJECTS-240 · Date conflicts refuse or warn

`validation` · trigger `validate` · applies to Task · confidence high

A date conflict is refused as an invalid date only when the save is not a reschedule and the task is new or one of the conflicting fields changed; an old, unchanged conflict is ignored. During a reschedule it is shown as an orange schedule warning and the save continues.

**Refused when**

- Refused when this save creates the conflict.

**Evidence** [task.py L205–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L205-L218) `Task.report_date_conflict`

---

<a id="e-projects-241"></a>

### E-PROJECTS-241 · Template and overdue status normalisation

`state` · trigger `validate` · applies to Task · confidence high

A template task is forced to status Template and a non-template with status Template becomes Open. A task saved as Overdue that is not actually overdue becomes Working if it has `actual_time`, otherwise Open.

**Evidence** [task.py L220–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L220-L226) `Task.validate_status`

---

<a id="e-projects-242"></a>

### E-PROJECTS-242 · Completing a task

`state` · trigger `validate` · applies to Task · confidence high

When the status changes to Completed, every task it depends on must be Completed or Cancelled, otherwise the save is refused. A missing `completed_on` becomes today and all assignments of the task are closed, ignoring permissions.

**Refused when**

- Refused when a predecessor is neither completed nor cancelled.

**Evidence** [task.py L227–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L227-L240) `Task.validate_status`

**Tests cited** `TestTask.test_completing_sets_completed_on`

---

<a id="e-projects-243"></a>

### E-PROJECTS-243 · Task progress range

`validation` · trigger `validate` · applies to Task · confidence high

`progress` outside 0 to 100 (inclusive bounds allowed) is refused. A Completed task has progress set to 100.

**Refused when**

- Refused when progress is below 0 or above 100.

**Evidence** [task.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L242-L247) `Task.validate_progress`

**Tests cited** `TestTask.test_negative_progress`

---
