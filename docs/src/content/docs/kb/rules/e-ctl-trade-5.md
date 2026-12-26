---
title: "E-CTL-TRADE: rules 486 to 520"
description: "Rule catalogue for Buying, selling, returns and status tracking controllers, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Buying, selling, returns and status tracking controllers](/kb/trade/e-ctl-trade/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-trade-486"></a>

### E-CTL-TRADE-486 · Sum commitments before and after actual expenses

`calculation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

For each matched key use company, account and exact dimension and the full transaction fiscal year. Sum submitted nonclosed purchase order rows with amount above billed amount and submitted nonstopped Purchase request rows with stock units above ordered units, both by transaction date. Evaluate actions first with actual expense zero. Then sum active general ledger debits less credits by posting date and fiscal year without a submission filter and evaluate actions again. Empty sums give zero. The current order or request is included only via the queries.

**Conditions**

- The whole-document budget map has a matching dimension and expense account.

**Formula**

Ordered amount sums (amount less billed) times conversion rate with null rate one. Requested amount sums (stock less ordered units) times rate or zero divided by conversion factor.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget_controller.py L53–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L53-L65) `BudgetValidation.initialize_dict`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L225–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L225-L253) `BudgetValidation.get_ordered_amount`; [budget_controller.py L255–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L255-L286) `BudgetValidation.get_requested_amount`; [budget_controller.py L288–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L288-L305) `BudgetValidation.get_actual_expense`

---

<a id="e-ctl-trade-487"></a>

### E-CTL-TRADE-487 · Compare individual and cumulative budgets

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

In each pass check purchase orders, requests and actual expenses in that order where individually enabled, annual before accumulated monthly. When cumulative checking is enabled compare the sum of all three regardless of individual switches, monthly before annual. Round each difference from the limit at Budget amount precision and act only if positive. A holder of the company exception role always receives a warning. Otherwise Warn displays a warning, Stop refuses and other actions do nothing. Identify dimension, account, limit and excess in company currency.

**Conditions**

- The whole-document controller finds a matching key and an enabled budget category.

**Settings**

- Company `exception_budget_approver_role` gives warning treatment. Each applicable category has annual and accumulated monthly actions.

**Refused when**

- Stop blocks a positive rounded excess without the exception role and reports the budget and excess.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget_controller.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L38-L46) `BudgetValidation.validate`; [budget_controller.py L307–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L307-L324) `BudgetValidation.execute_action`; [budget_controller.py L326–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L326-L355) `BudgetValidation.handle_individual_doctype_action`; [budget_controller.py L357–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L357-L374) `BudgetValidation.handle_purchase_order_overlimit`; [budget_controller.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L374-L389) `BudgetValidation.handle_material_request_overlimit`; [budget_controller.py L391–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L391-L406) `BudgetValidation.handle_actual_expense_overlimit`; [budget_controller.py L408–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L408-L413) `BudgetValidation.handle_actions`; [budget_controller.py L415–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L415-L418) `BudgetValidation.handle_cumulative_overlimit`; [budget_controller.py L435–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L435-L462) `BudgetValidation.handle_cumulative_overlimit_for_monthly`; [budget_controller.py L464–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L464-L488) `BudgetValidation.handle_cumulative_overlimit_for_annual`

---

<a id="e-ctl-trade-488"></a>

### E-CTL-TRADE-488 · Locate legacy expense budgets

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

Skip if no budgets exist, credit exceeds debit, or no submitted company budget overlaps the posting fiscal year. Mirror missing account and expense account from one another. If account or cost center is absent on a coded row replace both from company-specific item defaults, filling unresolved values from item group defaults then Company. Only expense-root accounts with a populated project, cost center or accounting dimension qualify. For each such dimension read every submitted company budget matching account, containing the posting date inclusively and matching the dimension or a tree ancestor including self.

**Conditions**

- Legacy checking is enabled and the order or request is submitted.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget.py L411–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L526) `validate_expense_against_budget`; [budget.py L896–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L896-L924) `get_item_details`; [budget.py L927–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L927-L937) `get_expense_cost_center`

---

<a id="e-ctl-trade-489"></a>

### E-CTL-TRADE-489 · Apply legacy budget thresholds

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

For nonzero budgets use enabled request or order actions for that type, otherwise the general actions. Compare only Stop or Warn limits, annual then accumulated distributions starting through posting date. Include active submitted company ledger debits less credits during the budget dates for the account and exact dimension or its subtree. The monthly check also limits ledger dates through month end, leaving that parameter on subsequent checks. For applicable orders add outstanding orders. For applicable requests add outstanding orders and requests. Act only when total less limit rounded to Budget amount precision is positive. Report actual excess if already over, otherwise projected excess, with an orange warning for Warn or a company exception approver.

**Conditions**

- A legacy budget matches and has nonzero amount and Stop or Warn action.

**Refused when**

- Without the company exception role, Stop rejects a positive rounded overrun and reports the allowance and excess.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget.py L443–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L443-L445) `validate_expense_against_budget`; [budget.py L529–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L567) `validate_budget_records`; [budget.py L601–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L601-L645) `compare_expense_with_budget`; [budget.py L733–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L733-L745) `get_actions`; [budget.py L827–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L827-L874) `get_actual_expense`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

---

<a id="e-ctl-trade-490"></a>

### E-CTL-TRADE-490 · Compute legacy unfulfilled commitments

`calculation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

Use submitted orders outside Closed and submitted Purchase requests outside Stopped. Match expense account and the populated exact dimension without an explicit company predicate. Cover the full start through end fiscal years by order transaction date or request schedule date. Include only orders with amount above billed and requests with stock units above ordered. Empty totals are zero and the monthly cutoff does not narrow either sum.

**Conditions**

- A legacy comparison runs with no separate expense amount.

**Formula**

Outstanding orders sum (amount less billed) × conversion rate with null rate one. Requests sum (stock units less ordered units) × rate / factor.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget.py L601–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L601-L615) `compare_expense_with_budget`; [budget.py L748–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L748-L772) `get_requested_amount`; [budget.py L775–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L775-L807) `get_ordered_amount`; [budget.py L810–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L810-L824) `get_other_condition`

---

<a id="e-ctl-trade-491"></a>

### E-CTL-TRADE-491 · Serialize blocking budget decisions

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

Before comparison claim the budgets with a selected Stop action. Whole-document checking considers each applicable category, legacy checking the actions selected for that row. Read distinct budget names and commitment versions in name order, then repeat with update locks. For unchanged snapshots increment each locked version by one without changing modification time. No candidates cause no write.

**Conditions**

- At least one matched budget has a qualifying Stop action.

**Refused when**

- If a locked version differs from the snapshot abort with a conflict identifying the affected budgets and requesting a retry.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget_controller.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L46) `BudgetValidation.validate`; [budget.py L35–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L35-L52) `<module>`; [budget.py L529–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L531) `validate_budget_records`; [budget.py L570–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L570-L591) `claim_budgets`; [budget.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L594-L598) `has_stop_action`

---

<a id="e-ctl-trade-492"></a>

### E-CTL-TRADE-492 · Value serial and batch receipts and normalize costs

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Both providers use cached bundle total amount for strictly positive requested units, including when reached with direct tracking. They use history for nonpositive quantities. Return absolute numeric value change divided by signed units in magnitude. Without batch units use the sum of available batch balances and return zero if still empty. Only Stock Reconciliation expressly handles zero serial units, leaving zero serial units in a trade request exposed to division by zero.

**Conditions**

- [E-CTL-TRADE-398](/kb/rules/e-ctl-trade-4/#e-ctl-trade-398) selects serial or batch valuation.

**Formula**

Unit cost equals abs(numeric value change / numeric units).

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`

---

<a id="e-ctl-trade-493"></a>

### E-CTL-TRADE-493 · Select historical bundle entries at posting ties

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

When a posting timestamp exists include earlier entries. At equal timestamps require an active ledger row linked to the candidate bundle. Use the named current ledger creation, otherwise one active creation for the current bundle when present. If available, the candidate ledger creation must be strictly earlier. Without a cutoff creation an active link suffices. Without a posting timestamp omit this predicate.

**Conditions**

- Nonpositive serial or individually valued batch units require bundle history.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L809–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L809-L823) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`

---

<a id="e-ctl-trade-494"></a>

### E-CTL-TRADE-494 · Price serials individually

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Use supplied serials or populated bundle serials ordered by index. Query groups of 500 for submitted active positive inward entries by serial and item excluding the current voucher number if supplied. Apply [E-CTL-TRADE-493](/kb/rules/e-ctl-trade-5/#e-ctl-trade-493) and order by posting timestamp then creation descending. Retain the first matching warehouse rate per serial. Sum it for each occurrence including zero prices and use legacy recovery only for null or absent rates.

**Conditions**

- Serial valuation has nonpositive units.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L809–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L809-L823) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L825–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L825-L847) `SerialNoValuation.get_inward_serial_no_rates`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`

---

<a id="e-ctl-trade-495"></a>

### E-CTL-TRADE-495 · Recover older serial purchase values

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Skip fallback on cancellation. Fetch missing serial masters in bulk and index by lowercase name. Prefer a nonzero same-company purchase rate unless valuation reposting suppresses it. Otherwise take one active positive ledger receipt through posting time for the same company, item and warehouse with null bundle and the exact serial as a complete line, ordered newest posting then newest creation. Add each recovered rate to that serial’s accumulator and add the updated accumulator to total value. A missing match contributes nothing.

**Conditions**

- Bundle history lacks a serial rate and cancellation is false.

**Settings**

- Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` suppresses master rates only during valuation reposting.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L798–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L798-L807) `SerialNoValuation.calculate_stock_value_change`; [deprecated_serial_batch.py L46–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L46-L58) `DeprecatedSerialNoValuation.calculate_stock_value_from_deprecarated_ledgers`; [deprecated_serial_batch.py L66–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L66-L103) `DeprecatedSerialNoValuation.get_incoming_value_for_serial_nos`; [deprecated_serial_batch.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L105-L130) `DeprecatedSerialNoValuation.get_last_inward_sle_for_serial_no`

---

<a id="e-ctl-trade-496"></a>

### E-CTL-TRADE-496 · Partition batches and seed individual balances

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Use direct batch data or sum signed bundle entry units by populated batch. A supplied nonempty individual batch list wins. Otherwise Moving Average with pooling puts every batch in the pooled set. Else value only batches flagged for individual valuation separately. For nonpositive requests with individual batches and a posting date later than the company closing of [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), seed from all closing balance rows for the item, warehouse and individual batches without a dimension key. Sum units and value change and start subsequent individual history at midnight the next day. Prefer supplied company over warehouse company.

**Conditions**

- The batch provider receives signed units.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` pools Moving Average batches. Otherwise Batch `use_batchwise_valuation` selects individual valuation.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L928–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L928-L938) `BatchNoValuation.__init__`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L961–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L961-L975) `BatchNoValuation.seed_from_stock_closing_balance`; [serial_batch_bundle.py L977–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L977-L990) `BatchNoValuation.get_closing_entry_for_seeding`; [serial_batch_bundle.py L992–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L992-L1005) `BatchNoValuation.get_stock_closing_balance_entries`; [serial_batch_bundle.py L1076–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1076-L1104) `BatchNoValuation.prepare_batches`; [serial_batch_bundle.py L1106–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1106-L1110) `BatchNoValuation.get_batch_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`

---

<a id="e-ctl-trade-497"></a>

### E-CTL-TRADE-497 · Value individual batches including empty balances

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Lock and sum active submitted inward and outward bundle entries excluding Pick List by item, warehouse and selected batch from any seed boundary. Exclude current detail if given, otherwise current voucher if given, and apply [E-CTL-TRADE-493](/kb/rules/e-ctl-trade-5/#e-ctl-trade-493). Add active direct ledger sums by item, warehouse and batch from the same boundary if any ledger names a selected batch. Exclude the current ledger by name and when dated require an earlier timestamp or earlier creation at equality, using a strict upper bound one millisecond past posting without creation. For nonzero available units divide total value by units. Otherwise take absolute change per unit of the latest qualifying nonzero bundle entry without the seed cutoff, ordered by posting then active ledger creation or child creation descending, default zero. Lock this last query except on PostgreSQL. Add rate times signed requested batch units to total value.

**Conditions**

- Individual batch history is needed for a nonpositive movement.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L1007–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1007-L1028) `BatchNoValuation.get_batch_stock_before_date`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [deprecated_serial_batch.py L15–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L36) `has_legacy_batch_ledgers`; [deprecated_serial_batch.py L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L140-L144) `DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers`; [deprecated_serial_batch.py L152–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L152-L202) `DeprecatedBatchNoValuation.get_sle_for_batches`

---

<a id="e-ctl-trade-498"></a>

### E-CTL-TRADE-498 · Value pooled batch quantities

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

For pooled balances under [E-CTL-TRADE-499](/kb/rules/e-ctl-trade-5/#e-ctl-trade-499) use value divided by quantity only when both are positive. Otherwise subtract individually valued batches’ available units and values from the last warehouse balances. Use this residual ratio only if both residuals are positive, else the original warehouse ratio if both totals are positive, else zero. Accumulate each rate times signed units in the overall change and advance its pool value and quantity. Only when both bundle and entry name exist persist the signed value change and absolute incoming rate on that entry. The ordinary bundle aggregate has no entry name.

**Conditions**

- The signed request is nonpositive and includes pooled batches.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`; [deprecated_serial_batch.py L210–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [deprecated_serial_batch.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L250-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`; [deprecated_serial_batch.py L265–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L265-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`

---

<a id="e-ctl-trade-499"></a>

### E-CTL-TRADE-499 · Read pooled warehouse and batch history

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Use the prior ledger if supplied, otherwise lock the latest active item and warehouse row excluding the current name and bundle, ordered by posting and creation descending. For direct history exclude the current name and lock active selected batch sums if legacy rows exist. For both reads require earlier posting or earlier creation at equal posting, moving the exclusive posting bound one millisecond forward without creation. Separately lock sums from submitted active inward and outward bundle entries excluding current bundle and Pick List. For these ties first recover missing creation from an active current bundle ledger, then require an earlier active candidate ledger creation or use the same millisecond shift when unavailable. Both sums match item, warehouse and batches joined to Batch. Only Moving Average with pooling switch off restricts to unflagged batches and uses their individual summed values and units. Otherwise use last warehouse totals for batches with available history when that ledger exists.

**Conditions**

- A nonpositive batch request needs pooled history.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L449–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L510) `_get_incoming_rate`; [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`; [deprecated_serial_batch.py L318–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L318-L384) `DeprecatedBatchNoValuation.set_balance_value_from_sl_entries`; [deprecated_serial_batch.py L386–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L386-L432) `DeprecatedBatchNoValuation.get_last_sle_for_non_batch`; [deprecated_serial_batch.py L440–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L440-L531) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`; [deprecated_serial_batch.py L533–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L533-L536) `DeprecatedBatchNoValuation.get_valuation_method`; [deprecated_serial_batch.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L538-L546) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`; [deprecated_serial_batch.py L15–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L36) `has_legacy_batch_ledgers`

---

<a id="e-ctl-trade-500"></a>

### E-CTL-TRADE-500 · Form refresh defaults and visibility

`defaulting` · trigger `client` · applies to all transactions · confidence high

Each form refresh applies interface rules that can also fill data. When the document has a company field and exactly one company is known to the browser, that company is filled in if empty and the field is hidden; otherwise an empty company is filled with `last_selected_company` when one is remembered. A `naming_series` field of a type named by naming series is shown only while the document is new. When the user default `enable_serial_and_batch_no_for_item` is zero or not set, the item grid's bundle, direct-field switch, serial and batch fields are hidden, together with the package buttons and rejected tracking fields of the relevant document types. On a submitted document with at least one row carrying `serial_and_batch_bundle`, a view button opens the Serial and Batch Summary report filtered by voucher type, voucher number, company and the posting or transaction date.

**Conditions**

- Runs on refresh of a transaction form.

**Settings**

- The known company list decides whether the company field is filled and hidden.
- User default `enable_serial_and_batch_no_for_item` equal to zero, or absent, hides the tracking fields.

**Edge cases**

- If the serial number column is already hidden, the hiding step stops without changing any other field.
- A company already filled is never replaced.

**Porting notes**

- Company auto-fill is a data default that exists only in the browser.

**Evidence** [transaction.js L661–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L661-L679) `<module>`; [utils.js L22–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L22-L81) `<module>`; [utils.js L113–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L133) `<module>`; [utils.js L216–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L216-L240) `<module>`; [datatype.js L9–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datatype.js#L9-L16) `<module>`

---

<a id="e-ctl-trade-501"></a>

### E-CTL-TRADE-501 · Ineligible input tax added to valuation (India)

`calculation` · trigger `validate and every revaluation: the regional extension called at the end of BuyingController.update_valuation_rate` · applies to Purchase Receipt, Purchase Invoice · India-specific · confidence high

For an Indian region the empty valuation extension is replaced. Nothing happens when `is_opening` is Yes or the company is not an Indian registered company: a document without `company_gstin` needs a company in India whose `gst_category` is not Unregistered. A row is ineligible when its `is_ineligible_for_itc` mark is set, or all rows are when input credit is restricted by place of supply rules. The ineligible tax is the sum of the absolute CGST, SGST, IGST, cess and non-advalorem cess amounts on the row. For a stock item under perpetual inventory, or a fixed asset row, the valuation rate is increased by that tax divided by `stock_qty`, negated first on a return, and not rounded.

**Conditions**

- The document has at least one tax row with a `gst_tax_type`.
- The row has a nonzero ineligible tax amount.
- The row is a fixed asset, or a stock item in a company with perpetual inventory.

**Steps**

1. Map tax account heads by GST tax type; stop if none.
2. Decide place of supply restriction: an invoice reads the stored `ineligibility_reason`, a receipt derives it from the document.
3. For each ineligible row add up the absolute GST amounts.
4. Add the signed amount per stock unit to the valuation rate of stock and asset rows.

**Edge cases**

- Without perpetual inventory, stock rows are not flagged and their valuation is not increased; fixed asset rows still are.
- A qualifying row with zero `stock_qty`, such as one that only rejects material, would divide by zero.
- For a receipt, the place of supply restriction applies when the place of supply is not one of the two outside-India codes and its first two characters differ from those of the company GSTIN, unless GST validations are skipped, the document is out of GST scope or a mandatory GST field is missing.

**Porting notes**

- The override is chosen by the region, taken from a company flag or else the system country.

**Formula**

valuation_rate = valuation_rate + (sum of |GST amounts| × (-1 on a return, otherwise 1)) / stock_qty

**Evidence** [buying_controller.py L989–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L989-L989) `BuyingController.update_valuation_rate`; [__init__.py L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L145-L153) `allow_regional`; [__init__.py L127–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L127-L133) `get_region`; [hooks.py L389–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L389-L391) `<module>`; [ineligible_itc.py L497–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L497-L502) `update_valuation_rate`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [ineligible_itc.py L55–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L55-L64) `IneligibleITC.update_valuation_rate`; [ineligible_itc.py L87–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L87-L111) `IneligibleITC.update_item_ineligibility`; [ineligible_itc.py L312–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L312-L326) `IneligibleITC.update_ineligible_taxes`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [ineligible_itc.py L328–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L328-L330) `IneligibleITC.update_item_valuation_rate`; [ineligible_itc.py L348–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L348-L349) `IneligibleITC.is_eligibility_restricted_due_to_pos`; [ineligible_itc.py L353–354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L353-L354) `PurchaseReceipt.is_eligibility_restricted_due_to_pos`; [purchase_invoice.py L357–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L357-L379) `get_ineligibility_reason`

---

<a id="e-ctl-trade-502"></a>

### E-CTL-TRADE-502 · Valuation recomputed before save and submit (India)

`integration` · trigger `before_save and before_submit (India compliance application hooks)` · applies to Purchase Receipt, Purchase Invoice · India-specific · confidence high

With the India compliance application installed, both purchase receipts and purchase invoices run the whole valuation calculation again before saving and before submitting, after validation has already run it. The calculation starts again from the row amounts, so the ineligible tax of [E-CTL-TRADE-501](/kb/rules/e-ctl-trade-5/#e-ctl-trade-501) is added once to the fresh rate and not stacked.

**Conditions**

- The document type is Purchase Receipt or Purchase Invoice.

**Porting notes**

- The second pass runs with default arguments, so old-flow supplied material costs are repriced again. Bundle synchronization done after valuation during validation is not repeated.

**Evidence** [hooks.py L220–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L227) `<module>`; [hooks.py L250–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L257) `<module>`; [transaction.py L1905–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1905-L1907) `update_valuation_rate`; [buying_controller.py L902–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L902) `BuyingController.update_valuation_rate`; [buying_controller.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L96-L100) `BuyingController.validate`

---

<a id="e-ctl-trade-503"></a>

### E-CTL-TRADE-503 · Recalculate valuation rate during a repost

`integration` · trigger `background repost: Repost Item Valuation with recalculate_valuation_rate set` · applies to Purchase Receipt, Purchase Invoice · confidence high

A repost may ask to recalculate valuation rates only when it is based on a transaction that is a Purchase Receipt or a Purchase Invoice with `update_stock`. It loads the voucher, refreshes internal transfer incoming rates when `is_internal_supplier` is set, recalculates item valuation with default arguments, and writes only `valuation_rate` of each item row to the database. Document validation is not run.

**Conditions**

- `based_on` is Transaction and the voucher qualifies.
- The repost has `recalculate_valuation_rate` set.

**Refused when**

- Saving a repost that asks for recalculation on any other basis or voucher is refused, saying which documents allow it.

**Edge cases**

- Other values the calculation changes, such as `item_tax_amount` or supplied material cost, are not saved by this path.
- This path tests only the internal supplier flag, not that the supplier represents the same company.

**Evidence** [repost_item_valuation.py L160–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L160-L166) `RepostItemValuation.validate_recalculate_valuation_rate`; [repost_item_valuation.py L168–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L168-L178) `RepostItemValuation.can_recalculate_valuation_rate`; [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L675) `repost`; [buying_controller.py L1255–1259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1255-L1259) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [buying_controller.py L941–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L941-L944) `BuyingController.update_valuation_rate`

---

<a id="e-ctl-trade-504"></a>

### E-CTL-TRADE-504 · Revaluation of submitted purchase rows

`integration` · trigger `Landed Cost Voucher processing, billed-rate adjustment of a Purchase Receipt, and stock ledger reposting of subcontracted purchases` · applies to Purchase Receipt, Purchase Invoice · confidence high

Submitted purchase documents are revalued without validation, keeping old-flow raw material rates (`reset_outgoing_rate` false). A Landed Cost Voucher sets each row's landed amount, revalues and writes the item rows. A billing rate adjustment revalues a receipt, writes its items, asks a receipt to recalculate rates in its stock ledger rows and forces a repost of later stock and general ledger entries. When the stock ledger repost meets a subcontracted purchase, it revalues the document and writes both item and supplied rows.

**Conditions**

- The landed cost route skips this calculation for Subcontracting Receipts.
- The billing route runs when the billing update asks to adjust the incoming rate.

**Evidence** [landed_cost_voucher.py L514–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L514-L525) `LandedCostVoucher.update_landed_cost`; [purchase_receipt.py L1428–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1428-L1430) `update_billing_percentage`; [purchase_receipt.py L1815–1824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1824) `adjust_incoming_rate_for_pr`; [stock_ledger.py L2388–2393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2388-L2393) `update_entries_after.update_rate_on_purchase_receipt`; [buying_controller.py L902–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L902) `BuyingController.update_valuation_rate`

---

<a id="e-ctl-trade-505"></a>

### E-CTL-TRADE-505 · Which package an internal transfer row keeps

`defaulting` · trigger `called-by:BuyingController.keeps_transit_package` · applies to buying transactions · confidence high

A row keeps the serial and batch package of the in-transit warehouse when the document is an internal transfer and the row has no rejected stock. Rejected stock exists only for an internal receipt whose `rejected_qty` does not round to zero in stock units. A kept package is copied as an outward movement from `from_warehouse`; otherwise a row with `stock_qty` gets an inward package at the accepted warehouse, excluding the rejected serial numbers, and a row without it gets none.

**Conditions**

- The accepted package of a buying row is being prepared.

**Evidence** [buying_controller.py L1417–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1417-L1419) `BuyingController.keeps_transit_package`; [buying_controller.py L1421–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1421-L1423) `BuyingController.has_rejected_stock`; [buying_controller.py L267–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L267-L288) `BuyingController.make_accepted_package`

---

<a id="e-ctl-trade-506"></a>

### E-CTL-TRADE-506 · Row quantity in stock units

`calculation` · trigger `called-by:get_stock_qty` · applies to buying transactions · confidence high

Convert a row quantity to stock units by multiplying it by the row `conversion_factor` and rounding the product once at the row `stock_qty` precision, matching what the stock ledger posts. Missing values convert to zero, and no default factor of one is applied.

**Edge cases**

- A missing or zero conversion factor yields zero stock units.

**Formula**

Stock units equal round(qty × `conversion_factor`, `stock_qty` precision).

**Evidence** [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-trade-507"></a>

### E-CTL-TRADE-507 · Transit value of an internal transfer quantity

`calculation` · trigger `called-by:get_transit_amount` · applies to buying transactions · confidence high

Value an internal transfer quantity at the transit rate: take the quantity rounded into stock units, multiply by `sales_incoming_rate` and divide by the row conversion factor. Valuation uses this instead of the base net amount when the row carries a transit rate.

**Conditions**

- The item row has `sales_incoming_rate`.

**Edge cases**

- The divisor is not defaulted, so a zero conversion factor fails.

**Formula**

Amount equals `get_stock_qty` of the quantity × `sales_incoming_rate` / `conversion_factor`. The result is not rounded.

**Evidence** [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L952–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L952-L954) `BuyingController.update_valuation_rate`

---

<a id="e-ctl-trade-508"></a>

### E-CTL-TRADE-508 · Regional valuation hook

`integration` · trigger `called-by:BuyingController.update_valuation_rate` · applies to buying transactions · confidence high

After row valuation rates are computed, the buying controller calls a regional hook that does nothing by default. The India compliance app registers its ineligible input tax credit valuation update in place of this hook; see [E-CTL-TRADE-501](/kb/rules/e-ctl-trade-5/#e-ctl-trade-501).

**Evidence** [buying_controller.py L2198–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2198-L2200) `update_regional_item_valuation_rate`; [buying_controller.py L989–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L989-L989) `BuyingController.update_valuation_rate`; [hooks.py L389–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L389-L391) `<module>`

---

<a id="e-ctl-trade-509"></a>

### E-CTL-TRADE-509 · Quantity of assets already linked to a row

`calculation` · trigger `called-by:get_linked_asset_qty` · applies to buying transactions · confidence high

For the given purchase detail links, sum `asset_quantity` of assets per link, counting drafts and submitted assets but not cancelled ones. One named asset can be excluded so that it does not count against itself. A detail with no asset is absent from the result. The purchase return check and asset linking both use this total.

**Conditions**

- The caller supplies the link field and the detail names.

**Formula**

Linked quantity equals the sum of `asset_quantity` grouped by the link field where `docstatus` is below 2.

**Evidence** [buying_controller.py L2203–2213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2213) `get_linked_asset_qty`; [buying_controller.py L719–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L719-L721) `BuyingController.validate_assets_left_after_return`; [asset.py L338–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L338-L342) `Asset.get_linked_item`; [asset.py L1654–1664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1654-L1664) `get_values_from_purchase_doc`

---

<a id="e-ctl-trade-510"></a>

### E-CTL-TRADE-510 · Purchase expense account defaults

`defaulting` · trigger `called-by:get_purchase_expense_account` · applies to buying transactions · confidence high

Find the purchase expense account and its contra account for an item and company. Start from the item company defaults. If they give no expense account, take the item group company defaults; if that still gives none, take the brand company defaults. Each fallback replaces both accounts, decided only by the expense account. The result is cached for the request, and the caller then fills each empty account from the company and refuses if one is still missing.

**Conditions**

- A purchase expense account is needed for an item of the company.

**Refused when**

- Request the missing account in the Company or the item defaults when no level supplies it.

**Edge cases**

- A contra account set on the item is dropped when the item has no expense account. Only the direct item group is read, not its parents.

**Evidence** [buying_controller.py L2216–2241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2216-L2241) `get_purchase_expense_account`; [buying_controller.py L810–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L824) `BuyingController.get_validated_purchase_expense_details`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`

---

<a id="e-ctl-trade-511"></a>

### E-CTL-TRADE-511 · Valuation charges shared by item-wise tax

`calculation` · trigger `called-by:is_valued_by_item_wise_tax` · applies to buying transactions · confidence high

A charge on item quantity always takes each item share from the tax calculation. A charge on a previous row amount or total does so only when `allocate_by_item_wise_tax` is set and the base tax amount after discount is not zero. Other charges are spread by the controller instead; a zero total spreads nothing, so no item gets a share without a credit.

**Conditions**

- A tax or charge row is being distributed into item valuation.

**Settings**

- Tax row `allocate_by_item_wise_tax` enables item-wise shares for previous-row charges.

**Evidence** [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L1056–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1056-L1057) `BuyingController.get_tax_details`; [buying_controller.py L1098–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1098-L1101) `BuyingController.distribute_actual_tax_amount`

---

<a id="e-ctl-trade-512"></a>

### E-CTL-TRADE-512 · Stock quantity a return row counts at

`calculation` · trigger `called-by:add_returned_row and validate_quantity, while return quantities are validated` · applies to all returns · confidence high

When the system counts how much stock a return row takes back, it normally uses the absolute value of the row quantity (`qty`) times the row `conversion_factor`, with a missing or zero factor treated as one and no rounding. The exception is a `Delivery Note` row without a `dn_detail` link to a delivered row: it counts at the stock quantity the row itself stores, computed by the rule [E-CTL-TRADE-513](/kb/rules/e-ctl-trade-5/#e-ctl-trade-513), because no delivered row caps what it posts.

**Edge cases**

- A negative return quantity and a positive one count the same.
- The running totals of the current return and the per-row comparison both use this figure.

**Formula**

Counted stock quantity = abs(`qty` × (`conversion_factor` or 1)).

**Evidence** [sales_and_purchase_return.py L523–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L523-L528) `get_counted_stock_qty`; [sales_and_purchase_return.py L509–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L509-L514) `add_returned_row`; [sales_and_purchase_return.py L437–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L437-L439) `validate_quantity`

---

<a id="e-ctl-trade-513"></a>

### E-CTL-TRADE-513 · Stored stock quantity of a sales return row

`calculation` · trigger `called-by:get_counted_stock_qty for unlinked Delivery Note rows, and the bundled-component check of a return` · applies to sales returns · confidence high

The stored stock quantity of a sales return row is the absolute value of `qty` times `conversion_factor` (one when empty). It is rounded to the precision of the row field `stock_qty` only when the Stock Settings option `allow_to_edit_stock_uom_qty_for_sales` is enabled. When the option is disabled the unrounded product is used.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_sales`: when enabled, the product is rounded to the `stock_qty` precision.

**Formula**

Stored stock quantity = abs(`qty` × (`conversion_factor` or 1)), rounded at `stock_qty` precision if the option is on.

**Evidence** [sales_and_purchase_return.py L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L531-L536) `get_stored_stock_qty`; [sales_and_purchase_return.py L526–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L526-L527) `get_counted_stock_qty`; [sales_and_purchase_return.py L363–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L363-L363) `validate_returned_bundle_components`

---

<a id="e-ctl-trade-514"></a>

### E-CTL-TRADE-514 · Keys and quantity totals of the original document rows

`calculation` · trigger `called-by:validate_returned_items, for every row of the original and, on sales returns, every packed row` · applies to all returns · confidence high

To know what may be returned, the system folds the rows of the original document into a map. A row with a row name is keyed by the pair of `item_code` and `name`; a row without a name is keyed by `item_code` alone. Rows sharing a key add up their `qty` and their `stock_qty` (zero if absent). On a `Delivery Note` return each original row is entered twice, once under its pair and once with the name blanked, so an item-wide total also exists. For `Delivery Note` and `Sales Invoice` returns the original packed rows are added under the item code, with their `qty` used as stock quantity.

**Conditions**

- Original item rows are read by parent equal to the original named in `return_against`.
- Packed rows are read only when the return is a `Delivery Note` or `Sales Invoice`.

**Steps**

1. For each original item row set `stock_qty` to `qty` times `conversion_factor`, or times one when the factor is empty.
2. Add the row into the map under its key.
3. On a Delivery Note return add it again with the name removed.
4. On delivery and sales invoice returns add each packed row, setting `stock_qty` equal to `qty`.

**Edge cases**

- The first row entered under a key fixes the stored `conversion_factor` of that key; later rows do not change it, and a packed row without that column gets one.
- Quantities are summed with their original signs.
- A packed row and an original item row of the same item on a delivery share the item-wide entry.

**Evidence** [sales_and_purchase_return.py L539–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L539-L563) `get_ref_item_dict`; [sales_and_purchase_return.py L230–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L230-L247) `validate_returned_items`

---

<a id="e-ctl-trade-515"></a>

### E-CTL-TRADE-515 · Price, rejected, received and tracking data collected from original rows

`calculation` · trigger `called-by:validate_returned_items, together with E-CTL-TRADE-514` · applies to all returns · confidence high

While folding original rows the system also keeps, per key, the highest price per stock unit: the row `rate` divided by `conversion_factor` (one when empty), starting from zero. When the row parent is a `Purchase Invoice`, `Purchase Receipt` or `Subcontracting Receipt` it adds up `received_qty` and `rejected_qty` as stored, without converting them to stock units. Serial numbers of each row are parsed and appended to one list, and each non-empty `batch_no` is appended to a batch list.

**Conditions**

- Received and rejected totals are added only for the three purchase-side parent types.
- On a `Purchase Invoice` return the serial and batch columns are not read from the original, so both lists stay empty.

**Edge cases**

- A negative original rate never raises the maximum above zero.
- Duplicate serial numbers and batch numbers are kept in the lists.
- Packed rows carry no rate or parent type, so they contribute no price, received or rejected figures.

**Formula**

Price per stock unit of a key = max(0, max over rows of `rate` / (`conversion_factor` or 1)).

**Evidence** [sales_and_purchase_return.py L550–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L550-L577) `get_ref_item_dict`; [sales_and_purchase_return.py L223–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L223-L228) `validate_returned_items`

---

<a id="e-ctl-trade-516"></a>

### E-CTL-TRADE-516 · When sales documents ask for the original cost of a return

`integration` · trigger `called-by:SellingController.set_incoming_rate` · applies to Delivery Note, Sales Invoice, POS Invoice · confidence high

The selling controller takes the incoming rate (`incoming_rate`) of a return row from the original-cost lookup `get_rate_for_return`, passing the whole row and no row name, in two situations. First, on a return with `return_against` whose item uses the `Moving Average` valuation method, when the rate computed just before is still empty or zero. Second, for rows outside the preceding valuation branch, whenever the document has `return_against`; here the lookup result replaces the row rate. Because no row name is passed, the row-based fallbacks of [E-CTL-TRADE-140](/kb/rules/e-ctl-trade-2/#e-ctl-trade-140) find nothing, so a lookup with no usable ledger value can return no rate at all.

**Conditions**

- The first situation also requires the row to be in the branch for documents without `return_against` or for `Moving Average` returns of items with neither serial nor batch numbers.
- The second situation is the alternative branch: it needs `return_against` to be set.

**Edge cases**

- A standalone return of an expired batch with the zero-rate option gets zero and skips this lookup.

**Evidence** [selling_controller.py L742–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L742-L762) `SellingController.set_incoming_rate`; [selling_controller.py L802–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L802-L810) `SellingController.set_incoming_rate`; [selling_controller.py L845–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L845-L850) `SellingController.set_incoming_rate`; [sales_and_purchase_return.py L1265–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1265-L1266) `get_rate_for_return`

---

<a id="e-ctl-trade-517"></a>

### E-CTL-TRADE-517 · When purchase, subcontracting and reposting code ask for the original cost

`integration` · trigger `called-by:BuyingController.update_stock_ledger, SubcontractingController.update_stock_ledger, SubcontractingReceipt.calculate_items_qty_and_amount, stock ledger repost, validate_return_warehouse_stock` · applies to Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Delivery Note, Sales Invoice · confidence high

Other code calls `get_rate_for_return` as follows. A purchase return uses it as the `outgoing_rate` of the accepted-stock entry, and passes zero instead when serial-number-wise valuation is disabled for the item; an internal-transfer return also uses it as the `incoming_rate` of the source-warehouse entry. A subcontracting return uses it as the `outgoing_rate` of the finished item unless serial-number-wise valuation is disabled, and as the `rate` of secondary-item rows of a return with `return_against`. The purchase-return warehouse check rounds the result with `round_rate`. During stock ledger reposting of a return, the lookup is given the ledger row and row name instead of the document row.

**Conditions**

- In reposting, a `Moving Average` item whose batch or serial valuation is skipped, or whose entry has no serial, batch or bundle, first uses the moving average return rate; only a zero result on a delivery or sales invoice then calls the lookup.
- In reposting, when serial and batch valuation is skipped and the entry quantity is negative (and the previous branch did not apply) the rate is zero without a lookup.

**Edge cases**

- For a delivery or sales invoice with a bundle, a positive reposted rate is written back to the row `incoming_rate`.

**Evidence** [buying_controller.py L1737–1743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1737-L1743) `BuyingController.update_stock_ledger`; [buying_controller.py L1787–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1787-L1790) `BuyingController.update_stock_ledger`; [subcontracting_controller.py L1794–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1794-L1800) `SubcontractingController.update_stock_ledger`; [subcontracting_receipt.py L1248–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1248-L1257) `SubcontractingReceipt.calculate_items_qty_and_amount`; [sales_and_purchase_return.py L62–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L62-L64) `validate_return_warehouse_stock`; [stock_ledger.py L2153–2202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2153-L2202) `update_entries_after.get_incoming_outgoing_rate_from_transaction`

---

<a id="e-ctl-trade-518"></a>

### E-CTL-TRADE-518 · Subcontracting return warehouse override for the ledger search

`defaulting` · trigger `called-by:get_filters` · applies to Subcontracting Receipt · confidence high

For a subcontracting return with a link to the original row, the return row is the supplied row or is read from storage. When the warehouse being searched equals the main warehouse of that row, the warehouse filter is set to a warehouse of the original row even if the earlier list did not contain the current one. It is the original rejected warehouse when the return row has `return_qty_from_rejected_warehouse` set, has a warehouse, and that warehouse equals the original rejected warehouse; otherwise it is the original accepted warehouse. A search for the separate rejected-quantity movement, in another warehouse, keeps the earlier filter.

**Conditions**

- The voucher type is `Subcontracting Receipt` and the original row link is populated.

**Edge cases**

- The same test is used elsewhere in the subcontracting controller to pick out the rows of a return that send back rejected quantity.

**Evidence** [sales_and_purchase_return.py L1417–1428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1417-L1428) `get_filters`; [sales_and_purchase_return.py L1433–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1433-L1441) `get_subcontracting_return_warehouse`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [subcontracting_controller.py L530–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L530-L536) `SubcontractingController.get_rejected_return_rows`

---

<a id="e-ctl-trade-519"></a>

### E-CTL-TRADE-519 · Batch expiry test for returns

`validation` · trigger `called-by:SellingController.set_incoming_rate; called-by:get_rate_for_return` · applies to Batch, Delivery Note, Sales Invoice, POS Invoice · confidence high

The expiry test reads the `expiry_date` of the named batch and compares it with a posting date. A batch counts as expired only when the posting date is strictly later than the expiry date. On the expiry date itself, or earlier, it is not expired. When no expiry date is found the test gives no result, which callers treat as not expired. The test refuses nothing and writes nothing.

**Conditions**

- A caller supplies a batch number and a posting date.

**Edge cases**

- A missing posting date is converted by the framework date helper to the current date before comparing.
- An empty batch number finds no expiry date, so the row is not expired.

**Porting notes**

- The lookup of a record with no name on an ordinary document type returns nothing in the framework database layer.

**Formula**

expired = posting_date &gt; expiry_date

**Evidence** [sales_and_purchase_return.py L1972–1983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1972-L1983) `is_batch_expired`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [database.py L687–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L729) `Database.get_values`

---

<a id="e-ctl-trade-520"></a>

### E-CTL-TRADE-520 · Reserved warehouses of order rows

`calculation` · trigger `called-by:SellingController.validate_against_stock_reservation_entries` · applies to Stock Reservation Entry, Delivery Note, Sales Invoice · confidence high

For a list of Sales Order row identifiers the system returns, for each row, the warehouses that still hold reserved stock for it. It reads submitted Stock Reservation Entries of Sales Orders whose `delivered_qty` is below `reserved_qty`. It groups them by order row and warehouse and orders them by the earliest creation time, so the first warehouse in each list is the one reserved first. An empty input gives an empty result without a query. Rows with no open reservation are absent from the result.

**Conditions**

- The caller supplies the order row identifiers.

**Edge cases**

- Transferred and consumed quantities and the reservation status are not part of the filter.
- The lookup does not filter by item.

**Evidence** [selling_controller.py L1687–1709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1687-L1709) `get_reserved_warehouses_by_order_row`

---
