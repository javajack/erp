---
title: "E-ACC-BUDGET: rules 125 to 245"
description: "Rule catalogue for Budgets, subscriptions, dunning, statements and report templates, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Budgets, subscriptions, dunning, statements and report templates](/kb/accounting/e-acc-budget/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-budget-125"></a>

### E-ACC-BUDGET-125 · Value pending legacy orders

`calculation` · trigger `called-by:get_ordered_amount` · applies to Budget · confidence high

Join order items to submitted non-Closed orders with amount above billed amount and matching expense account. Require exact dimension if field and value exist. Use parent transaction dates within the full linked fiscal years. Convert each remainder at the parent rate, defaulting only null rates to one. Return zero for null or empty aggregates.

**Conditions**

- Join order items to submitted non-Closed orders with amount above billed amount and matching expense account.

**Edge cases**

- The dimension filter uses the transaction's own dimension value, so orders booked on other nodes under a group budget are not counted.

**Porting notes**

- There is no separate company filter.

**Formula**

Company amount = sum of (amount − `billed_amt`) × `conversion_rate` over qualifying rows.

**Evidence** [budget.py L775–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L775-L807) `get_ordered_amount`

**Tests cited** `TestBudget.test_monthly_budget_crossed_for_po_in_foreign_currency_legacy_controller`

---

<a id="e-acc-budget-126"></a>

### E-ACC-BUDGET-126 · Measure actual budget use

`calculation` · trigger `called-by:get_actual_expense` · applies to Budget · confidence high

When the caller gives no `budget_against_doctype`, it is derived from the field name `budget_against_field` by turning it into its title form (`frappe.unscrub`). Actual budget use is the sum of debits less the sum of credits of GL Entry rows that are submitted, not cancelled, of the given company and account, dated from `budget_start_date` to `budget_end_date` inclusive and, when `month_end_date` is set, not after it. For a tree dimension the rows counted are those on the dimension value held in the parameters and on all its descendants (by `lft` and `rgt`); otherwise the value must match exactly. In the transaction check the parameters hold the transaction's own dimension value, not the budget's, so under a budget on a group node only the subtree of the transaction's node is measured; during budget validation they hold the budget's value. A missing sum counts as zero and the result can be negative.

**Conditions**

- Include submitted uncancelled ledger entries for company and account in the inclusive budget dates, also at or before month end if supplied.

**Porting notes**

- The tree bounds read for one dimension are stored back into the shared parameters.

**Formula**

Actual = sum(debit) - sum(credit)

**Evidence** [budget.py L827–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L827-L874) `get_actual_expense`

**Tests cited** `TestBudget.test_monthly_budget_against_group_cost_center`, `TestBudget.test_monthly_budget_against_parent_group_cost_center`

---

<a id="e-acc-budget-127"></a>

### E-ACC-BUDGET-127 · Accumulate available allocation

`calculation` · trigger `called-by:get_accumulated_monthly_budget` · applies to Budget · confidence high

Join distribution rows to their named budget and include each whose start is on or before the posting day. Sum entire qualifying amounts without prorating or filtering by end date. Convert the result to floating form, using zero for null or absent data.

**Conditions**

- Join distribution rows to their named budget and include each whose start is on or before the posting day.

**Formula**

Available amount = sum of started allocations.

**Evidence** [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

**Tests cited** `TestBudget.test_action_for_cumulative_limit`, `TestBudget.test_evenly_distribute_budget`

---

<a id="e-acc-budget-128"></a>

### E-ACC-BUDGET-128 · Initialize batch checks

`defaulting` · trigger `called-by:BudgetValidation.__init__` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

Prefer a supplied document's type, company and transaction date. Otherwise use the first ledger row's company and posting date for the entire map. Resolve fiscal year and bounds without company filtering, load dimensions and cache the company exception role and Budget amount precision.

**Conditions**

- Prefer a supplied document's type, company and transaction date. Otherwise use the first ledger row's company and posting date for the entire map.

**Settings**

- Company `exception_budget_approver_role` determines the user's warning override.

**Porting notes**

- Batches spanning companies or years share the first row's context.
- A Material Request is dated here by `transaction_date`, while the older budget check uses `schedule_date` for it.

**Evidence** [budget_controller.py L19–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L41) `BudgetValidation.__init__`; [buying_controller.py L1921–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1921-L1925) `BuyingController.validate_budget`

---

<a id="e-acc-budget-129"></a>

### E-ACC-BUDGET-129 · Resolve field precision

`calculation` · trigger `called-by:BudgetValidation.__init__` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For the budget amount, look up the field definition without a document or explicit currency. Explicit field precision takes priority. Currency fields otherwise use configured currency precision if non-null, then the number format precision, substituting a cached currency format when enabled and available. Other fields use integer float precision or three.

**Conditions**

- For the budget amount, look up the field definition without a document or explicit currency.

**Settings**

- System Settings `use_number_format_from_currency` allows the currency format to supersede the default.

**Formula**

Precision = first applicable field, currency or format precision.

**Evidence** [budget_controller.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L41-L41) `BudgetValidation.__init__`; [__init__.py L721–727](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L721-L727) `<module>`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `<module>`

---

<a id="e-acc-budget-130"></a>

### E-ACC-BUDGET-130 · Load batch candidates

`report` · trigger `called-by:BudgetValidation.get_dimensions` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

Read all Accounting Dimension names without filtering disabled records and load lazy documents, then append cost center and project. Select all submitted company budgets covering the document date inclusively, including all dimension columns, account, amount, boundaries, years and the four applicability switches and action pairs. Annotate each with tree status from the selected dimension's metadata.

**Conditions**

- Read all Accounting Dimension names without filtering disabled records and load lazy documents, then append cost center and project.

**Evidence** [budget_controller.py L168–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L168-L177) `BudgetValidation.get_dimensions`; [budget_controller.py L179–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L179-L223) `BudgetValidation.get_budget_records`

---

<a id="e-acc-budget-131"></a>

### E-ACC-BUDGET-131 · Expand grouped budgets

`state` · trigger `called-by:BudgetValidation.get_child_nodes` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For a tree dimension marked as a group, fetch the selected node's nested-set bounds. Map every node contained inclusively, including the group itself, to the budget using normalized dimension field, node name and account. Otherwise map only the selected value. Later candidates overwrite identical keys without explicit query ordering.

**Conditions**

- For a tree dimension marked as a group, fetch the selected node's nested-set bounds.

**Evidence** [budget_controller.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L116-L120) `BudgetValidation.get_child_nodes`; [budget_controller.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L123-L124) `BudgetValidation.budget_keys`; [budget_controller.py L126–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L126-L143) `BudgetValidation.build_budget_keys`

**Tests cited** `TestBudget.test_monthly_budget_against_group_cost_center`, `TestBudget.test_monthly_budget_against_parent_group_cost_center`

---

<a id="e-acc-budget-132"></a>

### E-ACC-BUDGET-132 · Group transaction rows

`state` · trigger `called-by:BudgetValidation.build_item_keys` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For Purchase Orders and Material Requests, iterate all items and all populated dimensions. Group by dimension field, value and expense account. For ledger maps use ledger account in place of expense account. Preserve every repeated row in a list.

**Conditions**

- For Purchase Orders and Material Requests, iterate all items and all populated dimensions.

**Evidence** [budget_controller.py L149–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L149-L166) `BudgetValidation.build_item_keys`

**Tests cited** `TestBudget.test_budget_includes_other_items`

---

<a id="e-acc-budget-133"></a>

### E-ACC-BUDGET-133 · Intersect and initialize keys

`state` · trigger `called-by:BudgetValidation.validate` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

Build budget keys then item keys and visit only their intersection. Skip ledger groups whose summed debit less credit rounded at budget precision is nonpositive. Retain budget and amount, compute started allocations at document date, initialize existing and current requested, ordered and actual amounts to zero and attach matching items or ledger rows. Claim qualifying budgets before overbooking checks.

**Conditions**

- Build budget keys then item keys and visit only their intersection. Skip ledger groups whose summed debit less credit rounded at budget precision is nonpositive.

**Evidence** [budget_controller.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L46) `BudgetValidation.validate`; [budget_controller.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L48-L51) `BudgetValidation.build_validation_map`; [budget_controller.py L53–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L53-L79) `BudgetValidation.initialize_dict`; [budget_controller.py L81–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L81-L83) `BudgetValidation.overlap`; [budget_controller.py L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L85-L91) `BudgetValidation.build_to_validate_map`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`

**Tests cited** `TestBudget.test_monthly_budget_on_cancellation1`, `TestBudget.test_monthly_budget_on_cancellation2`, `TestBudget.test_concurrent_purchase_orders_respect_stop_budget`

---

<a id="e-acc-budget-134"></a>

### E-ACC-BUDGET-134 · Identify blocking budgets

`state` · trigger `called-by:BudgetValidation.validate` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For each retained key, inspect request, order, actual and cumulative categories. Claim the budget if any enabled category has Stop in its annual or accumulated monthly action. Disabled categories and warning-only configurations do not trigger a claim.

**Conditions**

- For each retained key, inspect request, order, actual and cumulative categories.

**Evidence** [budget_controller.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L46) `BudgetValidation.validate`; [budget.py L34–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L34-L52) `<module>`; [budget.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L594-L598) `has_stop_action`

**Tests cited** `TestBudget.test_concurrent_purchase_orders_respect_stop_budget`, `TestBudget.test_warn_only_budget_is_not_claimed`, `TestBudget.test_warn_only_budget_is_not_claimed`

---

<a id="e-acc-budget-135"></a>

### E-ACC-BUDGET-135 · Evaluate twice per key

`automation` · trigger `called-by:BudgetValidation.validate_for_overbooking` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For each retained key first fetch pending orders then pending requests. Run order, request, actual and cumulative checks in that order before fetching existing actuals. For ledger maps add the unrounded sum of matching debit less credit as current actual. Submitted purchasing documents already enter the queries and their current increments remain zero. Fetch existing actuals and repeat the full sequence.

**Conditions**

- For each retained key first fetch pending orders then pending requests.

**Porting notes**

- Warning actions can run twice. An early refusal precedes any offset from negative existing actuals.

**Evidence** [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L408–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L408-L413) `BudgetValidation.handle_actions`; [budget_controller.py L415–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L415-L418) `BudgetValidation.handle_cumulative_overlimit`

**Tests cited** `TestBudget.test_budget_includes_other_items`, `TestBudget.test_action_for_cumulative_limit`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-136"></a>

### E-ACC-BUDGET-136 · Sum company order commitments

`calculation` · trigger `called-by:BudgetValidation.get_ordered_amount` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For a supplied key join items to submitted company orders excluding Closed within the document fiscal year's inclusive transaction dates. Require exact item dimension and expense account and amount greater than billed. Treat null arithmetic operands as zero except a null conversion rate becomes one. Store the unrounded aggregate or zero. A missing key does nothing.

**Conditions**

- For a supplied key join items to submitted company orders excluding Closed within the document fiscal year's inclusive transaction dates.

**Formula**

Ordered amount = sum of (amount − `billed_amt`) × order `conversion_rate` over eligible items.

**Evidence** [budget_controller.py L225–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L225-L253) `BudgetValidation.get_ordered_amount`

**Tests cited** `TestBudget.test_monthly_budget_crossed_for_po`, `TestBudget.test_monthly_budget_crossed_for_po_in_foreign_currency`

---

<a id="e-acc-budget-137"></a>

### E-ACC-BUDGET-137 · Sum company request commitments

`calculation` · trigger `called-by:BudgetValidation.get_requested_amount` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For a supplied key join items to submitted company Purchase requests excluding Stopped within the document fiscal year's inclusive transaction dates. Require exact dimension and expense account and stock quantity strictly greater than ordered. Treat null quantities and rate in the expression as zero and store the unrounded aggregate or zero. No conversion factor fallback is supplied.

**Conditions**

- For a supplied key join items to submitted company Purchase requests excluding Stopped within the document fiscal year's inclusive transaction dates.

**Formula**

Requested amount = sum of (`stock_qty` − `ordered_qty`) × rate / `conversion_factor` over eligible items.

**Evidence** [budget_controller.py L255–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L255-L286) `BudgetValidation.get_requested_amount`

**Tests cited** `TestBudget.test_monthly_budget_crossed_for_mr`, `TestBudget.test_budget_ignores_over_ordered_requests`, `TestBudget.test_budget_counts_requested_amount_in_purchase_uom`, `TestBudget.test_budget_allows_request_equal_to_budget_with_fractional_uom`, `TestBudget.test_budget_ignores_over_ordered_requests`, `TestBudget.test_budget_counts_requested_amount_in_purchase_uom`

---

<a id="e-acc-budget-138"></a>

### E-ACC-BUDGET-138 · Read existing annual actuals

`calculation` · trigger `called-by:BudgetValidation.get_actual_expense` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For a supplied key require uncancelled company ledger rows matching account, exact dimension value, fiscal year and inclusive fiscal year posting dates. Store debit sum minus credit sum or zero. No separate submission test, month cutoff or sibling expansion appears here.

**Conditions**

- For a supplied key require uncancelled company ledger rows matching account, exact dimension value, fiscal year and inclusive fiscal year posting dates.

**Edge cases**

- The range runs to the fiscal year end, not to the document date, so later-dated entries of the same year also count against the allocation accumulated up to the document date.

**Formula**

Existing actual = sum of debit − sum of credit.

**Evidence** [budget_controller.py L288–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L288-L305) `BudgetValidation.get_actual_expense`

**Tests cited** `TestBudget.test_yearly_budget_crossed_stop1`

---

<a id="e-acc-budget-139"></a>

### E-ACC-BUDGET-139 · Compare individual annual limits

`validation` · trigger `called-by:BudgetValidation.handle_individual_doctype_action` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For each enabled category use its own existing and current amounts, full budget and annual action. Compare orders alone, requests alone and actuals alone, regardless of the incoming type. Round existing plus current less budget at budget amount precision. Only positive excess invokes the annual action with account, dimension, limit and excess in company currency.

**Conditions**

- For each enabled category use its own existing and current amounts, full budget and annual action.

**Evidence** [budget_controller.py L326–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L326-L342) `BudgetValidation.handle_individual_doctype_action`; [budget_controller.py L357–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L357-L372) `BudgetValidation.handle_purchase_order_overlimit`; [budget_controller.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L374-L389) `BudgetValidation.handle_material_request_overlimit`; [budget_controller.py L391–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L391-L406) `BudgetValidation.handle_actual_expense_overlimit`

**Tests cited** `TestBudget.test_yearly_budget_crossed_stop1`, `TestBudget.test_yearly_budget_crossed_stop2`

---

<a id="e-acc-budget-140"></a>

### E-ACC-BUDGET-140 · Compare individual accumulated limits

`validation` · trigger `called-by:BudgetValidation.handle_individual_doctype_action` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For each enabled order, request or actual category use its corresponding monthly action. Subtract the accumulated allocation from that category's existing plus current amounts and round at budget precision. Invoke the action only above zero with account, dimension and company-currency limit and excess.

**Conditions**

- For each enabled order, request or actual category use its corresponding monthly action.

**Evidence** [budget_controller.py L326–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L326-L331) `BudgetValidation.handle_individual_doctype_action`; [budget_controller.py L344–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L344-L355) `BudgetValidation.handle_individual_doctype_action`; [budget_controller.py L357–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L357-L372) `BudgetValidation.handle_purchase_order_overlimit`; [budget_controller.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L374-L389) `BudgetValidation.handle_material_request_overlimit`; [budget_controller.py L391–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L391-L406) `BudgetValidation.handle_actual_expense_overlimit`

**Tests cited** `TestBudget.test_monthly_budget_crossed_stop1`, `TestBudget.test_monthly_budget_crossed_for_mr`, `TestBudget.test_monthly_budget_crossed_for_po`

---

<a id="e-acc-budget-141"></a>

### E-ACC-BUDGET-141 · Check combined monthly exposure

`calculation` · trigger `called-by:BudgetValidation.handle_cumulative_overlimit` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

With cumulative control enabled, perform the monthly comparison before the annual one. Sum existing orders, requests and actuals and their three current increments, including amounts from individually disabled categories. Only positive rounded excess invokes the cumulative monthly action with account, dimension, company-currency limit, contributors and excess.

**Conditions**

- With cumulative control enabled, perform the monthly comparison before the annual one.

**Formula**

Excess = round(combined exposure − accumulated budget, budget precision).

**Evidence** [budget_controller.py L415–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L415-L418) `BudgetValidation.handle_cumulative_overlimit`; [budget_controller.py L420–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L420-L433) `BudgetValidation.budget_applicable_for`; [budget_controller.py L435–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L435-L462) `BudgetValidation.handle_cumulative_overlimit_for_monthly`

**Tests cited** `TestBudget.test_action_for_cumulative_limit`, `TestBudget.test_action_for_cumulative_limit`

---

<a id="e-acc-budget-142"></a>

### E-ACC-BUDGET-142 · Check combined annual exposure

`calculation` · trigger `called-by:BudgetValidation.handle_cumulative_overlimit` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

When cumulative control is on and execution reaches the annual comparison, include all existing and current order, request and actual figures. Subtract the full budget and round at budget precision. A positive result invokes the cumulative annual action with company-currency limit, excess, dimension, account and contributors. Otherwise no annual action runs.

**Conditions**

- When cumulative control is on and execution reaches the annual comparison, include all existing and current order, request and actual figures.

**Formula**

Excess = round(combined exposure − full budget, budget precision).

**Evidence** [budget_controller.py L415–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L415-L418) `BudgetValidation.handle_cumulative_overlimit`; [budget_controller.py L464–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L464-L488) `BudgetValidation.handle_cumulative_overlimit_for_annual`

**Tests cited** `TestBudget.test_action_for_cumulative_limit`

---

<a id="e-acc-budget-143"></a>

### E-ACC-BUDGET-143 · Describe contributors

`report` · trigger `called-by:BudgetValidation.budget_applicable_for` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

For cumulative explanations, list purchases, requests and actual expenses in that order only when individually enabled with nonzero existing amounts. Append the current document for a nonzero combined current increment. Quote each label and join with plus signs. An empty list yields empty text.

**Conditions**

- For cumulative explanations, list purchases, requests and actual expenses in that order only when individually enabled with nonzero existing amounts.

**Evidence** [budget_controller.py L420–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L420-L433) `BudgetValidation.budget_applicable_for`

---

<a id="e-acc-budget-144"></a>

### E-ACC-BUDGET-144 · Apply the approver exception

`permission` · trigger `called-by:BudgetValidation.stop` · applies to Budget, Material Request, Purchase Order, GL Entry · confidence high

When the configured exception role belongs to the session user, issue a warning and return for any dispatched action, even Ignore. Otherwise Warn displays the overrun, Stop throws and other values do nothing.

**Conditions**

- When the configured exception role belongs to the session user, issue a warning and return for any dispatched action, even Ignore.

**Refused when**

- Stop for a user without the override refuses the operation and reports the budget excess.

**Evidence** [budget_controller.py L307–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L307-L308) `BudgetValidation.stop`; [budget_controller.py L310–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L310-L311) `BudgetValidation.warn`; [budget_controller.py L313–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L313-L324) `BudgetValidation.execute_action`

**Tests cited** `TestBudget.test_exception_approver_role`, `TestBudget.test_monthly_budget_crossed_ignore`, `TestBudget.test_exception_approver_role`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-145"></a>

### E-ACC-BUDGET-145 · Name the collection policy

`naming` · trigger `autoname` · applies to Dunning Type · confidence high

Read the company's abbreviation and append it to the entered dunning type separated by a space, a hyphen and another space.

**Evidence** [dunning_type.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L35-L37) `DunningType.autoname`

---

<a id="e-acc-budget-146"></a>

### E-ACC-BUDGET-146 · Keep one letter per language

`validation` · trigger `validate` · applies to Dunning Type · confidence high

Validate letter languages before default flags and templates, followed by income account and cost center before updating the company default. Compare the number of language entries to the size of their distinct set, including missing values.

**Conditions**

- Validate letter languages before default flags and templates, followed by income account and cost center before updating the company default.

**Refused when**

- Repeated values block saving and prompt removal of duplicate languages.

**Evidence** [dunning_type.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L39-L43) `DunningType.validate`; [dunning_type.py L45–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L45-L48) `DunningType.validate_dunning_letter_text`; [dunning_type.py L129–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L129-L135) `DunningType.validate_languages`

**Tests cited** `TestDunningType.test_duplicate_languages_not_allowed`, `TestDunningType.test_unique_languages_allowed`

---

<a id="e-acc-budget-147"></a>

### E-ACC-BUDGET-147 · Choose at most one letter default

`validation` · trigger `validate` · applies to Dunning Type · confidence high

Count only rows whose default marker equals one. Zero or one is allowed. More than one blocks validation and lists the conflicting languages.

**Conditions**

- Count only rows whose default marker equals one.

**Refused when**

- Multiple defaults require the user to choose a single language.

**Evidence** [dunning_type.py L137–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L137-L149) `DunningType.validate_is_default_language`

**Tests cited** `TestDunningType.test_only_one_default_language_allowed`, `TestDunningType.test_single_default_language_allowed`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-148"></a>

### E-ACC-BUDGET-148 · Check letter syntax and globals

`validation` · trigger `validate` · applies to Dunning Type · confidence high

For each nonempty body and closing template, compile with restricted globals before parsing attribute accesses. For each dotted chain rooted at `frappe` follow sandbox dictionary keys. Stop checking once the value ceases to be a dictionary. Other roots and chains without a simple root name skip this check.

**Conditions**

- For each nonempty body and closing template, compile with restricted globals before parsing attribute accesses.

**Refused when**

- Template syntax errors report their location and reason.
- An absent dictionary key refuses the unsupported global path.

**Evidence** [dunning_type.py L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L151-L156) `DunningType.validate_dunning_letter_text_templates`; [dunning_letter_text.py L79–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.py#L79-L84) `validate_letter_globals`; [terms_and_conditions.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L118-L137) `<module>`; [jinja.py L96–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/jinja.py#L96-L108) `<module>`

**Tests cited** `TestDunningType.test_invalid_jinja_template_in_body_text_raises`, `TestDunningType.test_invalid_jinja_template_in_closing_text_raises`, `TestDunningType.test_valid_jinja_template_passes`, `TestDunningType.test_letter_text_refuses_globals_the_sandbox_lacks`

---

<a id="e-acc-budget-149"></a>

### E-ACC-BUDGET-149 · Qualify optional income account

`validation` · trigger `validate` · applies to Dunning Type · confidence high

If an income account is supplied, load the cached account and collect all violations before failing. Require the same company, enabled status, Income root and a leaf. A blank income account skips this validation.

**Conditions**

- If an income account is supplied, load the cached account and collect all violations before failing.

**Refused when**

- A different company requires an account owned by the selected company.
- A disabled account requires an enabled replacement.
- A different root requires an income account.
- A group requires a posting account.

**Evidence** [dunning_type.py L50–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L50-L91) `DunningType.validate_income_account`

**Tests cited** `TestDunningType.test_income_account_must_belong_to_company`, `TestDunningType.test_income_account_must_not_be_disabled`, `TestDunningType.test_income_account_must_be_income_type`, `TestDunningType.test_income_account_must_not_be_group`, `TestDunningType.test_income_account_is_optional`, `TestDunningType.test_valid_income_account_passes`

---

<a id="e-acc-budget-150"></a>

### E-ACC-BUDGET-150 · Qualify optional cost center

`validation` · trigger `validate` · applies to Dunning Type · confidence high

With a cost center, load its cached document and report all applicable failures together. Require the same company, enabled status and a leaf. A blank choice passes.

**Conditions**

- With a cost center, load its cached document and report all applicable failures together.

**Refused when**

- A foreign company requires a center of the selected company.
- A disabled center requires an enabled replacement.
- A group requires a leaf center.

**Evidence** [dunning_type.py L93–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L93-L127) `DunningType.validate_cost_center`

**Tests cited** `TestDunningType.test_cost_center_must_belong_to_company`, `TestDunningType.test_cost_center_must_not_be_disabled`, `TestDunningType.test_cost_center_must_not_be_group`, `TestDunningType.test_cost_center_is_optional`, `TestDunningType.test_valid_cost_center_passes`

---

<a id="e-acc-budget-151"></a>

### E-ACC-BUDGET-151 · Replace company default

`state` · trigger `validate` · applies to Dunning Type · confidence high

Only a default flag equal to one changes other types. Directly clear the flag on all differently named defaults in the same company. Turning it off does not elect a replacement.

**Conditions**

- Only a default flag equal to one changes other types.

**Porting notes**

- Concurrent default changes have no explicit serialization here.

**Evidence** [dunning_type.py L158–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L158-L167) `DunningType.set_default_dunning_type`

**Tests cited** `TestDunningType.test_set_default_dunning_type_unsets_previous_default`, `TestDunningType.test_set_default_dunning_type_scoped_per_company`

---

<a id="e-acc-budget-152"></a>

### E-ACC-BUDGET-152 · Restrict letter capabilities

`permission` · trigger `called-by:<module>` · applies to Dunning Letter Text · confidence high

Create a sandbox with debug undefined values and add JSON, length, integer, string and float filters. Supply translation and a restricted `frappe` dictionary with bold, global date formatting and both formatting aliases that pass value, field, currency, translation and format without document context. Its utilities are limited to `cint`, `cstr`, `flt`, `fmt_money`, `formatdate`, `format_date`, `format_time`, `format_datetime`, `getdate`, `get_datetime`, `today`, `nowdate`, `add_days`, `add_months`, `add_years`, `date_diff`, `strip_html`, `escape_html` and `money_in_words`.

**Evidence** [dunning_letter_text.py L19–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.py#L19-L39) `<module>`; [dunning_letter_text.py L87–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.py#L87-L101) `get_letter_environment`; [terms_and_conditions.py L140–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L140-L142) `<module>`; [jinja.py L219–231](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/jinja.py#L219-L231) `<module>`

**Tests cited** `TestDunningType.test_letter_text_renders_fields_and_formatting_helpers`, `TestDunningType.test_stored_letter_text_cannot_query_database`

---

<a id="e-acc-budget-153"></a>

### E-ACC-BUDGET-153 · Render stored notices

`integration` · trigger `called-by:render_letter_text` · applies to Dunning Letter Text · confidence high

An empty template returns an empty string. For other input increment the safe-render nesting counter from zero if unset, compile and render in the letter sandbox using supplied context, then decrement even on failure.

**Conditions**

- An empty template returns an empty string.

**Refused when**

- Any rendering exception becomes a validation failure identifying the type with escaped error detail.

**Evidence** [dunning_letter_text.py L63–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.py#L63-L76) `render_letter_text`; [jinja.py L273–283](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/jinja.py#L273-L283) `<module>`

**Tests cited** `TestDunningType.test_stored_letter_text_cannot_query_database`, `TestDunningType.test_letter_render_errors_are_escaped_validation_errors`

---

<a id="e-acc-budget-154"></a>

### E-ACC-BUDGET-154 · Validate and reset drafts

`state` · trigger `validate` · applies to Dunning · confidence high

Run currency, fee, reference, interest and total processing in that order. Only drafts reset status to Draft and clear `superseded_by`. Then refresh party details and installment levels for all statuses.

**Conditions**

- Run currency, fee, reference, interest and total processing in that order.

**Evidence** [dunning.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L78-L88) `Dunning.validate`

**Tests cited** `TestDunning.test_opening_invoice_dunning_payment_lifecycle`

---

<a id="e-acc-budget-155"></a>

### E-ACC-BUDGET-155 · Set a usable conversion rate

`defaulting` · trigger `validate` · applies to Dunning · confidence high

Use company currency when missing and force rate one for that currency. For foreign currency fetch the selling rate from notice currency to company currency at posting date if the rate is empty or zero, or if a previous copy exists, the rate is unchanged and currency, company or posting date changed. Keep other explicit rates.

**Conditions**

- Use company currency when missing and force rate one for that currency.

**Refused when**

- A floating rate at or below zero blocks validation and identifies both currencies.

**Evidence** [dunning.py L90–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L90-L108) `Dunning.validate_currency`

**Tests cited** `TestDunning.test_document_api_defaults_converted_fee_and_preserves_overrides`, `TestDunning.test_missing_fee_uses_company_currency_conversion_rate`, `TestDunning.test_missing_fee_requires_positive_foreign_conversion_rate`

---

<a id="e-acc-budget-156"></a>

### E-ACC-BUDGET-156 · Preserve fee overrides

`calculation` · trigger `validate` · applies to Dunning · confidence high

Without a type, coerce the supplied fee to floating form and return. With a type, read its cached floating fee. Set the fee if null, or when a previous record has the same type and unchanged fee, its rate was positive and changed, and its fee exactly equals the old converted default rounded at fee precision. Otherwise preserve overrides including explicit zero. Round the new converted fee at fee precision.

**Conditions**

- Without a type, coerce the supplied fee to floating form and return. With a type, read its cached floating fee.

**Refused when**

- A nonpositive rate when conversion is required blocks fee defaulting and requests a positive rate.

**Formula**

Notice fee = rounded type fee divided by current rate, with rounding applied after division.

**Evidence** [dunning.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L116-L134) `Dunning.set_dunning_fee`

**Tests cited** `TestDunning.test_document_api_defaults_converted_fee_and_preserves_overrides`, `TestDunning.test_missing_fee_uses_company_currency_conversion_rate`, `TestDunning.test_missing_fee_requires_positive_foreign_conversion_rate`

---

<a id="e-acc-budget-157"></a>

### E-ACC-BUDGET-157 · Load allowed invoice references

`permission` · trigger `validate` · applies to Dunning · confidence high

If there are no overdue rows, the reference checks are skipped. Otherwise all distinct referenced Sales Invoices are read without pagination through the permission-filtered list, unless the notice carries the ignore-permissions flag; an invoice the user cannot see is therefore treated as missing. Read fields are the name, customer, company, currency, party account currency, document status, return and opening flags, due date, conversion rate, grand and rounded totals and outstanding amount. Only when invoices were found, every Payment Schedule row of those invoices is loaded, without permission filtering. Current installment balances are computed per invoice before the rows are checked.

**Conditions**

- If overdue rows are absent, skip reference validation.

**Evidence** [dunning.py L136–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L136-L199) `Dunning.validate_overdue_payment_references`

**Tests cited** `TestDunning.test_opening_invoice_dunning_reference_validation`, `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`

---

<a id="e-acc-budget-158"></a>

### E-ACC-BUDGET-158 · Require consistent invoices

`validation` · trigger `validate` · applies to Dunning · confidence high

For each overdue row, first check the accessible invoice is submitted and is not a return. Compare customer, company and currency in that order for exact equality with the notice. An invoice status label alone is insufficient.

**Conditions**

- For each overdue row, first check the accessible invoice is submitted and is not a return.

**Refused when**

- A missing, inaccessible, unsubmitted or return invoice prompts selection of an accessible submitted invoice for the row.
- A mismatch identifies the row, invoice and field that must agree.

**Evidence** [dunning.py L200–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L200-L211) `Dunning.validate_overdue_payment_references`

**Tests cited** `TestDunning.test_opening_invoice_dunning_reference_validation`

---

<a id="e-acc-budget-159"></a>

### E-ACC-BUDGET-159 · Enforce installment identity

`validation` · trigger `validate` · applies to Dunning · confidence high

Require an owned schedule whenever a row names one, the invoice is not opening or any invoice schedules exist. Otherwise use the opening invoice itself. Track each invoice and schedule pair, using empty text for absent schedules.

**Conditions**

- Require an owned schedule whenever a row names one, the invoice is not opening or any invoice schedules exist.

**Refused when**

- A missing or foreign required schedule is refused with a row ownership error.
- Reusing the same pair is refused as an already included schedule or invoice.

**Evidence** [dunning.py L213–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L213-L229) `Dunning.validate_overdue_payment_references`

**Tests cited** `TestDunning.test_opening_invoice_dunning_payment_lifecycle`, `TestDunning.test_opening_invoice_dunning_reference_validation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-160"></a>

### E-ACC-BUDGET-160 · Protect copied terms

`validation` · trigger `validate` · applies to Dunning · confidence high

With a schedule compare term and payment mode after replacing missing or empty values with empty text. Compare payment amount and invoice portion after rounding each side to the corresponding row precision. Without a schedule clear term and mode, assign the invoice rounded total or, when that is zero or missing, the grand total and set the portion to 100.

**Conditions**

- With a schedule compare term and payment mode after replacing false values with empty text.

**Refused when**

- Any discrepancy rejects the row and names the field that must agree with the schedule.

**Evidence** [dunning.py L231–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L231-L249) `Dunning.validate_overdue_payment_references`

**Tests cited** `TestDunning.test_copied_payment_schedule_fields_cannot_be_changed`, `TestDunning.test_opening_invoice_dunning_payment_lifecycle`

---

<a id="e-acc-budget-161"></a>

### E-ACC-BUDGET-161 · Require strictly overdue dates

`validation` · trigger `validate` · applies to Dunning · confidence high

Both the row and the selected schedule or invoice must have a due date. Their calendar days must agree and the reference must precede the notice posting day. Same-day maturity fails.

**Conditions**

- Both the row and the selected schedule or invoice must have a due date.

**Refused when**

- A missing or different due date requires the reference date on that row.
- A due date on or after posting is refused as not yet overdue.

**Evidence** [dunning.py L251–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L251-L260) `Dunning.validate_overdue_payment_references`

**Tests cited** `TestDunning.test_opening_invoice_dunning_reference_validation`

---

<a id="e-acc-budget-162"></a>

### E-ACC-BUDGET-162 · Cap the amount demanded

`validation` · trigger `validate` · applies to Dunning · confidence high

For each row accumulate unrounded floating claims by invoice and select the recalculated installment or invoice balance. Require positive row amount at row precision and positive unrounded floating invoice balance. Compare row amount and reference balance at row precision. Only when account and invoice currencies agree, also compare running claims and invoice outstanding at row precision. Equality with either cap passes.

**Conditions**

- For each row accumulate unrounded floating claims by invoice and select the recalculated installment or invoice balance.

**Refused when**

- A nonpositive amount or balance or either exceeded cap rejects the row as outside the payable range.

**Evidence** [dunning.py L262–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L262-L284) `Dunning.validate_overdue_payment_references`

**Tests cited** `TestDunning.test_opening_invoice_dunning_reference_validation`, `TestDunning.test_dunning_and_payment_against_partially_due_invoice`, `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`

---

<a id="e-acc-budget-163"></a>

### E-ACC-BUDGET-163 · Accrue installment interest

`calculation` · trigger `validate` · applies to Dunning · confidence high

For every overdue row store posting day less due day as overdue days, using zero for a zero difference. Set `interest_from` to the most recent qualifying paid notice date keyed by invoice and schedule or null schedule, falling back to due day. Clamp elapsed days since that date to at least zero and round only the resulting interest at row interest precision. The interest is the row outstanding amount times `rate_of_interest` divided by 100 and by 365, times the clamped days.

**Conditions**

- For every overdue row store posting day less due day as overdue days, using zero for a zero difference.

**Formula**

Interest = outstanding × rate_of_interest / 100 / 365 × max(posting date - interest_from, 0)

**Evidence** [dunning.py L286–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L286-L296) `Dunning.validate_overdue_payments`

**Tests cited** `TestDunning.test_dunning_with_fees_and_interest`, `TestDunning.test_dunning_stores_amounts_at_field_precision`, `TestDunning.test_next_dunning_charges_interest_after_paid_dunning`

---

<a id="e-acc-budget-164"></a>

### E-ACC-BUDGET-164 · Locate the last paid interest date

`defaulting` · trigger `validate` · applies to Dunning · confidence high

Use distinct nonempty invoice references and exclude this notice by name or empty string. Return an empty mapping without invoices or matching rows. Join overdue rows of parent type Dunning having positive interest to submitted notices, newest posting date then newest creation first. No earlier-date bound is imposed. For each invoice and schedule, normalizing blank schedules to null, keep the first posting day whose total collected at base charge precision covers the parent base charge at that precision. Missing collections count as zero.

**Conditions**

- Use distinct nonempty invoice references and exclude this notice by name or empty string. Return an empty mapping without invoices or matching rows.

**Evidence** [dunning.py L298–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L298-L316) `Dunning.get_paid_dunning_dates`; [dunning.py L650–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L650-L674) `get_earlier_dunning_rows`

**Tests cited** `TestDunning.test_next_dunning_charges_interest_after_paid_dunning`

---

<a id="e-acc-budget-165"></a>

### E-ACC-BUDGET-165 · Compute collection totals

`calculation` · trigger `validate` · applies to Dunning · confidence high

Sum row outstanding amounts and row interest separately, with empty sums zero. Add the fee to summed interest. Store principal, interest and charges independently rounded to each destination precision. Convert the rounded charges to company currency before rounding the base field. Compute grand total from the original sums and fee before rounding at its own precision.

**Conditions**

- Sum row outstanding amounts and row interest separately, with empty sums zero.

**Formula**

`base_dunning_amount` = round(`dunning_amount` × `conversion_rate`, base precision). `grand_total` = round(principal + interest + fee, grand total precision).

**Evidence** [dunning.py L318–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L318-L329) `Dunning.validate_totals`

**Tests cited** `TestDunning.test_dunning_without_fees`, `TestDunning.test_dunning_with_fees_and_interest`, `TestDunning.test_dunning_stores_amounts_at_field_precision`, `TestDunning.test_unpaid_dunning_amount_is_tracked_in_company_currency`

---

<a id="e-acc-budget-166"></a>

### E-ACC-BUDGET-166 · Number repeat notices

`calculation` · trigger `validate` · applies to Dunning · confidence high

For every overdue row count all submitted Overdue Payment rows for the same invoice and schedule or an unset schedule when absent, excluding that row's parent. Store the count plus one even if previous notices are resolved. No chronological cutoff applies.

**Conditions**

- For every overdue row count all submitted Overdue Payment rows for the same invoice and schedule or an unset schedule when absent, excluding that row's parent.

**Formula**

`dunning_level` = matching row count + 1.

**Evidence** [dunning.py L356–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L356-L367) `Dunning.set_dunning_level`

**Tests cited** `TestDunning.test_next_dunning_charges_interest_after_paid_dunning`

---

<a id="e-acc-budget-167"></a>

### E-ACC-BUDGET-167 · Open a submitted notice

`state` · trigger `before_submit` · applies to Dunning · confidence high

A truthy charge amount requires an income account before submission. If allowed, set status to Unresolved and clear the successor even for zero charges.

**Conditions**

- A truthy charge amount requires an income account before submission.

**Refused when**

- Charges without an income account block submission and prompt for the collection account.

**Evidence** [dunning.py L110–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L110-L114) `Dunning.before_submit`

**Tests cited** `TestDunning.test_opening_invoice_dunning_payment_lifecycle`, `TestDunning.test_dunning_without_fees`, `TestDunning.test_dunning_with_fees_and_interest`

---

<a id="e-acc-budget-168"></a>

### E-ACC-BUDGET-168 · Express principal in invoice currency

`calculation` · trigger `called-by:get_invoice_outstanding` · applies to Dunning · confidence high

When account and invoice currencies match, use floating invoice outstanding directly. Otherwise divide floating outstanding by the floating invoice conversion rate. No explicit rounding or zero-rate guard occurs.

**Conditions**

- When account and invoice currencies match, use floating invoice outstanding directly.

**Formula**

Foreign invoice balance = `outstanding_amount` / `conversion_rate`.

**Evidence** [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`

**Tests cited** `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`, `TestDunning.test_payment_uses_receivable_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-169"></a>

### E-ACC-BUDGET-169 · Apply unassigned receipts oldest first

`calculation` · trigger `called-by:get_payment_schedule_outstanding` · applies to Dunning · confidence high

Start from each schedule's floating outstanding and the invoice's floating outstanding. When currencies differ, multiply each schedule by invoice rate for account-currency output, otherwise divide invoice outstanding into transaction currency. Compute unassigned receipts as the positive part of summed installments less invoice outstanding. Visit schedules by ascending due day then index. Subtract the smaller of row balance and remaining receipts from both, returning balances by schedule name without further rounding.

**Conditions**

- Start from each schedule's floating outstanding and the invoice's floating outstanding.

**Formula**

Unassigned receipts = max(sum of schedule balances − invoice balance, 0).

**Evidence** [dunning.py L514–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L514-L532) `get_payment_schedule_outstanding`

**Tests cited** `TestDunning.test_unallocated_payments_reduce_oldest_installments`, `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`, `TestDunning.test_payment_after_partial_invoice_payment_without_term_allocation`, `TestDunning.test_payment_uses_receivable_currency`

---

<a id="e-acc-budget-170"></a>

### E-ACC-BUDGET-170 · Load live claims

`report` · trigger `called-by:Dunning.get_unpaid_overdue_payments` · applies to Dunning · confidence high

Return an empty list without overdue rows. Fetch current balance, currencies and rate for all referenced invoices. For invoices with at least one referenced installment, group all Sales Invoice schedules by parent with identifier, index, due date and outstanding. Return original rows paired with strictly positive live amounts in row order, forwarding the account-currency choice, which defaults off.

**Conditions**

- Return an empty list without overdue rows.

**Evidence** [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`; [dunning.py L677–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L677-L697) `get_invoices_with_payment_schedules`

**Tests cited** `TestDunning.test_dunning_and_payment_against_partially_due_invoice`, `TestDunning.test_payment_against_invoice_with_multiple_overdue_installments_in_dunning`, `TestDunning.test_payment_uses_receivable_currency`

---

<a id="e-acc-budget-171"></a>

### E-ACC-BUDGET-171 · Limit live collection

`calculation` · trigger `called-by:get_current_outstanding` · applies to Dunning · confidence high

Start with the notice row amount. For requested account currency differing from invoice currency multiply by invoice rate and round at row outstanding precision. Cap a schedule claim at recalculated outstanding in the selected units, treating missing schedules as zero. Without a schedule cap at invoice-currency balance unless requesting account currency. Return zero if invoice balance or resulting amount is nonpositive. Finally cap by raw invoice outstanding in account mode or when currencies coincide.

**Conditions**

- Start with the notice row amount. For requested account currency differing from invoice currency multiply by invoice rate and round at row outstanding precision.

**Formula**

Live claim = minimum of the converted demand and applicable current balances, floored at zero.

**Evidence** [dunning.py L700–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L700-L721) `get_current_outstanding`

**Tests cited** `TestDunning.test_opening_invoice_dunning_payment_lifecycle`, `TestDunning.test_dunning_and_payment_against_partially_due_invoice`, `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`, `TestDunning.test_payment_after_partial_invoice_payment_without_term_allocation`, `TestDunning.test_payment_uses_receivable_currency`

---

<a id="e-acc-budget-172"></a>

### E-ACC-BUDGET-172 · Recognize collected charges

`calculation` · trigger `called-by:get_paid_dunning_amount` · applies to Dunning · confidence high

For requested notice names join deductions by parent payment and linked notice. Include only submitted Receive payments from a Customer matching notice customer and company, with negative deductions against the notice income account. Group by notice and negate the floating sum. A single-name lookup defaults to zero.

**Conditions**

- For requested notice names join deductions by parent payment and linked notice.

**Formula**

Collected company amount = −sum of qualifying deduction amounts.

**Evidence** [dunning.py L616–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L616-L618) `get_paid_dunning_amount`; [dunning.py L621–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L621-L647) `get_paid_dunning_amounts`

**Tests cited** `TestDunning.test_dunning_with_payment_entry`, `TestDunning.test_dunning_not_resolved_by_payment_of_invoiced_sum_only`, `TestDunning.test_unpaid_dunning_amount_is_tracked_in_company_currency`

---

<a id="e-acc-budget-173"></a>

### E-ACC-BUDGET-173 · Find remaining charges

`calculation` · trigger `called-by: payment entry creation from a dunning, dunning status updates, settled successor search` · applies to Dunning · confidence high

`get_unpaid_base_dunning_amount` returns the dunning fee and interest still to be collected in company currency. It returns zero when `base_dunning_amount` is empty or zero. Otherwise it subtracts the amount already collected ([E-ACC-BUDGET-172](/kb/rules/e-acc-budget-2/#e-acc-budget-172)) and rounds to the precision of `base_dunning_amount`. When the result is positive, the caller has not asked to ignore successors and a settled later notice exists ([E-ACC-BUDGET-174](/kb/rules/e-acc-budget-2/#e-acc-budget-174)), it returns zero instead. A negative result is returned as is. `get_unpaid_dunning_amount` divides the result by `conversion_rate` (one when empty or zero) and rounds at the precision of `dunning_amount`.

**Conditions**

- Return zero when the base charge is empty or zero.

**Formula**

unpaid base = round(base_dunning_amount - collected); unpaid in dunning currency = round(unpaid base / conversion_rate)

**Evidence** [dunning.py L369–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L369-L380) `Dunning.get_unpaid_base_dunning_amount`; [dunning.py L419–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L419-L424) `Dunning.get_unpaid_dunning_amount`; [payment_entry.py L3308–3317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3308-L3317) `get_payment_entry`; [payment_entry.py L3607–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3607-L3617) `set_grand_total_and_outstanding_amount`

**Tests cited** `TestDunning.test_dunning_not_resolved_by_payment_of_invoiced_sum_only`, `TestDunning.test_unpaid_dunning_amount_is_tracked_in_company_currency`, `TestDunning.test_payment_uses_receivable_currency`

---

<a id="e-acc-budget-174"></a>

### E-ACC-BUDGET-174 · Identify a covering later notice

`validation` · trigger `called-by:Dunning.get_settled_successor` · applies to Dunning · confidence high

Require a submitted notice with a nonempty set of entirely populated payment schedule links. Search distinct submitted notices for the same customer, company and currency that share a schedule, with posting day no earlier and either a later posting day or later creation time. Accept the first returned candidate with at least the current charges at current notice precision, all original schedules, no live unpaid principal and nonpositive unpaid base charges ignoring its own successors. Otherwise return no successor.

**Conditions**

- Require a submitted notice with a nonempty set of entirely populated payment schedule links.

**Porting notes**

- No explicit ordering selects among qualifying successors.

**Evidence** [dunning.py L382–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L382-L417) `Dunning.get_settled_successor`

---

<a id="e-acc-budget-175"></a>

### E-ACC-BUDGET-175 · Expand the affected notices

`report` · trigger `called-by:get_related_dunnings` · applies to Dunning · confidence high

Collect schedule links from submitted overdue rows of the input parents. Return the union of the original names and parents of submitted overdue rows matching those links. The expansion runs once without an explicit blank-link filter.

**Evidence** [dunning.py L724–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L724-L736) `get_related_dunnings`

---

<a id="e-acc-budget-176"></a>

### E-ACC-BUDGET-176 · React to changed principal

`state` · trigger `called-by:update_linked_dunnings` · applies to Dunning · confidence high

For an eligible voucher with party type and party, the outstanding updater reads the first payment ledger result filtered by party and optional account and skips empty results. It writes account-currency outstanding at invoice precision, optionally synchronizes schedules and calls the notice updater before refreshing voucher status. Only changed non-return Sales Invoices continue. Find submitted overdue rows for that invoice, exiting without matches. Expand related parents and reconsider submitted Unresolved notices on decreases or Resolved notices on increases, respecting manual resolution and checking live principal.

**Conditions**

- For an eligible voucher with party type and party, the outstanding updater reads the first payment ledger result filtered by party and optional account and skips empty results.

**Evidence** [dunning.py L535–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L562) `update_linked_dunnings`; [utils.py L2332–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2332-L2372) `<module>`

**Tests cited** `TestDunning.test_dunning_resolution_from_credit_note`, `TestDunning.test_dunning_not_affected_by_standalone_credit_note`, `TestDunning.test_dunning_not_resolved_by_payment_of_invoiced_sum_only`

---

<a id="e-acc-budget-177"></a>

### E-ACC-BUDGET-177 · React to receipt changes

`state` · trigger `called-by:update_dunnings_linked_to_payment` · applies to Dunning · confidence high

After Payment Entry submission or cancellation updates ledgers and outstanding balances, collect distinct nonempty deduction notice links. Stop without any. Expand related names and recalculate submitted notices using live unpaid principal. Respect manual resolution only for indirectly linked notices.

**Conditions**

- After Payment Entry submission or cancellation updates ledgers and outstanding balances, collect distinct nonempty deduction notice links. Stop without any.

**Evidence** [dunning.py L565–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L565-L580) `update_dunnings_linked_to_payment`; [payment_entry.py L269–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L269-L281) `<module>`; [payment_entry.py L380–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L388) `<module>`

**Tests cited** `TestDunning.test_dunning_with_payment_entry`, `TestDunning.test_paid_dunning_requires_payment_cancellation`, `TestDunning.test_waived_interest_keeps_a_manually_resolved_dunning_resolved`

---

<a id="e-acc-budget-178"></a>

### E-ACC-BUDGET-178 · Repair superseded notices

`automation` · trigger `migration` · applies to Dunning · confidence high

The migration calls this sweep over submitted Unresolved notices. Recalculate status without a manual override only for those without unpaid principal. Leave other notices unchanged.

**Conditions**

- The migration calls this sweep over submitted Unresolved notices.

**Evidence** [dunning.py L583–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L583-L587) `update_superseded_dunnings`; [patches.txt L547–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches.txt#L547-L547) `<module>`

---

<a id="e-acc-budget-179"></a>

### E-ACC-BUDGET-179 · Resolve or reopen a notice

`state` · trigger `called-by:set_dunning_status` · applies to Dunning · confidence high

When respecting manual choices, leave a Resolved notice without successor or unpaid principal unchanged. Otherwise determine whether base charges remain ignoring successors. Seek a settled successor only for unpaid charges with no unpaid principal, clearing the link otherwise. Set Unresolved for any unpaid principal or uncovered unpaid charges and Resolved otherwise. Write both status and successor directly with notification only when either differs.

**Conditions**

- When respecting manual choices, leave a Resolved notice without successor or unpaid principal unchanged.

**Evidence** [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`

**Tests cited** `TestDunning.test_opening_invoice_dunning_payment_lifecycle`, `TestDunning.test_dunning_with_payment_entry`, `TestDunning.test_dunning_not_resolved_by_payment_of_invoiced_sum_only`, `TestDunning.test_waived_interest_keeps_a_manually_resolved_dunning_resolved`, `TestDunning.test_dunning_resolution_from_credit_note`

---

<a id="e-acc-budget-180"></a>

### E-ACC-BUDGET-180 · Select letter language

`defaulting` · trigger `api:erpnext.accounts.doctype.dunning.dunning.Dunning.get_dunning_letter_text` · applies to Dunning · confidence high

Without a dunning type the call makes no changes. Read one letter under that type by explicit language, or by default flag when no language is supplied. Render body then closing against successive document dictionaries and set the matched language. A missing match raises a yellow alert identifying type and any requested language, clears both texts to null and preserves language without fallback. The missing match is only an alert: the call is not refused. `body_text` and `closing_text` are assigned on every call that has a dunning type, so earlier content of the two fields, including hand edits, is replaced by the rendered template or by nothing.

**Conditions**

- Without a dunning type the call makes no changes.

**Refused when**

- No letter text exists for the dunning type, or for the type in the chosen language: a yellow alert is shown and the call is not refused.

**Evidence** [dunning.py L466–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L466-L504) `Dunning.get_dunning_letter_text`

**Tests cited** `TestDunningType.test_letter_text_renders_fields_and_formatting_helpers`

---

<a id="e-acc-budget-181"></a>

### E-ACC-BUDGET-181 · Select stored exchange rate

`defaulting` · trigger `validate` · applies to Dunning · confidence high

When foreign notice pricing needs a rate, try direct selling records dated on or before posting, then reciprocal buying records if no direct result exists. If stale rates are disabled require dates strictly after posting minus stale days. Select one by descending date, ascending opposite-side flag and descending name. A direct zero is returned, a reverse zero is skipped. Disabled currency exchange returns zero after these misses. Missing currencies return no value and equal valid currencies return one.

**Conditions**

- When foreign notice pricing needs a rate, try direct selling records dated on or before posting, then reciprocal buying records if no direct result exists.

**Settings**

- Accounts Settings `allow_stale` and `stale_days` both default to one.
- Currency Exchange Settings `disabled` blocks provider fallback.

**Refused when**

- A non-string or unknown supplied currency is refused as invalid.
- An invalid parsed transaction date is refused as unusable.

**Evidence** [dunning.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L94-L101) `Dunning.validate_currency`; [utils.py L66–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L137) `<module>`; [accounts_settings.json L201–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L201-L216) `<module>`

---

<a id="e-acc-budget-182"></a>

### E-ACC-BUDGET-182 · Obtain fallback exchange rates

`integration` · trigger `validate` · applies to Dunning · confidence high

After stored-rate misses with exchange enabled, try configured pegs when allowed. Map each source in Pegged Currencies to base and ratio. For two pegs use target ratio divided by source ratio times the recursively obtained base rate, using one for identical bases. A direct source peg to target returns its ratio and the opposite case its reciprocal. Without a usable peg rate check the cache by date and pair. On a miss request the configured endpoint using peg bases where applicable, formatted parameters, escaped URL substitutions and configured timeout or ten seconds. Walk configured response keys and cache a positive finite nonboolean number for 21600 seconds. Recheck positivity and finiteness and multiply by target peg ratio and divide by source peg ratio where applicable.

**Conditions**

- After stored-rate misses with exchange enabled, try configured pegs when allowed.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` enables peg handling.

**Refused when**

- A provider fetch by a non-system user is refused for lack of permission.

**Edge cases**

- Other provider errors including invalid results are logged and reported with a request for manual rates and return zero.

**Evidence** [dunning.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L94-L101) `Dunning.validate_currency`; [utils.py L18–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L63) `<module>`; [utils.py L139–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L139-L210) `<module>`

---

<a id="e-acc-budget-183"></a>

### E-ACC-BUDGET-183 · Refresh customer details

`defaulting` · trigger `validate` · applies to Dunning · confidence high

During validation request customer details with company, posting date, document type and supplied customer and company addresses, suppressing payment terms retrieval. Unless bypassing permissions, require select for select-only access or read otherwise and check company restrictions. Fall back to default customer and company addresses and the customer's default contact. Overwrite customer address and display, company address, contact person, display and mobile, and render company address separately. Contact email is not in the copied list.

**Conditions**

- During validation request customer details with company, posting date, document type and supplied customer and company addresses, suppressing payment terms retrieval.

**Refused when**

- Absent required customer permission blocks retrieval with an access error.
- A customer barred for the company fails the company restriction check.

**Edge cases**

- The contact is always the customer's default contact, so a contact picked by the user is replaced on every validation, including at submission.
- An entered customer address or company address is passed in and kept.

**Open questions**

- Which address and contact wins when multiple defaults exist on a site?

**Evidence** [dunning.py L331–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L331-L354) `Dunning.set_party_details`; [party.py L139–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L139-L188) `<module>`; [party.py L230–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L230-L268) `<module>`; [party.py L294–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L294-L298) `<module>`; [party.py L394–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L394-L396) `<module>`; [party.py L394–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L394-L396) `set_contact_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-184"></a>

### E-ACC-BUDGET-184 · Cancel the notice

`state` · trigger `on_cancel` · applies to Dunning · confidence high

Before cancellation the inherited regional electronic invoice check runs, empty in the base implementation, and the status is set to Cancelled. On cancellation the inherited handler removes the notice from bank transactions. Its cancellation of system generated credit and debit notes, exchange gain or loss journals and common party journals, and its unlinking of payment references, apply only to Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, so none of them runs for a Dunning. Links from general, stock and payment ledger entries, item valuation reposts, payment and accounting repost records, unreconciliation records and serial and batch bundles are ignored when the cancellation is checked. Payment Entry is not on that ignore list.

**Refused when**

- An active receipt linked through its deduction can block notice cancellation until the payment is cancelled.

**Open questions**

- Which installed regional overrides add electronic invoice requirements?

**Evidence** [dunning.py L446–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L446-L448) `Dunning.before_cancel`; [dunning.py L450–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L450-L464) `Dunning.on_cancel`; [accounts_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L513-L514) `<module>`; [accounts_controller.py L5556–5558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5556-L5558) `<module>`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `<module>`

**Tests cited** `TestDunning.test_paid_dunning_requires_payment_cancellation`

---

<a id="e-acc-budget-185"></a>

### E-ACC-BUDGET-185 · Map invoice installments

`integration` · trigger `called-by:create_dunning` · applies to Dunning · confidence high

The Sales Invoice mapper accepts a target, JSON options and permission bypass, treating a boolean options argument as the bypass instead. Map customer address and payment schedules into overdue rows with schedule and invoice links. Include only positive outstanding schedules due before today, restricted to selected children when supplied. A company default type sets type, interest rate, type fee divided by target rate, income account and cost center. Copy invoice language, recalculate balances over the entire schedule, replace matching target row amounts and remove those nonpositive at row precision.

**Conditions**

- The Sales Invoice mapper accepts a target, JSON options and permission bypass, treating a boolean options argument as the bypass instead.

**Evidence** [dunning.py L514–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L514-L532) `get_payment_schedule_outstanding`; [sales_invoice.py L3835–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3835-L3862) `<module>`; [sales_invoice.py L3886–3907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3886-L3907) `<module>`

**Tests cited** `TestDunning.test_fetch_overdue_payments`, `TestDunning.test_fetch_overdue_payments_with_dialog_args`, `TestDunning.test_fetch_overdue_payments_with_positional_ignore_permissions`, `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`

---

<a id="e-acc-budget-186"></a>

### E-ACC-BUDGET-186 · Finish invoice mapping

`integration` · trigger `called-by:create_dunning` · applies to Dunning · confidence high

For an opening invoice without schedules, require a due date before target posting day and positive invoice outstanding to append a row. Use invoice name, due date and transaction-currency balance. After either mapping path validate the target and load letter text if a default type was found.

**Conditions**

- For an opening invoice without schedules, require a due date before target posting day and positive invoice outstanding to append a row.

**Refused when**

- An empty resulting table blocks mapping because nothing overdue remains.

**Evidence** [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`; [sales_invoice.py L3864–3884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3864-L3884) `<module>`

**Tests cited** `TestDunning.test_opening_invoice_dunning_payment_lifecycle`, `TestDunning.test_opening_invoice_dunning_reference_validation`

---

<a id="e-acc-budget-187"></a>

### E-ACC-BUDGET-187 · Prepare receipt for current balances

`integration` · trigger `called-by:get_payment_entry` · applies to Dunning, Payment Entry · confidence high

For a Dunning receipt use only still-payable amounts. Use total live receivable-currency principal plus unpaid charges in notice currency if that matches the party account, otherwise in company currency, for both grand and outstanding totals. Add one Sales Invoice reference per positive live row with term, due date and identical total, outstanding and allocation equal to live account-currency principal. Append a deduction only for positive unpaid base charges, negated against notice income account and cost center with the notice link.

**Conditions**

- For a Dunning receipt use only still-payable amounts.

**Evidence** [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`; [dunning.py L419–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L419-L424) `Dunning.get_unpaid_dunning_amount`; [payment_entry.py L3607–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3607-L3617) `<module>`; [payment_entry.py L3293–3318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3293-L3318) `<module>`

**Tests cited** `TestDunning.test_dunning_with_payment_entry`, `TestDunning.test_unpaid_dunning_amount_is_tracked_in_company_currency`, `TestDunning.test_dunning_and_payment_against_partially_due_invoice`, `TestDunning.test_payment_against_invoice_with_multiple_overdue_installments_in_dunning`, `TestDunning.test_payment_uses_receivable_currency`

---

<a id="e-acc-budget-188"></a>

### E-ACC-BUDGET-188 · Validate receipt ownership

`validation` · trigger `validate` · applies to Dunning, Payment Entry · confidence high

Skip deductions without notice links and fetch linked notice names in bulk. Validate each linked row in order against the submitted notice and the payment's direction, party and company.

**Conditions**

- Skip deductions without notice links and fetch linked notice names in bulk.

**Refused when**

- An absent or unsubmitted notice requires a submitted reference.
- Any payment other than a customer receipt is refused as the wrong payment direction or party type.
- A different party is refused for customer mismatch.
- A different company is refused for company mismatch.

**Evidence** [dunning.py L382–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L382-L387) `Dunning.get_settled_successor`; [payment_entry.py L208–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L242) `<module>`

---

<a id="e-acc-budget-189"></a>

### E-ACC-BUDGET-189 · Avoid duplicate collection

`validation` · trigger `validate` · applies to Dunning, Payment Entry · confidence high

A notice deduction must use its income account and have a strictly negative floating amount. For new payments or those previously in draft also check for a settled successor. Other previous states skip that additional test.

**Conditions**

- A notice deduction must use its income account and have a strictly negative floating amount.

**Refused when**

- A wrong account prompts for the notice's income account.
- A nonnegative deduction is refused and a negative value requested.
- A covering paid successor blocks collection and identifies both notices.

**Evidence** [dunning.py L382–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L382-L417) `Dunning.get_settled_successor`; [payment_entry.py L244–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L244-L261) `<module>`

---

<a id="e-acc-budget-190"></a>

### E-ACC-BUDGET-190 · Post a receipt with notice charges

`posting` · trigger `on_submit` · applies to Dunning, Payment Entry · confidence high

On submitting a customer receipt with positive invoice allocations and a party account, the Payment Entry credits the party (receivable) account once per allocation and debits the receiving account `paid_to`. A receivable credit takes the payment cost center, else for a `Sales Invoice` the invoice cost center. Its company amount is the allocation times the source exchange rate at base paid precision; the difference from the separately rounded amount at the reference rate (1 when that rate is null) is stored on the reference row. Normally the credit is applied against the referenced invoice. When `book_advance_payments_in_separate_party_account` is on, it is applied against the Payment Entry itself, and a second pair is then posted for a `Sales Invoice` reference: a credit to the account held on the reference row, against the invoice, and a debit to the party account, against the Payment Entry, so that the invoice outstanding still falls. For an advance order document type the credit is applied against the Payment Entry and records the order as the advance voucher. The bank debit uses the received amount and base received amount. Every deduction with a non-zero `amount` is posted to its account as a debit of that signed amount in company and account currency, with the deduction cost center; ledger processing moves a negative amount to the credit side. Notice charges are such negative deductions against the notice income account, and they are what later counts as collected on the Dunning ([E-ACC-BUDGET-172](/kb/rules/e-acc-budget-2/#e-acc-budget-172)).

**Conditions**

- The payment type is Receive from a Customer, with a party account and positive invoice allocations.
- The second pair is posted only when `book_advance_payments_in_separate_party_account` is on.

**Steps**

1. Receivable rows carry the exchange rate `target_exchange_rate` as their transaction exchange rate.
2. In transaction currency each row uses the account-currency amount when the account currency is the transaction currency, else the company amount divided by the transaction rate; a deduction is divided by the transaction rate.
3. The second pair is dated on the `reconcile_effect_on` date of the reference row (worked out and stored there when empty) and is posted after the main entries.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls payment entry merging.

**Refused when**

- A deduction account outside company currency blocks posting and identifies the required currency.

**Evidence** [dunning.py L621–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L621-L647) `get_paid_dunning_amounts`; [payment_entry.py L1532–1581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1581) `<module>`; [payment_entry.py L1592–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1592-L1636) `<module>`; [payment_entry.py L1252–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1252-L1276) `<module>`; [payment_entry.py L1812–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1812-L1828) `<module>`; [payment_entry.py L1895–1917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1895-L1917) `<module>`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `<module>`; [general_ledger.py L401–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L424) `<module>`; [payment_entry.py L1601–1634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1601-L1634) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1544–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1544-L1544) `PaymentEntry.make_gl_entries`; [payment_entry.py L1688–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1688-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1703–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1703-L1704) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1732–1791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1732-L1791) `PaymentEntry.add_advance_gl_for_reference`

**Tests cited** `TestDunning.test_dunning_with_payment_entry`, `TestDunning.test_unpaid_dunning_amount_is_tracked_in_company_currency`, `TestDunning.test_payment_uses_receivable_currency`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-budget-191"></a>

### E-ACC-BUDGET-191 · Reverse a notice receipt

`posting` · trigger `on_cancel` · applies to Dunning, Payment Entry · confidence high

Payment cancellation cancels the payment requests and schedule updates of the payment, reprocesses the payment map for reversal, cancels exchange differences and refreshes balances and notices. When advances are booked in a separate party account (`book_advance_payments_in_separate_party_account`), the extra per-reference entries ([E-ACC-BUDGET-190](/kb/rules/e-acc-budget-2/#e-acc-budget-190)) are reversed too, as a partial cancellation. Reverse payment ledger effects and check period, freeze and closing constraints. In mutable mode mark original entries cancelled by names when all present or by voucher otherwise. Copy each entry with a new identity, swap debit and credit in company, account and transaction units and post when any company or account amount is nonzero. Mutable reversals are flagged cancelled. Immutable reversals remain active and use the supplied date or cancellation day.

**Conditions**

- Payment cancellation reprocesses the payment map for reversal, cancels exchange differences and refreshes balances and notices.

**Evidence** [dunning.py L565–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L565-L580) `update_dunnings_linked_to_payment`; [payment_entry.py L380–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L386) `<module>`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `<module>`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `<module>`; [general_ledger.py L755–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L775) `<module>`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `<module>`; [payment_entry.py L1675–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1675-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1688–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1688-L1700) `PaymentEntry.add_advance_gl_entries`

**Tests cited** `TestDunning.test_paid_dunning_requires_payment_cancellation`

---

<a id="e-acc-budget-192"></a>

### E-ACC-BUDGET-192 · Filter collection links

`defaulting` · trigger `client` · applies to Dunning · confidence high

At setup both notice and type forms limit income accounts to company Income leaves and cost centers to company leaves. Notice invoice choices require submitted Overdue invoices with positive balance for this company and customer. Set contact, customer address and company address query handlers and prohibit manual overdue-row additions.

**Conditions**

- At setup both notice and type forms limit income accounts to company Income leaves and cost centers to company leaves.

**Evidence** [dunning.js L4–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L4-L41) `<module>`; [dunning_type.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.js#L4-L24) `<module>`

---

<a id="e-acc-budget-193"></a>

### E-ACC-BUDGET-193 · Offer notice actions

`state` · trigger `client` · applies to Dunning · confidence high

On refresh remember the rate, lock company on saved records, set the customer dynamic link and show customer name only if present and distinct. Submitted Unresolved records offer a local change to Resolved. Submitted records other than Resolved offer a primary creation action that fetches a payment by document type and name and synchronizes and opens it on success. Drafts offer submitted Overdue company invoices with customer preset when available, using due date and selectable schedules showing date and outstanding. The list shows green for Resolved and red with an Unresolved filter for every other state.

**Conditions**

- On refresh remember the rate, lock company on saved records, set the customer dynamic link and show customer name only if present and distinct.

**Evidence** [dunning.js L42–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L42-L89) `<module>`; [dunning.js L268–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L268-L283) `<module>`; [dunning_list.js L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning_list.js#L1-L9) `<module>`

**Tests cited** `TestDunning.test_waived_interest_keeps_a_manually_resolved_dunning_resolved`

---

<a id="e-acc-budget-194"></a>

### E-ACC-BUDGET-194 · Refresh company defaults

`defaulting` · trigger `client` · applies to Dunning · confidence high

A populated company triggers a default-address request with current address or empty text and 2000 millisecond debounce. Set company address from response or blank. If the currency field exists fill missing currency and force rate one for company currency. Apply an available company default letterhead when its field exists. Customer changes request party details and either address change refreshes its display.

**Conditions**

- A populated company triggers a default-address request with current address or empty text and 2000 millisecond debounce.

**Evidence** [dunning.js L91–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L91-L122) `<module>`; [dunning.js L150–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L150-L152) `<module>`; [dunning.js L165–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L165-L170) `<module>`

---

<a id="e-acc-budget-195"></a>

### E-ACC-BUDGET-195 · Update browser rate

`defaulting` · trigger `client` · applies to Dunning · confidence high

When currency changes to a nonempty foreign value, freeze and request the posting-date selling rate to company currency and store the floating response only if different. Otherwise trigger rate handling directly. Rate handling forces one for company currency, locks the field unless stale rates are allowed and runs default fee then totals serially.

**Conditions**

- When currency changes to a nonempty foreign value, freeze and request the posting-date selling rate to company currency and store the floating response only if different.

**Evidence** [dunning.js L123–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L123-L149) `<module>`; [dunning.js L153–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L153-L164) `<module>`

---

<a id="e-acc-budget-196"></a>

### E-ACC-BUDGET-196 · Guard asynchronous fee changes

`defaulting` · trigger `client` · applies to Dunning · confidence high

On type change clear the fee, request its default, then request the letter. Language changes also request the letter when typed, refreshing fields on success. Skip default lookup without type or positive rate. Discard responses if type, rate or fee changed meanwhile. Remember the current rate and set type fee divided by rate without explicit final rounding only for null fees or fees matching the old default at fee precision with positive previous rate. Preserve other overrides.

**Conditions**

- On type change clear the fee, request its default, then request the letter. Language changes also request the letter when typed, refreshing fields on success.

**Evidence** [dunning.js L171–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L171-L213) `<module>`

---

<a id="e-acc-budget-197"></a>

### E-ACC-BUDGET-197 · Preview overdue interest

`calculation` · trigger `client` · applies to Dunning · confidence high

In the browser, changing `posting_date` recomputes `overdue_days` as the day difference from `due_date` for every overdue row that has both dates, and then recomputes interest. Changing `rate_of_interest` also recomputes interest. For each row, interest days are the days from `interest_from` to `posting_date`, never below zero, when `interest_from` exists, and otherwise the stored `overdue_days` without clamping. Row `interest` is the rate divided by 100 and by 365, times those days, times `outstanding`, rounded at the row interest precision.

**Conditions**

- Changing posting date recomputes whole overdue days wherever both dates exist, then triggers interest. A rate change also triggers interest.

**Formula**

Interest = rate_of_interest / 100 / 365 × interest days × outstanding

**Evidence** [dunning.js L214–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L214-L250) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-198"></a>

### E-ACC-BUDGET-198 · Preview totals

`calculation` · trigger `client` · applies to Dunning · confidence high

Fee changes, overdue additions and removals and row interest changes trigger totals. Sum outstanding and interest separately from zero. Add fee to interest, multiply these unrounded charges by conversion rate and add unrounded charges to outstanding for the grand total. Set all five outputs separately at their respective browser field precisions.

**Conditions**

- Fee changes, overdue additions and removals and row interest changes trigger totals.

**Formula**

Base charge preview = (sum of interest + fee) × conversion rate before field rounding.

**Evidence** [dunning.js L220–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L220-L228) `<module>`; [dunning.js L251–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L251-L267) `<module>`; [dunning.js L286–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L286-L290) `<module>`

---

<a id="e-acc-budget-199"></a>

### E-ACC-BUDGET-199 · Positive plan intervals

`validation` · trigger `validate` · applies to Subscription Plan · confidence high

A plan interval count of one or greater passes validation without adjustment.

**Refused when**

- Any count below one blocks saving and identifies the minimum.

**Evidence** [subscription_plan.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L36-L37) `SubscriptionPlan.validate`; [subscription_plan.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L39-L41) `SubscriptionPlan.validate_interval_count`

**Tests cited** `TestSubscriptionPlan.test_billing_interval_count_must_be_positive`, `TestSubscriptionPlan.test_billing_interval_count_must_be_positive`

---

<a id="e-acc-budget-200"></a>

### E-ACC-BUDGET-200 · Authorize plan quotes

`permission` · trigger `api:erpnext.accounts.doctype.subscription_plan.subscription_plan.get_plan_rate` · applies to Subscription Plan · confidence high

Load the named plan and check read permission before any pricing branch. Quantity and proration factor each default to one. Fixed Rate multiplies cost by the factor without multiplying by quantity or rounding. An unsupported pricing option has no explicit result.

**Conditions**

- Load the named plan and check read permission before any pricing branch.

**Refused when**

- A user lacking plan read permission cannot retrieve its price.

**Evidence** [subscription_plan.py L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L44-L51) `get_plan_rate`

**Tests cited** `TestSubscriptionPlan.test_fixed_rate_applies_prorate_factor`, `TestSubscriptionPlan.test_plan_rate_needs_plan_read`

---

<a id="e-acc-budget-201"></a>

### E-ACC-BUDGET-201 · Quote a list price

`calculation` · trigger `api:erpnext.accounts.doctype.subscription_plan.subscription_plan.get_plan_rate` · applies to Subscription Plan · confidence high

After plan read authorization, price-list pricing looks up the named customer's group if supplied. Select Item Price by item and price list, retrying with the item's variant template only on a miss. Use the first result without explicit ordering. Request selling rules as a shopping-cart Quotation with the item, quantity also as stock quantity, list and its currency, initial rate, group, no company and conversion one. Add customer identity only for a separate Customer party object. Return zero for no price.

**Conditions**

- After plan read authorization, price-list pricing looks up the named customer's group if supplied.

**Edge cases**

- The Item Price lookup filters only by item and price list; validity dates, unit of measure, customer and the plan's currency are not considered.
- A plan without a price list yields zero.

**Open questions**

- Which applicable rule wins when multiple external pricing rules compete?

**Formula**

Unit rate = resulting list rate × supplied proration factor.

**Evidence** [subscription_plan.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L45-L49) `get_plan_rate`; [subscription_plan.py L53–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L53-L70) `get_plan_rate`; [product.py L10–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L10-L49) `<module>`; [product.py L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L13-L27) `get_price`

**Tests cited** `TestSubscriptionPlan.test_price_list_discounts`

---

<a id="e-acc-budget-202"></a>

### E-ACC-BUDGET-202 · Apply quoted adjustments

`calculation` · trigger `api:erpnext.accounts.doctype.subscription_plan.subscription_plan.get_plan_rate` · applies to Subscription Plan · confidence high

When a pricing rule is returned start from its rate override or original price, a missing or zero original counting as zero (the original price is used only when the rule result carries no rate at all). Apply percentage margin multiplicatively or add amount margin. Then reduce by discount percentage or subtract discount amount, a missing or zero final rate becoming zero. Without a rule retain the first price. The formatted sales unit conversion does not alter the numeric price used here.

**Conditions**

- When a pricing rule is returned start from its rate override or original price with a missing or zero original counting as zero.

**Formula**

Discounted unit quote = adjusted price × (1 − discount percentage / 100) × supplied factor for percentage discounts.

**Evidence** [subscription_plan.py L53–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L53-L70) `get_plan_rate`; [product.py L49–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L49-L115) `<module>`

**Tests cited** `TestSubscriptionPlan.test_price_list_discounts`, `TestSubscriptionPlan.test_price_list_discounts`

---

<a id="e-acc-budget-203"></a>

### E-ACC-BUDGET-203 · Charge for relative months

`calculation` · trigger `api:erpnext.accounts.doctype.subscription_plan.subscription_plan.get_plan_rate` · applies to Subscription Plan · confidence high

Monthly Rate uses calendar dates defaulting missing inputs to today. Take whole years and remaining whole months of the calendar difference, ignoring the residual days. Multiply plan cost by this inclusive count. If proration is enabled subtract cost times the skipped fraction. Ignore the caller's factor and quantity and do not round the result.

**Conditions**

- Monthly Rate uses calendar dates defaulting missing inputs to today.

**Settings**

- Subscription Settings `prorate` activates partial-month deductions.

**Edge cases**

- An end date earlier than the start date is not refused and can give a zero or negative month count.

**Formula**

Month count = years × 12 + months + 1; rate = cost × month count − (cost × skipped fraction when proration is on).

**Evidence** [subscription_plan.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L45-L49) `get_plan_rate`; [subscription_plan.py L72–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L72-L86) `get_plan_rate`; [data.py L119–130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L130) `<module>`

**Tests cited** `TestSubscriptionPlan.test_monthly_rate_within_year`, `TestSubscriptionPlan.test_monthly_rate_across_year_boundary`, `TestSubscriptionPlan.test_monthly_rate_within_year`, `TestSubscriptionPlan.test_monthly_rate_across_year_boundary`

---

<a id="e-acc-budget-204"></a>

### E-ACC-BUDGET-204 · Measure skipped months

`calculation` · trigger `called-by:get_prorate_factor` · applies to Subscription Plan · confidence high

For monthly proration count days before the start day in its month and days after the end day in its month. Divide each by the respective month's actual day count and sum both floating fractions, including when the months coincide.

**Conditions**

- For monthly proration count days before the start day in its month and days after the end day in its month.

**Formula**

Skipped fraction = preceding days / start month length + following days / end month length.

**Evidence** [subscription_plan.py L89–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L89-L98) `get_prorate_factor`

**Tests cited** `TestSubscriptionPlan.test_monthly_rate_within_year`, `TestSubscriptionPlan.test_monthly_rate_across_year_boundary`

---

<a id="e-acc-budget-205"></a>

### E-ACC-BUDGET-205 · Display plan usage

`integration` · trigger `called-by:get_data` · applies to Subscription Plan · confidence high

The plan dashboard lists Payment Request and Subscription references through `plan` instead of its default `subscription_plan` link.

**Evidence** [subscription_plan_dashboard.py L4–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan_dashboard.py#L4-L9) `get_data`

---

<a id="e-acc-budget-206"></a>

### E-ACC-BUDGET-206 · Detect missing payments integration

`integration` · trigger `client` · applies to Subscription Plan · confidence medium

On the `subscription_plan` event, if boot version information exists without Payments, show installation links for the marketplace and GitHub. Otherwise show nothing. This check does not refuse saving.

**Conditions**

- On the `subscription_plan` event, if boot version information exists without Payments, show installation links for the marketplace and GitHub.

**Edge cases**

- The handler is bound to a form event named `subscription_plan`, and Subscription Plan has no field of that name, so in normal form use it appears never to run.

**Open questions**

- Whether anything triggers this event.

**Evidence** [subscription_plan.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.js#L4-L8) `<module>`; [utils.js L499–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L499-L510) `<module>`

---

<a id="e-acc-budget-207"></a>

### E-ACC-BUDGET-207 · Complete a subscription

`defaulting` · trigger `validate` · applies to Subscription · confidence high

On every save of a Subscription the system checks, in this order, the trial dates, that all plans share one billing cycle, the end date and the calendar month mode. It then fills an empty cost center with the default cost center of the company, which is read once per request and is empty when there is no company. For a new document only, it sets the status, and finally it checks the plan currencies. The status of a new document is evaluated with no posting date, so the current day is used.

**Conditions**

- Check trial, compatible cycles, end date and calendar mode in sequence.

**Edge cases**

- A new subscription has no invoices, so its status becomes Trialing during a trial, Completed when an end date already lies before today, and otherwise Active unless another branch of [E-ACC-BUDGET-223](/kb/rules/e-acc-budget-2/#e-acc-budget-223) applies.
- The billing period fields are already filled before this validation by the insert hook ([E-ACC-BUDGET-214](/kb/rules/e-acc-budget-2/#e-acc-budget-214)).

**Evidence** [subscription.py L330–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L330-L341) `Subscription.validate`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `<module>`; [subscription.py L260–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L260-L274) `Subscription.set_subscription_status`

**Tests cited** `TestSubscription.test_create_subscription_with_trial_with_correct_period`, `TestSubscription.test_create_subscription_without_trial_with_correct_period`

---

<a id="e-acc-budget-208"></a>

### E-ACC-BUDGET-208 · Compare billing currencies

`validation` · trigger `validate` · applies to Subscription · confidence high

Only when a party is present, use its cached default currency or the company's cached default as fallback. Fetch names and currencies for all selected plan names and collect links to every differing plan. No currency conversion is attempted.

**Conditions**

- Only when a party is present, use its cached default currency or the company's cached default as fallback.

**Refused when**

- Any mismatch refuses validation with the expected currency and offending plan links.

**Evidence** [subscription.py L343–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L343-L371) `Subscription.validate_party_billing_currency`

**Tests cited** `TestSubscription.test_multi_currency_subscription`, `TestSubscription.test_multi_currency_subscription_with_default_company_currency`

---

<a id="e-acc-budget-209"></a>

### E-ACC-BUDGET-209 · Constrain trial dates

`validation` · trigger `validate` · applies to Subscription · confidence high

If both trial dates exist require end on or after start. A trial start requires an end and must be no later than subscription start. An end alone escapes these checks.

**Conditions**

- If both trial dates exist require end on or after start.

**Refused when**

- An earlier trial end is refused as reversed dates.
- A start without an end prompts for both dates.
- A trial beginning after subscription start is refused as too late.

**Edge cases**

- A trial end date without a start date is not refused, and it still moves the first billing period when it is later than the subscription start date.
- An empty subscription start date is read as the current day in the comparison.

**Evidence** [subscription.py L373–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L373-L385) `Subscription.validate_trial_period`; [subscription.py L148–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L148-L149) `Subscription.get_current_invoice_start`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestSubscription.test_create_subscription_trial_with_wrong_dates`, `TestSubscription.test_create_subscription_trial_with_wrong_dates`

---

<a id="e-acc-budget-210"></a>

### E-ACC-BUDGET-210 · Require one cycle

`validation` · trigger `validate` · applies to Subscription · confidence high

Query distinct pairs of billing interval and count among selected plan names without ordering. An empty result or one distinct pair passes this test. Different counts are incompatible even with a common unit.

**Conditions**

- Query distinct pairs of billing interval and count among selected plan names without ordering.

**Refused when**

- Multiple pairs prompt selection of plans sharing a cycle.

**Evidence** [subscription.py L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L201-L207) `Subscription.validate_plans_billing_cycle`; [subscription.py L209–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L209-L224) `Subscription.get_billing_cycle_and_interval`

---

<a id="e-acc-budget-211"></a>

### E-ACC-BUDGET-211 · Compute inclusive offsets

`calculation` · trigger `validate, and called-by:Subscription.get_current_invoice_end, Subscription.validate_end_date and Subscription.can_generate_new_invoice` · applies to Subscription · confidence high

No returned plan cycle yields no offset. Otherwise use the first pair. Day uses count minus one days and Week uses seven times count minus one days. Month and Year add count in their respective unit plus minus one day. Other units retain only minus one day.

**Conditions**

- No returned plan cycle yields no offset. Otherwise use the first pair.

**Formula**

Inclusive cycle end = anchor + specified calendar interval − one day.

**Evidence** [subscription.py L226–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L226-L251) `Subscription.get_billing_cycle_data`; [subscription.py L173–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L173-L174) `Subscription.get_current_invoice_end`; [subscription.py L666–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L666-L668) `Subscription.can_generate_new_invoice`

**Tests cited** `TestSubscription.test_create_subscription_without_trial_with_correct_period`, `TestSubscription.test_invoice_is_generated_at_end_of_billing_period`, `TestSubscription.test_subscription_with_follow_calendar_months`

---

<a id="e-acc-budget-212"></a>

### E-ACC-BUDGET-212 · Require more than one initial cycle

`validation` · trigger `validate` · applies to Subscription · confidence high

Skip without plans or cycle data. Apply the inclusive offset to subscription start. If an end date is present it must be strictly later than this result, even if billing follows calendar months.

**Conditions**

- Skip without plans or cycle data.

**Refused when**

- An equal or earlier end date is refused with the computed threshold.

**Edge cases**

- The check runs on every save, including saves made by billing runs.
- An empty subscription start date is replaced by the current date and time when the offset is added.

**Evidence** [subscription.py L387–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L387-L400) `Subscription.validate_end_date`; [data.py L297–298](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L297-L298) `add_to_date`

**Tests cited** `TestSubscription.test_validate_end_date_with_no_plans_does_not_crash`

---

<a id="e-acc-budget-213"></a>

### E-ACC-BUDGET-213 · Restrict calendar alignment

`validation` · trigger `validate` · applies to Subscription · confidence high

If calendar alignment is off, return immediately. Otherwise fetch the cycles and require a subscription end and the first interval to be Month. An empty query result has no guard before indexing once an end exists.

**Conditions**

- If calendar alignment is off, return immediately.

**Refused when**

- Missing end date prompts for a termination date.
- An interval other than Month prompts for a monthly plan.

**Evidence** [subscription.py L402–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L402-L412) `Subscription.validate_to_follow_calendar_months`

**Tests cited** `TestSubscription.test_subscription_with_follow_calendar_months`

---

<a id="e-acc-budget-214"></a>

### E-ACC-BUDGET-214 · Choose period start

`defaulting` · trigger `called-by:Subscription.before_insert` · applies to Subscription · confidence high

Before insertion initialize both period fields from subscription start. The read-only period calculation uses the same start and end logic without writes. When trial end is later than subscription start, use the day after trial end even over a supplied date. Otherwise prefer the supplied date, then trial start when trialling, then today. Determine end from that selected start.

**Conditions**

- Before insertion initialize both period fields from subscription start. The read-only period calculation uses the same start and end logic without writes.

**Edge cases**

- When the trial end is later than the subscription start, the first stored period begins after the trial even though the status is Trialing.

**Porting notes**

- A trial endpoint may repeatedly override a requested later start.

**Evidence** [subscription.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L86-L88) `Subscription.before_insert`; [subscription.py L123–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L123-L132) `Subscription.update_subscription_period`; [subscription.py L134–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L134-L138) `Subscription._get_subscription_period`; [subscription.py L140–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L140-L157) `Subscription.get_current_invoice_start`

**Tests cited** `TestSubscription.test_create_subscription_with_trial_with_correct_period`, `TestSubscription.test_create_subscription_without_trial_with_correct_period`, `TestSubscription.test_create_subscription_with_trial_with_correct_period`, `TestSubscription.test_create_subscription_without_trial_with_correct_period`

---

<a id="e-acc-budget-215"></a>

### E-ACC-BUDGET-215 · Choose provisional period end

`calculation` · trigger `called-by:Subscription.get_current_invoice_end` · applies to Subscription · confidence high

While trialling, if the input day precedes trial end, use trial end. Otherwise without cycle data use the input month's last day. With a cycle use subscription start as anchor only when earlier than the input and the previously stored invoice end is not earlier than the input. Otherwise use the input. Add the inclusive offset to that anchor. A stored period end that is still empty is read as today in this comparison.

**Conditions**

- While trialling, if the input day precedes trial end, use trial end.

**Edge cases**

- When the stored period end is not earlier than the input date, the result is the subscription start plus one cycle, so for a subscription older than one cycle the computed end can lie before the input date.

**Formula**

Provisional end = selected anchor + inclusive cycle offset outside trial and fallback cases.

**Evidence** [subscription.py L159–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L159-L184) `Subscription.get_current_invoice_end`; [subscription.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L280) `Subscription.is_trialling`; [subscription.py L283–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L283-L293) `Subscription.period_has_passed`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestSubscription.test_create_subscription_with_trial_with_correct_period`, `TestSubscription.test_create_subscription_without_trial_with_correct_period`

---

<a id="e-acc-budget-216"></a>

### E-ACC-BUDGET-216 · Apply calendar alignment and cap

`calculation` · trigger `called-by:Subscription.get_current_invoice_end` · applies to Subscription · confidence high

This applies only when the period end is not taken from the trial. With `follow_calendar_months`, the provisional end is replaced by the last day of the month reached by adding the first plan's interval count minus one months to the input date. Then, with or without calendar alignment, an end later than the subscription's `end_date` is replaced by that date. A period that ends on the trial end is neither aligned nor capped by these steps.

**Conditions**

- The subscription is not in the trial branch of the period end calculation.

**Formula**

Aligned end = month end(input + (count − 1) months), capped by termination.

**Evidence** [subscription.py L186–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L186-L198) `Subscription.get_current_invoice_end`; [subscription.py L170–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L170-L172) `Subscription.get_current_invoice_end`

**Tests cited** `TestSubscription.test_subscription_with_follow_calendar_months`, `TestSubscription.test_subscription_auto_cancellation_uneven_cycle`

---

<a id="e-acc-budget-217"></a>

### E-ACC-BUDGET-217 · Catch up at insertion

`automation` · trigger `after_insert` · applies to Subscription · confidence high

After a Subscription is inserted, and unless an import or a migration is running or the start date is after today, the system bills the elapsed periods. While the next trigger date is today or earlier, it runs the processing routine with that trigger date. It stops when the subscription became Cancelled, when the current period start did not change, or after the first run when `generate_new_invoices_past_due_date` is not set. That last stop applies whether or not an invoice is unpaid.

**Conditions**

- The import flag (`in_import`) and the migration flag (`in_migrate`) are not set.
- The start date is today or earlier; an empty start date is read as today.

**Settings**

- Subscription `generate_new_invoices_past_due_date` lets the catch-up run more than one period.

**Evidence** [subscription.py L90–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L90-L97) `Subscription.after_insert`; [subscription.py L99–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L99-L114) `Subscription.generate_invoices_till_date`

**Tests cited** `TestSubscription.test_subscription_auto_cancellation`, `TestSubscription.test_subscription_auto_cancellation_uneven_cycle`, `TestSubscription.test_first_invoice_generated_on_create_for_prepaid`, `TestSubscription.test_first_invoice_not_generated_on_create_during_trial`, `TestSubscription.test_first_invoice_not_generated_during_bulk_import`, `TestSubscription.test_first_invoice_not_generated_for_future_dated_subscription`

---

<a id="e-acc-budget-218"></a>

### E-ACC-BUDGET-218 · Find next trigger

`calculation` · trigger `called-by:Subscription.generate_invoices_till_date and Subscription.can_generate_new_invoice` · applies to Subscription · confidence high

Beginning mode uses the current period start and advance-days mode subtracts the requested number of days from that start. All other modes use the current period end. There is no lower bound at subscription start.

**Conditions**

- Beginning mode uses the current period start and advance-days mode subtracts the requested number of days from that start.

**Formula**

Advance trigger = `current_invoice_start` − `number_of_days` days.

**Evidence** [subscription.py L116–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L116-L121) `Subscription._next_invoice_trigger_date`; [subscription.py L106–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L106-L108) `Subscription.generate_invoices_till_date`; [subscription.py L659–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L659-L659) `Subscription.can_generate_new_invoice`

**Tests cited** `TestSubscription.test_invoice_is_generated_at_end_of_billing_period`, `TestSubscription.test_prepaid_subscriptions`, `TestSubscription.test_subscription_invoice_generation_before_days`, `TestSubscription.test_invoice_generation_days_before_subscription_period_with_prorate`

---

<a id="e-acc-budget-219"></a>

### E-ACC-BUDGET-219 · Locate invoices

`report` · trigger `called-by:Subscription.invoice_document_type` · applies to Subscription · confidence high

Choose Sales Invoice for Customer, Purchase Invoice otherwise. For the current invoice fetch one linked name with document status below two by descending service end and load it if found. This includes drafts. The history query returns all linked records in ascending service start order including cancellations.

**Conditions**

- Choose Sales Invoice for Customer, Purchase Invoice otherwise.

**Evidence** [subscription.py L327–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L327-L328) `Subscription.invoice_document_type`; [subscription.py L701–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L701-L705) `Subscription.current_invoice`; [subscription.py L707–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L707-L720) `Subscription.get_current_invoice`; [subscription.py L723–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L723-L728) `Subscription.invoices`

**Tests cited** `TestSubscription.test_invoice_is_generated_at_end_of_billing_period`, `TestSubscription.test_subscription_cancellation_and_process`

---

<a id="e-acc-budget-220"></a>

### E-ACC-BUDGET-220 · Determine payment state

`validation` · trigger `called-by:Subscription.is_paid` · applies to Subscription · confidence high

An individual invoice is paid only for status Paid. The outstanding predicate counts every submitted linked invoice with status other than Paid. Drafts and cancelled records do not enter the count, and the test does not inspect numeric balances.

**Conditions**

- An individual invoice is paid only for status Paid.

**Evidence** [subscription.py L731–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L731-L735) `Subscription.is_paid`; [subscription.py L737–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L737-L748) `Subscription.has_outstanding_invoice`

**Tests cited** `TestSubscription.test_status_goes_back_to_active_after_invoice_is_paid`, `TestSubscription.test_subscription_generate_invoice_past_due`, `TestSubscription.test_subscription_without_generate_invoice_past_due`

---

<a id="e-acc-budget-221"></a>

### E-ACC-BUDGET-221 · Determine trial state

`state` · trigger `called-by:Subscription.is_trialling` · applies to Subscription · confidence high

An absent trial end counts as passed. A supplied end passes only strictly after its calendar day. Trial detection negates this result using today without a start-date check. Thus the end day itself remains in trial.

**Conditions**

- An absent trial end counts as passed. A supplied end passes only strictly after its calendar day.

**Evidence** [subscription.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L280) `Subscription.is_trialling`; [subscription.py L283–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L283-L293) `Subscription.period_has_passed`; [data.py L119–130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L130) `<module>`

**Tests cited** `TestSubscription.test_create_subscription_with_trial_with_correct_period`, `TestSubscription.test_first_invoice_not_generated_on_create_during_trial`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-222"></a>

### E-ACC-BUDGET-222 · Detect delinquency

`validation` · trigger `called-by:Subscription.is_past_grace_period` · applies to Subscription · confidence high

The latest invoice must exist, lack Paid status and have a due date strictly before the comparison day. Otherwise neither overdue nor expired grace applies. For an overdue invoice require comparison day strictly beyond due plus grace days for expiration. Convert grace to integer, retrying via floating conversion and falling back to zero.

**Conditions**

- The latest invoice must exist, lack Paid status and have a due date strictly before the comparison day.

**Settings**

- Subscription Settings `grace_period` adds days to the invoice due date.

**Edge cases**

- The latest invoice can be a draft, because it is looked up among documents with status below 2.
- Any status other than Paid, including a credit note status, counts as unpaid.
- On the grace boundary day itself the grace period has not yet passed.

**Evidence** [subscription.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L304-L312) `Subscription.is_past_grace_period`; [subscription.py L314–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L314-L324) `Subscription.current_invoice_is_past_due`; [subscription.py L731–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L731-L735) `Subscription.is_paid`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [subscription.py L711–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L711-L716) `Subscription.get_current_invoice`

**Tests cited** `TestSubscription.test_subscription_grace_period_boundaries`, `TestSubscription.test_subscription_is_past_due_doesnt_change_within_grace_period`, `TestSubscription.test_subscription_grace_period_boundaries`

---

<a id="e-acc-budget-223"></a>

### E-ACC-BUDGET-223 · Prioritize subscription states

`state` · trigger `called-by:Subscription.set_subscription_status` · applies to Subscription · confidence high

Leave Cancelled unchanged. Otherwise set Trialing during trial, then prefer Completed if no outstanding invoices and posting day strictly exceeds a supplied end. Next, expired grace gives Cancelled when the integer cancellation switch is true or Unpaid otherwise, setting cancellation date to posting day or clearing it respectively. A past-due current invoice still within grace gives Grace Period. Otherwise set Active only without outstanding invoices. Leave the old status in all remaining cases. Trial and delinquency calls omit the supplied posting day.

**Conditions**

- Leave Cancelled unchanged. Otherwise set Trialing during trial, then prefer Completed if no outstanding invoices and posting day strictly exceeds a supplied end.

**Settings**

- Subscription Settings `cancel_after_grace` chooses cancellation over Unpaid.

**Edge cases**

- An absent posting day is read as the current day, both in the completion test and in the cancellation date.
- Cancellation through an expired grace period only sets the status and the cancellation date; it creates no final invoice.
- A new or unchanged status is persisted only by the caller's save.

**Evidence** [subscription.py L253–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L274) `Subscription.set_subscription_status`; [subscription.py L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L295-L302) `Subscription.get_status_for_past_grace_period`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestSubscription.test_status_goes_back_to_active_after_invoice_is_paid`, `TestSubscription.test_subscription_cancel_after_grace_period`, `TestSubscription.test_subscription_unpaid_after_grace_period`, `TestSubscription.test_subscription_is_past_due_doesnt_change_within_grace_period`, `TestSubscription.test_subscription_remains_active_during_invoice_period`, `TestSubscription.test_subscription_unpaid_back_to_active`

---

<a id="e-acc-budget-224"></a>

### E-ACC-BUDGET-224 · Detect a previously billed period

`validation` · trigger `called-by:Subscription.is_current_invoice_generated` · applies to Subscription · confidence high

When either endpoint is missing, recompute both using the day after current invoice end. Treat a start strictly beyond subscription end as already billed. Otherwise prefer the latest invoice's service start for exact day equality. Only absent service start permits its posting day within the inclusive range as fallback. Missing invoice or both dates returns false.

**Conditions**

- When either endpoint is missing, recompute both using the day after current invoice end.

**Edge cases**

- The latest invoice may still be a draft; it is looked up among documents with status below 2 and counts as billed.

**Porting notes**

- The latest-only lookup is not a uniqueness constraint.

**Evidence** [subscription.py L674–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L674-L698) `Subscription.is_current_invoice_generated`; [subscription.py L711–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L711-L720) `Subscription.get_current_invoice`

**Tests cited** `TestSubscription.test_subscription_days_before_with_end_date_does_not_rebill`

---

<a id="e-acc-budget-225"></a>

### E-ACC-BUDGET-225 · Respect the billing window

`validation` · trigger `called-by:Subscription.can_generate_new_invoice` · applies to Subscription · confidence high

Reject eligibility for any cancellation date or any outstanding invoice unless outstanding billing is enabled for the latter. Require posting day on or after the trigger and at or before the current end plus one inclusive cycle offset. Without cycle data the end itself is the upper bound. Outside this window skip generation.

**Conditions**

- Reject eligibility for any cancellation date or any outstanding invoice unless outstanding billing is enabled for the latter.

**Settings**

- Subscription `generate_new_invoices_past_due_date` bypasses the outstanding invoice gate.

**Edge cases**

- An absent posting date is read as the current day.
- This eligibility test does not look at `end_date`; a period starting after it is rejected by the already-billed test ([E-ACC-BUDGET-224](/kb/rules/e-acc-budget-2/#e-acc-budget-224)).

**Evidence** [subscription.py L651–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L651-L672) `Subscription.can_generate_new_invoice`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [subscription.py L684–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L684-L685) `Subscription.is_current_invoice_generated`

**Tests cited** `TestSubscription.test_subscription_generate_invoice_past_due`, `TestSubscription.test_subscription_without_generate_invoice_past_due`, `TestSubscription.test_future_subscription`, `TestSubscription.test_invoice_generated_when_scheduler_runs_one_day_late`

---

<a id="e-acc-budget-226"></a>

### E-ACC-BUDGET-226 · Process an eligible period

`state` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.process` · applies to Subscription · confidence high

Snapshot the old period end. If the current range is unbilled and eligible, generate an invoice with the supplied posting date. If the next day exceeds a configured subscription end, cancel when requested or refresh status otherwise, save and return without rolling. Otherwise update both period fields from the day after the old end. There is no explicit success value.

**Conditions**

- Snapshot the old period end. If the current range is unbilled and eligible, generate an invoice with the supplied posting date.

**Porting notes**

- The duplicate check and invoice insertion have no explicit shared lock.

**Evidence** [subscription.py L608–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L608-L636) `Subscription.process`

**Tests cited** `TestSubscription.test_invoice_is_generated_at_end_of_billing_period`, `TestSubscription.test_subscription_days_before_with_end_date_does_not_rebill`, `TestSubscription.test_subscription_auto_cancellation`, `TestSubscription.test_subscription_auto_cancellation_uneven_cycle`

---

<a id="e-acc-budget-227"></a>

### E-ACC-BUDGET-227 · Recover and close periods

`state` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.process` · applies to Subscription · confidence high

When no invoice is generated in this run, because the period is already billed or not eligible, and the supplied posting date is strictly after the current period end, the period is recalculated without a date unless the current end already reaches the subscription end date. Without a date the new start is the day after a trial end later than the subscription start, else the trial start while trialling, else today. Then, unless the final-period early return happened, the subscription is cancelled when `cancel_at_period_end` is set and the posting date reaches the period end remembered before any change or the subscription end date. The status is then updated and the subscription saved, even after a cancellation.

**Conditions**

- When no invoice was generated, a supplied posting date strictly beyond current end causes period recalculation without a date unless current end already reaches a configured termination.

**Refused when**

- Processing is refused when cancellation is attempted on a subscription that is already Cancelled.

**Edge cases**

- Cancellation refuses a subscription that is already Cancelled, so processing a cancelled subscription with period-end cancellation set can fail.
- Without a posting date the period-end cancellation test compares the current day with the old period end.
- The method is declared to return a yes/no value but returns nothing.

**Evidence** [subscription.py L621–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L649) `Subscription.process`; [subscription.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L148-L155) `Subscription.get_current_invoice_start`; [subscription.py L756–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L756-L757) `Subscription.cancel_subscription`; [subscription.py L609–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L609-L610) `Subscription.process`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestSubscription.test_subscription_recovery`, `TestSubscription.test_subscription_auto_cancellation_uneven_cycle`, `TestSubscription.test_subscription_cancels_at_period_end_without_end_date`, `TestSubscription.test_cancelled_subscription_stays_cancelled_after_payment_and_reprocess`, `TestSubscription.test_subscription_cancels_at_period_end_without_end_date`

---

<a id="e-acc-budget-229"></a>

### E-ACC-BUDGET-229 · Restart billing

`state` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.restart_subscription` · applies to Subscription · confidence high

Restart requires Cancelled status. Set Active, clear cancellation date, rebuild the billing period from the supplied posting date or today and save. When `trial_period_end` is set and later than `start_date`, the period instead starts on the day after `trial_period_end`, whatever date was passed. The method does not delete or unlink historical invoices.

**Conditions**

- Restart requires Cancelled status.

**Refused when**

- Any other status refuses restart because cancellation is required.

**Evidence** [subscription.py L773–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L773-L786) `Subscription.restart_subscription`; [subscription.py L140–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L140-L157) `Subscription.get_current_invoice_start`

**Tests cited** `TestSubscription.test_subscription_restart_and_process`, `TestSubscription.test_restart_active_subscription`

---

<a id="e-acc-budget-230"></a>

### E-ACC-BUDGET-230 · Force a trigger date

`automation` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.force_fetch_subscription_updates` · applies to Subscription · confidence high

If today precedes the current period start, display a future-period notice and stop, even for early billing. Otherwise process at period start, period end or start less the configured lead days according to mode. An unknown mode passes a null date. Normal processing gates still apply.

**Conditions**

- If today precedes the current period start, display a future-period notice and stop, even for early billing.

**Evidence** [subscription.py L788–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L788-L808) `Subscription.force_fetch_subscription_updates`

---

<a id="e-acc-budget-231"></a>

### E-ACC-BUDGET-231 · Start the invoice

`defaulting` · trigger `called-by:Subscription.generate_invoice` · applies to Subscription · confidence high

The compatibility method forwards the three date overrides and returns the created document. Prefer subscription company, then the first company default for the session user, then Global Defaults. Create a Sales Invoice for Customer or a Purchase Invoice otherwise, assign company and enable explicit posting time.

**Conditions**

- The compatibility method forwards the three date overrides and returns the created document.

**Refused when**

- With no company available refuse generation and prompt for a default company.

**Evidence** [subscription.py L414–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L414-L425) `Subscription.generate_invoice`; [subscription.py L427–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L427-L448) `Subscription.create_invoice`; [subscription.py L327–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L327-L328) `Subscription.invoice_document_type`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `<module>`

---

<a id="e-acc-budget-232"></a>

### E-ACC-BUDGET-232 · Set invoice date and party

`defaulting` · trigger `called-by:Subscription.create_invoice` · applies to Subscription · confidence high

Beginning mode posts on current start. Advance-days mode uses the supplied posting date or current start. Otherwise use the earlier of supplied service end and current end, defaulting to current end. Copy subscription cost center. Assign customer on sales or supplier on purchases. For a supplier with either withholding category or group enable `apply_tds`. Use the first plan's currency.

**Conditions**

- Beginning mode posts on current start. Advance-days mode uses the supplied posting date or current start.

**Evidence** [subscription.py L450–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L450-L473) `Subscription.create_invoice`

**Tests cited** `TestSubscription.test_invoice_is_generated_at_end_of_billing_period`, `TestSubscription.test_prepaid_subscriptions`, `TestSubscription.test_subscription_invoice_generation_before_days`, `TestSubscription.test_cancellation_invoice_with_deferred_item`

---

<a id="e-acc-budget-233"></a>

### E-ACC-BUDGET-233 · Add invoice dimensions and taxes

`integration` · trigger `called-by:Subscription.create_invoice` · applies to Subscription · confidence high

Copy truthy enabled accounting dimensions from the subscription, then append generated items in plan order. Use sales tax template for sales and purchase tax template for purchases only when set. Assign the tax master and on the new invoice with an empty tax table and a taxes field append its tax rows. No explicit stock update is requested.

**Conditions**

- Copy truthy enabled accounting dimensions from the subscription, then append generated items in plan order.

**Open questions**

- Which additional taxes and defaults do the external invoice controllers supply on save?

**Evidence** [subscription.py L475–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L475-L499) `Subscription.create_invoice`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `<module>`; [accounts_controller.py L1580–1593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1580-L1593) `<module>`; [accounts_controller.py L1625–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1625-L1629) `<module>`

---

<a id="e-acc-budget-234"></a>

### E-ACC-BUDGET-234 · Set payment deadline

`defaulting` · trigger `called-by:Subscription.create_invoice` · applies to Subscription · confidence high

Only a truthy due-day offset appends a schedule. Give it the entire 100 percent portion due on invoice posting day plus the integer offset. A zero offset leaves scheduling to invoice defaults.

**Conditions**

- Only a truthy due-day offset appends a schedule.

**Evidence** [subscription.py L501–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L501-L509) `Subscription.create_invoice`

**Tests cited** `TestSubscription.test_subscription_invoice_days_until_due`, `TestSubscription.test_subscription_invoice_days_until_due`

---

<a id="e-acc-budget-235"></a>

### E-ACC-BUDGET-235 · Apply discount precedence

`defaulting` · trigger `called-by:Subscription.create_invoice` · applies to Subscription · confidence high

During trial set the invoice additional discount percentage to 100 and skip the nontrial choices. Otherwise independently copy truthy percentage and amount, including both when present. If either exists set the selected discount basis or Grand Total when absent.

**Conditions**

- During trial set the invoice additional discount percentage to 100 and skip the nontrial choices.

**Evidence** [subscription.py L511–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L511-L523) `Subscription.create_invoice`

**Tests cited** `TestSubscription.test_subscription_invoice_discount_percentage`, `TestSubscription.test_subscription_invoice_discount_amount`, `TestSubscription.test_subscription_invoice_discount_percentage`, `TestSubscription.test_subscription_invoice_discount_amount`

---

<a id="e-acc-budget-236"></a>

### E-ACC-BUDGET-236 · Persist the generated invoice

`state` · trigger `called-by:Subscription.create_invoice` · applies to Subscription · confidence high

The invoice is linked to the subscription and receives the service period from the explicit override dates or else the current period. Mandatory-field checks are switched off, the invoice fills its missing values and is saved, and it is submitted only when `submit_invoice` is set. The save and the submission run with the permissions of the current user. The saved invoice is returned in either case.

**Conditions**

- Set the subscription link and service dates from explicit overrides or the current boundaries.

**Settings**

- Subscription `submit_invoice` (on by default) controls submission after the save.

**Open questions**

- Which ledger rows and validations does the downstream invoice pipeline produce for each item and tax configuration?

**Evidence** [subscription.py L525–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L525-L538) `Subscription.create_invoice`; [subscription.json L236–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L236-L242) `<module>`

**Tests cited** `TestSubscription.test_invoice_is_generated_at_end_of_billing_period`, `TestSubscription.test_first_invoice_generated_on_create_for_prepaid`

---

<a id="e-acc-budget-237"></a>

### E-ACC-BUDGET-237 · Prorate postpaid unit prices

`calculation` · trigger `called-by:Subscription.get_items_from_plans` · applies to Subscription · confidence high

Start with factor one. When integer proration is enabled, beginning and advance-days modes still use one. Otherwise divide inclusive elapsed days through today by inclusive days in the current period as floating quantities. Do not substitute the cancellation end or supplied posting date, clamp the factor or guard a zero denominator.

**Conditions**

- Start with factor one. When integer proration is enabled, beginning and advance-days modes still use one.

**Settings**

- Subscription Settings `prorate` enables this calculation.

**Edge cases**

- A postpaid run later than the period end gives a factor above one, because nothing caps it.
- A plan priced by Monthly Rate ignores this factor ([E-ACC-BUDGET-203](/kb/rules/e-acc-budget-2/#e-acc-budget-203)).

**Formula**

Postpaid factor = (today − period start + 1) / (period end − period start + 1).

**Evidence** [subscription.py L540–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L540-L559) `Subscription.get_items_from_plans`; [subscription.py L811–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L811-L812) `is_prorate`; [subscription.py L815–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L815-L825) `get_prorata_factor`; [subscription_plan.py L72–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L72-L86) `get_plan_rate`

**Tests cited** `TestSubscription.test_subscription_cancellation_invoices_with_prorata_false`, `TestSubscription.test_subscription_cancellation_invoices_with_prorata_true`, `TestSubscription.test_prepaid_subscriptions_with_prorate_true`, `TestSubscription.test_invoice_generation_days_before_subscription_period_with_prorate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-238"></a>

### E-ACC-BUDGET-238 · Build invoice items

`defaulting` · trigger `called-by:Subscription.get_items_from_plans` · applies to Subscription · confidence high

For every plan row load its plan, use its item and cost center and the row quantity. Quote the plan with quantity, subscription party in the customer slot, current start and end and computed factor. Copy truthy enabled plan dimensions. If the item enables deferred revenue for a Customer or deferred expense otherwise, copy that flag and set service dates from current start through supplied end or current end. Other rows omit those fields.

**Conditions**

- For every plan row load its plan, use its item and cost center and the row quantity.

**Edge cases**

- The subscription party is passed in the customer position even for a Supplier subscription, and the separate party object is not passed, so customer-specific selling pricing rules are not triggered by party identity.
- The rate is quoted for the current period even when explicit invoice dates override it; only the deferred service end date uses the override.
- A missing cost center on the plan is not replaced here by the item default.

**Evidence** [subscription.py L561–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L561-L606) `Subscription.get_items_from_plans`; [subscription_plan.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L45-L49) `get_plan_rate`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `<module>`

**Tests cited** `TestSubscription.test_deferred_revenue_applied_for_customer_subscription`, `TestSubscription.test_cancellation_invoice_with_deferred_item`

---

<a id="e-acc-budget-239"></a>

### E-ACC-BUDGET-239 · Resolve proposed dimensions

`defaulting` · trigger `api:erpnext.accounts.doctype.subscription.subscription.get_plan_dimensions` · applies to Subscription · confidence high

For cost center and each enabled dimension, prefer a truthy cached plan value. Otherwise without company provide no fallback. With company overlay each matching Item Default row excluding its name and private properties on cached item fields. Use the dimension directly except for cost center, where Supplier prefers buying then selling and others prefer selling then buying. Return only populated entries. On the Subscription form, picking a plan requests these values and fills only dimension fields that exist on the form and are still empty; a reply for a plan that is no longer selected is ignored.

**Conditions**

- For cost center and each enabled dimension, prefer a truthy cached plan value.

**Edge cases**

- The callable method performs no permission check on the plan or the item before returning these values.
- Without a matching company default row, a value held on the item itself is still used when the field name exists there.

**Evidence** [subscription.py L828–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L828-L841) `get_plan_dimensions`; [subscription.py L844–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L844-L858) `get_item_dimension`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `<module>`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `<module>`; [subscription.js L101–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L101-L125) `<module>`; [subscription.py L828–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L828-L834) `get_plan_dimensions`

**Tests cited** `TestSubscription.test_plan_dimensions_resolve_from_plan_then_item`

---

<a id="e-acc-budget-240"></a>

### E-ACC-BUDGET-240 · Queue subscription processing

`automation` · trigger `scheduler:daily_maintenance` · applies to Subscription · confidence high

Daily maintenance creates and submits a Process Subscription for today. Explicit calls can restrict the subscription and posting day. Submission lists permitted non-Cancelled names optionally matching that subscription without explicit order or cap. Enqueue batches of 500 on the long queue after commit, passing the posting date to each worker.

**Conditions**

- Daily maintenance creates and submits a Process Subscription for today. Explicit calls can restrict the subscription and posting day.

**Evidence** [subscription.py L861–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L869) `process_all`; [hooks.py L569–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L594) `<module>`; [process_subscription.py L25–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L25-L53) `<module>`

---

<a id="e-acc-budget-241"></a>

### E-ACC-BUDGET-241 · Isolate worker transactions

`automation` · trigger `called-by:process_all` · applies to Subscription · confidence high

For each supplied name load the subscription and process it at the supplied optional posting date. Commit each success outside tests. Roll back validation failures, log on the loaded subscription and continue. Other exceptions propagate and there is no fresh cancelled-status filter in this loop.

**Conditions**

- For each supplied name load the subscription and process it at the supplied optional posting date.

**Edge cases**

- The error log call uses the subscription loaded in the loop, so a validation failure while loading would log against the previously loaded one, or fail if none was loaded.

**Porting notes**

- A validation failure during loading could leave the log target unset or stale.

**Evidence** [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`

**Tests cited** `TestSubscription.test_process_all_logs_error_when_first_subscription_fails`

---

<a id="e-acc-budget-242"></a>

### E-ACC-BUDGET-242 · Refresh after receipts

`automation` · trigger `Payment Entry on_submit and on_cancel` · applies to Subscription · confidence high

When a Payment Entry is submitted or cancelled, the system takes the distinct Sales Invoices and then Purchase Invoices it references that are linked to a subscription. For each, it loads the invoice, recalculates the status of the linked Subscription without a posting date, so as of today, and saves the Subscription without a permission check. An error for one invoice is logged and the others are still processed. A helper for invoice update events that does the same also exists, but no caller of it was found in the applications searched.

**Conditions**

- The payment references a Sales Invoice or Purchase Invoice whose `subscription` is set.

**Porting notes**

- The save runs the subscription validations again; a failure is only logged, so the payment goes through with a stale status.
- Payments recorded through other vouchers do not use this trigger.

**Evidence** [subscription.py L253–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L259) `Subscription.set_subscription_status`; [utils.py L2948–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2948-L2956) `<module>`; [payment_entry.py L273–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L273-L276) `<module>`; [payment_entry.py L388–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L388-L390) `<module>`; [payment_entry.py L606–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L606-L620) `<module>`; [sales_invoice.py L962–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L962-L964) `<module>`; [purchase_invoice.py L1044–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1044-L1046) `<module>`

**Tests cited** `TestSubscription.test_status_updates_immediately_when_invoice_paid`, `TestSubscription.test_invoice_update_hook_refreshes_subscription_status`, `TestSubscription.test_payment_entry_triggers_subscription_status_update`, `TestSubscription.test_cancelled_subscription_stays_cancelled_after_payment_and_reprocess`, `TestSubscription.test_payment_entry_triggers_subscription_status_update`

---

<a id="e-acc-budget-243"></a>

### E-ACC-BUDGET-243 · Control billing actions

`state` · trigger `client` · applies to Subscription · confidence high

Limit parties to Customer or Supplier types and restrict cost center and sales tax template by company. New forms have no actions. Saved noncancelled forms offer ordinary and forced processing and confirmed cancellation. Cancelled forms offer confirmed restart. After each of these actions the form reloads the document unless the response carries a truthy `exec` property, so an absent property also reloads. The list colors Trialing, Active and Completed green, Past Due Date orange, Unpaid red and Cancelled gray, leaving Grace Period without a mapping.

**Conditions**

- Limit parties to Customer or Supplier types and restrict cost center and sales tax template by company.

**Edge cases**

- The company restriction is applied to the sales tax template picker only; no matching filter is set for the purchase tax template.

**Evidence** [subscription.js L4–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L4-L58) `<module>`; [subscription.js L61–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L61-L97) `<module>`; [subscription_list.js L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription_list.js#L1-L17) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-budget-244"></a>

### E-ACC-BUDGET-244 · Fill empty parent dimensions

`defaulting` · trigger `client` · applies to Subscription · confidence high

On selecting a nonempty plan request dimensions with plan, company and party type. Ignore empty responses or a changed or removed row. Write only existing empty subscription fields so earlier selections and manual values survive.

**Conditions**

- On selecting a nonempty plan request dimensions with plan, company and party type.

**Evidence** [subscription.js L100–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L100-L125) `<module>`

---

<a id="e-acc-budget-245"></a>

### E-ACC-BUDGET-245 · Check statement account

`validation` · trigger `validate` · applies to Process Statement Of Accounts · confidence high

Validate the optional account before checking cost centers and projects. Use cached account ownership. A missing selection skips this check and a matching company passes.

**Conditions**

- Validate the optional account before checking cost centers and projects.

**Refused when**

- A mismatch blocks saving and identifies the account and required company.

**Evidence** [process_statement_of_accounts.py L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L87-L90) `ProcessStatementOfAccounts.validate`; [process_statement_of_accounts.py L152–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L152-L162) `ProcessStatementOfAccounts.validate_account`

---
