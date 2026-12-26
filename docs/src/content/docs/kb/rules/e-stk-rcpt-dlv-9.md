---
title: "E-STK-RCPT-DLV: rules 953 to 999"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 9 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 9 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-953"></a>

### E-STK-RCPT-DLV-953 · Capital work account fallback

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Only for the first fixed asset line with `enable_cwip_accounting` set on its category, require the company asset receipt liability and resolve `capital_work_in_progress_account`. Use the account on the Asset Category Account row for this category and company first. Fall back to the cached Company field. Stop checking further lines after success.

**Conditions**

- Only for the first fixed asset line with `enable_cwip_accounting` set on its category, require the company asset receipt liability and resolve `capital_work_in_progress_account`.
- Use the account on the Asset Category Account row for this category and company first.
- Stop checking further lines after success.

**Settings**

- Asset Category `enable_cwip_accounting` activates the capital work account check. The schema defaults `enable_cwip_accounting` to disabled.

**Refused when**

- When no capital work account resolves and the category is absent, require it on the company.
- When a category exists but neither source supplies the account, request configuration on the category or company.

**Evidence** [purchase_receipt.py L319–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L319-L330) `PurchaseReceipt.validate_cwip_accounts`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`; [asset.py L1486–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1486-L1509) `get_asset_account`; [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `get_asset_category_account`; [asset_category.json L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L64-L69) `<module>`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entries_for_asset_item`, `TestPurchaseReceipt.test_purchase_receipt_gl_entries_with_mixed_asset_and_stock_items`

---

<a id="e-stk-rcpt-dlv-954"></a>

### E-STK-RCPT-DLV-954 · Company account requirements

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

When a receipt requests a company account default, read the cached field for its company. The capital work precheck requires the asset receipt liability. Enabling provisions requires the default provisional account before filling empty rows. Accepted item accounting requires the relevant stock or asset receipt liability. Only a call with `ignore_validation` permits a missing value, as for the expense fallback when allocating a loss.

**Conditions**

- When a receipt requests a company account default, read the cached field for its company.
- The capital work precheck requires the asset receipt liability.
- Enabling provisions requires the default provisional account before filling empty rows.
- Accepted item accounting requires the relevant stock or asset receipt liability.
- Only a call with `ignore_validation` permits a missing value, as for the expense fallback when allocating a loss.

**Refused when**

- A missing required default stops the operation with its field label and company.

**Edge cases**

- Enabling provisions requires the default provisional account before filling empty rows.
- Only a call with `ignore_validation` permits a missing value, as for the expense fallback when allocating a loss.

**Evidence** [purchase_receipt.py L319–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L319-L330) `PurchaseReceipt.validate_cwip_accounts`; [purchase_receipt.py L332–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L332-L343) `PurchaseReceipt.validate_provisional_expense_account`; [purchase_receipt.py L787–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L787-L791) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L864–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L864-L885) `PurchaseReceipt.get_divisional_loss_account`; [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entries_for_asset_item`, `TestPurchaseReceipt.test_purchase_receipt_gl_entries_with_mixed_asset_and_stock_items`

---

<a id="e-stk-rcpt-dlv-955"></a>

### E-STK-RCPT-DLV-955 · Approval values

`calculation` · trigger `on_submit` · applies to Delivery Note, Purchase Receipt · confidence high

Skip authorization when there are no Authorization Rule records. Both documents pass their company base grand total. Only the delivery supplies its rows. Sum the base list rate or fallback base rate times quantity for rows with either rate. Sum base rate times quantity on those rows and subtract any base discount amount. Use zero average discount without a list total. A customer discount uses this average and filters by customer when a document is supplied, skipping a delivery without a customer. Receipt discount checks start at zero without a customer filter and cannot iterate items.

**Conditions**

- Skip authorization when there are no Authorization Rule records.
- Only the delivery supplies its rows.
- Sum the base list rate or fallback base rate times quantity for rows with either rate.
- Use zero average discount without a list total.
- A customer discount uses this average and filters by customer when a document is supplied, skipping a delivery without a customer.
- Receipt discount checks start at zero without a customer filter and cannot iterate items.

**Steps**

1. Skip authorization when there are no Authorization Rule records.
2. Both documents pass their company base grand total.
3. Only the delivery supplies its rows.
4. Sum the base list rate or fallback base rate times quantity for rows with either rate.
5. Sum base rate times quantity on those rows and subtract any base discount amount.
6. Use zero average discount without a list total.
7. A customer discount uses this average and filters by customer when a document is supplied, skipping a delivery without a customer.
8. Receipt discount checks start at zero without a customer filter and cannot iterate items.

**Edge cases**

- Skip authorization when there are no Authorization Rule records.
- Sum the base list rate or fallback base rate times quantity for rows with either rate.
- Use zero average discount without a list total.
- Receipt discount checks start at zero without a customer filter and cannot iterate items.

**Formula**

Average discount equals 100 minus 100 times the discounted base sum divided by the list sum.

**Evidence** [delivery_note.py L506–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L506-L508) `DeliveryNote.on_submit`; [purchase_receipt.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L401-L403) `PurchaseReceipt.on_submit`; [authorization_control.py L163–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L163-L186) `AuthorizationControl.validate_approving_authority`; [authorization_control.py L122–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L122-L161) `AuthorizationControl.bifurcate_based_on_type`

---

<a id="e-stk-rcpt-dlv-956"></a>

### E-STK-RCPT-DLV-956 · Approval by product

`calculation` · trigger `on_submit` · applies to Delivery Note · confidence high

For delivery approval based on item or item group, start with each line's numeric `discount_percentage`. For a nonzero `price_list_rate` choose the larger of that discount and the implicit discount rounded at the discount field precision. Apply the threshold to the item code or group respectively. Without a list rate keep the entered discount.

**Conditions**

- For delivery approval based on item or item group, start with each line's numeric `discount_percentage`.
- For a nonzero `price_list_rate` choose the larger of that discount and the implicit discount rounded at the discount field precision.
- Without a list rate keep the entered discount.

**Steps**

1. For delivery approval based on item or item group, start with each line's numeric `discount_percentage`.
2. For a nonzero `price_list_rate` choose the larger of that discount and the implicit discount rounded at the discount field precision.
3. Apply the threshold to the item code or group respectively.
4. Without a list rate keep the entered discount.

**Formula**

Implicit discount is 100 times the difference between one and rate divided by `price_list_rate`.

**Evidence** [delivery_note.py L506–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L506-L508) `DeliveryNote.on_submit`; [authorization_control.py L146–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L146-L159) `AuthorizationControl.bifurcate_based_on_type`

---

<a id="e-stk-rcpt-dlv-957"></a>

### E-STK-RCPT-DLV-957 · Approval precedence

`permission` · trigger `on_submit` · applies to Delivery Note, Purchase Receipt · confidence high

Check grand total, average discount, customer discount, item discount and group discount. First apply distinct bases for this transaction type and session user, then bases matching any current role, then global rules with empty role and user. User and role queries include matching or blank company and exclude cancelled rules. Remove a matched basis before the next tier except for item and group discount, which remain eligible at every tier. The role query does not deduplicate bases.

**Conditions**

- First apply distinct bases for this transaction type and session user, then bases matching any current role, then global rules with empty role and user.
- User and role queries include matching or blank company and exclude cancelled rules.
- Remove a matched basis before the next tier except for item and group discount, which remain eligible at every tier.

**Edge cases**

- First apply distinct bases for this transaction type and session user, then bases matching any current role, then global rules with empty role and user.
- User and role queries include matching or blank company and exclude cancelled rules.

**Evidence** [delivery_note.py L506–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L506-L508) `DeliveryNote.on_submit`; [purchase_receipt.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L401-L403) `PurchaseReceipt.on_submit`; [authorization_control.py L180–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L180-L242) `AuthorizationControl.validate_approving_authority`; [authorization_control.py L122–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L122-L134) `AuthorizationControl.bifurcate_based_on_type`

---

<a id="e-stk-rcpt-dlv-958"></a>

### E-STK-RCPT-DLV-958 · Approval thresholds

`permission` · trigger `on_submit` · applies to Delivery Note, Purchase Receipt · confidence high

For the transaction type, basis and tier, find noncancelled rules whose threshold is at most the measured value. Prefer company-specific matches over blank company. For item and group discounts first seek the specific master, falling back to blank master only when no threshold qualifies. With no eligible thresholds continue. Otherwise take their maximum and independently prefer company-specific then blank company approvers whose threshold equals this maximum or exceeds the measured value. A match on either the current user or any current role suffices.

**Conditions**

- For the transaction type, basis and tier, find noncancelled rules whose threshold is at most the measured value.
- For item and group discounts first seek the specific master, falling back to blank master only when no threshold qualifies.
- With no eligible thresholds continue.
- Otherwise take their maximum and independently prefer company-specific then blank company approvers whose threshold equals this maximum or exceeds the measured value.

**Refused when**

- If neither the user nor a role is an approver, identify the exceeded basis and the roles or users who may approve.

**Edge cases**

- Prefer company-specific matches over blank company.
- For item and group discounts first seek the specific master, falling back to blank master only when no threshold qualifies.
- With no eligible thresholds continue.
- Otherwise take their maximum and independently prefer company-specific then blank company approvers whose threshold equals this maximum or exceeds the measured value.

**Evidence** [delivery_note.py L506–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L506-L508) `DeliveryNote.on_submit`; [purchase_receipt.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L401-L403) `PurchaseReceipt.on_submit`; [authorization_control.py L64–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L64-L120) `AuthorizationControl.validate_auth_rule`; [authorization_control.py L23–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L23-L62) `AuthorizationControl.get_appr_user_role`

---

<a id="e-stk-rcpt-dlv-959"></a>

### E-STK-RCPT-DLV-959 · Outstanding order exposure

`calculation` · trigger `called-by:DeliveryNote.check_credit_limit` · applies to Delivery Note · confidence high

For this customer and company add active Customer ledger debits less credits, outstanding orders and qualifying standalone deliveries. Orders must be submitted, below 100 percent billed and outside Closed. Without bypass sum base grand total times the unbilled percentage divided by 100. With bypass count only delivered excess on positive base net orders with positive row amount and delivered quantity. A missing aggregate is zero.

**Conditions**

- For this customer and company add active Customer ledger debits less credits, outstanding orders and qualifying standalone deliveries.
- Orders must be submitted, below 100 percent billed and outside Closed.
- Without bypass sum base grand total times the unbilled percentage divided by 100.
- With bypass count only delivered excess on positive base net orders with positive row amount and delivered quantity.

**Steps**

1. For this customer and company add active Customer ledger debits less credits, outstanding orders and qualifying standalone deliveries.
2. Orders must be submitted, below 100 percent billed and outside Closed.
3. Without bypass sum base grand total times the unbilled percentage divided by 100.
4. With bypass count only delivered excess on positive base net orders with positive row amount and delivered quantity.
5. A missing aggregate is zero.

**Edge cases**

- A missing aggregate is zero.

**Formula**

Bypass contribution per row is the larger of zero and `delivered_qty` divided by qty less `billed_amt` divided by amount, times `base_net_amount` divided by `base_net_total` times `base_grand_total`.

**Evidence** [delivery_note.py L604–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L604-L607) `DeliveryNote.check_credit_limit`; [customer.py L715–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L726) `check_credit_limit`; [customer.py L921–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L921-L943) `get_customer_outstanding`; [customer.py L1016–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1016-L1019) `get_customer_outstanding`; [customer.py L1022–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1061) `get_sales_order_outstanding`

**Tests cited** `TestDeliveryNote.test_credit_limit_with_sales_order_bypass`, `TestDeliveryNote.test_customer_outstanding_uses_delivery_base_net_amount`

---

<a id="e-stk-rcpt-dlv-960"></a>

### E-STK-RCPT-DLV-960 · Standalone delivery exposure

`calculation` · trigger `called-by:DeliveryNote.check_credit_limit` · applies to Delivery Note · confidence high

Group submitted invoice stock by delivery detail for this customer and company. Include returns only when they update delivery billing and redirect credit rows linked to submitted returns to their original detail when nonnull. Count submitted delivery rows for this customer and company with no order or invoice link, a positive header base net total and status outside Closed and Stopped. Require stock quantity strictly above billed plus returned stock, taking absent amounts as zero. Add the prorated base gross value without intermediate rounding.

**Conditions**

- Group submitted invoice stock by delivery detail for this customer and company.
- Include returns only when they update delivery billing and redirect credit rows linked to submitted returns to their original detail when nonnull.
- Count submitted delivery rows for this customer and company with no order or invoice link, a positive header base net total and status outside Closed and Stopped.
- Require stock quantity strictly above billed plus returned stock, taking absent amounts as zero.
- Add the prorated base gross value without intermediate rounding.

**Steps**

1. Group submitted invoice stock by delivery detail for this customer and company.
2. Include returns only when they update delivery billing and redirect credit rows linked to submitted returns to their original detail when nonnull.
3. Count submitted delivery rows for this customer and company with no order or invoice link, a positive header base net total and status outside Closed and Stopped.
4. Require stock quantity strictly above billed plus returned stock, taking absent amounts as zero.
5. Add the prorated base gross value without intermediate rounding.

**Edge cases**

- Count submitted delivery rows for this customer and company with no order or invoice link, a positive header base net total and status outside Closed and Stopped.
- Require stock quantity strictly above billed plus returned stock, taking absent amounts as zero.

**Formula**

Contribution equals `base_net_amount` times remaining stock divided by `stock_qty` divided by `base_net_total` times `base_grand_total`.

**Evidence** [delivery_note.py L604–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L604-L607) `DeliveryNote.check_credit_limit`; [customer.py L720–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L720-L725) `check_credit_limit`; [customer.py L945–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L945-L1019) `get_customer_outstanding`

**Tests cited** `TestDeliveryNote.test_customer_outstanding_uses_delivery_base_net_amount`, `TestDeliveryNote.test_delivery_outstanding_clears_with_invoice_discount_and_exchange_rate`, `TestDeliveryNote.test_customer_outstanding_excludes_returned_delivery_qty`, `TestDeliveryNote.test_customer_outstanding_after_billed_delivery_return`

---

<a id="e-stk-rcpt-dlv-961"></a>

### E-STK-RCPT-DLV-961 · Automatic receipt assets

`automation` · trigger `on_submit` · applies to Purchase Receipt · confidence high

Before approval on ordinary receipt submission, find fixed asset item codes by cached Item lookup over distinct receipt codes. If any exist visit each fixed asset row. For automatic creation require an item series and create one grouped asset or one asset per integer unit with fractional units truncated. Show links up to five assets and a count above five. Otherwise request manual creation. A manual row enables alert display for all accumulated messages. Returns skip this stage.

**Conditions**

- Before approval on ordinary receipt submission, find fixed asset item codes by cached Item lookup over distinct receipt codes.
- If any exist visit each fixed asset row.
- For automatic creation require an item series and create one grouped asset or one asset per integer unit with fractional units truncated.
- Otherwise request manual creation.
- A manual row enables alert display for all accumulated messages.
- Returns skip this stage.

**Steps**

1. Before approval on ordinary receipt submission, find fixed asset item codes by cached Item lookup over distinct receipt codes.
2. If any exist visit each fixed asset row.
3. For automatic creation require an item series and create one grouped asset or one asset per integer unit with fractional units truncated.
4. Show links up to five assets and a count above five.
5. Otherwise request manual creation.
6. A manual row enables alert display for all accumulated messages.
7. Returns skip this stage.

**Settings**

- Item `auto_create_assets` and `is_grouped_asset` decide whether and how to create assets. The schema defaults `auto_create_assets` to disabled. The schema defaults `is_grouped_asset` to disabled.

**Refused when**

- If automatic creation is enabled without a naming series, stop and identify the item and row.

**Edge cases**

- Otherwise request manual creation.
- Returns skip this stage.

**Evidence** [purchase_receipt.py L397–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L397-L398) `PurchaseReceipt.on_submit`; [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`; [buying_controller.py L1931–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1931-L1937) `BuyingController.process_fixed_asset`; [buying_controller.py L1939–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1939-L2001) `BuyingController.auto_make_assets`; [accounts_controller.py L2794–2802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2794-L2802) `AccountsController.get_asset_items`; [item.json L898–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L898-L904) `<module>`; [item.json L926–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L926-L934) `<module>`

**Tests cited** `TestPurchaseReceipt.test_auto_asset_creation`, `TestPurchaseReceipt.test_assets_bought_in_a_purchase_uom_carry_the_full_value`

---

<a id="e-stk-rcpt-dlv-962"></a>

### E-STK-RCPT-DLV-962 · Initialize an asset

`automation` · trigger `on_submit` · applies to Purchase Receipt · confidence high

For each requested asset require row location. Use the cached item category and series with AST as the constructor fallback. Set Draft, disable depreciation calculation, and copy code, display name, company, supplier, posting date, receipt and detail, leaving invoice links null. Set both purchase values to the same amount. For empty dimensions including center and project prefer row, then receipt, then company dimension default. Suppress validation and mandatory checks, fill missing values and insert directly.

**Conditions**

- For each requested asset require row location.
- Use the cached item category and series with AST as the constructor fallback.
- For empty dimensions including center and project prefer row, then receipt, then company dimension default.

**Steps**

1. For each requested asset require row location.
2. Use the cached item category and series with AST as the constructor fallback.
3. Set Draft, disable depreciation calculation, and copy code, display name, company, supplier, posting date, receipt and detail, leaving invoice links null.
4. Set both purchase values to the same amount.
5. For empty dimensions including center and project prefer row, then receipt, then company dimension default.
6. Suppress validation and mandatory checks, fill missing values and insert directly.

**Refused when**

- A missing location stops creation with the item and row requiring it.

**Edge cases**

- Use the cached item category and series with AST as the constructor fallback.
- Set Draft, disable depreciation calculation, and copy code, display name, company, supplier, posting date, receipt and detail, leaving invoice links null.
- For empty dimensions including center and project prefer row, then receipt, then company dimension default.
- Suppress validation and mandatory checks, fill missing values and insert directly.

**Formula**

Purchase value is numeric `valuation_rate` times `conversion_factor` or one when absent, multiplied by row quantity for grouped assets or one unit otherwise.

**Evidence** [purchase_receipt.py L397–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L397-L398) `PurchaseReceipt.on_submit`; [buying_controller.py L1882–1887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1887) `BuyingController.on_submit`; [buying_controller.py L1943–1960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1943-L1960) `BuyingController.auto_make_assets`; [buying_controller.py L2003–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2003-L2051) `BuyingController.make_asset`

**Tests cited** `TestPurchaseReceipt.test_auto_asset_creation`, `TestPurchaseReceipt.test_assets_bought_in_a_purchase_uom_carry_the_full_value`

---

<a id="e-stk-rcpt-dlv-963"></a>

### E-STK-RCPT-DLV-963 · Reverse receipt assets

`automation` · trigger `on_cancel` · applies to Purchase Receipt · confidence high

After inherited cancellation skip this cleanup for returns. Otherwise after the last purchase rate refresh, force deletion of the movement found by receipt reference name. For each fixed asset line load all assets by receipt and code. With automatic creation enabled force delete all joined asset movements then the asset. For other assets skip cancelled records and clear receipt and supplier on drafts. Save remaining records ignoring mandatory and submitted-update checks and bypass validation for drafts.

**Conditions**

- After inherited cancellation skip this cleanup for returns.
- Otherwise after the last purchase rate refresh, force deletion of the movement found by receipt reference name.
- For each fixed asset line load all assets by receipt and code.
- With automatic creation enabled force delete all joined asset movements then the asset.
- For other assets skip cancelled records and clear receipt and supplier on drafts.
- Save remaining records ignoring mandatory and submitted-update checks and bypass validation for drafts.

**Steps**

1. After inherited cancellation skip this cleanup for returns.
2. Otherwise after the last purchase rate refresh, force deletion of the movement found by receipt reference name.
3. For each fixed asset line load all assets by receipt and code.
4. With automatic creation enabled force delete all joined asset movements then the asset.
5. For other assets skip cancelled records and clear receipt and supplier on drafts.
6. Save remaining records ignoring mandatory and submitted-update checks and bypass validation for drafts.

**Refused when**

- A submitted asset in the manual branch prevents cancellation and must first be cancelled.

**Edge cases**

- After inherited cancellation skip this cleanup for returns.
- Otherwise after the last purchase rate refresh, force deletion of the movement found by receipt reference name.
- For other assets skip cancelled records and clear receipt and supplier on drafts.

**Evidence** [purchase_receipt.py L422–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L423) `PurchaseReceipt.on_cancel`; [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [buying_controller.py L2095–2100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2095-L2100) `BuyingController.delete_linked_asset`; [buying_controller.py L2053–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2053-L2093) `BuyingController.update_fixed_asset`

**Tests cited** `TestPurchaseReceipt.test_auto_asset_creation`, `TestPurchaseReceipt.test_purchase_return_with_submitted_asset`

---

<a id="e-stk-rcpt-dlv-964"></a>

### E-STK-RCPT-DLV-964 · Item purchase rate

`defaulting` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Receipt · confidence high

On ordinary receipt submission or cancellation skip internal suppliers, disabled rate tracking and free rows. Compare the receipt posting date or transaction date with the latest other eligible purchase. On cancellation or a strictly later other purchase use that other purchase's base net stock unit rate if available. Otherwise on submission divide the row base net rate by its numeric conversion factor. Write the resulting `last_purchase_rate` or zero to Item without changing its modification time. Cancellation without history therefore clears the price.

**Conditions**

- On ordinary receipt submission or cancellation skip internal suppliers, disabled rate tracking and free rows.
- Compare the receipt posting date or transaction date with the latest other eligible purchase.
- On cancellation or a strictly later other purchase use that other purchase's base net stock unit rate if available.
- Otherwise on submission divide the row base net rate by its numeric conversion factor.
- Write the resulting `last_purchase_rate` or zero to Item without changing its modification time.
- Cancellation without history therefore clears the price.

**Steps**

1. On ordinary receipt submission or cancellation skip internal suppliers, disabled rate tracking and free rows.
2. Compare the receipt posting date or transaction date with the latest other eligible purchase.
3. On cancellation or a strictly later other purchase use that other purchase's base net stock unit rate if available.
4. Otherwise on submission divide the row base net rate by its numeric conversion factor.
5. Write the resulting `last_purchase_rate` or zero to Item without changing its modification time.
6. Cancellation without history therefore clears the price.

**Settings**

- Buying Settings `disable_last_purchase_rate` suppresses the item price write. The schema defaults `disable_last_purchase_rate` to disabled.

**Refused when**

- When the current submitted row determines the rate, a coded item with no numeric conversion factor requires that factor.

**Edge cases**

- On ordinary receipt submission or cancellation skip internal suppliers, disabled rate tracking and free rows.
- Otherwise on submission divide the row base net rate by its numeric conversion factor.
- Write the resulting `last_purchase_rate` or zero to Item without changing its modification time.

**Evidence** [purchase_receipt.py L397–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L397-L398) `PurchaseReceipt.on_submit`; [purchase_receipt.py L422–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L423) `PurchaseReceipt.on_cancel`; [buying_controller.py L1882–1900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1900) `BuyingController.on_submit`; [utils.py L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L51) `update_last_purchase_rate`; [buying_settings.json L161–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L161-L167) `<module>`

**Tests cited** `TestPurchaseReceipt.test_disable_last_purchase_rate`

---

<a id="e-stk-rcpt-dlv-965"></a>

### E-STK-RCPT-DLV-965 · Last purchase candidates

`calculation` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Receipt · confidence high

For the same item find one submitted external nonfree purchase from each of Purchase Order, Purchase Receipt and Purchase Invoice, excluding the current document name without restricting company. Exclude receipt and invoice returns. Order those two by descending posting date, time and name and orders by descending transaction date and name. Across the winners choose the latest calendar date with ties preferring order, then receipt, then invoice. No candidate yields an empty result.

**Conditions**

- For the same item find one submitted external nonfree purchase from each of Purchase Order, Purchase Receipt and Purchase Invoice, excluding the current document name without restricting company.
- Exclude receipt and invoice returns.
- Across the winners choose the latest calendar date with ties preferring order, then receipt, then invoice.

**Steps**

1. For the same item find one submitted external nonfree purchase from each of Purchase Order, Purchase Receipt and Purchase Invoice, excluding the current document name without restricting company.
2. Exclude receipt and invoice returns.
3. Order those two by descending posting date, time and name and orders by descending transaction date and name.
4. Across the winners choose the latest calendar date with ties preferring order, then receipt, then invoice.
5. No candidate yields an empty result.

**Edge cases**

- No candidate yields an empty result.

**Formula**

Historical base net stock price equals the selected `base_net_rate` divided by the selected `conversion_factor`.

**Evidence** [purchase_receipt.py L397–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L397-L398) `PurchaseReceipt.on_submit`; [purchase_receipt.py L422–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L423) `PurchaseReceipt.on_cancel`; [utils.py L23–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L23-L37) `update_last_purchase_rate`; [item.py L1589–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1612) `get_last_purchase_details`; [item.py L1629–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1629-L1666) `get_purchase_voucher_details`

**Tests cited** `TestPurchaseReceipt.test_disable_last_purchase_rate`

---

<a id="e-stk-rcpt-dlv-966"></a>

### E-STK-RCPT-DLV-966 · Merge invoice taxes

`automation` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

When mapping a receipt or delivery with `merge_taxes` requested, for each source charge add its discounted transaction and base amounts to every target charge with equal account and cost center. Map the source tax to the last match. With no match, change the source to Actual, remove inclusion in printed rate, prevent recomputation, clear row reference and index, replace both amounts with discounted amounts and append it to the target.

**Conditions**

- When mapping a receipt or delivery with `merge_taxes` requested, for each source charge add its discounted transaction and base amounts to every target charge with equal account and cost center.
- With no match, change the source to Actual, remove inclusion in printed rate, prevent recomputation, clear row reference and index, replace both amounts with discounted amounts and append it to the target.

**Steps**

1. When mapping a receipt or delivery with `merge_taxes` requested, for each source charge add its discounted transaction and base amounts to every target charge with equal account and cost center.
2. Map the source tax to the last match.
3. With no match, change the source to Actual, remove inclusion in printed rate, prevent recomputation, clear row reference and index, replace both amounts with discounted amounts and append it to the target.

**Edge cases**

- With no match, change the source to Actual, remove inclusion in printed rate, prevent recomputation, clear row reference and index, replace both amounts with discounted amounts and append it to the target.

**Evidence** [purchase_receipt.py L1891–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1891-L1892) `make_purchase_invoice.set_missing_values`; [delivery_note.py L1564–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1564-L1565) `make_sales_invoice.set_missing_values`; [accounts_controller.py L5508–5527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5508-L5527) `merge_taxes`

---

<a id="e-stk-rcpt-dlv-967"></a>

### E-STK-RCPT-DLV-967 · Carry item tax detail

`automation` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

When merging invoice taxes index target items by populated _old_name and use the source-to-target tax map. Append a live detail for each saved source tax detail with both mappings present. Keep its amount, rate and taxable amount. Skip unmatched entries and retain any existing live target details.

**Conditions**

- When merging invoice taxes index target items by populated _old_name and use the source-to-target tax map.
- Append a live detail for each saved source tax detail with both mappings present.
- Skip unmatched entries and retain any existing live target details.

**Steps**

1. When merging invoice taxes index target items by populated _old_name and use the source-to-target tax map.
2. Append a live detail for each saved source tax detail with both mappings present.
3. Keep its amount, rate and taxable amount.
4. Skip unmatched entries and retain any existing live target details.

**Edge cases**

- Skip unmatched entries and retain any existing live target details.

**Evidence** [purchase_receipt.py L1891–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1891-L1892) `make_purchase_invoice.set_missing_values`; [delivery_note.py L1564–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1564-L1565) `make_sales_invoice.set_missing_values`; [accounts_controller.py L5529–5548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5529-L5548) `merge_taxes`

---

<a id="e-stk-rcpt-dlv-968"></a>

### E-STK-RCPT-DLV-968 · Choose internal parties

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note, Purchase Receipt · confidence high

A delivery requires enabled internal suppliers representing the source company and uses the customer's represented company as target. A receipt requires enabled internal customers representing its company and takes the supplier's represented company. Use the sole candidate directly. With several candidates prefer a Dynamic Link on the company address or fallback shipping address for the desired party type, otherwise take the first unordered candidate. The address lookup does not test membership of the resulting party in the candidate list.

**Conditions**

- A delivery requires enabled internal suppliers representing the source company and uses the customer's represented company as target.
- A receipt requires enabled internal customers representing its company and takes the supplier's represented company.
- With several candidates prefer a Dynamic Link on the company address or fallback shipping address for the desired party type, otherwise take the first unordered candidate.

**Steps**

1. A delivery requires enabled internal suppliers representing the source company and uses the customer's represented company as target.
2. A receipt requires enabled internal customers representing its company and takes the supplier's represented company.
3. Use the sole candidate directly.
4. With several candidates prefer a Dynamic Link on the company address or fallback shipping address for the desired party type, otherwise take the first unordered candidate.
5. The address lookup does not test membership of the resulting party in the candidate list.

**Refused when**

- No matching supplier blocks delivery conversion and identifies the company.
- No matching customer blocks receipt conversion and identifies the company.

**Edge cases**

- With several candidates prefer a Dynamic Link on the company address or fallback shipping address for the desired party type, otherwise take the first unordered candidate.

**Evidence** [delivery_note.py L1920–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1920-L1933) `make_inter_company_transaction`; [sales_invoice.py L3155–3189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3155-L3189) `get_inter_company_details`; [sales_invoice.py L3192–3213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3192-L3213) `get_internal_party`

**Tests cited** `TestPurchaseReceipt.test_inter_company_purchase_receipt_does_not_inherit_party_fields`, `TestPurchaseReceipt.test_inter_company_delivery_note_maps_the_kept_qty_of_a_submitted_receipt`

---

<a id="e-stk-rcpt-dlv-969"></a>

### E-STK-RCPT-DLV-969 · Cross-company pricing

`validation` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note, Purchase Receipt · confidence high

Check the selling list for a delivery or buying list for a receipt by name with both buying and selling flags enabled. A failed lookup is tolerated only for an internal transfer. Require a resolved counterparty in either case.

**Conditions**

- Check the selling list for a delivery or buying list for a receipt by name with both buying and selling flags enabled.
- A failed lookup is tolerated only for an internal transfer.
- Require a resolved counterparty in either case.

**Refused when**

- An unsuitable price list outside internal transfers must be enabled on both sides.
- If the resolved party is empty, report a missing customer for these document types.

**Evidence** [delivery_note.py L1920–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1920-L1933) `make_inter_company_transaction`; [sales_invoice.py L3216–3230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3216-L3230) `validate_inter_company_transaction`

---

<a id="e-stk-rcpt-dlv-970"></a>

### E-STK-RCPT-DLV-970 · Internal receipt destination

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note · confidence high

After defaults only an internal Purchase Receipt uses the source delivery's populated sales order detail links to derive warehouses. Skip when no such links exist. Query purchase order rows referencing those sales details without ordering or status restriction, keeping the first warehouse per sales detail. Replace each receipt warehouse by that result through its delivery detail, even if missing. If still empty with both purchase references set, use the explicitly linked purchase order row's warehouse.

**Conditions**

- After defaults only an internal Purchase Receipt uses the source delivery's populated sales order detail links to derive warehouses.
- Skip when no such links exist.
- Query purchase order rows referencing those sales details without ordering or status restriction, keeping the first warehouse per sales detail.
- Replace each receipt warehouse by that result through its delivery detail, even if missing.
- If still empty with both purchase references set, use the explicitly linked purchase order row's warehouse.

**Steps**

1. After defaults only an internal Purchase Receipt uses the source delivery's populated sales order detail links to derive warehouses.
2. Skip when no such links exist.
3. Query purchase order rows referencing those sales details without ordering or status restriction, keeping the first warehouse per sales detail.
4. Replace each receipt warehouse by that result through its delivery detail, even if missing.
5. If still empty with both purchase references set, use the explicitly linked purchase order row's warehouse.

**Edge cases**

- Skip when no such links exist.
- Replace each receipt warehouse by that result through its delivery detail, even if missing.
- If still empty with both purchase references set, use the explicitly linked purchase order row's warehouse.

**Evidence** [delivery_note.py L1935–1938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1935-L1938) `make_inter_company_transaction.set_missing_values`; [sales_invoice.py L3559–3572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3559-L3572) `set_purchase_references`; [sales_invoice.py L3612–3616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3612-L3616) `update_pr_items`; [sales_invoice.py L3619–3624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3619-L3624) `get_delivery_note_details`; [sales_invoice.py L3646–3662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3646-L3662) `get_pd_details`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_converts_returned_stock_qty`, `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-971"></a>

### E-STK-RCPT-DLV-971 · Landed account allocation

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Without any truthy landed row amount or without submitted landed receipt references matching this receipt name, return no account allocation. Load each referenced voucher without deduplication. Sum the normalized allocation basis across all its rows, using `applicable_charges` for manual distribution. Only for rows of this receipt group charges by item code and receipt detail, then expense account and the ordered tuple of cost center, project and custom dimensions selected from charge then item. Accumulate transaction and base amounts separately without rounding.

**Conditions**

- Without any truthy landed row amount or without submitted landed receipt references matching this receipt name, return no account allocation.
- Load each referenced voucher without deduplication.
- Sum the normalized allocation basis across all its rows, using `applicable_charges` for manual distribution.
- Only for rows of this receipt group charges by item code and receipt detail, then expense account and the ordered tuple of cost center, project and custom dimensions selected from charge then item.
- Accumulate transaction and base amounts separately without rounding.

**Steps**

1. Without any truthy landed row amount or without submitted landed receipt references matching this receipt name, return no account allocation.
2. Load each referenced voucher without deduplication.
3. Sum the normalized allocation basis across all its rows, using `applicable_charges` for manual distribution.
4. Only for rows of this receipt group charges by item code and receipt detail, then expense account and the ordered tuple of cost center, project and custom dimensions selected from charge then item.
5. Accumulate transaction and base amounts separately without rounding.

**Edge cases**

- Without any truthy landed row amount or without submitted landed receipt references matching this receipt name, return no account allocation.

**Formula**

For positive total basis, multiply each charge amount by row basis divided by total basis. Otherwise add the row's full `applicable_charges` per charge as base value and divide that by its `exchange_rate` or one for transaction value.

**Evidence** [purchase_receipt.py L792–792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L792-L792) `PurchaseReceipt.make_item_gl_entries`; [stock_controller.py L1627–1632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1627-L1632) `StockController.has_landed_cost_amount`; [stock_controller.py L1634–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1634-L1704) `StockController.get_item_account_wise_lcv_entries`; [landed_cost_voucher.py L759–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L759-L764) `get_lcv_dimension_fields`; [landed_cost_voucher.py L767–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L767-L770) `get_row_dimensions`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_charge_row_dimension_reaches_gl_entry`, `TestLandedCostVoucherAccountingDimensions.test_charge_row_cost_center_and_project_override_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_blank_charge_row_falls_back_to_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_charge_rows_on_same_account_with_different_dimensions_stay_separate`, `TestLandedCostVoucherAccountingDimensions.test_two_vouchers_on_same_account_with_different_dimensions_stay_separate`, `TestLandedCostVoucherAccountingDimensions.test_dimensions_survive_reposting`

---

<a id="e-stk-rcpt-dlv-972"></a>

### E-STK-RCPT-DLV-972 · Receipt general ledger inputs

`data-model` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

For each requested posting supply account, center, debit, credit, counterpart and remarks. Include project, voucher detail, account-currency debit and credit, and posting date only when each supplied value is truthy. Overlay any supplied dimensions last and append the normalized dictionary with its item context. The helper accepts `account_currency` but does not pass that argument explicitly to the dictionary builder. Zero account-currency amounts are omitted.

**Conditions**

- For each requested posting supply account, center, debit, credit, counterpart and remarks.
- Include project, voucher detail, account-currency debit and credit, and posting date only when each supplied value is truthy.
- Overlay any supplied dimensions last and append the normalized dictionary with its item context.

**Edge cases**

- Zero account-currency amounts are omitted.

**Evidence** [purchase_receipt.py L510–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L510-L527) `PurchaseReceipt.make_item_gl_entries.make_item_asset_inward_gl_entry`; [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entries_for_asset_item`

---

<a id="e-stk-rcpt-dlv-973"></a>

### E-STK-RCPT-DLV-973 · Serial allocation on putaway

`defaulting` · trigger `before_validate` · applies to Purchase Receipt · confidence high

For an ordinary receipt with putaway enabled and items present, each split with any remaining serials consumes a prefix of that list. Take the integer part of allocated units times the conversion factor, substituting one for a missing or zero factor, and store newline-separated serials. An exhausted list leaves the cloned text untouched. Clear the ordinary bundle when the source uses legacy fields or has serial or batch text. Clear the rejected bundle on splits that do not retain rejections.

**Conditions**

- For an ordinary receipt with putaway enabled and items present, each split with any remaining serials consumes a prefix of that list.
- Take the integer part of allocated units times the conversion factor, substituting one for a missing or zero factor, and store newline-separated serials.
- Clear the ordinary bundle when the source uses legacy fields or has serial or batch text.

**Steps**

1. For an ordinary receipt with putaway enabled and items present, each split with any remaining serials consumes a prefix of that list.
2. Take the integer part of allocated units times the conversion factor, substituting one for a missing or zero factor, and store newline-separated serials.
3. An exhausted list leaves the cloned text untouched.
4. Clear the ordinary bundle when the source uses legacy fields or has serial or batch text.
5. Clear the rejected bundle on splits that do not retain rejections.

**Edge cases**

- Take the integer part of allocated units times the conversion factor, substituting one for a missing or zero factor, and store newline-separated serials.

**Formula**

The received quantity is allocated quantity plus retained rejected quantity. Stock quantity is allocated quantity times conversion factor.

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L262–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L262-L271) `_apply_putaway_rule`; [putaway_rule.py L386–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L386-L419) `add_row`; [putaway_rule.py L524–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L524-L530) `get_serial_nos_to_allocate`

---

<a id="e-stk-rcpt-dlv-974"></a>

### E-STK-RCPT-DLV-974 · Bundle identities after putaway

`state` · trigger `before_validate` · applies to Purchase Receipt · confidence high

Only when putaway changes the nonempty replacement table, group rows with a bundle link by that link. Read the referenced bundles by name. For one row with absolute stock quantity matching absolute bundle quantity at bundle total precision, retain the bundle unchanged if outward or in the same warehouse. Otherwise clear the link on rows without a share. On ordinary server allocation reuse the original only for the first row. Copy the bundle for later rows or for every row in a synchronized preview. Replace entries with the share, change warehouse to the row destination only for inward movement, save and assign the resulting link.

**Conditions**

- Only when putaway changes the nonempty replacement table, group rows with a bundle link by that link.
- For one row with absolute stock quantity matching absolute bundle quantity at bundle total precision, retain the bundle unchanged if outward or in the same warehouse.
- Otherwise clear the link on rows without a share.
- On ordinary server allocation reuse the original only for the first row.
- Copy the bundle for later rows or for every row in a synchronized preview.
- Replace entries with the share, change warehouse to the row destination only for inward movement, save and assign the resulting link.

**Steps**

1. Only when putaway changes the nonempty replacement table, group rows with a bundle link by that link.
2. Read the referenced bundles by name.
3. For one row with absolute stock quantity matching absolute bundle quantity at bundle total precision, retain the bundle unchanged if outward or in the same warehouse.
4. Otherwise clear the link on rows without a share.
5. On ordinary server allocation reuse the original only for the first row.
6. Copy the bundle for later rows or for every row in a synchronized preview.
7. Replace entries with the share, change warehouse to the row destination only for inward movement, save and assign the resulting link.

**Edge cases**

- For one row with absolute stock quantity matching absolute bundle quantity at bundle total precision, retain the bundle unchanged if outward or in the same warehouse.
- Otherwise clear the link on rows without a share.

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L295–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L295-L301) `_apply_putaway_rule`; [putaway_rule.py L422–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L422-L467) `_split_bundles`

---

<a id="e-stk-rcpt-dlv-975"></a>

### E-STK-RCPT-DLV-975 · Split batch entries between destinations

`calculation` · trigger `before_validate` · applies to Purchase Receipt · confidence high

Take the absolute stock quantity of each putaway row in table order and round demand to bundle total precision. While demand is positive and entries remain, use the absolute quantity of the current entry or its unconsumed balance. Copy the entry without default fields and replace its quantity by the lesser of balance and demand. Round both remaining quantities after subtraction and advance only when the entry is exhausted. A short supply leaves the final share partial or empty.

**Conditions**

- Copy the entry without default fields and replace its quantity by the lesser of balance and demand.
- Round both remaining quantities after subtraction and advance only when the entry is exhausted.

**Steps**

1. Take the absolute stock quantity of each putaway row in table order and round demand to bundle total precision.
2. While demand is positive and entries remain, use the absolute quantity of the current entry or its unconsumed balance.
3. Copy the entry without default fields and replace its quantity by the lesser of balance and demand.
4. Round both remaining quantities after subtraction and advance only when the entry is exhausted.
5. A short supply leaves the final share partial or empty.

**Edge cases**

- A short supply leaves the final share partial or empty.

**Formula**

Each slice quantity is the minimum of remaining entry quantity and remaining row demand.

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L438–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L438-L439) `_split_bundles`; [putaway_rule.py L451–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L451-L453) `_split_bundles`; [putaway_rule.py L470–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L470-L494) `_slice_entries`

---

<a id="e-stk-rcpt-dlv-976"></a>

### E-STK-RCPT-DLV-976 · Cost center allocation lookup

`calculation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

An empty receipt ledger map stays empty. For each entry use the first entry's company and posting date and the current main center. Pick the submitted allocation effective by that date with latest effective date then latest creation, using a request cache. Read its children by index. Without children preserve the entry. Otherwise check the main center budget on rounded debit less rounded credit except during reposting. Move the company rounding account to the first child center without splitting.

**Conditions**

- For each entry use the first entry's company and posting date and the current main center.
- Pick the submitted allocation effective by that date with latest effective date then latest creation, using a request cache.
- Without children preserve the entry.
- Otherwise check the main center budget on rounded debit less rounded credit except during reposting.
- Move the company rounding account to the first child center without splitting.

**Steps**

1. An empty receipt ledger map stays empty.
2. For each entry use the first entry's company and posting date and the current main center.
3. Pick the submitted allocation effective by that date with latest effective date then latest creation, using a request cache.
4. Read its children by index.
5. Without children preserve the entry.
6. Otherwise check the main center budget on rounded debit less rounded credit except during reposting.
7. Move the company rounding account to the first child center without splitting.

**Edge cases**

- An empty receipt ledger map stays empty.
- Otherwise check the main center budget on rounded debit less rounded credit except during reposting.

**Formula**

The budget basis is debit rounded at company ledger precision less credit rounded independently at that precision.

**Evidence** [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L283–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L283-L308) `<module>`

---

<a id="e-stk-rcpt-dlv-977"></a>

### E-STK-RCPT-DLV-977 · Allocate debit and credit by cumulative share

`calculation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

For each allocated receipt entry outside the rounding account, copy the entry for each child center. Calculate debit and credit separately in company, account and transaction currency. Use the company ledger debit precision for company and account figures. For transaction figures use the ledger transaction debit precision for that currency, falling back to company precision without a transaction currency. Start each running amount at zero and round both the cumulative target and its difference from the previous target.

**Conditions**

- For each allocated receipt entry outside the rounding account, copy the entry for each child center.
- Use the company ledger debit precision for company and account figures.
- For transaction figures use the ledger transaction debit precision for that currency, falling back to company precision without a transaction currency.

**Steps**

1. For each allocated receipt entry outside the rounding account, copy the entry for each child center.
2. Calculate debit and credit separately in company, account and transaction currency.
3. Use the company ledger debit precision for company and account figures.
4. For transaction figures use the ledger transaction debit precision for that currency, falling back to company precision without a transaction currency.
5. Start each running amount at zero and round both the cumulative target and its difference from the previous target.

**Edge cases**

- Start each running amount at zero and round both the cumulative target and its difference from the previous target.

**Formula**

The cumulative target is the original amount times the running sum of percentages divided by 100, rounded at field precision. The child receives the rounded difference between consecutive targets.

**Evidence** [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [general_ledger.py L210–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L218) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L238–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L238-L243) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`; [general_ledger.py L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L257-L280) `split_gl_entry_by_cost_center_allocation`

---

<a id="e-stk-rcpt-dlv-978"></a>

### E-STK-RCPT-DLV-978 · Consolidate receipt postings

`calculation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

After allocating centers, retain entries marked `_skip_merge` separately. Otherwise group by account, center, party and type, voucher detail, opposing voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions. Substitute empty text for absent key fields. Add each debit and credit in company, account and transaction currency to the first match without explicit rounding. Drop receipt entries where both company amounts round to zero at ledger debit precision, even if a foreign amount survives.

**Conditions**

- After allocating centers, retain entries marked `_skip_merge` separately.
- Otherwise group by account, center, party and type, voucher detail, opposing voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions.
- Substitute empty text for absent key fields.
- Add each debit and credit in company, account and transaction currency to the first match without explicit rounding.
- Drop receipt entries where both company amounts round to zero at ledger debit precision, even if a foreign amount survives.

**Steps**

1. After allocating centers, retain entries marked `_skip_merge` separately.
2. Otherwise group by account, center, party and type, voucher detail, opposing voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions.
3. Substitute empty text for absent key fields.
4. Add each debit and credit in company, account and transaction currency to the first match without explicit rounding.
5. Drop receipt entries where both company amounts round to zero at ledger debit precision, even if a foreign amount survives.

**Edge cases**

- Otherwise group by account, center, party and type, voucher detail, opposing voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions.
- Substitute empty text for absent key fields.
- Drop receipt entries where both company amounts round to zero at ledger debit precision, even if a foreign amount survives.

**Formula**

Each merged amount is the sum of that field over entries with equal grouping keys.

**Evidence** [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L311–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L364) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`

---

<a id="e-stk-rcpt-dlv-979"></a>

### E-STK-RCPT-DLV-979 · Normalize ledger signs

`calculation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

After merging, work independently in each of company, account and transaction currency. Turn equal negative debit and credit into equal positive amounts. Otherwise subtract a negative debit from credit and zero the debit, then subtract any still negative credit from debit and zero the credit. Only when `post_net_value` is set and both amounts remain nonzero, offset the smaller against the larger. Equality then clears both sides.

**Conditions**

- After merging, work independently in each of company, account and transaction currency.
- Otherwise subtract a negative debit from credit and zero the debit, then subtract any still negative credit from debit and zero the credit.
- Only when `post_net_value` is set and both amounts remain nonzero, offset the smaller against the larger.

**Steps**

1. After merging, work independently in each of company, account and transaction currency.
2. Turn equal negative debit and credit into equal positive amounts.
3. Otherwise subtract a negative debit from credit and zero the debit, then subtract any still negative credit from debit and zero the credit.
4. Only when `post_net_value` is set and both amounts remain nonzero, offset the smaller against the larger.
5. Equality then clears both sides.

**Edge cases**

- Turn equal negative debit and credit into equal positive amounts.
- Otherwise subtract a negative debit from credit and zero the debit, then subtract any still negative credit from debit and zero the credit.

**Formula**

When netting, the resulting debit is the positive part of debit less credit and the resulting credit is the positive part of credit less debit.

**Evidence** [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

---

<a id="e-stk-rcpt-dlv-980"></a>

### E-STK-RCPT-DLV-980 · Installation serial exclusions

`validation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_installation_note` · applies to Delivery Note · confidence high

Only with source serial text, collect submitted returns against this delivery with `dn_detail` equal to the source line. Use trimmed nonblank comma or newline tokens on unbundled returns and read serials by entry index for all collected bundle identifiers without filtering out empty serials in the list query. Trim the original delivery text, split on commas and newlines and trim each nonempty token. Check duplicates before removing the returned set. Keep the remaining order and join by newline. The installation mapping imposes no serial count check.

**Conditions**

- Only with source serial text, collect submitted returns against this delivery with `dn_detail` equal to the source line.
- Use trimmed nonblank comma or newline tokens on unbundled returns and read serials by entry index for all collected bundle identifiers without filtering out empty serials in the list query.
- Check duplicates before removing the returned set.

**Refused when**

- Repeating a serial in the original text stops mapping and identifies that serial.

**Edge cases**

- Use trimmed nonblank comma or newline tokens on unbundled returns and read serials by entry index for all collected bundle identifiers without filtering out empty serials in the list query.
- The installation mapping imposes no serial count check.

**Evidence** [delivery_note.py L1725–1732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1725-L1732) `make_installation_note.update_item`; [sales_and_purchase_return.py L1470–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1470-L1517) `get_returned_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [utils.py L624–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L637) `get_valid_serial_nos`

---

<a id="e-stk-rcpt-dlv-981"></a>

### E-STK-RCPT-DLV-981 · Single order for invoice terms

`validation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

The invoice reads the first item's sales order on the sales side or purchase order on the buying side. Require a populated reference shared by every item and either a template on that order or any payment schedule row with that parent name. An empty invoice, mixed references or an order with neither source of terms cannot supply order terms. A delivery return requests the order billing rollback instead of this scheduling branch.

**Conditions**

- Require a populated reference shared by every item and either a template on that order or any payment schedule row with that parent name.
- An empty invoice, mixed references or an order with neither source of terms cannot supply order terms.

**Edge cases**

- An empty invoice, mixed references or an order with neither source of terms cannot supply order terms.
- A delivery return requests the order billing rollback instead of this scheduling branch.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1895) `make_purchase_invoice.set_missing_values`; [accounts_controller.py L3203–3218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3203-L3218) `AccountsController.get_order_details`; [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3240) `AccountsController.linked_order_has_payment_terms_template`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-982"></a>

### E-STK-RCPT-DLV-982 · Amount due after advances

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

Clear the template and stop scheduling for a point of sale Sales Invoice or an opening invoice. Otherwise use the party account currency on the invoice, looking it up from the party and company when absent. Prefer bill date to posting date to transaction date. In each currency prefer a nonzero rounded total to grand total and deduct that currency's write-off. For a nonzero advance in company currency reduce base total then recalculate the invoice total. For other party currencies reduce the invoice total then recalculate the base total.

**Conditions**

- Clear the template and stop scheduling for a point of sale Sales Invoice or an opening invoice.
- Otherwise use the party account currency on the invoice, looking it up from the party and company when absent.
- For a nonzero advance in company currency reduce base total then recalculate the invoice total.
- For other party currencies reduce the invoice total then recalculate the base total.

**Steps**

1. Clear the template and stop scheduling for a point of sale Sales Invoice or an opening invoice.
2. Otherwise use the party account currency on the invoice, looking it up from the party and company when absent.
3. Prefer bill date to posting date to transaction date.
4. In each currency prefer a nonzero rounded total to grand total and deduct that currency's write-off.
5. For a nonzero advance in company currency reduce base total then recalculate the invoice total.
6. For other party currencies reduce the invoice total then recalculate the base total.

**Edge cases**

- Otherwise use the party account currency on the invoice, looking it up from the party and company when absent.

**Formula**

After deducting the advance, divide the base balance by the conversion rate at grand total precision or multiply the invoice balance by that rate at base grand total precision, respectively.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1895) `make_purchase_invoice.set_missing_values`; [accounts_controller.py L3094–3134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3134) `AccountsController.set_payment_schedule`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-983"></a>

### E-STK-RCPT-DLV-983 · Choose invoice schedule

`defaulting` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

For an empty invoice schedule, automatic fetching with eligible single-order terms takes precedence. Mark the default template to be ignored if an order template was brought over. Otherwise expand the current template, or create one installment for 100 percent at the supplied due date or effective posting date. With an existing schedule skip this initialization. In either case automatic fetching plus payment allocation by template terms plus eligible order terms replaces the schedule from the order and suppresses the default template. Otherwise recalculate existing rows.

**Conditions**

- For an empty invoice schedule, automatic fetching with eligible single-order terms takes precedence.
- Mark the default template to be ignored if an order template was brought over.
- Otherwise expand the current template, or create one installment for 100 percent at the supplied due date or effective posting date.
- With an existing schedule skip this initialization.
- Otherwise recalculate existing rows.

**Steps**

1. For an empty invoice schedule, automatic fetching with eligible single-order terms takes precedence.
2. Mark the default template to be ignored if an order template was brought over.
3. Otherwise expand the current template, or create one installment for 100 percent at the supplied due date or effective posting date.
4. With an existing schedule skip this initialization.
5. In either case automatic fetching plus payment allocation by template terms plus eligible order terms replaces the schedule from the order and suppresses the default template.
6. Otherwise recalculate existing rows.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms` allows order schedules to take priority. The schema defaults `automatically_fetch_payment_terms` to disabled.

**Edge cases**

- For an empty invoice schedule, automatic fetching with eligible single-order terms takes precedence.
- Otherwise expand the current template, or create one installment for 100 percent at the supplied due date or effective posting date.
- With an existing schedule skip this initialization.
- Otherwise recalculate existing rows.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1895) `make_purchase_invoice.set_missing_values`; [accounts_controller.py L3106–3108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3106-L3108) `AccountsController.set_payment_schedule`; [accounts_controller.py L3114–3118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3114-L3118) `AccountsController.set_payment_schedule`; [accounts_controller.py L3135–3188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3135-L3188) `AccountsController.set_payment_schedule`; [accounts_settings.json L217–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L223) `<module>`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-984"></a>

### E-STK-RCPT-DLV-984 · Outstanding amount per term

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

When the schedule is not being replaced for term allocation, round each nonzero portion's share of each adjusted total separately to its payment field precision. With zero portion retain the transaction payment and multiply it by the conversion rate at base payment precision. Only on a submitted invoice outside the submit action deduct previous payments and discounts. Round each outstanding balance to its own precision.

**Conditions**

- When the schedule is not being replaced for term allocation, round each nonzero portion's share of each adjusted total separately to its payment field precision.
- With zero portion retain the transaction payment and multiply it by the conversion rate at base payment precision.
- Only on a submitted invoice outside the submit action deduct previous payments and discounts.

**Steps**

1. When the schedule is not being replaced for term allocation, round each nonzero portion's share of each adjusted total separately to its payment field precision.
2. With zero portion retain the transaction payment and multiply it by the conversion rate at base payment precision.
3. Only on a submitted invoice outside the submit action deduct previous payments and discounts.
4. Round each outstanding balance to its own precision.

**Edge cases**

- With zero portion retain the transaction payment and multiply it by the conversion rate at base payment precision.

**Formula**

A share is the corresponding total times the portion divided by 100. Deduct paid plus discounted amount in transaction currency and base paid plus discount times conversion rate in company currency.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1895) `make_purchase_invoice.set_missing_values`; [accounts_controller.py L3161–3188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3161-L3188) `AccountsController.set_payment_schedule`; [accounts_controller.py L3190–3201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3190-L3201) `AccountsController.set_term_outstanding`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-985"></a>

### E-STK-RCPT-DLV-985 · Rebuild installments from the order

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

On automatic order retrieval clear the invoice schedule and adopt the cached order's template. Copy each term, due date, portion, payment mode, description and discount details in order. With a date basis recalculate due date and copy integer credit periods. Do the same for discount validity only for a nonzero discount with a basis. Round each portion's share at the corresponding order payment precision. For zero portions use the unchanged order payment and convert it at the invoice rate rounded to base payment precision. Set both outstanding balances to the new amounts.

**Conditions**

- With a date basis recalculate due date and copy integer credit periods.
- Do the same for discount validity only for a nonzero discount with a basis.
- For zero portions use the unchanged order payment and convert it at the invoice rate rounded to base payment precision.

**Steps**

1. On automatic order retrieval clear the invoice schedule and adopt the cached order's template.
2. Copy each term, due date, portion, payment mode, description and discount details in order.
3. With a date basis recalculate due date and copy integer credit periods.
4. Do the same for discount validity only for a nonzero discount with a basis.
5. Round each portion's share at the corresponding order payment precision.
6. For zero portions use the unchanged order payment and convert it at the invoice rate rounded to base payment precision.
7. Set both outstanding balances to the new amounts.

**Edge cases**

- For zero portions use the unchanged order payment and convert it at the invoice rate rounded to base payment precision.

**Formula**

For each nonzero portion multiply each adjusted total by the portion and divide by 100. Scale fixed discounts by new payment divided by old payment, rounding to payment precision or using zero for a zero old payment.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1895) `make_purchase_invoice.set_missing_values`; [accounts_controller.py L3242–3297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3242-L3297) `AccountsController.fetch_payment_terms_from_order`; [accounts_controller.py L3304–3314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3304-L3314) `AccountsController.fetch_payment_terms_from_order`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-986"></a>

### E-STK-RCPT-DLV-986 · Template installment dates

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

For template expansion copy each term in order with its description, portion, payment mode, credit and discount details. Start both payment and outstanding from the unrounded proportional totals. From the effective date add integer days directly, add integer days to month end, or advance by integer months then take month end, according to the corresponding due or discount basis. An unknown basis supplies no calculated date. Only compute discount dates for nonzero discounts. In template expansion clamp an earlier due date to the effective date. Order copying uses the date functions directly without that clamp.

**Conditions**

- For template expansion copy each term in order with its description, portion, payment mode, credit and discount details.
- Only compute discount dates for nonzero discounts.
- Order copying uses the date functions directly without that clamp.

**Steps**

1. For template expansion copy each term in order with its description, portion, payment mode, credit and discount details.
2. Start both payment and outstanding from the unrounded proportional totals.
3. From the effective date add integer days directly, add integer days to month end, or advance by integer months then take month end, according to the corresponding due or discount basis.
4. An unknown basis supplies no calculated date.
5. Only compute discount dates for nonzero discounts.
6. In template expansion clamp an earlier due date to the effective date.
7. Order copying uses the date functions directly without that clamp.

**Edge cases**

- An unknown basis supplies no calculated date.

**Formula**

Initial transaction and base amounts each equal the respective total times the term portion divided by 100.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1895) `make_purchase_invoice.set_missing_values`; [accounts_controller.py L3146–3151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3146-L3151) `AccountsController.set_payment_schedule`; [accounts_controller.py L3266–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3266-L3276) `AccountsController.fetch_payment_terms_from_order`; [accounts_controller.py L4412–4425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4412-L4425) `_get_payment_terms`; [accounts_controller.py L4444–4476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4444-L4476) `get_payment_term_details`; [accounts_controller.py L4479–4488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4479-L4488) `get_due_date`; [accounts_controller.py L4491–4500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4491-L4500) `get_discount_date`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-987"></a>

### E-STK-RCPT-DLV-987 · Invoice template and header deadline

`defaulting` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note, Purchase Receipt · confidence high

Receipt conversion defaults terms from supplier, then supplier group, then company. For ordinary delivery conversion with automatic fetching off and a qualifying linked order, copy the order template. For the deadline only, fall back to customer, then group, then company terms if the template is missing. Without a posting date or customer leave the calculated deadline empty. Otherwise start with the posting date and for each template term advance the running deadline by credit days, by days after its month end, or to the end of the month after the credit months for other bases. Never move the running date backwards. With no template the date remains the posting date.

**Conditions**

- For ordinary delivery conversion with automatic fetching off and a qualifying linked order, copy the order template.
- For the deadline only, fall back to customer, then group, then company terms if the template is missing.
- Without a posting date or customer leave the calculated deadline empty.
- Otherwise start with the posting date and for each template term advance the running deadline by credit days, by days after its month end, or to the end of the month after the credit months for other bases.
- With no template the date remains the posting date.

**Steps**

1. Receipt conversion defaults terms from supplier, then supplier group, then company.
2. For ordinary delivery conversion with automatic fetching off and a qualifying linked order, copy the order template.
3. For the deadline only, fall back to customer, then group, then company terms if the template is missing.
4. Without a posting date or customer leave the calculated deadline empty.
5. Otherwise start with the posting date and for each template term advance the running deadline by credit days, by days after its month end, or to the end of the month after the credit months for other bases.
6. Never move the running date backwards.
7. With no template the date remains the posting date.

**Edge cases**

- For the deadline only, fall back to customer, then group, then company terms if the template is missing.
- Without a posting date or customer leave the calculated deadline empty.
- Otherwise start with the posting date and for each template term advance the running deadline by credit days, by days after its month end, or to the end of the month after the credit months for other bases.
- With no template the date remains the posting date.

**Evidence** [delivery_note.py L1651–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1651-L1673) `make_sales_invoice`; [purchase_receipt.py L1887–1887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1887-L1887) `make_purchase_invoice.set_missing_values`; [party.py L757–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L757-L775) `get_due_date`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-988"></a>

### E-STK-RCPT-DLV-988 · Required inventory dimensions

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Before cancellation check each nonempty item, packed and supplied table for the mandatory dimensions of its first row's type. Skip rows with a populated code whose cached item is not a stock item. A missing item code does not grant this exemption. For each required dimension field skip fields absent from the row schema, already filled or gated by a condition that evaluates false with the child and parent as context. Cancellation bypasses this rule.

**Conditions**

- Before cancellation check each nonempty item, packed and supplied table for the mandatory dimensions of its first row's type.
- Skip rows with a populated code whose cached item is not a stock item.
- For each required dimension field skip fields absent from the row schema, already filled or gated by a condition that evaluates false with the child and parent as context.

**Refused when**

- A required empty field stops validation and identifies the row, field and inventory dimension.

**Edge cases**

- Skip rows with a populated code whose cached item is not a stock item.
- A missing item code does not grant this exemption.
- For each required dimension field skip fields absent from the row schema, already filled or gated by a condition that evaluates false with the child and parent as context.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L141–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L159) `StockController.validate`; [stock_controller.py L1706–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1716) `StockController.validate_inventory_dimension_mandatory`; [stock_controller.py L1718–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1718-L1729) `StockController.validate_mandatory_dimensions_in_table`; [stock_controller.py L1731–1733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1731-L1733) `StockController.is_service_item_row`; [stock_controller.py L1735–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1735-L1749) `StockController.validate_mandatory_dimension_row`

---

<a id="e-stk-rcpt-dlv-989"></a>

### E-STK-RCPT-DLV-989 · Draft tracking conflicts

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Only for drafts, examine each of the item, packed and supplied tables separately. Collect ordinary and rejected bundle links. For each nonempty collection query submitted stock ledger rows with a nonnull matching bundle, taking one result without ordering. Repetition in the current draft alone does not fail this lookup.

**Conditions**

- Only for drafts, examine each of the item, packed and supplied tables separately.
- For each nonempty collection query submitted stock ledger rows with a nonnull matching bundle, taking one result without ordering.

**Refused when**

- An already posted bundle prevents saving and identifies the bundle and voucher using it.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L146) `StockController.validate`; [stock_controller.py L269–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L269-L300) `StockController.validate_duplicate_serial_and_batch_bundle`

---

<a id="e-stk-rcpt-dlv-990"></a>

### E-STK-RCPT-DLV-990 · Bundle company and location

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Cache each main line's ordinary and rejected bundles by name and compare both companies to the document company. Skip missing results. Only on external outward movements also compare the ordinary bundle's warehouse against the row warehouse or fallback source warehouse.

**Conditions**

- Skip missing results.
- Only on external outward movements also compare the ordinary bundle's warehouse against the row warehouse or fallback source warehouse.

**Refused when**

- A different company blocks validation and identifies the row, bundle and conflicting companies.
- An outward ordinary bundle in another warehouse blocks validation and identifies both locations and the row.

**Edge cases**

- Skip missing results.
- Only on external outward movements also compare the ordinary bundle's warehouse against the row warehouse or fallback source warehouse.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L151-L151) `StockController.validate`; [stock_controller.py L165–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L205) `StockController.validate_warehouse_of_sabb`

---

<a id="e-stk-rcpt-dlv-991"></a>

### E-STK-RCPT-DLV-991 · Changed serialized outward package

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

For an external outward ordinary bundle with serials, look at the saved item at the same row index. Only if a previous row exists and the bundle changed, retrieve the new bundle and query serial masters by its nonempty serial names with warehouse unequal to its warehouse. No status field is required by that query.

**Conditions**

- For an external outward ordinary bundle with serials, look at the saved item at the same row index.
- Only if a previous row exists and the bundle changed, retrieve the new bundle and query serial masters by its nonempty serial names with warehouse unequal to its warehouse.

**Refused when**

- A conflicting warehouse stops the change and lists the serials unavailable for dispatch.

**Edge cases**

- No status field is required by that query.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L192–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L192-L199) `StockController.validate_warehouse_of_sabb`; [stock_controller.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L210-L214) `StockController.validate_warehouse_of_sabb`; [serial_and_batch_bundle.py L169–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L169-L186) `SerialandBatchBundle.validate_serial_no_status`

---

<a id="e-stk-rcpt-dlv-992"></a>

### E-STK-RCPT-DLV-992 · Serial to batch consistency

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Check ordinary rows and packed rows whose parent detail and parent item still match a main row. When both serial text and batch exist, retrieve serial masters by name. Only results with a warehouse must match the batch. After batch checks normalize populated serial text on all ordinary and packed rows by trimming comma or newline separated entries, dropping blanks and joining with newlines. A supplied list passes through the tokenizer unchanged.

**Conditions**

- When both serial text and batch exist, retrieve serial masters by name.
- Only results with a warehouse must match the batch.
- After batch checks normalize populated serial text on all ordinary and packed rows by trimming comma or newline separated entries, dropping blanks and joining with newlines.

**Refused when**

- A warehoused serial belonging to another batch stops the operation and identifies the row, serial and required batch.

**Edge cases**

- A supplied list passes through the tokenizer unchanged.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L152–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L152-L153) `StockController.validate`; [stock_controller.py L405–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L428) `StockController.validate_serialized_batch`; [stock_controller.py L631–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L631-L638) `StockController.get_current_packed_rows`; [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `StockController.clean_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`

**Tests cited** `TestDeliveryNote.test_delivery_note_internal_transfer_serial_no_status`

---

<a id="e-stk-rcpt-dlv-993"></a>

### E-STK-RCPT-DLV-993 · Direct batch eligibility

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Unless consolidated, inspect positive quantities on main and still-linked packed rows when the document has a posting date and status below cancellation. For a populated batch use cached expiry and disabled state. Reject disabled batches first. An expiry equal to the posting date passes. A negative return quantity skips this check.

**Conditions**

- Unless consolidated, inspect positive quantities on main and still-linked packed rows when the document has a posting date and status below cancellation.
- For a populated batch use cached expiry and disabled state.

**Refused when**

- A disabled batch blocks the row and identifies the batch.
- An expiry before posting stops the row and reports the expired batch.

**Edge cases**

- A negative return quantity skips this check.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L152-L152) `StockController.validate`; [stock_controller.py L412–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L412-L414) `StockController.validate_serialized_batch`; [stock_controller.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L430-L445) `StockController.validate_serialized_batch`; [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`; [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`; [stock_controller.py L631–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L631-L638) `StockController.get_current_packed_rows`

**Tests cited** `TestDeliveryNote.test_packed_row_on_batch_fields_rejects_an_expired_batch`, `TestPurchaseReceipt.test_return_of_a_disabled_batch`

---

<a id="e-stk-rcpt-dlv-994"></a>

### E-STK-RCPT-DLV-994 · Outward bundle batch eligibility

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Outside consolidation, skip returns, cancellations and documents without posting dates. Map each ordinary bundle on a positive quantity main or packed row to the last such row index. Join entries to these outward bundles and batches and select disabled batches or those expiring before posting. A missing join or empty bundle map yields no failure.

**Conditions**

- Outside consolidation, skip returns, cancellations and documents without posting dates.
- Join entries to these outward bundles and batches and select disabled batches or those expiring before posting.

**Refused when**

- An outward bundle with a disabled batch blocks the row with a batch reference.
- A batch expiring before posting blocks the row and identifies the expired batch.

**Edge cases**

- Outside consolidation, skip returns, cancellations and documents without posting dates.
- A missing join or empty bundle map yields no failure.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L444–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L444-L445) `StockController.validate_serialized_batch`; [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`; [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`; [stock_controller.py L470–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L470-L492) `StockController.validate_outward_bundle_batches`; [stock_controller.py L3752–3770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3770) `get_unusable_outward_bundle_batches`; [stock_controller.py L3773–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3773-L3777) `unusable_batch_condition`

**Tests cited** `TestDeliveryNote.test_packed_row_bundle_made_at_submit_leaves_out_an_expired_batch`, `TestDeliveryNote.test_packed_row_bundle_made_at_submit_rejects_a_disabled_batch`

---

<a id="e-stk-rcpt-dlv-995"></a>

### E-STK-RCPT-DLV-995 · Stock unit price and customer property

`calculation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

For a customer-provided item enable zero valuation on the main line. Leave that flag alone otherwise. When the transaction unit equals the stock unit and the conversion factor differs from 1.0, change the factor to 1.0 and alert the user. Then calculate the stock unit price on every item without explicit rounding.

**Conditions**

- For a customer-provided item enable zero valuation on the main line.
- Leave that flag alone otherwise.
- When the transaction unit equals the stock unit and the conversion factor differs from 1.0, change the factor to 1.0 and alert the user.
- Then calculate the stock unit price on every item without explicit rounding.

**Steps**

1. For a customer-provided item enable zero valuation on the main line.
2. Leave that flag alone otherwise.
3. When the transaction unit equals the stock unit and the conversion factor differs from 1.0, change the factor to 1.0 and alert the user.
4. Then calculate the stock unit price on every item without explicit rounding.

**Edge cases**

- For a customer-provided item enable zero valuation on the main line.
- Leave that flag alone otherwise.

**Formula**

The stock unit price is the rate divided by the conversion factor, substituting one for a falsy factor.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L154-L157) `StockController.validate`; [stock_controller.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L216-L228) `StockController.reset_conversion_factor`; [stock_controller.py L2168–2172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2168-L2172) `StockController.validate_customer_provided_item`; [stock_controller.py L2174–2185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2174-L2185) `StockController.set_rate_of_stock_uom`

**Tests cited** `TestPurchaseReceipt.test_same_stock_and_transaction_uom_conversion_factor`

---

<a id="e-stk-rcpt-dlv-996"></a>

### E-STK-RCPT-DLV-996 · Zero rate warning

`validation` · trigger `on_update` · applies to Delivery Note, Purchase Receipt · confidence high

After inherited update processing, issue an orange warning per stock item when `allow_zero_valuation_rate` equals zero and either valuation rate equals zero or incoming rate equals zero with `update_stock` truthy. Treat a missing update switch as enabled. Other rows produce no warning. This does not stop the save.

**Conditions**

- After inherited update processing, issue an orange warning per stock item when `allow_zero_valuation_rate` equals zero and either valuation rate equals zero or incoming rate equals zero with `update_stock` truthy.

**Edge cases**

- After inherited update processing, issue an orange warning per stock item when `allow_zero_valuation_rate` equals zero and either valuation rate equals zero or incoming rate equals zero with `update_stock` truthy.
- Treat a missing update switch as enabled.
- Other rows produce no warning.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L161-L163) `StockController.on_update`; [stock_controller.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L230-L255) `StockController.check_zero_rate`

---

<a id="e-stk-rcpt-dlv-997"></a>

### E-STK-RCPT-DLV-997 · Transit route and currency

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

An internal transfer requires an internal customer on deliveries or internal supplier on receipts and a represented company equal to the document company. Otherwise clear populated target and source transfer warehouses on every row. Internal transfers require company currency and a destination per delivery row or source per receipt row. Only drafts ignoring mandatory fields bypass the warehouse requirement.

**Conditions**

- An internal transfer requires an internal customer on deliveries or internal supplier on receipts and a represented company equal to the document company.
- Otherwise clear populated target and source transfer warehouses on every row.
- Internal transfers require company currency and a destination per delivery row or source per receipt row.
- Only drafts ignoring mandatory fields bypass the warehouse requirement.

**Refused when**

- A delivery with no transfer destination identifies the row needing a target warehouse.
- A receipt with no transfer origin identifies the row needing a source warehouse.
- A foreign currency prevents an internal transfer and requires company currency.

**Edge cases**

- Otherwise clear populated target and source transfer warehouses on every row.

**Evidence** [delivery_note.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L317-L317) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L158–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L158) `StockController.validate`; [stock_controller.py L2187–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2198) `StockController.validate_internal_transfer`; [stock_controller.py L2200–2206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2200-L2206) `StockController.validate_internal_transfer_warehouse`; [stock_controller.py L2208–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2208-L2227) `StockController.validate_in_transit_warehouses`; [stock_controller.py L2229–2231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2229-L2231) `StockController.validate_multi_currency`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestDeliveryNote.test_non_internal_transfer_delivery_note`

---

<a id="e-stk-rcpt-dlv-998"></a>

### E-STK-RCPT-DLV-998 · Earliest transfer receipt

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

For internal receipts other than returns with a populated `inter_company_reference`, read one active stock ledger posting timestamp by Delivery Note type and referenced number without explicit ordering. Parse date and time strings and use the time part of minimum datetime plus duration for a duration input. Combine date and time and allow equality with delivery time. Missing delivery postings bypass this check.

**Conditions**

- For internal receipts other than returns with a populated `inter_company_reference`, read one active stock ledger posting timestamp by Delivery Note type and referenced number without explicit ordering.
- Parse date and time strings and use the time part of minimum datetime plus duration for a duration input.
- Combine date and time and allow equality with delivery time.

**Refused when**

- An earlier receipt is refused with both timestamps and the delivery identity.

**Edge cases**

- Missing delivery postings bypass this check.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2237–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2237-L2269) `StockController.validate_internal_transfer_posting_datetime`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_receipt_cannot_be_posted_before_delivery`

---

<a id="e-stk-rcpt-dlv-999"></a>

### E-STK-RCPT-DLV-999 · Dispatched quantity for receipt control

`calculation` · trigger `validate` · applies to Purchase Receipt · confidence high

For submitted nonreturn internal supplier transfers join the submitted referenced delivery to its rows. Group by row name and code and subtract returned stock converted to transaction units, using one for a missing or zero factor. For packed rows of that delivery with matching parent detail remove the parent key and accumulate retained component quantity by packed name and code. The packed query supplies no received amount. Without transfer quantities skip the ceiling check.

**Conditions**

- For submitted nonreturn internal supplier transfers join the submitted referenced delivery to its rows.
- Group by row name and code and subtract returned stock converted to transaction units, using one for a missing or zero factor.
- For packed rows of that delivery with matching parent detail remove the parent key and accumulate retained component quantity by packed name and code.
- Without transfer quantities skip the ceiling check.

**Steps**

1. For submitted nonreturn internal supplier transfers join the submitted referenced delivery to its rows.
2. Group by row name and code and subtract returned stock converted to transaction units, using one for a missing or zero factor.
3. For packed rows of that delivery with matching parent detail remove the parent key and accumulate retained component quantity by packed name and code.
4. The packed query supplies no received amount.
5. Without transfer quantities skip the ceiling check.

**Edge cases**

- Group by row name and code and subtract returned stock converted to transaction units, using one for a missing or zero factor.
- The packed query supplies no received amount.
- Without transfer quantities skip the ceiling check.

**Formula**

Component quantity is packed quantity times one minus the returned fraction of parent stock, using parent transaction quantity if stock quantity is zero. A zero denominator gives zero.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2271–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2271-L2281) `StockController.validate_internal_transfer_qty`; [stock_controller.py L2311–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2311-L2314) `StockController.get_inter_company_reference`; [stock_controller.py L2322–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2322-L2356) `StockController.get_item_wise_inter_transfer_qty`; [stock_controller.py L2358–2371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2358-L2371) `StockController.add_component_transfer_qty`; [delivery_note.py L2134–2140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2134-L2140) `get_pending_component_qty`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_converts_returned_stock_qty`, `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`, `TestPurchaseReceipt.test_validate_received_qty_for_internal_pr`

---
