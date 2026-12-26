---
title: "E-CTL-TRADE: rules 481 to 499"
description: "Rule catalogue for Buying, selling, returns and status tracking controllers, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Buying, selling, returns and status tracking controllers](/kb/trade/e-ctl-trade/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-trade-481"></a>

### E-CTL-TRADE-481 · Select an item price and packing increment

`integration` · trigger `client` · applies to all transactions · confidence high

Try the item then its variant template only on a null result. Use the filters and descending order of [E-CTL-TRADE-478](/kb/rules/e-ctl-trade-4/#e-ctl-trade-478) allowing a blank batch as well as the requested one. Read all matches. With matches and truthy requested units take the first without a packing increment or with a nonzero numeric quantity exactly divisible by that increment. If this yields no party price for a named party in a different unit, prefer a fitting party price in stock units. Test the converted quantity rounded to child stock quantity precision, falling back to Item Price packing precision. Only when the original query found no rows, optionally retry ignoring party if requested, then try a different stock unit if still missing, taking one without a packing test. For a different price unit multiply by the numeric factor unless the list is unit independent.

**Conditions**

- A nonlocked row requests a price.

**Evidence** [transaction.js L2399–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2399-L2425) `<module>`; [transaction.js L2592–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2597) `<module>`; [get_item_details.py L1347–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1347-L1352) `get_item_or_template_rate`; [get_item_details.py L1479–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1479-L1496) `get_item_price`; [get_item_details.py L1535–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1535-L1572) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L1611–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1611-L1658) `get_price_list_rate_for`; [get_item_details.py L1661–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1661-L1669) `get_party_price_in_stock_uom`; [get_item_details.py L1672–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1672-L1684) `get_stock_qty_precision`; [get_item_details.py L1687–1688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1687-L1688) `is_party_price`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `get_prices_fitting_packing_unit`

---

<a id="e-ctl-trade-482"></a>

### E-CTL-TRADE-482 · Convert list prices into transaction currency

`integration` · trigger `client` · applies to all transactions · confidence high

Resolve a false factor through [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413) and compute stock units without rounding. Outside source locks, a selected list with missing exchange and an available price skips the entire row. With missing exchange and no price only pricing rules remain. Otherwise for currency-bearing transactions default a missing domestic rate to one and recheck foreign parity unless ignored, retaining one if lookup fails. Validate and round transaction conversion at field precision. Once priced validate the list currency and rate and round the latter when supported. Convert the price without further rounding. For zero converted buying prices outside internal suppliers and with purchase history enabled, request last purchase details before applying pricing rules.

**Conditions**

- List application receives an item without a locked rate.

**Settings**

- Buying Settings `disable_last_purchase_rate` prevents the buying history fallback.

**Refused when**

- Reject missing document conversion and require the exchange rate.
- Require a selected list currency when converting a list price.
- Reject missing list conversion and request a currency exchange record.

**Formula**

Transaction list rate equals list amount × rounded list conversion / rounded document conversion.

**Evidence** [transaction.js L2592–2618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2618) `<module>`; [get_item_details.py L2063–2086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2063-L2086) `apply_price_list_on_item`; [get_item_details.py L1292–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1292-L1344) `get_price_list_rate`; [get_item_details.py L1721–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1721-L1744) `validate_conversion_rate`; [get_item_details.py L1747–1764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1747-L1764) `validate_price_list_conversion_rate`; [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

---

<a id="e-ctl-trade-483"></a>

### E-CTL-TRADE-483 · Maintain stock unit item prices

`integration` · trigger `client` · applies to all transactions · confidence high

Price lookup can request a write for an absent price or when updating is enabled. Require a list, truthy context rate, external parties, matching list and document currencies, auto-insertion and Item Price write permission. Match by item, list, currency and stock unit, allowing blank or matching customer, supplier and batch. Sort descending by these three fields, then dated starts before null, newest validity start then newest creation. Prefer the first valid inclusive interval at posting date, transaction date, posting timestamp or today, otherwise the first candidate. An existing candidate requires updates enabled and a changed nonzero stock unit rate. Update a valid candidate or insert a new price starting that day if invalid or absent. Alert after writing.

**Conditions**

- The pricing context supplies a rate and meets all currency, party, setting and write-access guards.

**Settings**

- Stock Settings `auto_insert_price_list_rate_if_missing` gates writes, `update_existing_price_list_rate` permits changes and `update_price_list_based_on` chooses the rate.

**Formula**

Use transaction rate unless configured for list rate, which falls back to transaction rate only without a candidate. Divide by factor when truthy.

**Evidence** [transaction.js L2592–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2597) `<module>`; [get_item_details.py L1312–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1312-L1321) `get_price_list_rate`; [get_item_details.py L1355–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1355-L1376) `get_item_prices_to_auto_update`; [get_item_details.py L1379–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1379-L1472) `insert_item_price`; [get_item_details.py L1475–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1475-L1476) `_get_stock_uom_rate`

---

<a id="e-ctl-trade-484"></a>

### E-CTL-TRADE-484 · Reset recognized rule effects

`state` · trigger `client` · applies to all transactions · confidence high

Validate each supplied parent context and process only rows with pricing rules for bulk removal. Skip missing rule records. For price rules based on rate or either discount reset both discounts and use supplied list rate or zero. For percentage or fixed margins zero the margin and clear its type. For product rules with enforced free units mark the same or specified free code for removal. Mixed or cross-item rules set the normalized target field and comma-separated affected values. Finally clear pricing rules and flag removal even when no referenced rule survived.

**Conditions**

- An individual or bulk pricing reset reaches the server.

**Evidence** [transaction.js L2277–2291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2277-L2291) `<module>`; [transaction.js L2297–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2297-L2328) `<module>`; [pricing_rule.py L854–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L854-L858) `remove_pricing_rule_for_item`; [pricing_rule.py L861–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L861-L900) `reset_pricing_rule_details`; [pricing_rule.py L904–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L904-L918) `remove_pricing_rules`

---

<a id="e-ctl-trade-485"></a>

### E-CTL-TRADE-485 · Match whole-document budgets

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

Use transaction date even for material requests and derive the fiscal year from it. Fetch submitted company budgets whose inclusive dates contain it. Build keys by normalized dimension field, value and account, expanding tree groups to all nodes within their inclusive tree bounds. Later rows replace duplicate budget keys without explicit query ordering. Group purchase order or material request items by each populated accounting dimension, project and cost center and expense account. Check just intersecting keys. Sum each matched budget’s distribution amounts starting on or before transaction date for its accumulated monthly limit, defaulting to zero.

**Conditions**

- The legacy controller is off and [E-CTL-TRADE-081](/kb/rules/e-ctl-trade-1/#e-ctl-trade-081) requests validation.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget_controller.py L19–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L41) `BudgetValidation.__init__`; [budget_controller.py L48–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L48-L91) `BudgetValidation.build_validation_map`; [budget_controller.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L116-L120) `BudgetValidation.get_child_nodes`; [budget_controller.py L126–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L126-L143) `BudgetValidation.build_budget_keys`; [budget_controller.py L149–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L149-L166) `BudgetValidation.build_item_keys`; [budget_controller.py L168–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L168-L177) `BudgetValidation.get_dimensions`; [budget_controller.py L179–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L179-L223) `BudgetValidation.get_budget_records`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

---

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
