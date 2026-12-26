---
title: "E-CRM: rules 361 to 441"
description: "Rule catalogue for CRM, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [CRM](/kb/setup-crm/e-crm/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-crm-361"></a>

### E-CRM-361 · Lost opportunity report

`report` · trigger `report:Lost Opportunity` · applies to Lost Opportunity · confidence high

After the date range check the report returns its columns and rows of lost opportunities.

**Evidence** [lost_opportunity.py L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lost_opportunity/lost_opportunity.py#L17-L21) `execute`

---

<a id="e-crm-362"></a>

### E-CRM-362 · Lost opportunity columns

`report` · trigger `report:Lost Opportunity` · applies to Lost Opportunity · confidence high

Columns are opportunity, source document type, party, customer or lead name, opportunity type, lost reasons, sales stage and territory.

**Evidence** [lost_opportunity.py L24–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lost_opportunity/lost_opportunity.py#L24-L75) `get_columns`

---

<a id="e-crm-363"></a>

### E-CRM-363 · Lost opportunity rows

`report` · trigger `report:Lost Opportunity` · applies to Lost Opportunity · confidence high

Opportunities with status Lost of the filtered company whose `lost_on` lies between the from and to dates are listed, one row each in creation order, with all their lost reasons joined by a comma. The query applies no user permission filter.

**Porting notes**

- Uses a database string aggregation over the lost reason child rows.

**Evidence** [lost_opportunity.py L78–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lost_opportunity/lost_opportunity.py#L78-L107) `get_data`

---

<a id="e-crm-364"></a>

### E-CRM-364 · Lost opportunity filters

`report` · trigger `report:Lost Opportunity` · applies to Lost Opportunity · confidence high

Optional filters: territory including its descendants, source document type, party, and lost reason. The lost reason filter keeps opportunities having that reason among their rows, while the row still shows all their reasons.

**Evidence** [lost_opportunity.py L110–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lost_opportunity/lost_opportunity.py#L110-L133) `get_conditions`

---

<a id="e-crm-365"></a>

### E-CRM-365 · Opportunity summary entry point

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

The date range is checked, then the report returns columns, rows and a chart.

**Evidence** [opportunity_summary_by_sales_stage.py L18–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L18-L21) `execute`; [opportunity_summary_by_sales_stage.py L28–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L28-L33) `OpportunitySummaryBySalesStage.run`; [opportunity_summary_by_sales_stage.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L25-L26) `OpportunitySummaryBySalesStage.__init__`

---

<a id="e-crm-366"></a>

### E-CRM-366 · Company required for amounts

`validation` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

When `data_based_on` is Amount a company filter is mandatory, because amounts are converted to its currency.

**Refused when**

- Amount basis without a company: refused.

**Evidence** [opportunity_summary_by_sales_stage.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L35-L37) `OpportunitySummaryBySalesStage.validate_filters`

---

<a id="e-crm-367"></a>

### E-CRM-367 · Summary columns by grouping

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

The first column is the opportunity owner, the source (`utm_source`) or the opportunity type according to `based_on`, followed by one column per sales stage.

**Evidence** [opportunity_summary_by_sales_stage.py L39–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L39-L63) `OpportunitySummaryBySalesStage.get_columns`

---

<a id="e-crm-368"></a>

### E-CRM-368 · Sales stage columns

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

The stages are those the user can list, plus a Not Set column when any result row has no stage. Columns are integers for the Number basis and currency for the Amount basis.

**Evidence** [opportunity_summary_by_sales_stage.py L65–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L65-L89) `OpportunitySummaryBySalesStage.set_sales_stage_columns`; [opportunity_summary_by_sales_stage.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L91-L92) `OpportunitySummaryBySalesStage.get_sales_stage_label`

---

<a id="e-crm-369"></a>

### E-CRM-369 · Summary grouping and measure

`calculation` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

The grouping field is the assignment list `_assign` for Opportunity Owner, `utm_source` for Source and `opportunity_type` for Opportunity Type. The measure is a row count for Number and `opportunity_amount` for Amount; rows are then fetched and shaped.

**Evidence** [opportunity_summary_by_sales_stage.py L94–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L94-L110) `OpportunitySummaryBySalesStage.get_data`

---

<a id="e-crm-370"></a>

### E-CRM-370 · Summary query for counts

`calculation` · trigger `report:Opportunity Summary by Sales Stage (Number)` · applies to Opportunity Summary by Sales Stage · confidence high

Permission filtered opportunities matching the filters are counted per sales stage and grouping value.

**Evidence** [opportunity_summary_by_sales_stage.py L112–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L112-L121) `OpportunitySummaryBySalesStage.get_data_query`

---

<a id="e-crm-371"></a>

### E-CRM-371 · Summary query for amounts

`calculation` · trigger `report:Opportunity Summary by Sales Stage (Amount)` · applies to Opportunity Summary by Sales Stage · confidence high

Matching opportunities are fetched individually with conversion rate, currency and transaction date, converted to company currency, given Not Assigned when the grouping value is empty, and summed per stage and grouping value. No rounding is applied.

**Evidence** [opportunity_summary_by_sales_stage.py L123–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L123-L158) `OpportunitySummaryBySalesStage.get_data_query`

---

<a id="e-crm-372"></a>

### E-CRM-372 · Missing sales stage

`defaulting` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

A result row without a sales stage is given an internal marker so that it cannot collide with a real stage name.

**Evidence** [opportunity_summary_by_sales_stage.py L160–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L160-L162) `OpportunitySummaryBySalesStage.set_missing_sales_stage`; [opportunity_summary_by_sales_stage.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L14-L15) `<module>`

---

<a id="e-crm-373"></a>

### E-CRM-373 · Summary rows

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

One row is produced per grouping value; for every stage occurring in the results the cell holds that value\u2019s total, or nothing when it has none.

**Evidence** [opportunity_summary_by_sales_stage.py L164–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L164-L181) `OpportunitySummaryBySalesStage.get_rows`

---

<a id="e-crm-374"></a>

### E-CRM-374 · Splitting by opportunity owner

`calculation` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

When grouping by owner the assignment list is decoded; an empty or unreadable list counts as Not Assigned. With several assignees each of them receives the full count or amount of the group, so row totals can exceed the number of opportunities.

**Evidence** [opportunity_summary_by_sales_stage.py L183–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L183-L214) `OpportunitySummaryBySalesStage.get_formatted_data`

---

<a id="e-crm-375"></a>

### E-CRM-375 · Grouping by source or type

`calculation` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

For source and opportunity type the stored value is used as the row key.

**Evidence** [opportunity_summary_by_sales_stage.py L215–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L215-L219) `OpportunitySummaryBySalesStage.get_formatted_data`

---

<a id="e-crm-376"></a>

### E-CRM-376 · Accumulating summary cells

`calculation` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

Amounts or counts are added into the cell of a grouping value and stage, starting from 0.

**Evidence** [opportunity_summary_by_sales_stage.py L221–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L221-L223) `OpportunitySummaryBySalesStage.set_formatted_data_based_on_sales_stage`

---

<a id="e-crm-377"></a>

### E-CRM-377 · Summary filters

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

Optional filters: company, opportunity type, source, a list of statuses, and `transaction_date` between from and to dates when both are given. With no status filter all statuses are included.

**Evidence** [opportunity_summary_by_sales_stage.py L225–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L225-L245) `OpportunitySummaryBySalesStage.get_conditions`

---

<a id="e-crm-378"></a>

### E-CRM-378 · Summary chart

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

A line chart shows per listed stage the sum of counts or amounts of the grouped results (not multiplied by the number of assignees).

**Evidence** [opportunity_summary_by_sales_stage.py L247–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L247-L260) `OpportunitySummaryBySalesStage.get_chart_data`

---

<a id="e-crm-379"></a>

### E-CRM-379 · Converting summary amounts

`calculation` · trigger `report:Opportunity Summary by Sales Stage (Amount)` · applies to Opportunity Summary by Sales Stage · confidence high

Each amount, empty counting as 0, is multiplied by the rate of its opportunity towards the company currency.

**Evidence** [opportunity_summary_by_sales_stage.py L262–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L262-L265) `OpportunitySummaryBySalesStage.convert_to_base_currency`

---

<a id="e-crm-380"></a>

### E-CRM-380 · Rate used by the summary report

`calculation` · trigger `report:Opportunity Summary by Sales Stage (Amount)` · applies to Opportunity Summary by Sales Stage · confidence high

The stored `conversion_rate` is used when non-zero; else 1.0 for an empty or company currency; else the exchange rate of the transaction date is fetched.

**Evidence** [opportunity_summary_by_sales_stage.py L267–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.py#L267-L273) `OpportunitySummaryBySalesStage.get_conversion_rate`

---

<a id="e-crm-381"></a>

### E-CRM-381 · Prospects engaged but not converted report

`report` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

Default filter values are applied, then the report returns its columns and rows.

**Evidence** [prospects_engaged_but_not_converted.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L11-L17) `execute`

---

<a id="e-crm-382"></a>

### E-CRM-382 · Default filter values of the engagement report

`defaulting` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

An empty or zero `no_of_interaction` becomes 1 and an empty or zero `lead_age` becomes 60.

**Evidence** [prospects_engaged_but_not_converted.py L20–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L20-L24) `set_defaut_value_for_filters`

---

<a id="e-crm-383"></a>

### E-CRM-383 · Engagement report columns

`report` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

Columns are lead, name, organisation, reference document type, reference name, last communication content and its date.

**Evidence** [prospects_engaged_but_not_converted.py L27–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L27-L59) `get_columns`

---

<a id="e-crm-384"></a>

### E-CRM-384 · Engagement report rows

`report` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

For each permission filtered lead matching the filters, up to the chosen number of latest received communications are listed, one row each with lead, lead name, company name and the communication data. Leads without any communication do not appear.

**Evidence** [prospects_engaged_but_not_converted.py L69–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L69-L83) `get_data`

---

<a id="e-crm-385"></a>

### E-CRM-385 · Documents whose communications count for a lead

`calculation` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

For each lead the set is the lead itself plus the opportunities and quotations made to it and its issues not Closed, restricted to records the user can read.

**Evidence** [prospects_engaged_but_not_converted.py L86–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L86-L93) `get_references`; [prospects_engaged_but_not_converted.py L62–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L62-L66) `<module>`

---

<a id="e-crm-386"></a>

### E-CRM-386 · Latest received communications

`calculation` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

Communications referencing any of those documents (matched per document type) with `sent_or_received` Received are taken newest created first, limited to the chosen number; reference, content and communication date are returned.

**Evidence** [prospects_engaged_but_not_converted.py L96–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L96-L115) `get_received_communications`

---

<a id="e-crm-387"></a>

### E-CRM-387 · Reading linked documents with permission

`permission` · trigger `called-by: get_references` · applies to Prospects Engaged But Not Converted · confidence high

A document type the user may not read contributes nothing; otherwise records are listed with user permissions applied.

**Evidence** [prospects_engaged_but_not_converted.py L118–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L118-L121) `get_readable`

---

<a id="e-crm-388"></a>

### E-CRM-388 · Leads considered by the engagement report

`report` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

Leads whose status is not Converted and whose creation is on or before the age cut-off are considered, optionally a single chosen lead.

**Evidence** [prospects_engaged_but_not_converted.py L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L124-L130) `get_lead_filters`

---

<a id="e-crm-389"></a>

### E-CRM-389 · Lead age cut-off

`calculation` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

The cut-off is the current date and time minus `lead_age` days.

**Evidence** [prospects_engaged_but_not_converted.py L133–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.py#L133-L134) `get_creation_date_based_on_lead_age`

---

<a id="e-crm-390"></a>

### E-CRM-390 · Sales pipeline analytics entry point

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

The date range order is checked and the report runs with the filters.

**Evidence** [sales_pipeline_analytics.py L19–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L19-L22) `execute`; [sales_pipeline_analytics.py L26–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L26-L27) `SalesPipelineAnalytics.__init__`

---

<a id="e-crm-391"></a>

### E-CRM-391 · Mandatory pipeline filters

`validation` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

From date and to date are mandatory, and a company is mandatory when `based_on` is Amount.

**Refused when**

- No from date: refused.
- No to date: refused.
- Amount basis without a company: refused.

**Evidence** [sales_pipeline_analytics.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L29-L37) `SalesPipelineAnalytics.validate_filters`

---

<a id="e-crm-392"></a>

### E-CRM-392 · Pipeline report sequence

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

After filter validation the report builds columns, data and chart and returns them.

**Evidence** [sales_pipeline_analytics.py L39–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L39-L45) `SalesPipelineAnalytics.run`

---

<a id="e-crm-393"></a>

### E-CRM-393 · Pipeline columns

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

Columns are the period columns preceded by the pipeline column.

**Evidence** [sales_pipeline_analytics.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L47-L51) `SalesPipelineAnalytics.get_columns`

---

<a id="e-crm-394"></a>

### E-CRM-394 · Period columns

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

One column per period of the date range, integer for Number and currency for Amount.

**Evidence** [sales_pipeline_analytics.py L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L53-L57) `SalesPipelineAnalytics.set_range_columns`

---

<a id="e-crm-395"></a>

### E-CRM-395 · Pipeline column

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

The first column is the opportunity owner when `pipeline_by` is Owner and the sales stage when it is Sales Stage.

**Evidence** [sales_pipeline_analytics.py L59–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L59-L66) `SalesPipelineAnalytics.set_pipeline_based_on_column`

---

<a id="e-crm-396"></a>

### E-CRM-396 · Pipeline query fields

`data-model` · trigger `called-by: get_data` · applies to Sales Pipeline Analytics · confidence high

Owner groups by the assignment list and Sales Stage by the stage. The measure is a count or `opportunity_amount`. Periods come from the year and the month (range Monthly) or quarter (otherwise) of `expected_closing`.

**Evidence** [sales_pipeline_analytics.py L68–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L68-L95) `SalesPipelineAnalytics.get_fields`

---

<a id="e-crm-397"></a>

### E-CRM-397 · Pipeline counts

`calculation` · trigger `report:Sales Pipeline Analytics (Number)` · applies to Sales Pipeline Analytics · confidence high

Permission filtered opportunities are counted per pipeline value, year and period, ordered by year and period, and each row is given its period column key.

**Evidence** [sales_pipeline_analytics.py L100–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L100-L120) `SalesPipelineAnalytics.get_data`

---

<a id="e-crm-398"></a>

### E-CRM-398 · Pipeline amounts

`calculation` · trigger `report:Sales Pipeline Analytics (Amount)` · applies to Sales Pipeline Analytics · confidence high

Opportunities are fetched individually, converted to company currency and summed per pipeline value (empty counts as Not Assigned) and period, without rounding. The result is then pivoted.

**Evidence** [sales_pipeline_analytics.py L122–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L122-L152) `SalesPipelineAnalytics.get_data`

---

<a id="e-crm-399"></a>

### E-CRM-399 · Pipeline filters

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

Optional source, opportunity type, status, company and assignee filters apply. Without a status filter Lost and Closed are excluded. The assignee filter is a text match on the assignment list with wildcard characters escaped. `expected_closing` must lie between the from and to dates.

**Edge cases**

- Opportunities without an expected closing date are excluded.

**Evidence** [sales_pipeline_analytics.py L154–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L154-L180) `SalesPipelineAnalytics.get_conditions`

---

<a id="e-crm-400"></a>

### E-CRM-400 · Pipeline chart

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

A line chart has the period column labels and one data series.

**Evidence** [sales_pipeline_analytics.py L182–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L182-L194) `SalesPipelineAnalytics.get_chart_data`

---

<a id="e-crm-401"></a>

### E-CRM-401 · Pivoting the pipeline

`calculation` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

Each result is added into its pipeline value and period. For Owner, an empty assignment list is Not Assigned and otherwise it is decoded; for Sales Stage the stage is used as is.

**Evidence** [sales_pipeline_analytics.py L196–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L196-L219) `SalesPipelineAnalytics.get_periodic_data`

---

<a id="e-crm-402"></a>

### E-CRM-402 · Allocating to several owners

`calculation` · trigger `report:Sales Pipeline Analytics (Owner)` · applies to Sales Pipeline Analytics · confidence high

With several assignees each receives the full value, or only the filtered user when an assignee filter is set; with one assignee it goes to that user. Without an assignment list the plain value is used.

**Evidence** [sales_pipeline_analytics.py L221–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L221-L242) `SalesPipelineAnalytics.set_formatted_data`

---

<a id="e-crm-403"></a>

### E-CRM-403 · Assignee filter during pivoting

`calculation` · trigger `report:Sales Pipeline Analytics (Owner)` · applies to Sales Pipeline Analytics · confidence high

When an assignee filter is set, a result contributes only for entries of its assignment list equal to that user; otherwise every result is passed on.

**Evidence** [sales_pipeline_analytics.py L244–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L244-L250) `SalesPipelineAnalytics.check_for_assigned_to`

---

<a id="e-crm-404"></a>

### E-CRM-404 · Periods of the pipeline range

`calculation` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

Periods start at the first day of the month or quarter containing the from date and advance by 1 month for Monthly or 3 months otherwise while the start is on or before the to date.

**Evidence** [sales_pipeline_analytics.py L252–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L252-L261) `SalesPipelineAnalytics.get_periods`

---

<a id="e-crm-405"></a>

### E-CRM-405 · Start of a period

`calculation` · trigger `called-by: get_periods` · applies to Sales Pipeline Analytics · confidence high

The start is the first day of the first month of the block of months containing the date.

**Evidence** [sales_pipeline_analytics.py L263–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L263-L264) `SalesPipelineAnalytics.get_period_start`

---

<a id="e-crm-406"></a>

### E-CRM-406 · Period key and label

`calculation` · trigger `called-by: get_periods, set_row_periods` · applies to Sales Pipeline Analytics · confidence high

Monthly periods are keyed by lower cased month name and year and labelled with both; quarterly periods are keyed by quarter number and year.

**Evidence** [sales_pipeline_analytics.py L266–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L266-L272) `SalesPipelineAnalytics.get_period`

---

<a id="e-crm-407"></a>

### E-CRM-407 · Assigning results to periods

`calculation` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

The month of a result is its period number for Monthly, or quarter times 3 minus 2 for quarters; the result takes the key of that period and year.

**Evidence** [sales_pipeline_analytics.py L274–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L274-L277) `SalesPipelineAnalytics.set_row_periods`

---

<a id="e-crm-408"></a>

### E-CRM-408 · Chart series of the pipeline

`calculation` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

For every period the series sums the amounts or counts of the grouped results of that period, 0 when none.

**Evidence** [sales_pipeline_analytics.py L279–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L279-L288) `SalesPipelineAnalytics.append_to_dataset`

---

<a id="e-crm-409"></a>

### E-CRM-409 · Pipeline rows

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

One row per pipeline value holds, for every period occurring in the results, that value\u2019s total or 0.

**Evidence** [sales_pipeline_analytics.py L290–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L290-L299) `SalesPipelineAnalytics.append_data`

---

<a id="e-crm-410"></a>

### E-CRM-410 · Converting pipeline amounts

`calculation` · trigger `report:Sales Pipeline Analytics (Amount)` · applies to Sales Pipeline Analytics · confidence high

Each amount is multiplied by its conversion rate to the company currency.

**Evidence** [sales_pipeline_analytics.py L301–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L301-L304) `SalesPipelineAnalytics.convert_to_base_currency`

---

<a id="e-crm-411"></a>

### E-CRM-411 · Rate used by the pipeline report

`calculation` · trigger `report:Sales Pipeline Analytics (Amount)` · applies to Sales Pipeline Analytics · confidence high

A non-zero `conversion_rate` is used; else 1.0 for an empty or company currency; else the rate on the transaction date is fetched.

**Evidence** [sales_pipeline_analytics.py L306–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L306-L312) `SalesPipelineAnalytics.get_conversion_rate`

---

<a id="e-crm-412"></a>

### E-CRM-412 · Disabling Contact Us turns off opportunity creation

`automation` · trigger `on_update of Contact Us Settings` · applies to Contact Us Settings, CRM Settings · confidence high

When Contact Us Settings is saved with `is_disabled`, the CRM option to create opportunities from Contact Us is switched off.

**Evidence** [utils.py L11–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L11-L13) `disable_opportunity_creation_on_contact_us_disabled`; [hooks.py L470–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L470-L472) `<module>`

---

<a id="e-crm-413"></a>

### E-CRM-413 · Contact phone numbers copied to the lead

`automation` · trigger `validate of Contact` · applies to Contact, Lead · confidence high

If the contact is linked to a lead and has, or previously had, phone numbers, the lead phone and mobile are set to the contact\u2019s values where they differ, including clearing them, without changing the modification time. Past calls are then linked to the lead.

**Edge cases**

- Only one linked lead is updated.

**Evidence** [utils.py L16–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L16-L28) `update_lead_phone_numbers`; [hooks.py L499–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L499-L503) `<module>`

---

<a id="e-crm-414"></a>

### E-CRM-414 · Which numbers are copied

`calculation` · trigger `called-by: update_lead_phone_numbers` · applies to Contact, Lead · confidence high

The contact primary phone and mobile are used; if neither is set but numbers exist, the first number is used for both; with no numbers both are empty.

**Evidence** [utils.py L31–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L31-L37) `get_lead_phone_numbers`

---

<a id="e-crm-415"></a>

### E-CRM-415 · Whether the contact had numbers

`calculation` · trigger `called-by: update_lead_phone_numbers` · applies to Contact · confidence high

`had_phone_numbers` answers whether the contact had phone rows before the current save. It reads the stored previous version of the contact (`get_doc_before_save`) and is true only when that version exists and its `phone_nos` table is not empty. A new contact therefore counts as having had none.

**Evidence** [utils.py L40–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L40-L42) `had_phone_numbers`

---

<a id="e-crm-416"></a>

### E-CRM-416 · Linking past calls after a silent lead update

`integration` · trigger `called-by: update_lead_phone_numbers` · applies to Lead, Call Log · confidence high

Because the direct write skips lead hooks, the telephony routine that links existing calls is run for the lead explicitly.

**Evidence** [utils.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L45-L49) `link_existing_conversations_of_lead`

---

<a id="e-crm-417"></a>

### E-CRM-417 · Copying comments to a new record

`automation` · trigger `called-by: opportunity and prospect creation, add lead to prospect` · applies to Comment, Opportunity, Prospect · confidence high

Only when the source may be read (or permissions are ignored), every user comment of the source is duplicated onto the target, ignoring permissions.

**Evidence** [utils.py L52–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L52-L66) `copy_comments`

---

<a id="e-crm-418"></a>

### E-CRM-418 · Linking communications to a new record

`automation` · trigger `called-by: opportunity and prospect creation` · applies to Communication, Opportunity, Prospect · confidence high

Only when the source may be read, each communication of the source gets an extra link to the target, saved automatically.

**Evidence** [utils.py L69–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L69-L77) `link_communications`

---

<a id="e-crm-419"></a>

### E-CRM-419 · Communications of a record

`calculation` · trigger `called-by: link_communications` · applies to Communication · confidence high

The communications referencing the record plus those having a Communication Link to it that are not already in the first set; no permission filter.

**Evidence** [utils.py L80–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L80-L90) `get_linked_communication_list`

---

<a id="e-crm-420"></a>

### E-CRM-420 · New communications linked to the prospect

`automation` · trigger `after_insert of Communication` · applies to Communication, Prospect · confidence high

When the communication refers to a lead or opportunity belonging to a prospect, a timeline link to the prospect is added once and written directly.

**Evidence** [utils.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L93-L108) `link_communications_with_prospect`; [hooks.py L461–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L461-L465) `<module>`

---

<a id="e-crm-421"></a>

### E-CRM-421 · Received mail touches the lead or opportunity

`automation` · trigger `after_insert of Communication` · applies to Communication, Lead, Opportunity · confidence high

For a received communication referring to a Lead or Opportunity, when CRM Settings `update_timestamp_on_new_communication` is on, the record modification time is set to now.

**Settings**

- CRM Settings `update_timestamp_on_new_communication`.

**Edge cases**

- This also postpones auto closing of replied opportunities.

**Evidence** [utils.py L111–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L111-L122) `update_modified_timestamp`; [hooks.py L461–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L461-L465) `<module>`

---

<a id="e-crm-422"></a>

### E-CRM-422 · Prospect of a lead or opportunity

`calculation` · trigger `called-by: communication and event hooks` · applies to Prospect, Lead, Opportunity · confidence high

For a Lead: the prospect listing it. For an opportunity from a Lead: the prospect listing the opportunity; from a Prospect: that party. Otherwise none.

**Evidence** [utils.py L125–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L125-L139) `get_linked_prospect`

---

<a id="e-crm-423"></a>

### E-CRM-423 · New events include the prospect

`automation` · trigger `after_insert of Event` · applies to Event, Prospect · confidence high

When the first event participant has a linked prospect, the prospect is added as participant and the event saved.

**Edge cases**

- Only the first participant is examined.

**Evidence** [utils.py L142–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L142-L149) `link_events_with_prospect`; [hooks.py L467–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L467-L469) `<module>`

---

<a id="e-crm-424"></a>

### E-CRM-424 · Moving open tasks to the opportunity

`automation` · trigger `called-by: opportunity after_insert` · applies to ToDo, Lead, Opportunity · confidence high

Only when the source may be read, its open to-dos are re-pointed to the new record and saved, with the caller\u2019s ignore-permissions flag.

**Evidence** [utils.py L152–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L152-L162) `link_open_tasks`

---

<a id="e-crm-425"></a>

### E-CRM-425 · Adding open events to a new record

`automation` · trigger `called-by: opportunity and prospect creation, add lead to prospect` · applies to Event, Opportunity, Prospect · confidence high

Only when the source may be read, the target is added as participant to every open event of the source, saved with the ignore-permissions flag.

**Evidence** [utils.py L165–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L165-L173) `link_open_events`

---

<a id="e-crm-426"></a>

### E-CRM-426 · Activities of a record

`integration` · trigger `api: erpnext.crm.utils.get_open_activities` · applies to Lead, Opportunity, Prospect · confidence high

Permission on the referenced document is required. It returns open tasks, open events, closed tasks and closed events.

**Refused when**

- No permission on the referenced record: refused.

**Evidence** [utils.py L177–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L177-L192) `get_open_activities`

---

<a id="e-crm-427"></a>

### E-CRM-427 · Closed tasks of a record

`calculation` · trigger `called-by: get_open_activities` · applies to ToDo · confidence high

Closed history is every to-do whose status is not Open, including cancelled ones.

**Evidence** [utils.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L195-L196) `get_closed_todos`

---

<a id="e-crm-428"></a>

### E-CRM-428 · Open tasks of a record

`calculation` · trigger `called-by: activities, link_open_tasks` · applies to ToDo · confidence high

The open tasks of a record are its to-dos with status Open, obtained from the shared to-do query (`get_filtered_todos`). To-dos in any other status are not included.

**Evidence** [utils.py L199–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L199-L200) `get_open_todos`

---

<a id="e-crm-429"></a>

### E-CRM-429 · Open events of a record

`calculation` · trigger `called-by: activities, link_open_events` · applies to Event · confidence high

The open events of a record are obtained from the shared event query with its open flag set, so only events whose status is Open are returned.

**Evidence** [utils.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L203-L204) `get_open_events`

---

<a id="e-crm-430"></a>

### E-CRM-430 · Past events of a record

`calculation` · trigger `called-by: activities` · applies to Event · confidence high

The past events of a record are obtained from the shared event query with its open flag cleared, so events in any status other than Open are returned.

**Evidence** [utils.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L207-L208) `get_closed_events`

---

<a id="e-crm-431"></a>

### E-CRM-431 · Read access decides carry forward

`permission` · trigger `called-by: carry forward helpers` · applies to Lead, Opportunity, Prospect · confidence high

History may be carried forward when permissions are being ignored or the user can read the source record.

**Evidence** [utils.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L211-L213) `can_read_source`

---

<a id="e-crm-432"></a>

### E-CRM-432 · To-do query

`calculation` · trigger `called-by: activities` · applies to ToDo · confidence high

To-dos referencing the record with the given status are returned with description, assignee and date, earliest date first, without permission filtering.

**Evidence** [utils.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L216-L227) `get_filtered_todos`

---

<a id="e-crm-433"></a>

### E-CRM-433 · Event query

`calculation` · trigger `called-by: activities` · applies to Event · confidence high

Events having the record as participant are returned by start time; open means status Open and closed means any other status.

**Evidence** [utils.py L230–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L230-L260) `get_filtered_events`

---

<a id="e-crm-434"></a>

### E-CRM-434 · Events today reopen leads and opportunities

`automation` · trigger `scheduler: daily_maintenance` · applies to Lead, Opportunity, Event · confidence high

For every participant that is a Lead or Opportunity of an Open event starting today, the status is set to Open directly, but only from Lead, Replied or Interested for leads and from Replied for opportunities.

**Evidence** [utils.py L263–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L263-L286) `open_leads_opportunities_based_on_todays_event`; [utils.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L8-L8) `<module>`; [hooks.py L569–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L599) `<module>`

---

<a id="e-crm-435"></a>

### E-CRM-435 · Adding a CRM note

`integration` · trigger `api: CRMNote.add_note` · applies to Lead, Opportunity, Prospect · confidence high

A note row is appended, the document saved (so normal permissions and validations apply) and users mentioned in the note are notified.

**Evidence** [utils.py L291–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L291-L294) `CRMNote.add_note`

---

<a id="e-crm-436"></a>

### E-CRM-436 · Editing a CRM note

`integration` · trigger `api: CRMNote.edit_note` · applies to Lead, Opportunity, Prospect · confidence high

The note text of the row with the given id is replaced and the document saved; an unknown id changes nothing but still saves.

**Evidence** [utils.py L297–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L297-L302) `CRMNote.edit_note`

---

<a id="e-crm-437"></a>

### E-CRM-437 · Deleting a CRM note

`integration` · trigger `api: CRMNote.delete_note` · applies to Lead, Opportunity, Prospect · confidence high

The row with the given id is removed and the document saved.

**Evidence** [utils.py L305–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L305-L310) `CRMNote.delete_note`

---

<a id="e-crm-438"></a>

### E-CRM-438 · Note author and time are server controlled

`defaulting` · trigger `validate` · applies to Lead, Opportunity, Prospect · confidence high

Existing note rows keep the stored `added_by` and `added_on`. A new row gets the session user and the current time, unless it already carries both and matches a note of a source lead by text, author and time.

**Evidence** [utils.py L312–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L312-L327) `CRMNote.set_note_authors`

---

<a id="e-crm-439"></a>

### E-CRM-439 · Notes of source leads

`calculation` · trigger `called-by: set_note_authors` · applies to Lead, Opportunity, Prospect · confidence high

Only when there are source leads and some new row carries an author and time, the notes of those leads are read and keyed by text, author and time.

**Evidence** [utils.py L329–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L329-L339) `CRMNote.get_lead_notes`

---

<a id="e-crm-440"></a>

### E-CRM-440 · Default source leads

`data-model` · trigger `called-by: get_lead_notes` · applies to Lead, Opportunity, Prospect · confidence high

By default a document has no source leads; opportunities and prospects override this.

**Evidence** [utils.py L341–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L341-L342) `CRMNote.get_source_leads`

---

<a id="e-crm-441"></a>

### E-CRM-441 · Note identity key

`data-model` · trigger `called-by: set_note_authors` · applies to Lead, Opportunity, Prospect · confidence high

Two notes are the same when text, author and parsed time are equal.

**Evidence** [utils.py L345–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L345-L346) `get_note_key`

---
