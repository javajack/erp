---
title: "E-PROJECTS: rules 121 to 240"
description: "Rule catalogue for Projects and timesheets, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Projects and timesheets](/kb/assets-projects/e-projects/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-projects-121"></a>

### E-PROJECTS-121 · Budget default fiscal years

`defaulting` · trigger `api:erpnext.projects.doctype.project.costing.project_budgets.get_budget_defaults` · applies to Budget, Project, Fiscal Year · confidence high

The defaults require read permission on the project. The start date is `expected_start_date` or today; the end is `expected_end_date` if set. With no usable fiscal year for the company the request is refused. The from year is the year containing the start; the to year is the year containing the end, or the from year when there is no end or the end year would be earlier. The offered years begin at the from year, and `capped` says that the end lies after the last year's end date.

**Refused when**

- Refused when the company has no applicable fiscal year.

**Evidence** [project_budgets.py L58–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L58-L62) `get_budget_defaults`; [project_budgets.py L144–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L144-L149) `BudgetYears.__init__`; [project_budgets.py L151–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L151-L165) `BudgetYears.defaults`

**Tests cited** `TestProjectAccounts.test_budget_years_follow_the_project_dates`

---

<a id="e-projects-122"></a>

### E-PROJECTS-122 · Fiscal years usable by a company

`report` · trigger `called-by:BudgetYears.defaults` · applies to Fiscal Year · confidence high

Enabled fiscal years (`disabled` 0) ordered by start date are used when they list no company at all or list this company. The year containing a date is the first whose start and end include it; a date before the first year maps to the first, and any other unmatched date to the last.

**Evidence** [project_budgets.py L175–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L175-L187) `company_fiscal_years`; [project_budgets.py L190–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L190-L195) `year_containing`

---

<a id="e-projects-123"></a>

### E-PROJECTS-123 · Budget periods and whether the project runs in them

`report` · trigger `api:erpnext.projects.doctype.project.costing.project_budgets.get_budget_periods` · applies to Budget, Project · confidence high

After checking read permission on the project, the periods come from the Budget's own period splitting for the chosen frequency (default Monthly) and fiscal years. Each period is flagged `in_project` when it overlaps the project's expected dates; when either expected date is missing every period counts as inside.

**Evidence** [project_budgets.py L65–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L65-L81) `get_budget_periods`; [project_budgets.py L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L167-L172) `BudgetYears.runs_between`

---

<a id="e-projects-124"></a>

### E-PROJECTS-124 · Project budgets listing

`report` · trigger `api:erpnext.projects.doctype.project.costing.project_budgets.get_project_budgets` · applies to Budget, Project · confidence high

After checking read permission on the project, all Budgets against it that the user may list are returned newest created first, in every document status, with company currency. Each row has the account and `account_name`, amount, fiscal years, distribution frequency, strongest rule and its label, and status Draft, Active or Cancelled for `docstatus` 0, 1 or 2.

**Evidence** [project_budgets.py L84–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L84-L99) `get_project_budgets`; [project_budgets.py L102–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L102-L115) `budget_row`

**Tests cited** `TestProjectAccounts.test_budgets_tab_lists_every_status`

---

<a id="e-projects-125"></a>

### E-PROJECTS-125 · Costing tab data: access and assembly

`report` · trigger `api:erpnext.projects.doctype.project.costing.project_costing.get_project_costing` · applies to Project · confidence high

The GET method `get_project_costing` requires read permission on the project and computes every figure from the booked documents, not from the totals stored on the Project. It returns the project, the company currency, the consumption voucher types, the user's access flags and the sections named in `SECTIONS`. Each section is built separately: one that fails is logged, returned empty and flagged in `errors`, and the others are still returned.

**Refused when**

- Refused with a permission error when the user may not read the project.

**Porting notes**

- A section failure is swallowed and logged, so the response is partial rather than an error.

**Evidence** [project_costing.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L35-L43) `get_project_costing`; [project_costing.py L64–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L64-L68) `ProjectCosting.__init__`; [project_costing.py L70–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L70-L86) `ProjectCosting.build`; [project_costing.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L62-L62) `ProjectCosting`; [project_overview.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L45-L47) `check_access`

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

The offered reports are those listed on the Project dashboard definition. A report is kept only when it is enabled (`disabled` 0) and the user may open it: the report it derives from is not disabled, its roles permit the user, and the user has report permission on its reference document type. Each is returned filtered to this project, using the dashboard's non-standard field name for that report when one is defined.

**Evidence** [project_costing.py L105–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L105-L114) `ProjectCosting.reports`; [project_costing.py L170–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L170-L175) `permitted_reports`; [project_costing.py L178–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L178-L186) `can_open_report`

**Tests cited** `TestProjectCosting.test_reports_come_from_the_dashboard_and_keep_to_those_that_open`

---

<a id="e-projects-131"></a>

### E-PROJECTS-131 · Costing tab access flags

`permission` · trigger `called-by:get_project_costing` · applies to Project · confidence high

Anyone who can read the project sees the totals. Access to the documents behind them follows read permission per source in `SOURCE_DOCTYPES`; materials need read on both Stock Entry and Stock Ledger Entry, expenses need `hrms` installed and read on Expense Claim, the ledger view needs read on GL Entry, and create buttons need create permission on each of `NEW_DOCTYPES`.

**Evidence** [project_costing.py L147–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L147-L162) `get_costing_access`; [project_costing.py L25–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L25-L32) `<module>`; [project_costing.py L165–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L165-L167) `has_hrms`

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

Cost is the sum of all sources other than billed. The estimate is `estimated_costing`. The summary returns status, `percent_complete` rounded to 1 decimal, cost by source, estimate and contract (empty when zero), used percent (cost over estimate) and billed percent (billed over contract) each to 1 decimal or empty when the divisor is zero, forecast, variance (forecast less estimate, only with an estimate), health, billed, margins and an internal flag.

**Formula**

used_percent = round(cost * 100 / estimate, 1); variance = forecast - estimate

**Evidence** [project_costing.py L218–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L218-L224) `CostingSummary.__init__`; [project_costing.py L226–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L226-L242) `CostingSummary.build`; [project_costing.py L281–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L281-L283) `CostingSummary.percent_of`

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

Driver queries are limited to documents the user may read. The activities and employees lists need Timesheet access, suppliers need Purchase Invoice access and items need materials access; a list the user may not open is returned empty (not an empty list). Activities and employees are cut to `DRIVER_LIMIT`; all activity types are still computed for the rate gaps.

**Evidence** [drivers.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L30-L32) `CostDrivers.__init__`; [drivers.py L34–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L34-L44) `CostDrivers.build`; [drivers.py L49–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L49-L52) `CostDrivers.activities`

---

<a id="e-projects-138"></a>

### E-PROJECTS-138 · Labour cost by activity or employee

`calculation` · trigger `called-by:CostDrivers.build` · applies to Timesheet · confidence high

Submitted time logs of the project are joined to their Timesheet and grouped by activity type or employee, summing hours. Users who may see labour cost also get the sum of `base_costing_amount` and the hours logged with `costing_rate` 0, and the list is ordered by amount descending; others are ordered by hours.

**Evidence** [drivers.py L54–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L54-L66) `CostDrivers.labour_by`; [drivers.py L84–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L84-L97) `grouped_rows`

---

<a id="e-projects-139"></a>

### E-PROJECTS-139 · Top suppliers and consumed items

`calculation` · trigger `called-by:CostDrivers.build` · applies to Purchase Invoice, Stock Ledger Entry · confidence high

Suppliers are ranked by the sum of `base_net_amount` of the project's never-stocked purchase invoice rows, with supplier name and number of distinct invoices. Items are ranked by the negated sum of `stock_value_difference` of the consumption ledger entries. Both are ordered largest first and limited to 5 (`DRIVER_LIMIT`).

**Evidence** [drivers.py L68–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L68-L76) `CostDrivers.suppliers`; [drivers.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L78-L81) `CostDrivers.items`; [drivers.py L84–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L84-L97) `grouped_rows`; [drivers.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L16-L16) `<module>`

---

<a id="e-projects-140"></a>

### E-PROJECTS-140 · Hours logged without a costing rate

`calculation` · trigger `called-by:CostDrivers.rate_gaps` · applies to Timesheet · confidence high

Only for users with labour access: unpriced hours are summed over activity types, the average rate is the total amount over priced hours (0 when none), and the share is unpriced hours as a percentage of all hours rounded to 1 decimal (0 when there are none). The estimate is unpriced hours times the average rate, empty when the rate is 0, and labour is flagged understated when the share is at least 5 (`UNDERSTATED_LABOUR_SHARE`).

**Formula**

estimate = unpriced_hours * average_rate

**Evidence** [drivers.py L100–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L100-L113) `summarise_rate_gaps`; [drivers.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L46-L47) `CostDrivers.rate_gaps`; [drivers.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L18-L18) `<module>`

**Tests cited** `TestProjectCosting.test_rate_gaps_flag_understated_labour`

---

<a id="e-projects-141"></a>

### E-PROJECTS-141 · Totals count all documents, driver lists only readable ones

`permission` · trigger `called-by:ProjectCostQueries` · applies to Project · confidence high

Cost queries count every document for totals. Only when built with `readable_only` are the time log, purchase and stock queries limited to documents the user may read under the framework's permission rules.

**Evidence** [queries.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L34-L38) `ProjectCostQueries.__init__`; [queries.py L219–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L219-L227) `ProjectCostQueries.keep_readable`

---

<a id="e-projects-142"></a>

### E-PROJECTS-142 · Project labour cost and hours

`calculation` · trigger `called-by:Project.update_costing and costing tab` · applies to Timesheet, Project · confidence high

Labour cost is the sum of `base_costing_amount` and labour hours the sum of `hours` of Timesheet Detail rows that name the project and are submitted (`docstatus` 1). A row's date is `from_time`, or `to_time` when there is no start.

**Evidence** [queries.py L40–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L40-L43) `ProjectCostQueries.labour_cost`; [queries.py L45–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L45-L48) `ProjectCostQueries.labour_hours`; [queries.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L101-L104) `ProjectCostQueries.time_logs`; [queries.py L236–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L236-L239) `work_date`

---

<a id="e-projects-143"></a>

### E-PROJECTS-143 · Purchase cost of a project

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Purchase Invoice, Project · confidence high

Purchase cost is the net amount (`base_net_amount`) of never-stocked purchase invoice rows of the project, minus landed cost capitalised into stock: the sum of `landed_cost_voucher_amount` over submitted project rows of the receipt kinds in `LANDED_COST_RECEIPTS`, dated by the parent's posting date. The result can be reduced by landed cost even when the related goods are not yet consumed.

**Formula**

purchase_cost = base_net_amount - landed_cost_voucher_amount

**Evidence** [queries.py L50–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L50-L57) `ProjectCostQueries.purchase_cost`; [queries.py L106–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L106-L110) `ProjectCostQueries.non_stock_purchase_cost`; [queries.py L138–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L138-L152) `ProjectCostQueries.capitalised_landed_cost`; [queries.py L12–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L20) `<module>`

---

<a id="e-projects-144"></a>

### E-PROJECTS-144 · Which purchase invoice rows never enter stock

`calculation` · trigger `called-by:ProjectCostQueries.purchase_cost` · applies to Purchase Invoice · confidence high

A submitted purchase invoice row naming the project counts when its item is not a stock item (or the item is unknown) or it is delivered by the supplier (`delivered_by_supplier` 1), and it was not bought on a subcontracting purchase order (`is_subcontracted` empty or 0). Stock items otherwise count only when consumed.

**Evidence** [queries.py L112–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L112-L136) `ProjectCostQueries.non_stock_purchase_items`

---

<a id="e-projects-145"></a>

### E-PROJECTS-145 · Material cost of a project

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Stock Ledger Entry, Stock Entry, Project · confidence high

Material cost is consumed stock value plus costs capitalised on stock entries. Consumed value is the negated `stock_value_difference` of non-cancelled ledger entries of the project from the voucher types in `CONSUMPTION_VOUCHER_TYPES`, excluding stock entries whose purpose is Material Receipt. Capitalised cost is `additional_cost` plus `landed_cost_voucher_amount` of rows of the project on submitted stock entries other than Material Receipt.

**Edge cases**

- Returns into stock carry a positive value difference and therefore reduce the cost.

**Evidence** [queries.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L59-L61) `ProjectCostQueries.material_cost`; [queries.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L154-L157) `ProjectCostQueries.stock_value_consumed`; [queries.py L159–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L159-L174) `ProjectCostQueries.stock_consumption_entries`; [queries.py L176–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L176-L190) `ProjectCostQueries.stock_entry_capitalised_cost`

---

<a id="e-projects-146"></a>

### E-PROJECTS-146 · Billed amount of a project

`calculation` · trigger `called-by:Project.update_costing and costing tab` · applies to Sales Invoice, Project · confidence high

Billed amount is the sum of `base_net_amount` of submitted Sales Invoice rows for the project, returns included: rows that name the project themselves, plus rows with an empty project on invoices whose header names it.

**Evidence** [queries.py L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L63-L71) `ProjectCostQueries.billed_amount`; [queries.py L192–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L192-L204) `ProjectCostQueries.billed_items`

---

<a id="e-projects-147"></a>

### E-PROJECTS-147 · Sales order value of a project

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Sales Order, Project · confidence high

The contract value is the sum of `base_net_amount` of submitted Sales Order rows that name the project, plus rows with an empty project whose order header names it. An empty string counts as empty.

**Evidence** [queries.py L80–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L80-L84) `ProjectCostQueries.sales_order_amount`; [queries.py L86–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L86-L99) `ProjectCostQueries.ordered_items`

---

<a id="e-projects-148"></a>

### E-PROJECTS-148 · Expense claim cost of a project

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Expense Claim, Project · confidence high

With the HR application installed, expense cost is the sum of `sanctioned_amount` of rows of submitted Expense Claims whose own project, or the claim's project when the row's is empty, is this project.

**Evidence** [queries.py L73–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L73-L78) `ProjectCostQueries.expense_claim_cost`; [queries.py L206–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L206-L217) `ProjectCostQueries.expense_claim_rows`

---

<a id="e-projects-149"></a>

### E-PROJECTS-149 · Summing by month

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Project · confidence high

An amount is summed either as one total (0 when nothing matches) or grouped by year and month of the posting date into keys of the form year-month. Two such results are added or, with sign -1, subtracted month by month, a month missing from one side counting as 0.

**Evidence** [queries.py L242–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L242-L256) `sum_amount`; [queries.py L259–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L259-L269) `combine`

---

<a id="e-projects-150"></a>

### E-PROJECTS-150 · Project activity summary on load and print

`report` · trigger `called-by:Project.onload and before_print` · applies to Project · confidence high

When a Project form is loaded or printed, the hours of its Timesheet Detail rows are summed per `activity_type`, ordered by total hours descending, and attached as `activity_summary`. Draft and submitted rows count (`docstatus` below 2).

**Evidence** [project.py L96–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L96-L107) `Project.onload`; [project.py L109–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L109-L110) `Project.before_print`

---

<a id="e-projects-151"></a>

### E-PROJECTS-151 · Project validation sequence and date order

`validation` · trigger `validate` · applies to Project · confidence medium

Saving a project checks the template, then (only for an existing project) adjusts user access, sends welcome emails, recalculates costing and percent complete, and finally checks the order of expected start against expected end and of actual start against actual end through the framework's from/to date check.

**Open questions**

- The exact comparison and message of `validate_from_to_dates` live in the framework, which is outside the source tree.

**Evidence** [project.py L112–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L112-L120) `Project.validate`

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

`automation` · trigger `called-by:Project.after_insert` · applies to Project, Task, Project Template · confidence high

Tasks are generated only when the project has a template and no Task yet names the project. A missing `expected_start_date` becomes today and a missing `project_type` is taken from the template. One task is created per template row, then parent links and dependencies are mapped and tasks moved by holidays are rescheduled.

**Evidence** [project.py L130–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L130-L155) `Project.copy_from_template`

---

<a id="e-projects-154"></a>

### E-PROJECTS-154 · Fields of a task created from a template

`defaulting` · trigger `called-by:Project.copy_from_template` · applies to Task · confidence high

Each new task is inserted with status Open, the template task's subject, description, `task_weight`, type, issue, `is_group`, color, priority, `expected_time` and `is_milestone`, the project, and `template_task` naming its source, with computed expected start and end dates.

**Evidence** [project.py L157–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L157-L175) `Project.create_task_from_template`

---

<a id="e-projects-155"></a>

### E-PROJECTS-155 · Template task dates and holidays

`calculation` · trigger `called-by:Project.create_task_from_template` · applies to Task, Project · confidence high

Start is the project's expected start plus the template task's `start` days; end is that (holiday-adjusted) start plus `duration` days. Each date is moved forward one day at a time while it is a holiday in the project's `holiday_list`, or otherwise the company's `default_holiday_list`.

**Formula**

start = first non-holiday on or after expected_start_date + start; end = first non-holiday on or after start + duration

**Evidence** [project.py L177–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L177-L180) `Project.calculate_start_date`; [project.py L182–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L182-L184) `Project.calculate_end_date`; [project.py L186–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L186-L192) `Project.update_if_holiday`

---

<a id="e-projects-156"></a>

### E-PROJECTS-156 · Template parents before dependencies

`automation` · trigger `called-by:Project.copy_from_template` · applies to Task · confidence high

All parent links are set before any dependency, so saving a dependency never moves a task's own group. A created task whose template has a `parent_task` and which has none yet gets the copy of that parent, after the parent is extended to cover the child's end date.

**Evidence** [project.py L194–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L194-L199) `Project.dependency_mapping`; [project.py L233–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L233-L241) `Project.check_for_parent_tasks`

---

<a id="e-projects-157"></a>

### E-PROJECTS-157 · Extending a group task to cover a child

`calculation` · trigger `called-by:Project.check_for_parent_tasks` · applies to Task · confidence high

When the child's end date is later than the group's `exp_end_date` (both present), the group's own parent is extended first, recursively, and then the group's end date is set to the child's end. Otherwise nothing changes.

**Evidence** [project.py L243–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L243-L254) `Project.extend_group_to_cover`

**Tests cited** `TestProject.test_holiday_under_child_task_extends_its_groups`

---

<a id="e-projects-158"></a>

### E-PROJECTS-158 · Copying template dependencies

`automation` · trigger `called-by:Project.dependency_mapping` · applies to Task · confidence high

For a template task with dependencies, each predecessor that was also copied from the template is added to the new task's `depends_on` unless already present; predecessors without a copy are skipped. The task is saved only when a row was added.

**Evidence** [project.py L216–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L216-L231) `Project.check_depends_on_value`

---

<a id="e-projects-159"></a>

### E-PROJECTS-159 · Rescheduling successors of holiday-shifted tasks

`automation` · trigger `called-by:Project.copy_from_template` · applies to Task · confidence high

For each created task whose stored start or end differs from the plain template arithmetic (expected start plus `start` days, plus `duration` days) because of holidays, its dependent tasks are rescheduled.

**Evidence** [project.py L201–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L201-L211) `Project.reschedule_tasks_moved_by_holidays`

**Tests cited** `TestProject.test_holiday_on_template_task_moves_its_dependent`

---

<a id="e-projects-160"></a>

### E-PROJECTS-160 · Actions after a project is created

`automation` · trigger `called-by:after_insert` · applies to Project, Sales Order · confidence high

After insertion the template tasks are created; if the project names a `sales_order`, that order's `project` is set to this project and `total_sales_amount` is recalculated and stored; finally the listed users are given access.

**Evidence** [project.py L272–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L272-L278) `Project.after_insert`

---

<a id="e-projects-161"></a>

### E-PROJECTS-161 · Deleting a project unlinks sales orders

`state` · trigger `on_trash` · applies to Project, Sales Order · confidence high

Deleting a project empties the `project` field of every Sales Order that names it.

**Evidence** [project.py L280–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L280-L281) `Project.on_trash`

---

<a id="e-projects-162"></a>

### E-PROJECTS-162 · Renaming a duplicated project

`naming` · trigger `called-by:after_rename` · applies to Project · confidence high

When the old name equals the project's `copied_from`, that field is updated to the new name.

**Evidence** [project.py L426–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L426-L428) `Project.after_rename`

---

<a id="e-projects-163"></a>

### E-PROJECTS-163 · Completing a project without tasks and manual percent

`state` · trigger `validate` · applies to Project · confidence high

A project set to Completed that has no tasks is switched to the Manual method with 100 percent. With the Manual method, a Completed project gets 100 percent, and otherwise a value below 0 or above 100 is refused; no further percent or status derivation happens for manual projects.

**Refused when**

- Refused when a manual percent complete is below 0 or above 100.

**Evidence** [project.py L283–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L283-L296) `Project.update_percent_complete`

---

<a id="e-projects-164"></a>

### E-PROJECTS-164 · Percent complete from tasks

`calculation` · trigger `validate` · applies to Project, Task · confidence high

With no tasks the value is 0. With the Task Completion method (or no method) it is the number of tasks with status Completed or Cancelled over all tasks of the project, times 100. With Task Progress or Task Weight it is the weighted average progress. The result is 100 when nothing counted is unfinished, otherwise rounded to 2 decimals and capped at 99.99.

**Formula**

percent = finished / total * 100; unfinished result = min(round(percent, 2), 99.99)

**Evidence** [project.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L298-L317) `Project.update_percent_complete`; [project.py L481–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L481-L486) `round_percent_complete`

**Tests cited** `TestProject.test_unfinished_task_does_not_round_project_to_completed`, `TestProject.test_percent_complete_counts_cancelled_tasks_and_zero_weights`

---

<a id="e-projects-165"></a>

### E-PROJECTS-165 · Weighted task progress

`calculation` · trigger `called-by:update_percent_complete` · applies to Task · confidence high

Completed and Cancelled tasks count as progress 100, others use `progress`. Weights are each task's `task_weight` only for the Task Weight method with a non-zero weight total; otherwise every task weighs 1. A task counts as unfinished when its weight is non-zero and its progress is below 100.

**Formula**

weighted average of progress by weight

**Evidence** [project.py L340–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L340-L361) `Project.get_task_progress`

---

<a id="e-projects-166"></a>

### E-PROJECTS-166 · Automatic project status

`state` · trigger `validate` · applies to Project · confidence high

Unless the status is Cancelled or On hold, a non-manual project becomes Completed when percent complete equals 100 and Open otherwise, after the hand-set completion check.

**Evidence** [project.py L319–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L319-L324) `Project.update_percent_complete`

**Tests cited** `TestProject.test_on_hold_project_keeps_status`

---

<a id="e-projects-167"></a>

### E-PROJECTS-167 · Manual completion with unfinished tasks is refused

`validation` · trigger `validate` · applies to Project · confidence high

When an existing project that was not Completed is set to Completed while its percent complete is below 100, the save is refused.

**Refused when**

- Refused when tasks are not all done; the user is told to complete or cancel them first.

**Evidence** [project.py L326–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L326-L338) `Project.validate_completed_status`

**Tests cited** `TestProject.test_completed_status_is_refused_until_tasks_are_done`

---

<a id="e-projects-168"></a>

### E-PROJECTS-168 · Recalculation triggered by tasks and timesheets

`automation` · trigger `called-by:Task and Timesheet` · applies to Project · confidence high

The externally called refresh recalculates percent complete and costing and writes the project directly to the database without running document validation.

**Evidence** [project.py L266–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L266-L270) `Project.update_project`

---

<a id="e-projects-169"></a>

### E-PROJECTS-169 · Time and billing totals stored on a project

`calculation` · trigger `validate` · applies to Project, Timesheet · confidence high

From submitted (`docstatus` 1) Timesheet Detail rows naming the project: `actual_start_date` is the earliest `from_time`, `actual_end_date` the latest `to_time`, `actual_time` the sum of `hours`, `total_costing_amount` the sum of `base_costing_amount` and `total_billable_amount` the sum of `base_billing_amount`. Purchase cost, sales amount and billed amount are then recalculated, followed by gross margin.

**Evidence** [project.py L363–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L363-L391) `Project.update_costing`

---

<a id="e-projects-170"></a>

### E-PROJECTS-170 · Purchase, sales, billed and material totals

`calculation` · trigger `validate` · applies to Project · confidence high

`total_purchase_cost`, `total_sales_amount`, `total_billed_amount` and `total_consumed_material_cost` are each set from the corresponding project cost query (purchase cost, sales order amount, billed amount and material cost).

**Evidence** [project.py L417–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L417-L418) `Project.update_purchase_costing`; [project.py L420–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L420-L421) `Project.update_sales_amount`; [project.py L423–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L423-L424) `Project.update_billed_amount`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`

---

<a id="e-projects-171"></a>

### E-PROJECTS-171 · Gross margin of a project

`calculation` · trigger `validate` · applies to Project · confidence high

Gross margin is billed amount less the sum of timesheet costing, purchase cost and consumed material cost, missing values as 0. The margin percentage is margin over billed amount times 100, or 0 when nothing is billed. It is not rounded here and expense claims are not part of this calculation.

**Formula**

gross_margin = total_billed_amount - (total_costing_amount + total_purchase_cost + total_consumed_material_cost)

**Evidence** [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`

---

<a id="e-projects-172"></a>

### E-PROJECTS-172 · Welcome email to new project users

`integration` · trigger `validate` · applies to Project · confidence high

Each project user row with `welcome_email_sent` 0 whose user is enabled and has an email gets an invitation email linking to the project, and the flag is set to 1. Users that are disabled or have no email keep the flag at 0.

**Evidence** [project.py L430–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L430-L450) `Project.send_welcome_email`

---

<a id="e-projects-173"></a>

### E-PROJECTS-173 · Sharing the project with its users

`permission` · trigger `validate` · applies to Project · confidence high

On creation every listed user gets a document share. On later saves, users removed from the list lose their share when they have one, and newly added users get one; users who stay are not touched.

**Evidence** [project.py L465–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L465-L478) `Project.control_access_for_project_users`; [project.py L453–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L453-L459) `Project.control_access_for_project_users.revoke_access_for_project_users`; [project.py L461–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L461-L463) `Project.control_access_for_project_users.grant_access_for_project_users`; [project.py L278–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L278-L278) `Project.after_insert`

**Tests cited** `TestProject.test_adding_and_removing_project_user_updates_access`

---

<a id="e-projects-174"></a>

### E-PROJECTS-174 · Timeline data for a project

`report` · trigger `api:framework timeline` · applies to Project · confidence high

The activity heatmap counts, per day, the draft and submitted Timesheet Detail rows of the project (`docstatus` below 2) whose `from_time` is within the last year.

**Evidence** [project.py L489–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L489-L502) `get_timeline_data`

---

<a id="e-projects-175"></a>

### E-PROJECTS-175 · Website portal project list

`permission` · trigger `called-by:website list context` · applies to Project · confidence high

The portal list returns distinct projects with paging (20 by default) ordered by creation. A logged-in website user linked to customers sees only projects of those customers, with record permissions ignored. A search text matches, with OR, the search fields of text types, or the name when there are no search fields. The portal context shows sidebar and search and uses this function as its list source.

**Porting notes**

- Customer filtering skips permission checks; the access rule is the customer link itself.

**Evidence** [project.py L505–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L505-L548) `get_project_list`; [project.py L551–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L551-L567) `get_list_context`

---

<a id="e-projects-176"></a>

### E-PROJECTS-176 · User search for project members

`permission` · trigger `api:erpnext.projects.doctype.project.project.get_users_for_project` · applies to Project User · confidence high

The user picker returns enabled users other than Guest and Administrator whose search field or full name contains the text, subject to the user's match conditions, ordered by the position of the match in name then full name, then `idx` descending and name, with paging.

**Evidence** [project.py L570–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L570-L595) `get_users_for_project`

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

Every hour, projects with Hourly frequency whose window `from_time` to `to_time` contains the current time are sent an update request. Both ends are inclusive, and a window whose start is after its end wraps past midnight.

**Evidence** [project.py L604–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L604-L610) `hourly_reminder`; [project.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L613-L618) `is_now_between`; [hooks.py L552–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L552-L555) `<module>`

**Tests cited** `TestProject.test_hourly_reminder_is_sent_only_within_the_time_window`

---

<a id="e-projects-180"></a>

### E-PROJECTS-180 · Daily, twice daily and weekly progress requests

`automation` · trigger `scheduler:hourly_maintenance` · applies to Project · confidence high

The hourly maintenance job runs the daily, twice daily and weekly reminders. Daily projects get a request once `daily_time_to_send` has passed; twice daily projects get as many requests as are due for `first_email` and `second_email`; weekly projects only on the weekday named in `day_to_send`, after `weekly_time_to_send`.

**Evidence** [project.py L621–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L621-L624) `project_status_update_reminder`; [project.py L627–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L627-L633) `daily_reminder`; [project.py L636–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L636-L641) `twice_daily_reminder`; [project.py L644–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L644-L654) `weekly_reminder`; [hooks.py L557–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L565) `<module>`

**Tests cited** `TestProject.test_twice_daily_reminder_waits_for_the_second_time`, `TestProject.test_twice_daily_reminder_sends_both_overdue_updates`

---

<a id="e-projects-181"></a>

### E-PROJECTS-181 · How many requests are due today

`calculation` · trigger `called-by:progress reminders` · applies to Project Update · confidence high

The number due is the count of configured send times that are at or before the current time, minus the Project Updates already existing for the project today, never below 0.

**Formula**

due = max(times already passed - updates today, 0)

**Evidence** [project.py L657–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L657-L661) `get_due_project_updates`

---

<a id="e-projects-182"></a>

### E-PROJECTS-182 · Sending a progress request

`integration` · trigger `called-by:progress reminders` · applies to Project Update, Project · confidence high

Nothing is sent when today is a holiday of the project's `holiday_list` or the project has no users. Otherwise a Project Update is inserted with today's date, the current time and `sent` 0, and each enabled project user gets a copy whose replies go to the default incoming email account.

**Evidence** [project.py L729–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L729-L751) `send_project_update_email_to_users`; [project.py L1052–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1052-L1053) `get_users_email`

---

<a id="e-projects-183"></a>

### E-PROJECTS-183 · One copy of a request per recipient

`integration` · trigger `called-by:send_project_update_email_to_users` · applies to Project Update · confidence high

For each recipient a sent Communication with the project's `subject` and `message` is created ignoring permissions, its links are removed so it stays off the timeline, and an email referencing the Project Update is sent with that message id, so a reply can be matched to the recipient.

**Evidence** [project.py L754–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L754-L784) `send_project_update_copy`

---

<a id="e-projects-184"></a>

### E-PROJECTS-184 · Collecting replies into the project update

`automation` · trigger `scheduler:hourly_maintenance` · applies to Project Update · confidence high

For every Project Update dated today with `sent` 0, replies not yet listed are appended to its `users` rows and the document is saved ignoring permissions. A reply is new when the count of identical user and status text pairs exceeds what is already stored.

**Evidence** [project.py L787–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L787-L794) `collect_project_status`; [project.py L797–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L797-L806) `get_uncollected_replies`; [hooks.py L557–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L565) `<module>`

**Tests cited** `TestProjectUpdate.test_replies_are_collected_once`

---

<a id="e-projects-185"></a>

### E-PROJECTS-185 · Which replies count and their content

`validation` · trigger `called-by:get_uncollected_replies` · applies to Project Update · confidence high

Received emails on the update are read oldest first. When per-user copies exist, only a direct reply to a copy sent from that copy's recipient address (case ignored) is credited; without copies the sender is used. The author must be a user listed on the project. The stored status is the reply part of the text (or the full content), converted from markdown and sanitised.

**Evidence** [project.py L809–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L809-L848) `get_project_update_replies`; [project.py L851–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L851-L872) `get_sent_copies`; [project.py L875–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L875-L883) `get_reply_author`

**Tests cited** `TestProjectUpdate.test_reply_from_someone_other_than_the_copy_recipient_is_skipped`, `TestProjectUpdate.test_reply_to_an_earlier_reply_is_skipped`

---

<a id="e-projects-186"></a>

### E-PROJECTS-186 · Daily project summary email

`automation` · trigger `scheduler:daily_maintenance` · applies to Project Update · confidence high

Each day, for every Project Update dated yesterday with `sent` 0, the collected replies are emailed to the enabled project users with the daily summary template, and the update is marked `sent` 1.

**Evidence** [project.py L886–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L886-L905) `send_project_status_email_to_users`; [project.py L1052–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1052-L1053) `get_users_email`; [hooks.py L568–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L568-L582) `<module>`

---

<a id="e-projects-187"></a>

### E-PROJECTS-187 · Periodic refresh of project totals

`automation` · trigger `scheduler:daily_maintenance` · applies to Project · confidence high

The job does nothing when Selling Settings `sales_update_frequency` is Each Transaction, or when it is Monthly and today is not day 1. Otherwise every project not Cancelled is loaded and saved, which reruns validation and all recalculations.

**Settings**

- Selling Settings `sales_update_frequency`

**Evidence** [project.py L908–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L908-L917) `update_project_sales_billing`; [hooks.py L568–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L568-L582) `<module>`

---

<a id="e-projects-188"></a>

### E-PROJECTS-188 · Duplicating a project

`automation` · trigger `api:erpnext.projects.doctype.project.project.create_duplicate_project` · applies to Project · confidence high

The POST method copies a saved project under a new name used as both name and `project_name`. The user must be able to read the source. The copy is inserted with no template so none of the template tasks are created, the source tasks are copied, and the template link is then restored directly.

**Refused when**

- Refused when the given project is unsaved.
- Refused without read permission on the source project.
- Refused when the new name equals the source name.

**Evidence** [project.py L664–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L664-L690) `create_duplicate_project`

---

<a id="e-projects-189"></a>

### E-PROJECTS-189 · Copying tasks to a duplicated project

`automation` · trigger `called-by:create_duplicate_project` · applies to Task · confidence high

Source tasks are copied in tree order (`lft`) with the new project, each parent replaced by its copy (empty when not copied) and dependencies cleared. In a second pass dependencies are restored, pointing to the copies where they exist and keeping the original task otherwise.

**Evidence** [project.py L693–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L693-L716) `copy_tasks`

**Tests cited** `TestProject.test_create_duplicate_project_links_tasks_to_their_copies`, `TestProject.test_create_duplicate_project_detaches_parents_outside_the_project`

---

<a id="e-projects-190"></a>

### E-PROJECTS-190 · Creating a project Kanban board

`automation` · trigger `api:erpnext.projects.doctype.project.project.create_kanban_board_if_not_exists` · applies to Project, Task · confidence high

With read permission on the project, an existing listable Task board filtered to this project is returned. Otherwise a board grouped by status and filtered to the project is created, named after `project_name` with a number appended if taken.

**Evidence** [project.py L920–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L920-L932) `create_kanban_board_if_not_exists`; [project.py L935–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L935-L941) `get_project_kanban_board`

**Tests cited** `TestProject.test_kanban_board_needs_project_read`, `TestProject.test_kanban_board_is_found_by_project_not_by_name`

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

Only tasks of the project the user may read are returned, with name, subject, status, priority, assignees, expected dates and progress. Empty values sort last in both directions, a Select field sorts by the position of its option, ties follow creation order, and search text matches subject or name.

**Evidence** [project.py L965–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L965-L1001) `get_project_tasks`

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

Tasks of the project not already in the target status are ordered topologically so each comes after the tasks it depends on; predecessors outside that set are not included.

**Porting notes**

- A dependency cycle makes the topological sort raise.

**Evidence** [project.py L1025–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1025-L1037) `get_tasks_in_dependency_order`

---

<a id="e-projects-195"></a>

### E-PROJECTS-195 · Default holiday list of a company

`defaulting` · trigger `called-by:get_holiday_list` · applies to Company · confidence high

Without a company the default company, else the first company, is used. A company without a `default_holiday_list` is refused.

**Refused when**

- Refused when the company has no default holiday list.

**Evidence** [project.py L1040–1049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1040-L1049) `get_holiday_list`

---

<a id="e-projects-196"></a>

### E-PROJECTS-196 · Refreshing purchase cost after purchases

`posting` · trigger `called-by:Purchase Invoice and Landed Cost Voucher` · applies to Project, Purchase Invoice, Landed Cost Voucher · confidence high

For each affected project, locked for update, the purchase cost is recalculated and stored with the gross margin fields without changing the modification time. Both Purchase Invoices and Landed Cost Vouchers (on their receipt rows' projects, on submit and cancel) do this only when Buying Settings `project_update_frequency` is Each Transaction.

**Settings**

- Buying Settings `project_update_frequency`

**Evidence** [project.py L1056–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1056-L1060) `update_purchase_cost`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`; [purchase_invoice.py L2156–2157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2156-L2157) `PurchaseInvoice.update_project`; [purchase_invoice.py L1021–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1021-L1022) `PurchaseInvoice.on_submit`; [landed_cost_voucher.py L469–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L469-L475) `LandedCostVoucher.update_project_purchase_cost`

---

<a id="e-projects-197"></a>

### E-PROJECTS-197 · Refreshing consumed material cost after stock movements

`posting` · trigger `called-by:stock controller and repost` · applies to Project, Stock Ledger Entry · confidence high

Stock transactions refresh the consumed material cost and gross margin of each project on their header or rows, locking each project. After a valuation repost the projects of the reposted vouchers of consumption types are found in the stock ledger, in batches of 1000 voucher numbers, and refreshed the same way.

**Evidence** [project.py L1063–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1063-L1067) `update_consumed_material_cost`; [project.py L1070–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1070-L1086) `update_consumed_material_cost_for_vouchers`; [stock_controller.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2471) `StockController.update_project_consumed_material_cost`; [repost_item_valuation.py L685–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L685-L687) `repost`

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

For users other than Administrator, any of the project fields read for the overview that their permission levels do not allow them to read is blanked. The due-soon horizon is today plus `DUE_SOON_DAYS`.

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

The summary says whether there are tasks, whether all of them are Cancelled, and how many there are. The next milestone is the open task with `is_milestone` due first, undated ones last, with days left from today (empty without a due date); all milestones are met when milestones exist and none is open.

**Evidence** [project_overview.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L96-L102) `ProjectOverview.summary`; [project_overview.py L104–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L104-L114) `ProjectOverview.milestone`; [project_overview.py L228–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L228-L234) `ProjectOverview.milestone_details`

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

An open task's single attention reason is, in order of priority, Overdue, Blocked, Unassigned (no assignee, group tasks excepted) or Due Soon; otherwise none. Its workflow status shows a stored Overdue as Open, and its displayed open status is Overdue only when the date test says so.

**Evidence** [project_overview.py L264–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L264-L278) `ProjectOverview.attention_reason`; [project_overview.py L290–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L290-L292) `ProjectOverview.open_status`; [project_overview.py L294–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L294-L296) `ProjectOverview.workflow_status`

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

Only for a Completed or Cancelled project. It finished on the latest completion date of its Completed tasks (`completed_on`, else last modification). Days late is that date minus `expected_end_date`, empty if either is missing. It counts total, completed, cancelled and open tasks, the completed tasks having both a due date and `completed_on`, and how many of those finished after the due date.

**Evidence** [project_overview.py L157–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L157-L183) `ProjectOverview.delivery`; [project_overview.py L314–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L314-L317) `ProjectOverview.is_closed`; [project_overview.py L319–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L319-L321) `ProjectOverview.can_be_late`; [project_overview.py L323–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L323-L324) `ProjectOverview.finished_late`; [project_overview.py L326–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L326-L328) `ProjectOverview.completed_date`

---

<a id="e-projects-209"></a>

### E-PROJECTS-209 · Overview: loose ends of a finished project

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

For a Completed or Cancelled project, the tasks still open are sorted by priority, due date (undated last) and name; the total and the first `ATTENTION_LIMIT` rows are returned, each labelled with its own status rather than Overdue.

**Evidence** [project_overview.py L207–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L207-L226) `ProjectOverview.loose_ends`

---

<a id="e-projects-210"></a>

### E-PROJECTS-210 · Overview: profitability card

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Project · confidence high

The card uses the stored `total_billed_amount` and `gross_margin`; cost is billed minus margin and the margin percent is `per_gross_margin` rounded to 1 decimal, empty when nothing is billed. It is omitted when any of `MARGIN_FIELDS` is hidden from the user.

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

Every task gets one outcome: Cancelled; Still Open when not Completed; No Due Date when it lacks a due date or completion date; otherwise Late or On Time. Outcomes that occur are listed in the fixed order with counts, names and total.

**Evidence** [project_overview_breakdown.py L63–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L63-L77) `TaskBreakdown.by_delivery`; [project_overview_breakdown.py L119–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L119-L126) `TaskBreakdown.outcome`

---

<a id="e-projects-215"></a>

### E-PROJECTS-215 · Completed tasks by the people who did them

`report` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

Completed non-group tasks are counted per person, taken from current assignees plus all ToDos for the task that are not Cancelled (completion empties the assignment field). A task with nobody counts under no user. Rows order by completed descending then late ascending, unassigned last.

**Evidence** [project_overview_breakdown.py L79–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L79-L100) `TaskBreakdown.by_completer`; [project_overview_breakdown.py L102–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L102-L117) `TaskBreakdown.assignees`

---

<a id="e-projects-216"></a>

### E-PROJECTS-216 · Planned against completed: when the chart is empty

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

No points are returned when `percent_complete_method` is Manual, the project is Cancelled, or every task is Cancelled (including when there are no tasks).

**Evidence** [project_overview_progress.py L27–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L27-L31) `PlannedVsCompleted.__init__`; [project_overview_progress.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L33-L40) `PlannedVsCompleted.build`

---

<a id="e-projects-217"></a>

### E-PROJECTS-217 · Planned against completed: series and summary

`report` · trigger `called-by:ProjectOverview.build` · applies to Project, Task · confidence high

Each axis date gets a planned percentage (only when there is a plan) and, up to today, a completed percentage; the latest point not after today is evaluated as of today including open progress. The result also has the today index, the counts of undated tasks and of Completed tasks without `completed_on`, the total, and for a Completed project with a plan the worst gap.

**Evidence** [project_overview_progress.py L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L42-L55) `PlannedVsCompleted.build`; [project_overview_progress.py L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L83-L92) `PlannedVsCompleted.point`

---

<a id="e-projects-218"></a>

### E-PROJECTS-218 · Planned and completed weights

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Task, Project · confidence high

Each task weighs `task_weight` under the Task Weight method with a non-zero total, else 1. Planned weight at a date sums tasks planned on or before it; completed weight sums closed tasks closed on or before it, plus, at the latest point and except under Task Completion, each open task's weight times `progress` over 100. Percentages are over the total weight, rounded to 1 decimal, 0 with no weight.

**Evidence** [project_overview_progress.py L194–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L194-L199) `PlannedVsCompleted.weights`; [project_overview_progress.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L94-L95) `PlannedVsCompleted.planned_weight`; [project_overview_progress.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L97-L101) `PlannedVsCompleted.completed_weight`; [project_overview_progress.py L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L103-L110) `PlannedVsCompleted.open_progress`; [project_overview_progress.py L112–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L112-L114) `PlannedVsCompleted.percent`

---

<a id="e-projects-219"></a>

### E-PROJECTS-219 · Planned and closed dates of a task

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Task · confidence high

A task is planned on its due date, else the project's `expected_end_date`, else the chart end. A closed task closes on `completed_on`, else its last modification; for a Cancelled task no later than the chart end. There is a plan when at least half the tasks have a due date.

**Evidence** [project_overview_progress.py L179–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L179-L185) `PlannedVsCompleted.planned_date`; [project_overview_progress.py L187–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L187-L192) `PlannedVsCompleted.closed_date`; [project_overview_progress.py L173–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L173-L177) `PlannedVsCompleted.has_plan`

---

<a id="e-projects-220"></a>

### E-PROJECTS-220 · Planned against completed: time axis

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Project · confidence high

The axis starts at the earliest of the expected start (or, without one, all task dates), the closing dates of Completed tasks, and today while the project is open. It ends at the latest of task due, start and completion dates, the start, `expected_end_date`, and today while open. Points are a whole number of weeks apart covering both ends, anchored on today for an open project whose range contains it, otherwise on the start. The today marker is absent for closed projects or when today is not a point.

**Evidence** [project_overview_progress.py L141–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L141-L152) `PlannedVsCompleted.axis_start`; [project_overview_progress.py L154–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L154-L162) `PlannedVsCompleted.axis_end`; [project_overview_progress.py L164–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L164-L171) `PlannedVsCompleted.task_dates`; [project_overview_progress.py L122–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L122-L139) `PlannedVsCompleted.axis_dates`; [project_overview_progress.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L116-L120) `PlannedVsCompleted.today_index`

---

<a id="e-projects-221"></a>

### E-PROJECTS-221 · Worst gap between planned and completed

`calculation` · trigger `called-by:PlannedVsCompleted.build` · applies to Task · confidence high

Over every planned date up to today, the gap is planned weight minus weight closed by that date, as a percentage of total weight. The largest positive gap, rounded to 1 decimal, and its date are returned; with no positive gap the date is empty.

**Formula**

gap = (planned - completed) / total * 100

**Evidence** [project_overview_progress.py L57–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L57-L81) `PlannedVsCompleted.worst_gap`

---

<a id="e-projects-222"></a>

### E-PROJECTS-222 · Unbilled billable time of a project

`calculation` · trigger `called-by:ProjectOverview.build` · applies to Timesheet, Project · confidence high

The card is omitted unless the user can read Timesheet and the field `base_billing_amount` of its rows. It sums `base_billing_amount` in the global default currency and, if permitted, `billing_hours` (otherwise empty) over the unbilled rows.

**Evidence** [project_overview_unbilled.py L9–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_unbilled.py#L9-L27) `get_unbilled_time`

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

The whitelisted method is restricted to the Projects Manager role. It processes every project with no limit. It checks once whether any Holiday record is dated today, and for each project counts its draft Project Updates (`docstatus` 0, any date) and reads the name, date and time of its Project Updates dated yesterday, in any state, then calls the email routine. It sends regardless of the project's frequency, status or whether any update exists.

**Evidence** [project_update.py L33–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L33-L80) `daily_reminder`

**Tests cited** `TestProjectUpdate.test_daily_reminder_runs_and_finds_yesterdays_update`

---

<a id="e-projects-228"></a>

### E-PROJECTS-228 · Project update reminder email: content and recipients

`integration` · trigger `called-by:daily_reminder` · applies to Project Update, Project User · confidence high

The email states the project name, frequency, expected start and end, percent progress, the number of yesterday's updates and the number of drafts, and tables each update's id, date and time. Unless a holiday is dated today, it is sent separately to every Project User row of the project without a limit, with a subject made from the project name.

**Evidence** [project_update.py L83–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L83-L142) `email_sending`

---

<a id="e-projects-229"></a>

### E-PROJECTS-229 · Project dashboard links and heatmap

`report` · trigger `called-by:framework dashboard` · applies to Project · confidence high

The Project dashboard shows a time sheet heatmap and links Task, Timesheet, Issue, Project Update, material, sales, purchase and Work Order documents through `project`, and offers the Timesheet Billing Summary report.

**Evidence** [project_dashboard.py L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_dashboard.py#L4-L20) `get_data`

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

Saving a task runs, in this order: project inherited from the parent and pushed to children, the group-conversion check, default end date, date checks, progress check, status rules, clearing completion on reopening, dependency list update, template dependency checks, completion date check, default weight, parent-is-group check, the completed-parent check, web form project permission and project access.

**Evidence** [task.py L97–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L97-L113) `Task.validate`

---

<a id="e-projects-234"></a>

### E-PROJECTS-234 · Task date checks

`validation` · trigger `validate` · applies to Task · confidence medium

Expected and actual start/end pairs are checked with the framework's from/to date check, followed by the parent task, child task and project date checks.

**Open questions**

- The exact comparison of `validate_from_to_dates` lives in the framework.

**Evidence** [task.py L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L115-L120) `Task.validate_dates`

---

<a id="e-projects-235"></a>

### E-PROJECTS-235 · Default task weight from its type

`defaulting` · trigger `validate` · applies to Task, Task Type · confidence high

When the task has a `type` and either `task_weight` is missing, or the type changed while the weight did not, the weight is copied from the Task Type `weight`.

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
