---
title: "E-ACC-SINV: rules 255 to 382"
description: "Rule catalogue for Sales invoice and point of sale, part 3 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-255"></a>

### E-ACC-SINV-255 · Supplier delivery exclusion

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Skip when stock update is off. Otherwise scan all items for supplier delivery. Any supplier delivery on these lines prevents the invoice from also moving stock.

**Conditions**

- Skip when stock update is off.
- Otherwise scan all items for supplier delivery.

**Refused when**

- Any supplier-delivered row requires disabling stock movement or removing the item.

**Evidence** [sales_invoice.py L1628–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1628-L1638) `SalesInvoice.validate_dropship_item`

**Tests cited** `TestPOSInvoice.test_drop_ship_item_not_allowed`

---

<a id="e-acc-sinv-256"></a>

### E-ACC-SINV-256 · Refresh inventory snapshots

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

Bulk fetch bins for ordinary and packed rows. Set ordinary actual quantity only with item and warehouse. For packed rows set both actual and projected quantities. Missing bins supply zero. The single-line refresh likewise uses actual bin quantity or zero only with both keys. Build separate item and warehouse sets from complete pairs across both tables and query bins by membership in each set, indexing by pair. An empty code set returns no bins.

**Conditions**

- Set ordinary actual quantity only with item and warehouse.
- The single-line refresh likewise uses actual bin quantity or zero only with both keys.

**Steps**

1. Bulk fetch bins for ordinary and packed rows.
2. Set ordinary actual quantity only with item and warehouse.
3. For packed rows set both actual and projected quantities.
4. Missing bins supply zero.
5. The single-line refresh likewise uses actual bin quantity or zero only with both keys.

**Evidence** [sales_invoice.py L1640–1651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1640-L1651) `SalesInvoice.update_current_stock`; [sales_invoice_item.py L122–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L122-L129) `SalesInvoiceItem.set_actual_qty`; [utils.py L292–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L292-L309) `get_bin_qty_map`

**Tests cited** `TestSalesInvoice.test_bin_details_of_packed_item`

---

<a id="e-acc-sinv-257"></a>

### E-ACC-SINV-257 · Packing list lifetime

`state` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Invoke packing generation only when the integer stock switch equals 1. Otherwise clear all packed items. Both invoice types call this in validation. Generation itself returns without changing packing for subcontracted records and updates after submission.

**Conditions**

- The stock flag converted to integer must equal one to request generation. Subcontracting and the update-after-submit action bypass rebuilding.

**Steps**

1. Invoke packing generation only when the integer stock switch equals 1.
2. Otherwise clear all packed items.

**Evidence** [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [packed_item.py L81–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L90) `make_packing_list`

**Tests cited** `TestSalesInvoice.test_bin_details_of_packed_item`

---

<a id="e-acc-sinv-258"></a>

### E-ACC-SINV-258 · Complete pending time rows

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

Skip returns. For linked sheets missing any of detail, truthy hours or truthy amount, fetch unbilled project logs once per sheet and share an exchange cache. Expand rows lacking detail. For named details fill false hours and amount from the first matching log and preserve unmatched rows. The per-sheet fetch limits submitted billable Timesheet details to permitted sheets, the named parent and empty invoice links. Require an allowed or blank project and exact project equality when supplied. Apply no customer or time filter and order by start time. An empty permitted sheet list yields no logs. A time log amount is taken as it is when the log has no currency or the invoice currency. Otherwise it is multiplied, without rounding, by the exchange rate from the log currency to the invoice currency on the posting date, looked up once per currency per pass.

**Conditions**

- Skip returns.

**Steps**

1. Skip returns.
2. For linked sheets missing any of detail, truthy hours or truthy amount, fetch unbilled project logs once per sheet and share an exchange cache.
3. Expand rows lacking detail.
4. For named details fill false hours and amount from the first matching log and preserve unmatched rows.

**Refused when**

- No exchange rate from the time log currency to the invoice currency exists for the posting date; a Currency Exchange record is required.

**Edge cases**

- This runs after the time log checks of [E-ACC-SINV-221](/kb/rules/e-acc-sinv-2/#e-acc-sinv-221), so details added or filled here are not checked again in the same validation.

**Evidence** [sales_invoice.py L1661–1680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1661-L1680) `SalesInvoice.set_billing_hours_and_amount`; [sales_invoice.py L1682–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1682-L1685) `SalesInvoice.fill_from_time_log`; [timesheet.py L485–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L485-L540) `get_projectwise_timesheet_data`; [sales_invoice.py L1756–1771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1756-L1771) `SalesInvoice.get_billing_amount`; [sales_invoice.py L414–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L414-L415) `SalesInvoice.validate`; [sales_invoice.py L435–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L435-L435) `SalesInvoice.validate`

---

<a id="e-acc-sinv-259"></a>

### E-ACC-SINV-259 · Expand unspecified time logs

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

Exclude logs already represented by detail identifier. For a truthy entered amount link the row to a log. Otherwise remove it and append one new row per remaining log. If no billable log remains, refuse the row. Each appended row carries the sheet, detail identifier, billing hours, converted billing amount, activity type, description, start and end times and project name of its log.

**Conditions**

- A time row has a sheet but no detail.
- The entered amount determines whether the row survives.

**Steps**

1. Exclude logs already represented by detail identifier.
2. For a truthy entered amount link the row to a log.
3. Otherwise remove it and append one new row per remaining log.

**Refused when**

- No remaining billable log blocks the row and identifies the sheet.

**Evidence** [sales_invoice.py L1687–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1687-L1703) `SalesInvoice.replace_with_time_logs`; [sales_invoice.py L1743–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1743-L1754) `SalesInvoice.get_timesheet_row`

---

<a id="e-acc-sinv-260"></a>

### E-ACC-SINV-260 · Unambiguous manual time price

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For a manually priced row use the sole remaining detail and keep existing hours or take its hours. The entered amount survives. If multiple logs remain, require the operator to select one explicitly.

**Conditions**

- A time row without a selected log has an entered amount and at least one candidate.

**Refused when**

- More than one candidate requires explicit time log selection.

**Evidence** [sales_invoice.py L1705–1715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1705-L1715) `SalesInvoice.link_time_log`

---

<a id="e-acc-sinv-261"></a>

### E-ACC-SINV-261 · Automatic project time

`defaulting` · trigger `validate (via SalesInvoice.validate); api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.is_auto_fetch_timesheet_enabled` · applies to Sales Invoice · confidence high

During validation the invoice reloads its time rows from the project only when it is not a return, has no rows in `timesheets`, has a `project`, that project value has changed, and Projects Settings `fetch_timesheet_in_sales_invoice` is on. In every other case it only recomputes the time totals from the rows already present. The setting value is also available to callers through a server method.

**Conditions**

- `is_return` is false, `timesheets` is empty, `project` is set and has changed, and the setting is on.

**Settings**

- Projects Settings `fetch_timesheet_in_sales_invoice` enables automatic loading.

**Evidence** [sales_invoice.py L1717–1727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1717-L1727) `SalesInvoice.update_timesheet_billing_for_project`; [sales_invoice.py L1730–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1730-L1731) `SalesInvoice.is_auto_fetch_timesheet_enabled`; [sales_invoice.py L436–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L436-L436) `SalesInvoice.validate`

---

<a id="e-acc-sinv-262"></a>

### E-ACC-SINV-262 · Reload project time

`defaulting` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.add_timesheet_data` · applies to Sales Invoice · confidence high

Reloading time rows first empties `timesheets`. When the invoice has a `project`, the project time logs for that project and the invoice customer are appended, each with time sheet, billing hours, billing amount converted to invoice currency, detail row name, activity type, description, start and end time and project name, and the totals are then recomputed. A log qualifies only when its Timesheet Detail is submitted, billable and has no `sales_invoice` yet, its timesheet is visible to the user and its project (if any) is visible to the user, and the timesheet customer is that customer or blank. Logs are ordered by start time. Without a project the rows are cleared but the stored totals are not recomputed.

**Conditions**

- The caller may read at least one Timesheet, otherwise no logs are returned.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-669](/kb/rules/e-acc-sinv-6/#e-acc-sinv-669).

**Evidence** [sales_invoice.py L1733–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1733-L1741) `SalesInvoice.add_timesheet_data`; [sales_invoice.py L1743–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1743-L1754) `SalesInvoice.get_timesheet_row`; [timesheet.py L495–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L495-L540) `get_projectwise_timesheet_data`

---

<a id="e-acc-sinv-263"></a>

### E-ACC-SINV-263 · Convert time value

`calculation` · trigger `called-by:SalesInvoice.get_timesheet_row` · applies to Sales Invoice · confidence high

Keep the billing amount for absent or matching currency. Otherwise cache the exchange rate per source currency for invoice currency and posting date. Multiply without explicit rounding.

**Conditions**

- Otherwise cache the exchange rate per source currency for invoice currency and posting date.
- Multiply without explicit rounding.

**Steps**

1. Keep the billing amount for absent or matching currency.
2. Otherwise cache the exchange rate per source currency for invoice currency and posting date.
3. Multiply without explicit rounding.

**Refused when**

- A missing or zero rate requires a manual exchange record identifying the currency pair and date.

**Formula**

Invoice value equals numeric billing amount times cached exchange rate.

**Evidence** [sales_invoice.py L1756–1771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1756-L1771) `SalesInvoice.get_billing_amount`

---

<a id="e-acc-sinv-264"></a>

### E-ACC-SINV-264 · Time totals

`calculation` · trigger `validate; api:SalesInvoice.add_timesheet_data; called-by:timesheet.make_sales_invoice` · applies to Sales Invoice · confidence high

The invoice stores `total_billing_amount` as the sum of `billing_amount` over all time rows and `total_billing_hours` as the sum of `billing_hours`. A missing or empty value counts as zero and negative values, as on returns, stay negative. No rounding is applied by this step. The same calculation runs when an invoice is built from a timesheet.

**Conditions**

- Substitute zero for each false value, retaining negative returns.

**Steps**

1. Sum hours and billing amounts separately across all time rows.
2. Substitute zero for each false value, retaining negative returns.

**Formula**

Total hours and total billing amount equal the respective row sums.

**Evidence** [sales_invoice.py L1773–1778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1773-L1778) `SalesInvoice.calculate_billing_amount_for_timesheet`; [sales_invoice.py L1774–1775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1774-L1775) `SalesInvoice.calculate_billing_amount_for_timesheet.timesheet_sum`; [timesheet.py L684–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L684-L684) `make_sales_invoice`

---

<a id="e-acc-sinv-265"></a>

### E-ACC-SINV-265 · Warehouse fallback

`defaulting` · trigger `SalesInvoice.get_warehouse (no caller found in this repository)` · applies to Sales Invoice · confidence high

Take the first company profile warehouse for the current user, falling back when false to the first company profile with null or empty user. A found profile can still yield a blank warehouse. Neither query orders or restricts disabled profiles. A user match without a warehouse and no global match returns the blank value.

**Conditions**

- Take the first company profile warehouse for the current user, falling back when false to the first company profile with null or empty user.

**Steps**

1. Take the first company profile warehouse for the current user, falling back when false to the first company profile with null or empty user.
2. A found profile can still yield a blank warehouse.

**Refused when**

- No personal or global profile requires a POS profile.

**Porting notes**

- This query expects a user column directly on the profile.
- The trigger names the callable helper itself. No specific production caller is established by this package.

**Open questions**

- No server or client call of this method was found, and it is not exposed to the browser; an implementation may not need it.

**Evidence** [sales_invoice.py L1780–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1780-L1800) `SalesInvoice.get_warehouse`

---

<a id="e-acc-sinv-266"></a>

### E-ACC-SINV-266 · Asset account defaults

`defaulting` · trigger `validate` · applies to Sales Invoice, Sales Invoice Item · confidence high

Validation calls the line helper on every item. For a row flagged `is_fixed_asset` the helper overwrites the income account (`income_account`) with the company disposal account and fills an empty cost center with the company depreciation cost center; other rows are left unchanged. Both cached company settings are mandatory whenever such a row exists, even if the line already has a cost center.

**Conditions**

- Only fixed assets replace income with the company disposal account and fill missing cost center with the depreciation center.

**Steps**

1. Call the line helper on every item.
2. Only fixed assets replace income with the company disposal account and fill missing cost center with the depreciation center.

**Refused when**

- A missing company disposal account requires gain or loss setup.
- A missing company depreciation center blocks the operation even with an asset center.

**Evidence** [sales_invoice.py L1802–1804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1802-L1804) `SalesInvoice.set_income_account_for_fixed_assets`; [sales_invoice_item.py L131–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L131-L140) `SalesInvoiceItem.set_income_account_for_fixed_asset`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

---

<a id="e-acc-sinv-268"></a>

### E-ACC-SINV-268 · Value redeemed loyalty points before totals

`calculation` · trigger `validate` · applies to Sales Invoice · confidence high

Before the totals are calculated, an invoice that redeems loyalty points (`redeem_loyalty_points` and a truthy `loyalty_points`) and is not consolidated gets `loyalty_amount` set to the points multiplied by the `conversion_factor` of its Loyalty Program, without explicit rounding. The program is the one on the invoice, otherwise the one on the customer. When there is no program or any prerequisite is missing, `loyalty_amount` is left as it is.

**Conditions**

- `redeem_loyalty_points` and `loyalty_points` are truthy.
- `is_consolidated` is off.
- A loyalty program resolves from the invoice or the customer.

**Settings**

- Loyalty Program `conversion_factor` sets the monetary value per point.

**Formula**

Loyalty value equals points times `conversion_factor`.

**Evidence** [sales_invoice.py L454–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L454-L460) `SalesInvoice.set_loyalty_amount`; [loyalty_program.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L228-L230) `get_loyalty_amount`; [loyalty_program.py L222–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L222-L226) `get_loyalty_program`

**Tests cited** `TestSalesInvoice.test_loyalty_points_redemption_with_shopping_cart`

---

<a id="e-acc-sinv-269"></a>

### E-ACC-SINV-269 · Verify previous submission

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

Check each populated order then delivery reference using cached document status. Only submitted references pass.

**Conditions**

- Only submitted references pass.

**Refused when**

- An order whose status differs from 1 is identified as unsubmitted.
- A delivery whose status differs from 1 is identified as unsubmitted.

**Evidence** [sales_invoice.py L1806–1818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1806-L1818) `SalesInvoice.check_prev_docstatus`

---

<a id="e-acc-sinv-270"></a>

### E-ACC-SINV-270 · Split partial asset disposal

`calculation` · trigger `on_submit` · applies to Sales Invoice · confidence high

For nonreturns group coded fixed asset references and sum numeric sale quantities. Fetch actual asset quantities in bulk. Split off the positive remainder and do nothing on equality. Returns and empty sets produce no splits. Missing actual quantities convert to zero. The invoice passes the remainder to the split operation, even for a zero sale quantity when the asset quantity is positive.

**Steps**

1. For nonreturns group coded fixed asset references and sum numeric sale quantities.
2. Fetch actual asset quantities in bulk.
3. Split off the positive remainder and do nothing on equality.
4. Returns and empty sets produce no splits.

**Refused when**

- Excessive sale quantity blocks disposal and shows available quantity.

**Formula**

Remainder equals asset quantity minus total sale quantity.

**Evidence** [sales_invoice.py L1820–1832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1820-L1832) `SalesInvoice.split_asset_based_on_sale_qty`; [sales_invoice.py L1834–1863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1834-L1863) `SalesInvoice.get_asset_qty`

**Tests cited** `TestSalesInvoice.test_fixed_asset_cannot_be_added_to_multiple_invoice_rows`

---

<a id="e-acc-sinv-271"></a>

### E-ACC-SINV-271 · Asset action by direction

`state` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

For invoices that are not internal transfers, linked assets are depreciated when a sale is submitted or a return is cancelled, and restored when a return is submitted or a sale is cancelled; the asset record is then updated. On submission of a sale this runs before the ledger entries are built, while for a return it runs after them, because the regain entries need the asset value as it was before the disposal depreciation is reversed. On cancellation it runs before the ledger entries are reversed. The disposal date is the original invoice posting date for a return and this invoice posting date otherwise.

**Conditions**

- The invoice is not an internal transfer (internal customer representing the billing company).

**Evidence** [sales_invoice.py L1865–1874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1865-L1874) `SalesInvoice.process_asset_depreciation`; [sales_invoice.py L1960–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1960-L1966) `SalesInvoice.get_disposal_date`; [accounts_controller.py L3435–3448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3448) `AccountsController.is_internal_transfer`; [sales_invoice.py L601–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L601-L612) `SalesInvoice.on_submit`; [sales_invoice.py L757–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L757-L759) `SalesInvoice.on_cancel`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`, `TestSalesInvoice.test_asset_depreciation_on_sale_with_pro_rata`

---

<a id="e-acc-sinv-272"></a>

### E-ACC-SINV-272 · Freeze values for repost

`defaulting` · trigger `on_submit` · applies to Sales Invoice · confidence high

Outside internal transfers store value after depreciation and gross value from the asset and finance book on every linked fixed asset row. Reuse both stored values only when numeric stored gross value is nonzero. For current values round net purchase amount plus additional cost plus value adjustments at net purchase precision. Without depreciation use the header adjustment and header remaining value. Otherwise take the first book when unspecified or first matching book when specified. A missing selected book contributes zero adjustment and has no explicit remaining value. Round the remaining value at net purchase precision.

**Conditions**

- Outside internal transfers store value after depreciation and gross value from the asset and finance book on every linked fixed asset row.
- Reuse both stored values only when numeric stored gross value is nonzero.

**Steps**

1. Outside internal transfers store value after depreciation and gross value from the asset and finance book on every linked fixed asset row.
2. Reuse both stored values only when numeric stored gross value is nonzero.

**Edge cases**

- The values are captured on every submission after splitting; for a return they are read before the earlier disposal depreciation is reversed.

**Evidence** [sales_invoice.py L1876–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1876-L1890) `SalesInvoice.set_asset_disposal_values`; [sales_invoice.py L3954–3962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3954-L3962) `get_stored_asset_disposal_values`; [depreciation.py L766–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L766-L771) `get_asset_disposal_values`; [depreciation.py L774–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L774-L781) `get_gross_asset_value`; [depreciation.py L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L784-L793) `get_value_adjustment_amount`; [asset.py L989–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L989-L1000) `Asset.get_value_after_depreciation`; [sales_invoice.py L601–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L601-L612) `SalesInvoice.on_submit`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

---

<a id="e-acc-sinv-273"></a>

### E-ACC-SINV-273 · Depreciate sold assets

`automation` · trigger `called-by:SalesInvoice.process_asset_depreciation` · applies to Sales Invoice · confidence high

Load each referenced asset. Only if depreciation is enabled and status differs from Fully Depreciated invoke depreciation at disposal date with a schedule note linking asset and invoice and distinguishing return from sale.

**Conditions**

- Only if depreciation is enabled and status differs from Fully Depreciated invoke depreciation at disposal date with a schedule note linking asset and invoice and distinguishing return from sale.

**Steps**

1. Load each referenced asset.
2. Only if depreciation is enabled and status differs from Fully Depreciated invoke depreciation at disposal date with a schedule note linking asset and invoice and distinguishing return from sale.

**Evidence** [sales_invoice.py L1892–1901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1892-L1901) `SalesInvoice.depreciate_asset_on_sale`; [sales_invoice.py L1903–1908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1903-L1908) `SalesInvoice.get_note_for_asset_sale`

**Tests cited** `TestSalesInvoice.test_asset_depreciation_on_sale_with_pro_rata`, `TestSalesInvoice.test_asset_depreciation_on_sale_without_pro_rata`

---

<a id="e-acc-sinv-274"></a>

### E-ACC-SINV-274 · Restore depreciation

`automation` · trigger `called-by:SalesInvoice.process_asset_depreciation` · applies to Sales Invoice · confidence high

For linked assets with depreciation enabled reverse disposal depreciation and reset the schedule. Link asset and invoice in the note and distinguish a return from restoration on cancellation.

**Steps**

1. For linked assets with depreciation enabled reverse disposal depreciation and reset the schedule.
2. Link asset and invoice in the note and distinguish a return from restoration on cancellation.

**Evidence** [sales_invoice.py L1910–1922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1910-L1922) `SalesInvoice.restore_asset`; [sales_invoice.py L1924–1934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1924-L1934) `SalesInvoice.get_note_for_asset_return`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

---

<a id="e-acc-sinv-275"></a>

### E-ACC-SINV-275 · Update asset record

`state` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

For every asset link on submitted returns or cancelled sales clear disposal date and request derived status. Otherwise set disposal date and Sold status. Persist the date, log the activity then set status. The activity for a cancelled return distinguishes that cancellation from an ordinary sale.

**Conditions**

- Otherwise set disposal date and Sold status.

**Steps**

1. For every asset link on submitted returns or cancelled sales clear disposal date and request derived status.
2. Otherwise set disposal date and Sold status.
3. Persist the date, log the activity then set status.

**Edge cases**

- Cancelling a sale records a sale activity even while clearing the date.

**Evidence** [sales_invoice.py L1936–1958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1936-L1958) `SalesInvoice.update_asset`; [sales_invoice.py L1941–1944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1941-L1944) `SalesInvoice.update_asset._update_asset`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

---

<a id="e-acc-sinv-276"></a>

### E-ACC-SINV-276 · Dispatch accounting batch

`posting` · trigger `on_submit, on_cancel, ledger repost (Repost Accounting Ledger)` · applies to Sales Invoice · confidence high

The invoice builds its ledger rows when the caller supplies none. A non-empty batch of a submitted invoice is posted without further merging, passing the repost flag, and the exchange gain or loss journal step is then called. A cancelled invoice has its ledger rows reversed by voucher type and name. If the batch is empty, a reversal is still requested for a cancelled invoice that updates stock in a company with perpetual inventory, and nothing is done otherwise. Repost Accounting Ledger calls the same method to rebuild the entries.

**Conditions**

- An empty or missing supplied list makes the invoice build the rows itself.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-689](/kb/rules/e-acc-sinv-6/#e-acc-sinv-689).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Invoice batch debits | Invoice batch credits | Signed ledger rows as composed. | Reverse by voucher under E-ACC-SINV-278. |

**Evidence** [sales_invoice.py L1968–1994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L1994) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2006–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2006-L2007) `SalesInvoice.make_gl_entries`; [repost_accounting_ledger.py L413–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L413-L413) `_repost_invoices`

**Tests cited** `TestSalesInvoice.test_sales_invoice_gl_entry_without_perpetual_inventory`, `TestSalesInvoice.test_pos_gl_entry_with_perpetual_inventory`, `TestSalesInvoice.test_system_generated_exchange_gain_or_loss_je_after_repost`

---

<a id="e-acc-sinv-277"></a>

### E-ACC-SINV-277 · Delay outstanding refresh

`posting` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

For a nonempty batch defer outstanding when POS, a write-off account or redemption is present. Otherwise request normal posting updates. After deferred handling recompute customer outstanding by debtor account and original voucher on linked returns or current voucher otherwise. The manual refresh does not test the linked return’s own-outstanding preference.

**Conditions**

- For a nonempty batch defer outstanding when POS, a write-off account or redemption is present.
- Otherwise request normal posting updates.
- After deferred handling recompute customer outstanding by debtor account and original voucher on linked returns or current voucher otherwise.

**Steps**

1. For a nonempty batch defer outstanding when POS, a write-off account or redemption is present.
2. Otherwise request normal posting updates.
3. After deferred handling recompute customer outstanding by debtor account and original voucher on linked returns or current voucher otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Customer balance | Payment allocations | Outstanding service calculation after all rows. | The same explicit refresh follows reversal. |

**Evidence** [sales_invoice.py L1975–1989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1975-L1989) `SalesInvoice.make_gl_entries`; [sales_invoice.py L1995–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1995-L2004) `SalesInvoice.make_gl_entries`

**Tests cited** `TestSalesInvoice.test_outstanding`, `TestSalesInvoice.test_outstanding_on_cost_center_allocation`, `TestSalesInvoice.test_pos_returns_without_update_outstanding_for_self`

---

<a id="e-acc-sinv-278"></a>

### E-ACC-SINV-278 · Cancellation ledger mechanics

`posting` · trigger `on_cancel` · applies to Sales Invoice · confidence high

Outside reposts cancel exchange journals. If voucher GL exists, invoke invoice accounting. For full reversal lock active rows and cancel payment-ledger effects first. Check the original accounting period subject to exempt role. Use today under Accounts Settings immutable ledger, otherwise the first original date, for freezing and period closing. Reject frozen dates absent the authorized role or for Administrator, dates through the last submitted close, and any opening batch after a submitted close. Mutable mode cancels named originals or the whole voucher if names are missing and writes cancelled reversals on original dates. Immutable mode keeps originals active and writes active reversals today. Swap all three currency pairs, annotate cancellation and write only for a nonzero base or account side. Mutable cancellation stamps affected originals with the session user and current modification time. Clear copied names, default missing sides to zero and request outstanding updates on reversal entries. After the reversal, a point of sale invoice, one with a write-off account or one redeeming loyalty points has its outstanding amount recalculated, on the original invoice when this is a linked return.

**Conditions**

- Exchange journal cancellation requires a non-repost call. Any voucher ledger row triggers invoice accounting.
- Full reversal requires a nonempty generated batch or the stock-updating perpetual inventory fallback. Only locked active rows proceed.
- Use the first original company, voucher type and date for the inclusive enabled period query and the first matching closed document period without ordering.
- Mutable cancellation uses active row names only if all are supplied.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off. Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` control frozen postings.

**Refused when**

- A closed period blocks the original date unless the first matching exemption role is held.
- Through the freeze date an unauthorized user or Administrator cannot post.
- Any opening row prevents reversal when a submitted company closing voucher exists.
- A date on or before the maximum submitted company period end is closed.

**Porting notes**

- Lock the original entry set for update.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credits | Original debits | Exact swapped values in all three currencies. | This is full voucher cancellation. |

**Evidence** [sales_invoice.py L759–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L759-L759) `SalesInvoice.on_cancel`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [sales_invoice.py L1992–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1992-L1993) `SalesInvoice.make_gl_entries`; [general_ledger.py L728–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L775) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [sales_invoice.py L1972–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1972-L1975) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2005–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2005-L2007) `SalesInvoice.make_gl_entries`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [general_ledger.py L873–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L884) `validate_opening_entry_against_pcv`; [general_ledger.py L887–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L887-L900) `validate_against_pcv`; [general_ledger.py L902–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L902-L912) `set_as_cancel`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L485-L490) `<module>`; [sales_invoice.py L1975–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1975-L2004) `SalesInvoice.make_gl_entries`

**Tests cited** `TestSalesInvoice.test_serialized_cancel`, `TestSalesInvoice.test_system_generated_exchange_gain_or_loss_je_after_repost`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-279"></a>

### E-ACC-SINV-279 · Composition order

`posting` · trigger `called-by:SalesInvoice.make_gl_entries` · applies to Sales Invoice · confidence high

Identify deferred returns then append customer, tax, internal transfer, item, precision and discount rows. Apply regional processing and merge similar rows before loyalty, POS, write-off and rounding entries. Stamp every row with invoice currency and conversion rate or one if false. Build a fresh batch only when the caller supplies no nonempty ledger list. Each component is conditional, including the separate customer debit under [E-ACC-SINV-280](/kb/rules/e-acc-sinv-3/#e-acc-sinv-280).

**Conditions**

- The caller supplies no entries or an empty list.

**Steps**

1. Check for deferred returns and evaluate the customer, tax, transfer, item, precision and discount components in order.
2. Apply regional processing and merge similar rows before loyalty, POS, write-off and rounding entries.
3. Stamp every row with invoice currency and conversion rate or one if false.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-687](/kb/rules/e-acc-sinv-6/#e-acc-sinv-687) and [E-ACC-SINV-688](/kb/rules/e-acc-sinv-6/#e-acc-sinv-688).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Composed debit roles | Composed credit roles | Transaction amounts in invoice currency. | Reverse the resulting voucher. |

**Evidence** [sales_invoice.py L2009–2036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2009-L2036) `SalesInvoice.get_gl_entries`; [accounts_controller.py L3627–3630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3627-L3630) `AccountsController.set_transaction_currency_and_rate_in_gl_map`; [sales_invoice.py L1971–1976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1971-L1976) `SalesInvoice.make_gl_entries`

**Tests cited** `TestSalesInvoice.test_gle_in_transaction_currency`

---

<a id="e-acc-sinv-280"></a>

### E-ACC-SINV-280 · Customer principal

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Select rounded total only when both adjustment and rounded total are truthy independently in each currency. Round the base choice at base grand total precision. Skip zero document total and internal transfers. Debit customer with due date, income summary, invoice cost center and project. Reference the original on linked returns unless updating own outstanding, otherwise this invoice.

**Conditions**

- Select rounded total only when both adjustment and rounded total are truthy independently in each currency.
- Skip zero document total and internal transfers.
- Reference the original on linked returns unless updating own outstanding, otherwise this invoice.

**Steps**

1. Select rounded total only when both adjustment and rounded total are truthy independently in each currency.
2. Round the base choice at base grand total precision.
3. Skip zero document total and internal transfers.
4. Debit customer with due date, income summary, invoice cost center and project.
5. Reference the original on linked returns unless updating own outstanding, otherwise this invoice.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customer receivable | Income and tax counterparts | Signed base total, base for company-currency party accounts and chosen document total otherwise and in transaction currency. | Reverse the voucher. |

**Evidence** [sales_invoice.py L2038–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2038-L2078) `SalesInvoice.make_customer_gl_entry`

**Tests cited** `TestSalesInvoice.test_sales_invoice_gl_entry_without_perpetual_inventory`, `TestSalesInvoice.test_return_sales_invoice`, `TestSalesInvoice.test_multi_currency_gle`, `TestSalesInvoice.test_gle_in_transaction_currency`, `TestSalesInvoice.test_create_return_invoice_for_self_update`

---

<a id="e-acc-sinv-281"></a>

### E-ACC-SINV-281 · Tax credits

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

For each nonzero numeric post-discount base tax, credit the tax head against the customer at the tax center. Use original tax only with Selling Settings discount accounting, a discount, an additional discount account and Grand Total basis. Round base credit, foreign account credit and transaction credit at document post-discount tax precision, and company account credit at base post-discount precision. The separate customer debit requires a nonzero selected total and no internal transfer. An internal transfer with nonzero base total tax instead debits unrealized profit/loss using document total tax for debit and transaction amount and base total tax for account amount.

**Conditions**

- Numeric post-discount base tax must be nonzero even for gross posting.
- Only enabled discount accounting with a discount amount, additional account and Grand Total basis restores original tax.

**Settings**

- Selling Settings `enable_discount_accounting` defaults off.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The separate receivable debit requires a nonzero selected document total outside internal transfers. Taxable internal transfers use the separate unrealized profit or loss debit. | Tax account head | Signed tax in the respective currencies at the specified precisions. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2080–2109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2080-L2109) `SalesInvoice.make_tax_gl_entries`; [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`; [sales_invoice.py L2038–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2038-L2078) `SalesInvoice.make_customer_gl_entry`; [sales_invoice.py L2111–2127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2111-L2127) `SalesInvoice.make_internal_transfer_gl_entries`; [selling_settings.json L215–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L215-L220) `<module>`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_tax_calculation_with_multiple_items`, `TestSalesInvoice.test_sales_invoice_with_payable_tax_account`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-acc-sinv-282"></a>

### E-ACC-SINV-282 · Internal tax offset

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Only on internal transfers with nonzero numeric base taxes debit unrealized profit or loss against the customer at invoice cost center. The base debit field takes document taxes while the account amount takes base taxes. The transaction debit also uses the document tax total. No explicit precision is supplied to these numeric conversions.

**Conditions**

- Only on internal transfers with nonzero numeric base taxes debit unrealized profit or loss against the customer at invoice cost center.
- The base debit field takes document taxes while the account amount takes base taxes.

**Steps**

1. Only on internal transfers with nonzero numeric base taxes debit unrealized profit or loss against the customer at invoice cost center.
2. The base debit field takes document taxes while the account amount takes base taxes.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Unrealized profit or loss | Tax credits | Document tax total for debit and transaction amount, base tax total for account currency. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2111–2127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2111-L2127) `SalesInvoice.make_internal_transfer_gl_entries`

**Tests cited** `TestSalesInvoice.test_internal_transfer_gl_entry`, `TestSalesInvoice.test_internal_transfer_gl_precision_issues`

---

<a id="e-acc-sinv-283"></a>

### E-ACC-SINV-283 · Income posting basis

`calculation` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Include lines with nonzero base net at field precision, fixed assets or enabled discount accounting, skipping internal transfers. Route linked fixed assets separately. Otherwise start at net amounts. With discount accounting, invoice discount and additional discount account use row amounts if no line has a distributed discount, else add the distributed discount. The document addition uses the distributed amount directly. The converted addition is rounded at the distributed discount field precision before adding it to base net.

**Conditions**

- Otherwise start at net amounts.
- With discount accounting, invoice discount and additional discount account use row amounts if no line has a distributed discount, else add the distributed discount.

**Steps**

1. Include lines with nonzero base net at field precision, fixed assets or enabled discount accounting, skipping internal transfers.
2. Route linked fixed assets separately.
3. Otherwise start at net amounts.
4. With discount accounting, invoice discount and additional discount account use row amounts if no line has a distributed discount, else add the distributed discount.

**Settings**

- Selling Settings `enable_discount_accounting` activates discount restoration.

**Formula**

Adjusted net equals net plus distributed discount. Add discount times conversion rate rounded at distributed discount precision to base net.

**Evidence** [sales_invoice.py L2129–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2129-L2152) `SalesInvoice.make_item_gl_entries`; [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`

**Tests cited** `TestSalesInvoice.test_sales_invoice_with_discount_accounting_enabled`, `TestSalesInvoice.test_additional_discount_for_sales_invoice_with_discount_accounting_enabled`

---

<a id="e-acc-sinv-284"></a>

### E-ACC-SINV-284 · Split deferred discounts

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

For deferred lines routed to the deferred account, if numeric calculated base differs from base net and historical deferred discount reversal does not apply, credit only net to deferral and the difference to income. Otherwise retain the single selected credit. Use the amounts from [E-ACC-SINV-283](/kb/rules/e-acc-sinv-3/#e-acc-sinv-283). The customer reference on those credits does not create a debit. [E-ACC-SINV-280](/kb/rules/e-acc-sinv-3/#e-acc-sinv-280) independently checks the selected document total and transfer status.

**Conditions**

- Exclude internal transfers and separately handled linked fixed assets. Require nonzero precision-rounded base net, a fixed asset flag or enabled discount accounting.
- Restoration requires enabled discount accounting, a discount and an additional discount account.
- Only enabled deferral to the deferred account with a base difference and no historical deferred reversal splits the credit.

**Steps**

1. For deferred lines routed to the deferred account, if numeric calculated base differs from base net and historical deferred discount reversal does not apply, credit only net to deferral and the difference to income.
2. Otherwise retain the single selected credit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The separate receivable debit requires a nonzero selected document total outside internal transfers. | Deferred revenue and item income | Net in each currency plus residual calculated amount less net in that currency. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2152–2167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2152-L2167) `SalesInvoice.make_item_gl_entries`; [sales_invoice.py L2038–2057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2038-L2057) `SalesInvoice.make_customer_gl_entry`; [sales_invoice.py L2129–2151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2129-L2151) `SalesInvoice.make_item_gl_entries`; [sales_invoice.py L2169–2194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2169-L2194) `SalesInvoice.make_item_gl_entries`; [sales_invoice.py L2200–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2200-L2221) `SalesInvoice.get_item_income_account`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`

**Tests cited** `TestSalesInvoice.test_deferred_revenue_with_discount_accounting`, `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

---

<a id="e-acc-sinv-285"></a>

### E-ACC-SINV-285 · Revenue line dimensions

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Credit each computed component, which can be net, discount-restored, or a separate discount difference, to its selected income or deferred account against the customer. Identify the item only on deferred returns. Use row center and row or header project. Round base and document components at their respective net precisions and select by account currency. If deferral is enabled, the selected account is deferred, calculated base differs from base net and historical deferred discount reversal is off, split net to deferral and the difference to income. Otherwise make one credit. The customer leg is created separately only for a nonzero selected total outside internal transfers.

**Conditions**

- Exclude internal transfers and separately handled linked fixed assets. Require nonzero precision-rounded base net, a fixed asset flag or enabled discount accounting.
- Restoration requires enabled discount accounting, a discount and an additional discount account.
- Only enabled deferral to the deferred account with a base difference and no historical deferred reversal splits the credit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The separate receivable debit requires a nonzero selected document total outside internal transfers. | Ordinary or deferred revenue, with any separated difference in ordinary income. | Signed net, restored or difference component in base and document currencies. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2169–2194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2169-L2194) `SalesInvoice.make_item_gl_entries`; [sales_invoice.py L2129–2168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2129-L2168) `SalesInvoice.make_item_gl_entries`; [sales_invoice.py L2200–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2200-L2212) `SalesInvoice.get_item_income_account`; [sales_invoice.py L2214–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2214-L2221) `SalesInvoice.reverses_discount_in_deferred_revenue`; [sales_invoice.py L2038–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2038-L2078) `SalesInvoice.make_customer_gl_entry`; [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_sales_invoice_gl_entry_without_perpetual_inventory`, `TestSalesInvoice.test_multi_currency_gle`, `TestSalesInvoice.test_deferred_revenue`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-286"></a>

### E-ACC-SINV-286 · Perpetual inventory postings

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Append inherited inventory ledger entries only with integer stock update enabled and company perpetual inventory. This occurs after the income loop. For each matched active stock entry, append a debit to inventory for its signed change in value at account debit precision and an equal opposite debit to expense or target inventory. Internal transfers have a separate residual check.

**Conditions**

- Append inherited inventory ledger entries only with integer stock update enabled and company perpetual inventory.
- This occurs after the income loop.

**Steps**

1. Append inherited inventory ledger entries only with integer stock update enabled and company perpetual inventory.
2. This occurs after the income loop.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for a gain in value, expense or destination for a loss | Expense or destination for a gain in value, inventory for a loss | Per stock ledger row, round signed value difference at ledger account debit precision. | Reverse with the invoice. |

**Evidence** [sales_invoice.py L2196–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2196-L2198) `SalesInvoice.make_item_gl_entries`; [stock_controller.py L1011–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1085) `StockController.get_gl_entries`; [stock_controller.py L1234–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1237) `StockController.get_debit_field_precision`; [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`

**Tests cited** `TestSalesInvoice.test_pos_gl_entry_with_perpetual_inventory`, `TestSalesInvoice.test_sales_invoice_gl_entry_with_perpetual_inventory_no_item_code`, `TestSalesInvoice.test_sales_invoice_gl_entry_with_perpetual_inventory_non_stock_item`, `TestSalesInvoice.test_internal_transfer_gl_entry`

---

<a id="e-acc-sinv-287"></a>

### E-ACC-SINV-287 · Choose deferred destination

`defaulting` · trigger `called-by:SalesInvoice.make_item_gl_entries` · applies to Sales Invoice · confidence high

Use ordinary income without deferral and deferred account on deferred nonreturns. A deferred return needs original invoice and original line references and membership in the deferred return set to use the deferred account. Compute the set if not supplied. Otherwise use ordinary income.

**Conditions**

- Use ordinary income without deferral and deferred account on deferred nonreturns.
- Compute the set if not supplied.
- Otherwise use ordinary income.

**Steps**

1. Use ordinary income without deferral and deferred account on deferred nonreturns.
2. A deferred return needs original invoice and original line references and membership in the deferred return set to use the deferred account.
3. Compute the set if not supplied.
4. Otherwise use ordinary income.

**Evidence** [sales_invoice.py L2200–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2200-L2212) `SalesInvoice.get_item_income_account`

**Tests cited** `TestSalesInvoice.test_deferred_revenue`, `TestSalesInvoice.test_credit_note_for_unrecognized_deferred_revenue`, `TestSalesInvoice.test_credit_note_after_deferred_revenue_recognition`

---

<a id="e-acc-sinv-288"></a>

### E-ACC-SINV-288 · Detect historic deferred discount treatment

`calculation` · trigger `called-by:SalesInvoice.make_item_gl_entries` · applies to Sales Invoice · confidence high

Only returns routed to a deferred account can reverse a discount there. Group the original invoice’s deferred base net sums by account and compare to active GL credits less debits by account for that voucher. Select positive excess after rounding to the first original item’s base net precision. No deferred rows yields an empty set. The cached result is the set of qualifying accounts. The net sums are local to the first calculation.

**Conditions**

- Only returns routed to a deferred account can reverse a discount there.
- Select positive excess after rounding to the first original item’s base net precision.

**Formula**

Excess equals summed credit minus debit minus summed deferred base net.

**Evidence** [sales_invoice.py L2214–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2214-L2221) `SalesInvoice.reverses_discount_in_deferred_revenue`; [sales_invoice.py L2223–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2223-L2257) `SalesInvoice.get_deferred_accounts_with_discount`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

---

<a id="e-acc-sinv-289"></a>

### E-ACC-SINV-289 · Preserve deferred return postings

`state` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Only linked returns with deferred lines referencing sale items proceed. Lock the original sale for update. Keep each return line already represented by its detail key and deferred account in this return’s active ledger. Skip further recognition work if all qualify.

**Conditions**

- Only linked returns with deferred lines referencing sale items proceed.
- Skip further recognition work if all qualify.

**Steps**

1. Only linked returns with deferred lines referencing sale items proceed.
2. Lock the original sale for update.
3. Keep each return line already represented by its detail key and deferred account in this return’s active ledger.
4. Skip further recognition work if all qualify.

**Evidence** [sales_invoice.py L2259–2282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2259-L2282) `SalesInvoice.get_deferred_return_items`

**Tests cited** `TestSalesInvoice.test_credit_note_for_unrecognized_deferred_revenue`, `TestSalesInvoice.test_deferred_return_account_queries`

---

<a id="e-acc-sinv-290"></a>

### E-ACC-SINV-290 · Recognition test for other credits

`calculation` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

For remaining lines require a deferred original with identical deferred account and no booked value in either currency. Sum matching company, invoice, detail and account debits from active GL and journal rows whose parent status is below 2, including drafts. Count only each detail’s own deferred account.

**Conditions**

- For remaining lines require a deferred original with identical deferred account and no booked value in either currency.
- Count only each detail’s own deferred account.

**Steps**

1. For remaining lines require a deferred original with identical deferred account and no booked value in either currency.
2. Sum matching company, invoice, detail and account debits from active GL and journal rows whose parent status is below 2, including drafts.
3. Count only each detail’s own deferred account.

**Formula**

Booked pair equals summed debits and summed account-currency debits, substituting ordinary debits for the latter when document and company currencies agree.

**Evidence** [sales_invoice.py L2284–2302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2284-L2302) `SalesInvoice.get_deferred_return_items`; [deferred_revenue.py L283–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L356) `get_already_booked_amounts`

**Tests cited** `TestSalesInvoice.test_credit_note_for_unrecognized_deferred_revenue`, `TestSalesInvoice.test_credit_note_after_deferred_revenue_recognition`, `TestSalesInvoice.test_deferred_return_account_queries`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-291"></a>

### E-ACC-SINV-291 · Asset accounting inputs

`calculation` · trigger `called-by:SalesInvoice.make_item_gl_entries` · applies to Sales Invoice · confidence high

Pass the cached asset, base net proceeds, book, invoice identity and date to regain for returns and disposal for sales. Use stored values only for nonzero stored gross, else current book values. Round gross less depreciated value at asset net purchase precision. Require a category fixed asset account. For depreciable categories require accumulated depreciation and expense accounts with company fallback. Require company disposal account and depreciation center before preferring the asset center. Sales credit gross and debit nonzero accumulated depreciation. Returns debit gross and credit accumulated depreciation even if zero. Post nonzero sale proceeds less book value, or absolute book value less absolute return proceeds, as a disposal credit if positive or debit if negative. Mark every row against the customer.

**Conditions**

- The noninternal invoice row is a fixed asset with an asset link.
- A nonzero numeric stored gross selects the stored pair.
- Only depreciable categories require depreciation accounts. Both company disposal defaults are always required.

**Refused when**

- Missing category fixed asset account requires category setup.
- Missing accumulated depreciation or expense account after fallback requires category or company setup.
- A missing company disposal account requires gain or loss setup.
- A missing company depreciation center blocks the operation even with an asset center.

**Formula**

Accumulated depreciation equals gross asset value minus depreciated value rounded to asset net purchase precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accumulated depreciation and any disposal loss | Fixed asset gross and any disposal gain | On sale base and account amounts coincide for gross, accumulated depreciation and gain or loss. | Cancel through voucher reversal. |
| general | Fixed asset and any disposal loss | Accumulated depreciation and any disposal gain | Base and account amounts coincide. | Cancel through voucher reversal. |

**Evidence** [sales_invoice.py L2304–2331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2304-L2331) `SalesInvoice.get_gl_entries_for_fixed_asset`; [depreciation.py L740–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L740-L763) `get_asset_details`; [sales_invoice.py L2135–2147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2135-L2147) `SalesInvoice.make_item_gl_entries`; [sales_invoice.py L3954–3962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3954-L3962) `get_stored_asset_disposal_values`; [depreciation.py L616–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L616-L673) `get_gl_entries_on_asset_regain`; [depreciation.py L676–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L676-L737) `get_gl_entries_on_asset_disposal`; [depreciation.py L766–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L766-L771) `get_asset_disposal_values`; [depreciation.py L796–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L796-L839) `get_depreciation_accounts`; [depreciation.py L842–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L842-L860) `get_profit_gl_entries`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-292"></a>

### E-ACC-SINV-292 · Asset disposal

`posting` · trigger `called-by:SalesInvoice.make_item_gl_entries` · applies to Sales Invoice · confidence high

On sale credit gross asset value and debit accumulated depreciation when nonzero. Post the nonzero difference of base net proceeds less depreciated value as a disposal credit for gain or a debit for loss at absolute value. Use today if the posting date is missing. Stamp the provided voucher identity on every generated row when both type and number are supplied.

**Conditions**

- On sale credit gross asset value and debit accumulated depreciation when nonzero.

**Steps**

1. On sale credit gross asset value and debit accumulated depreciation when nonzero.
2. Post the nonzero difference of base net proceeds less depreciated value as a disposal credit for gain or a debit for loss at absolute value.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accumulated depreciation and any disposal loss | Fixed asset gross and any disposal gain | On sale base and account amounts coincide for gross, accumulated depreciation and gain or loss. | Cancel through voucher reversal. |

**Evidence** [sales_invoice.py L2318–2331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2318-L2331) `SalesInvoice.get_gl_entries_for_fixed_asset`; [depreciation.py L676–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L676-L737) `get_gl_entries_on_asset_disposal`; [depreciation.py L842–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L842-L860) `get_profit_gl_entries`

**Tests cited** `TestSalesInvoice.test_asset_depreciation_on_sale_with_pro_rata`, `TestSalesInvoice.test_asset_depreciation_on_sale_without_pro_rata`

---

<a id="e-acc-sinv-293"></a>

### E-ACC-SINV-293 · Asset regain

`posting` · trigger `called-by:SalesInvoice.make_item_gl_entries` · applies to Sales Invoice · confidence high

On return debit gross asset value and credit accumulated depreciation. Compute absolute depreciated value less absolute sale amount and post a positive result as disposal credit, a negative result as absolute debit and zero as nothing. Use today if the posting date is missing. Stamp the provided voucher identity on every generated row when both type and number are supplied.

**Conditions**

- The asset accounting operation concerns a return.

**Steps**

1. On return debit gross asset value and credit accumulated depreciation.
2. Compute absolute depreciated value less absolute sale amount and post a positive result as disposal credit, a negative result as absolute debit and zero as nothing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Fixed asset and any disposal loss | Accumulated depreciation and any disposal gain | Base and account amounts coincide. | Cancel through voucher reversal. |

**Evidence** [sales_invoice.py L2304–2317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2304-L2317) `SalesInvoice.get_gl_entries_for_fixed_asset`; [depreciation.py L616–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L616-L673) `get_gl_entries_on_asset_regain`; [depreciation.py L842–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L842-L860) `get_profit_gl_entries`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

---

<a id="e-acc-sinv-295"></a>

### E-ACC-SINV-295 · Net conversion precision

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Resolve rounding defaults using Purchase Invoice as voucher type even for this sale. Debit the rounding account against customer only for nonzero precision loss. Use the returned cost center if company default is forced, otherwise invoice center first. Resolve the company account or expense fallback and center before testing the difference. Unless forced, a same-named stored purchase invoice can supply the center. Missing configuration can therefore fail even at zero loss.

**Conditions**

- Debit the rounding account against customer only for nonzero precision loss.
- Use the returned cost center if company default is forced, otherwise invoice center first.

**Steps**

1. Resolve rounding defaults using Purchase Invoice as voucher type even for this sale.
2. Debit the rounding account against customer only for nonzero precision loss.
3. Use the returned cost center if company default is forced, otherwise invoice center first.

**Settings**

- Company `round_off_account`, `default_expense_account`, `round_off_cost_center` and `round_off_for_opening` supply destinations.

**Refused when**

- No resolved account requires company round-off setup.
- No resolved center requires company round-off center setup.

**Formula**

Subtract the product of document net total and conversion rate, rounded at document net precision, from base net total.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Rounding account | Conversion residual | Signed base precision loss. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2021–2021](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2021-L2021) `SalesInvoice.get_gl_entries`; [accounts_controller.py L2086–2115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2115) `AccountsController.make_precision_loss_gl_entry`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`

**Tests cited** `TestSalesInvoice.test_ledger_entries_on_opening_invoice_with_rounding_loss_by_inclusive_tax`

---

<a id="e-acc-sinv-296"></a>

### E-ACC-SINV-296 · Line discount pair

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

With discount accounting and a line discount and account, debit that account and credit item income or the historic deferred account when reversing there. Use item center and project, with header project fallback only on credit. Tag deferred return credit with item name. Calculate the transaction and base amounts separately from the unrounded unit discount times signed quantity, multiplying by the exchange rate only for base and rounding both at unit discount precision. Both entries name the customer as the opposing party.

**Conditions**

- With discount accounting and a line discount and account, debit that account and credit item income or the historic deferred account when reversing there.
- Use item center and project, with header project fallback only on credit.

**Steps**

1. With discount accounting and a line discount and account, debit that account and credit item income or the historic deferred account when reversing there.
2. Use item center and project, with header project fallback only on credit.
3. Tag deferred return credit with item name.

**Settings**

- Selling Settings `enable_discount_accounting` enables the pair.

**Formula**

Discount equals unit discount times quantity. Round this and its product with conversion rate separately at line discount precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item discount account | Item income or deferred revenue | Signed converted base and document discount. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2022–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2022-L2022) `SalesInvoice.get_gl_entries`; [accounts_controller.py L2529–2586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2586) `AccountsController.make_discount_gl_entries`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`, `TestSalesInvoice.test_sales_invoice_with_discount_accounting_enabled`

---

<a id="e-acc-sinv-297"></a>

### E-ACC-SINV-297 · Additional discount debit

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Require both a discount amount and an additional discount account. If Selling Settings enables discount accounting or cash/nontrade treatment applies, debit that account by the base discount against the customer using the invoice or default company center. This step appends only the debit. Restoring item amounts requires discount accounting, and restoring tax also requires Grand Total basis.

**Conditions**

- Generate entries when no nonempty batch was supplied to invoice accounting.
- Require an additional account, a discount amount and either enabled discount accounting or cash or nontrade treatment.

**Settings**

- Selling Settings `enable_discount_accounting` defaults off.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Additional discount account | This step creates no credit. Item and tax restoration have separate conditions. | Base discount amount against customer. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2022–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2022-L2022) `SalesInvoice.get_gl_entries`; [accounts_controller.py L2529–2532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2532) `AccountsController.make_discount_gl_entries`; [accounts_controller.py L2588–2603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2588-L2603) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L1972–1973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1972-L1973) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2009–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2009-L2022) `SalesInvoice.get_gl_entries`; [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`; [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`; [selling_settings.json L215–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L215-L220) `<module>`

**Tests cited** `TestSalesInvoice.test_discount_amount_gl_entry`, `TestSalesInvoice.test_additional_discount_for_sales_invoice_with_discount_accounting_enabled`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-acc-sinv-298"></a>

### E-ACC-SINV-298 · Reward redemption posting

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

With redemption enabled and integer points nonzero credit the customer receivable against the original on returns or this invoice otherwise. Debit redemption expense using invoice center or redemption center. Supply the same loyalty amount for base and transaction sides without explicit conversion. The customer credit uses the invoice center. A standalone return supplies its empty original reference without a fallback.

**Conditions**

- With redemption enabled and integer points nonzero credit the customer receivable against the original on returns or this invoice otherwise.
- Supply the same loyalty amount for base and transaction sides without explicit conversion.

**Steps**

1. With redemption enabled and integer points nonzero credit the customer receivable against the original on returns or this invoice otherwise.
2. Debit redemption expense using invoice center or redemption center.
3. Supply the same loyalty amount for base and transaction sides without explicit conversion.

**Edge cases**

- The posting condition does not look at `is_consolidated`, so it depends only on the redemption flag and the points.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Loyalty redemption account | Customer receivable | Loyalty amount on both sides. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2342–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2342-L2374) `SalesInvoice.make_loyalty_point_redemption_gle`; [sales_invoice.py L651–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L651-L652) `SalesInvoice.on_submit`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_posts_redeemed_loyalty_amount`, `TestSalesInvoice.test_loyalty_points_redemption_with_shopping_cart`

---

<a id="e-acc-sinv-299"></a>

### E-ACC-SINV-299 · POS tender pair

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Only for POS subtract base change from the selected payment’s base amount by row identity. Skip zero resulting base amounts. Credit customer and debit the mode account at invoice center. Reference this voucher except linked returns not updating themselves reference the original. Each company-currency account uses adjusted base while foreign and transaction amounts keep the original payment amount. Without a selected row append separate change entries.

**Conditions**

- Only for POS subtract base change from the selected payment’s base amount by row identity.
- Skip zero resulting base amounts.
- Reference this voucher except linked returns not updating themselves reference the original.
- Each company-currency account uses adjusted base while foreign and transaction amounts keep the original payment amount.
- Without a selected row append separate change entries.

**Steps**

1. Only for POS subtract base change from the selected payment’s base amount by row identity.
2. Skip zero resulting base amounts.
3. Credit customer and debit the mode account at invoice center.
4. Reference this voucher except linked returns not updating themselves reference the original.
5. Each company-currency account uses adjusted base while foreign and transaction amounts keep the original payment amount.
6. Without a selected row append separate change entries.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Mode cash or bank | Customer receivable | Signed base tender adjusted once, original transaction tender. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2376–2431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2376-L2431) `SalesInvoice.make_pos_gl_entries`

**Tests cited** `TestSalesInvoice.test_pos_gl_entry_with_perpetual_inventory`, `TestSalesInvoice.test_pos_returns_with_repayment`, `TestSalesInvoice.test_pos_with_no_gl_entry_for_change_amount`, `TestSalesInvoice.test_pos_change_amount_multi_currency_gl_entry`, `TestSalesInvoice.test_pos_returns_with_party_account_currency`, `TestSalesInvoice.test_ledger_entries_of_return_pos_invoice`

---

<a id="e-acc-sinv-300"></a>

### E-ACC-SINV-300 · Net or separate change

`defaulting` · trigger `called-by:SalesInvoice.make_pos_gl_entries` · applies to Sales Invoice · confidence high

When separate posting is enabled select no tender for netting. Otherwise use the first payment matching the change account regardless of mode type, or none if unmatched. Even with a zero change, the first account match suppresses the separate change path.

**Conditions**

- When separate posting is enabled select no tender for netting.
- Otherwise use the first payment matching the change account regardless of mode type, or none if unmatched.

**Steps**

1. When separate posting is enabled select no tender for netting.
2. Otherwise use the first payment matching the change account regardless of mode type, or none if unmatched.

**Settings**

- POS Settings `post_change_gl_entries` forces separate entries.

**Evidence** [sales_invoice.py L2433–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2433-L2440) `SalesInvoice.get_payment_to_net_change_from`; [sales_invoice.py L2376–2385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2376-L2385) `SalesInvoice.make_pos_gl_entries`; [sales_invoice.py L2430–2431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2430-L2431) `SalesInvoice.make_pos_gl_entries`

**Tests cited** `TestSalesInvoice.test_pos_with_no_gl_entry_for_change_amount`, `TestSalesInvoice.test_pos_change_amount_multi_currency_gl_entry`

---

<a id="e-acc-sinv-301"></a>

### E-ACC-SINV-301 · Return change separately

`posting` · trigger `called-by:SalesInvoice.make_pos_gl_entries` · applies to Sales Invoice · confidence high

No change yields no rows. Otherwise debit customer with project and cost center and credit change account with cost center. Apply to original for linked returns and current voucher otherwise. Use base change for company-currency debtor and document change for foreign debtor and transaction amounts. This separate pair is requested only on payment-inclusive invoices with no selected netting row. The account credit supplies no explicit account-currency amount.

**Conditions**

- Otherwise debit customer with project and cost center and credit change account with cost center.
- Apply to original for linked returns and current voucher otherwise.

**Steps**

1. No change yields no rows.
2. Otherwise debit customer with project and cost center and credit change account with cost center.
3. Apply to original for linked returns and current voucher otherwise.
4. Use base change for company-currency debtor and document change for foreign debtor and transaction amounts.

**Refused when**

- Missing destination requires a change account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customer receivable | Change account | Base change and corresponding transaction change. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2442–2481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2442-L2481) `SalesInvoice.get_gle_for_change_amount`; [sales_invoice.py L2376–2379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2376-L2379) `SalesInvoice.make_pos_gl_entries`; [sales_invoice.py L2430–2431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2430-L2431) `SalesInvoice.make_pos_gl_entries`

**Tests cited** `TestSalesInvoice.test_pos_change_amount`, `TestSalesInvoice.test_pos_change_amount_multi_currency_gl_entry`, `TestSalesInvoice.test_pos_change_account_edited_after_submit`

---

<a id="e-acc-sinv-302"></a>

### E-ACC-SINV-302 · POS write-off

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Only with POS, write-off account and nonzero write-off at field precision credit customer against original on returns or self otherwise and debit write-off. Credit carries project and invoice center. Debit prefers invoice, write-off then company cost center. Round each currency to its field precision and select base for company-currency accounts and document value otherwise.

**Conditions**

- Only with POS, write-off account and nonzero write-off at field precision credit customer against original on returns or self otherwise and debit write-off.
- Round each currency to its field precision and select base for company-currency accounts and document value otherwise.

**Steps**

1. Only with POS, write-off account and nonzero write-off at field precision credit customer against original on returns or self otherwise and debit write-off.
2. Credit carries project and invoice center.
3. Debit prefers invoice, write-off then company cost center.
4. Round each currency to its field precision and select base for company-currency accounts and document value otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Write-off account | Customer receivable | Rounded base write-off and document write-off in transaction currency. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2483–2537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2483-L2537) `SalesInvoice.make_write_off_gl_entry`

**Tests cited** `TestSalesInvoice.test_auto_write_off_amount`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_keeps_pos_invoice_write_off`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-303"></a>

### E-ACC-SINV-303 · Rounding destinations

`defaulting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Fetch company round-off account, center and opening account. Fall back to default expense account. Unless company center is forced, prefer persisted voucher center when the type supports it and the value exists.

**Conditions**

- Unless company center is forced, prefer persisted voucher center when the type supports it and the value exists.

**Steps**

1. Fetch company round-off account, center and opening account.
2. Fall back to default expense account.
3. Unless company center is forced, prefer persisted voucher center when the type supports it and the value exists.

**Settings**

- Company `round_off_account`, `default_expense_account`, `round_off_cost_center` and `round_off_for_opening` supply destinations.

**Refused when**

- No resolved account requires company round-off setup.
- No resolved center requires company round-off center setup.

**Evidence** [sales_invoice.py L2545–2551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2545-L2551) `SalesInvoice.make_gle_for_rounding_adjustment`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`

**Tests cited** `TestSalesInvoice.test_opening_invoice_with_rounding_adjustment`

---

<a id="e-acc-sinv-304"></a>

### E-ACC-SINV-304 · Rounding credit

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

For nonzero precision-rounded adjustment and truthy base adjustment outside internal transfers, require a company round-off account or default expense account and a resolvable center. Unless company round-off center is forced, the stored invoice center can override it. Opening Yes then requires the separate opening account or a change to disable rounded totals. Credit against customer with each amount at its own precision, using base for company accounts and document amount for foreign accounts and transaction. Use the forced company center or prefer the current invoice center over the resolved center. The separate customer leg also requires a nonzero selected total.

**Conditions**

- Require nonzero document adjustment at field precision, truthy base adjustment and no internal transfer.
- Ordinary account and center resolution precedes the opening override. Only opening Yes requires the special account.

**Settings**

- Company `round_off_account`, `default_expense_account`, `round_off_cost_center` and `round_off_for_opening` supply destinations.
- The invoice flag `use_company_roundoff_cost_center` forces the company center.

**Refused when**

- No resolved account requires company round-off setup.
- No resolved center requires company round-off center setup.
- An opening adjustment without its special account requires configuring it or disabling rounded totals.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The separate receivable debit requires a nonzero selected document total outside internal transfers. | Selected rounding account | Signed base adjustment, using document adjustment for foreign account and transaction amounts. | Reverse with invoice. |

**Evidence** [sales_invoice.py L2539–2590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2539-L2590) `SalesInvoice.make_gle_for_rounding_adjustment`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`; [sales_invoice.py L2038–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2038-L2078) `SalesInvoice.make_customer_gl_entry`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_rounding_adjustment`, `TestSalesInvoice.test_rounding_adjustment_in_foreign_currency`, `TestSalesInvoice.test_validation_on_opening_invoice_with_rounding`, `TestSalesInvoice.test_opening_invoice_with_rounding_adjustment`, `TestSalesInvoice.test_rounding_validation_for_opening_with_inclusive_tax`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-305"></a>

### E-ACC-SINV-305 · Recalculate delivery billing

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Skip returns with delivery billing update disabled. For each delivery detail sum amounts of submitted sales items with that detail, defaulting to zero. Write billed amount respecting the modification flag. For rows with order detail alone invoke order-based refresh. Recompute billing percentage once per affected note reusing its document. This direct sum does not filter other submitted credits by their delivery update choice. The modification flag defaults on.

**Conditions**

- Skip returns with delivery billing update disabled.
- For each delivery detail sum amounts of submitted sales items with that detail, defaulting to zero.

**Steps**

1. Skip returns with delivery billing update disabled.
2. For each delivery detail sum amounts of submitted sales items with that detail, defaulting to zero.
3. Write billed amount respecting the modification flag.
4. For rows with order detail alone invoke order-based refresh.
5. Recompute billing percentage once per affected note reusing its document.

**Settings**

- The `update_billed_amount_in_delivery_note` choice gates returns.

**Formula**

Detail billed amount equals the sum of submitted linked amounts.

**Evidence** [sales_invoice.py L2592–2628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2592-L2628) `SalesInvoice.update_billing_status_in_dn`

**Tests cited** `TestSalesInvoice.test_over_billing_case_against_delivery_note`

---

<a id="e-acc-sinv-306"></a>

### E-ACC-SINV-306 · Refresh sibling returns

`state` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Unless a return suppresses delivery billing changes, find distinct notes with submitted lines for the same order details. Refresh return billing percentages over the union with directly affected notes, identifying those already updated. Only submitted returns linked to those originals and outside the updated set qualify. Skip empty sets, otherwise share one settlement calculation and refresh without changing modification timestamps.

**Conditions**

- Unless a return suppresses delivery billing changes, find distinct notes with submitted lines for the same order details.

**Steps**

1. Unless a return suppresses delivery billing changes, find distinct notes with submitted lines for the same order details.
2. Refresh return billing percentages over the union with directly affected notes, identifying those already updated.

**Evidence** [sales_invoice.py L2592–2594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2592-L2594) `SalesInvoice.update_billing_status_in_dn`; [sales_invoice.py L2630–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2630-L2640) `SalesInvoice.update_billing_status_in_dn`; [delivery_note.py L1177–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1177-L1201) `update_billing_percentage_of_returns`

---

<a id="e-acc-sinv-307"></a>

### E-ACC-SINV-307 · Recurring invoice reset

`automation` · trigger `on_recurring` · applies to Sales Invoice · confidence high

When Auto Repeat creates an invoice from a reference invoice, the inherited step first refreshes the exchange rates of the new document. The invoice then copies `write_off_amount`, the customer purchase order number (`po_no`) and `payment_terms_template` from the reference, clears `due_date` so the schedule is rebuilt from the template against the new posting date, and shifts the item service dates.

**Evidence** [sales_invoice.py L2642–2649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2642-L2649) `SalesInvoice.on_recurring`; [accounts_controller.py L1322–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1322-L1330) `AccountsController.on_recurring`

**Tests cited** `TestSalesInvoice.test_on_recurring_keeps_terms_and_shifts_service_dates`, `TestSalesInvoice.test_on_recurring_refreshes_exchange_rate`

---

<a id="e-acc-sinv-308"></a>

### E-ACC-SINV-308 · Recurring service period

`calculation` · trigger `on_recurring` · applies to Sales Invoice · confidence high

Require both bounds on source and target. Pair items strictly by position and shift populated service dates. Map the old period end directly to the new end. For frequencies outside the month map add the period start day difference. Otherwise shift by whole months, preserve month ends and cap dates earlier than the old end at the new end. If resulting end precedes start replace it with the day after the new period end. Monthly, Quarterly, Half-yearly and Yearly are the month-based frequencies.

**Conditions**

- Require both bounds on source and target.
- Otherwise shift by whole months, preserve month ends and cap dates earlier than the old end at the new end.
- If resulting end precedes start replace it with the day after the new period end.

**Steps**

1. Require both bounds on source and target.
2. Pair items strictly by position and shift populated service dates.
3. Map the old period end directly to the new end.
4. For frequencies outside the month map add the period start day difference.
5. Otherwise shift by whole months, preserve month ends and cap dates earlier than the old end at the new end.
6. If resulting end precedes start replace it with the day after the new period end.

**Refused when**

- Different item counts fail strict pairing.

**Formula**

Month offset equals year difference times 12 plus month difference between period starts.

**Evidence** [sales_invoice.py L2649–2649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2649-L2649) `SalesInvoice.on_recurring`; [accounts_controller.py L840–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L840-L886) `AccountsController.shift_service_dates`; [auto_repeat.py L31–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L31) `<module>`

**Tests cited** `TestSalesInvoice.test_on_recurring_keeps_terms_and_shifts_service_dates`, `TestSalesInvoice.test_on_recurring_keeps_service_dates_in_shorter_period`, `TestSalesInvoice.test_on_recurring_keeps_service_dates_after_period_end_ordered`, `TestSalesInvoice.test_on_recurring_keeps_short_service_range_after_period_end`, `TestSalesInvoice.test_on_recurring_keeps_service_end_at_month_end`

---

<a id="e-acc-sinv-309"></a>

### E-ACC-SINV-309 · Project refresh scope

`state` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Take distinct populated item projects plus the header project if absent. For each load the project, refresh billed amount then gross margin and persist directly. Only the Each Transaction preference runs this pass on submission and cancellation. Combine signed base net amounts of submitted rows explicitly naming the project with those having blank or null project on submitted invoices naming it. Subtract costing, purchases and consumed material costs from billed amount for gross margin and divide margin by billed amount times one hundred for the percentage, using zero for a false denominator.

**Conditions**

- The frequency is Each Transaction and a header or row project exists.

**Steps**

1. Take distinct populated item projects plus the header project if absent.
2. For each load the project, refresh billed amount then gross margin and persist directly.

**Settings**

- Selling Settings `sales_update_frequency` defaults to Daily.

**Formula**

Gross margin percentage equals 100 times gross margin divided by billed amount when that amount is truthy and zero otherwise.

**Evidence** [sales_invoice.py L2651–2660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2651-L2660) `SalesInvoice.update_project`; [sales_invoice.py L631–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L631-L633) `SalesInvoice.on_submit`; [sales_invoice.py L772–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L772-L774) `SalesInvoice.on_cancel`; [selling_settings.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L122-L128) `<module>`; [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [project.py L423–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L423-L424) `Project.update_billed_amount`; [queries.py L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L63-L71) `ProjectCostQueries.billed_amount`; [queries.py L192–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L192-L204) `ProjectCostQueries.billed_items`

**Tests cited** `TestSalesInvoice.test_total_billed_amount`, `TestSalesInvoice.test_total_billed_amount_with_different_projects`, `TestSalesInvoice.test_total_billed_amount_with_cleared_item_project`

---

<a id="e-acc-sinv-310"></a>

### E-ACC-SINV-310 · POS tender signs

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Require nonnegative payment amounts on POS sales and nonpositive amounts on POS returns (`is_return`). Zero passes both comparisons. Each check applies only when `is_pos` is set, walks the payment rows in order and stops validation at the first violating row, naming its row number. These checks run during validation even on consolidated sales.

**Conditions**

- Require nonnegative payment amounts on POS sales and nonpositive amounts on POS returns.

**Refused when**

- A negative sale amount requires a positive payment at the indicated row.
- A positive refund amount requires a negative payment at the indicated row.

**Evidence** [sales_invoice.py L438–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L438-L443) `SalesInvoice.validate`; [sales_invoice.py L2662–2665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2662-L2665) `SalesInvoice.verify_payment_amount_is_positive`; [sales_invoice.py L2667–2670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2667-L2670) `SalesInvoice.verify_payment_amount_is_negative`; [sales_invoice.py L438–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L438-L443) `SalesInvoice.validate`; [sales_invoice.py L438–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L438-L439) `SalesInvoice.validate`; [sales_invoice.py L442–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L442-L443) `SalesInvoice.validate`

**Tests cited** `TestSalesInvoice.test_pos_returns_with_repayment`

---

<a id="e-acc-sinv-311"></a>

### E-ACC-SINV-311 · Earn points net of returns

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Subtract integer loyalty amount from numeric grand total. Ask for customer, company and program terms using that current amount, posting date and inclusion of expired entries. Subtract the absolute summed grand totals of submitted same-type returns referencing this sale, defaulting to zero. Require program terms covering posting date inclusively with an optional end.

**Conditions**

- Require program terms covering posting date inclusively with an optional end.

**Steps**

1. Subtract integer loyalty amount from numeric grand total.
2. Ask for customer, company and program terms using that current amount, posting date and inclusion of expired entries.
3. Subtract the absolute summed grand totals of submitted same-type returns referencing this sale, defaulting to zero.
4. Require program terms covering posting date inclusively with an optional end.

**Formula**

Earned points equal integer conversion of eligible amount divided by collection factor, using divisor one when false.

**Evidence** [sales_invoice.py L2673–2691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2673-L2691) `SalesInvoice.make_loyalty_point_entry`; [sales_invoice.py L2750–2760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2750-L2760) `SalesInvoice.get_returned_amount`

**Tests cited** `TestPOSInvoice.test_loyalty_points`

---

<a id="e-acc-sinv-312"></a>

### E-ACC-SINV-312 · Store reward accrual

`posting` · trigger `on_submit/on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Award on submission with a program for nonreturns, excluding consolidated or reward-suppressed Sales Invoices. A linked return with a program rebuilds its original’s award on submission or cancellation, excluding consolidated Sales Invoices. Require program dates covering posting inclusively, allowing no end date. Compute eligible amount as grand total less integer loyalty amount and the absolute sum of submitted linked same-type return totals. Divide eligible purchase amount by the collection factor or one if falsy and convert to integer. Save the points and eligible amount with company, program, tier, customer, invoice type, name and posting date while bypassing permissions. Add the expiry days to posting date or use 9999-12-31 when duration is falsy. Refresh the customer tier.

**Conditions**

- A program is present and program dates include the posting date.
- A new award requires a nonreturn. Sales Invoice excludes consolidation and suppressed awards.
- A return rebuild requires the original link and excludes consolidated Sales Invoices.

**Formula**

Truncate toward zero after dividing numeric grand total less integer loyalty amount less absolute summed return totals by the collection factor or one.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Program award | Customer points balance | Earned points with eligible purchase amount. | With a program, ordinary sales remove entries subject to redemption checks. Linked returns rebuild the original. Consolidated Sales Invoices skip cleanup. |

**Evidence** [sales_invoice.py L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L95-L95) `<module>`; [sales_invoice.py L2685–2712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2685-L2712) `SalesInvoice.make_loyalty_point_entry`; [sales_invoice.py L639–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L639-L653) `SalesInvoice.on_submit`; [sales_invoice.py L775–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L775-L780) `SalesInvoice.on_cancel`; [pos_invoice.py L247–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L247-L256) `POSInvoice.on_submit`; [pos_invoice.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L304-L309) `POSInvoice.on_cancel`; [sales_invoice.py L2673–2684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2673-L2684) `SalesInvoice.make_loyalty_point_entry`; [sales_invoice.py L2750–2760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2750-L2760) `SalesInvoice.get_returned_amount`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestPOSInvoice.test_loyalty_points`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-313"></a>

### E-ACC-SINV-313 · Protect spent points

`state` · trigger `on_submit/on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Find loyalty rows by invoice name alone. Do nothing when absent. Check only the first row for referencing redemptions. If clear delete every row for that invoice name and refresh tier. There is no ordering, limit, invoice type or company restriction. Report all invoices referencing the first entry if blocked.

**Conditions**

- Do nothing when absent.
- Check only the first row for referencing redemptions.
- If clear delete every row for that invoice name and refresh tier.

**Steps**

1. Find loyalty rows by invoice name alone.
2. Do nothing when absent.
3. Check only the first row for referencing redemptions.
4. If clear delete every row for that invoice name and refresh tier.

**Refused when**

- Redemptions against the first row prevent cancellation until the listed consuming invoices are cancelled.

**Evidence** [sales_invoice.py L2715–2738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2715-L2738) `SalesInvoice.delete_loyalty_point_entry`

**Tests cited** `TestPOSInvoice.test_loyalty_points`

---

<a id="e-acc-sinv-314"></a>

### E-ACC-SINV-314 · Persist customer tier

`state` · trigger `called-by:SalesInvoice.make_loyalty_point_entry` · applies to Sales Invoice, POS Invoice · confidence high

Resolve program details with points for the customer, company and program including expired entries. Directly write the resulting tier name to the customer. Use today as the cutoff and no additional transaction amount. Reuse the first tier even below its threshold, then the last subsequent tier reached in ascending minimum spend order.

**Steps**

1. Resolve program details with points for the customer, company and program including expired entries.
2. Directly write the resulting tier name to the customer.

**Evidence** [sales_invoice.py L2740–2748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2740-L2748) `SalesInvoice.set_loyalty_program_tier`; [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`; [loyalty_program.py L90–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L90-L119) `get_loyalty_program_details_with_points`

**Tests cited** `TestPOSInvoice.test_loyalty_points`

---

<a id="e-acc-sinv-315"></a>

### E-ACC-SINV-315 · Spend points by expiry

`posting` · trigger `on_submit, on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

On submission with redemption and points, excluding consolidated Sales Invoices, spend positive customer, program and company awards by ascending expiry from posting date inclusive, defaulting the date to today. Skip this invoice. Take the lesser of demand and award less signed negative redemptions, without flooring. Save its negative with source tier, expiry and award link and current invoice identity, total and date, bypassing permissions. Stop below one remaining point or at exhaustion. On cancellation of an ordinary sale with a program, block deletion if the first matching entry has redemptions. Otherwise delete all rows matching the invoice name and refresh tier. A linked return instead rebuilds the original award. Consolidated Sales Invoices skip this cleanup. The grouped negative sum has no expiry or posting-date filter and the positive lookup has no posting-date ceiling or expiry tie breaker. The initial lookup uses invoice name alone with no ordering. An empty result skips deletion and tier refresh.

**Conditions**

- Submission requires redemption and nonzero points. Consolidated Sales Invoices skip redemption and cleanup.
- Only positive unexpired awards for this customer, program and company on other invoice names qualify.
- Cancellation cleanup requires a program. A return rebuild also requires an original.

**Refused when**

- Redemptions referencing the first matching entry prevent deletion until the identified redeeming invoices are cancelled.

**Edge cases**

- Subtracting a negative sum increases computed availability. No positive floor is applied here.

**Formula**

Redeemed per award equals the lesser of remaining demand and award points minus the signed sum of negative redemptions referencing that award.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Customer points balance | Redemption against source award | Negative of the calculated points used. | With a program, ordinary sales remove entries subject to redemption checks. Linked returns rebuild the original. Consolidated Sales Invoices skip cleanup. |

**Evidence** [sales_invoice.py L2763–2803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2763-L2803) `SalesInvoice.apply_loyalty_points`; [loyalty_point_entry.py L38–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L38-L52) `get_loyalty_point_entries`; [loyalty_point_entry.py L55–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L55-L66) `get_redemption_details`; [sales_invoice.py L639–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L639-L653) `SalesInvoice.on_submit`; [sales_invoice.py L775–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L775-L780) `SalesInvoice.on_cancel`; [pos_invoice.py L247–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L247-L256) `POSInvoice.on_submit`; [pos_invoice.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L304-L309) `POSInvoice.on_cancel`; [sales_invoice.py L2715–2738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2715-L2738) `SalesInvoice.delete_loyalty_point_entry`

**Tests cited** `TestPOSInvoice.test_loyalty_points_redeemption`, `TestPOSInvoice.test_cross_doctype_loyalty_points_redemption`, `TestSalesInvoice.test_loyalty_points_redemption_with_shopping_cart`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-acc-sinv-316"></a>

### E-ACC-SINV-316 · Avoid repeated coupon consumption

`validation` · trigger `validate/on_submit/on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Exclude returns, debit notes and consolidated Sales Invoices. Count use for empty item lists or any row missing its order or detail. Otherwise join those details to submitted orders matching coupon, customer and company. Count only if some detail does not resolve to the stated order.

**Conditions**

- Otherwise join those details to submitted orders matching coupon, customer and company.
- Count only if some detail does not resolve to the stated order.

**Evidence** [sales_invoice.py L2805–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2805-L2836) `SalesInvoice.counts_coupon_use`; [pos_invoice.py L240–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L240-L241) `POSInvoice.validate`; [pos_invoice.py L268–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L268-L271) `POSInvoice.on_submit`; [pos_invoice.py L314–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L314-L317) `POSInvoice.on_cancel`; [sales_invoice.py L382–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L382-L383) `SalesInvoice.validate`; [sales_invoice.py L636–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L636-L637) `SalesInvoice.on_submit`; [sales_invoice.py L769–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L769-L770) `SalesInvoice.on_cancel`

**Tests cited** `TestPOSInvoice.test_consolidation_does_not_count_coupon_again`, `TestPOSInvoiceMergeLog.test_consolidation_and_return_do_not_consume_coupon_again`

---

<a id="e-acc-sinv-317"></a>

### E-ACC-SINV-317 · Invoice status persistence

`state` · trigger `validate; on_submit of a return (original invoice); ledger outstanding updates (GL Entry, payment ledger); billing and advance payment status updates` · applies to Sales Invoice · confidence high

A status refresh on an unsaved invoice only sets Draft when the invoice is an amendment, and otherwise does nothing. For saved invoices without an explicit status argument a draft gets Draft and a submitted one is derived as in the status priority rules; for a cancelled invoice the word Cancelled is computed but not written to the `status` field (the cancel routine writes it separately). A supplied status argument skips derivation and is not assigned to the field. With the update flag the current `status` is written directly to the database, changing the modification timestamp unless told otherwise.

**Conditions**

- Cancellation sets only the local status parameter.
- A supplied status skips derivation.
- When update is requested store the object’s status respecting `update_modified`.

**Evidence** [sales_invoice.py L2838–2850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2838-L2850) `SalesInvoice.set_status`; [sales_invoice.py L2878–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2878-L2882) `SalesInvoice.set_status`; [sales_invoice.py L658–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L658-L658) `SalesInvoice.on_submit`; [sales_invoice.py L767–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L767-L767) `SalesInvoice.on_cancel`; [gl_entry.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L408-L415) `update_outstanding_amt`; [utils.py L2352–2371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2352-L2371) `update_voucher_outstanding`; [accounts_controller.py L2880–2881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2880-L2881) `AccountsController.set_advance_payment_status`; [status_updater.py L887–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L887-L898) `StatusUpdater.update_billing_status`

**Tests cited** `TestSalesInvoice.test_update_invoice_status`

---

<a id="e-acc-sinv-318"></a>

### E-ACC-SINV-318 · Submitted invoice priority

`state` · trigger `validate and later status refreshes (see E-ACC-SINV-317)` · applies to Sales Invoice · confidence high

With no override round outstanding at its precision. For submitted invoices choose Internal Transfer first then Overdue then Partly Paid for strictly positive outstanding below party total then Unpaid for remaining positive balances due today or later. Next choose Credit Note Issued for a nonreturn with a submitted return, Return for returns, Paid for nonpositive balances and Submitted otherwise. The credit-note lookup tests for a submitted linked return without a separate nonpositive balance requirement.

**Conditions**

- Next choose Credit Note Issued for a nonreturn with a submitted return, Return for returns, Paid for nonpositive balances and Submitted otherwise.

**Steps**

1. With no override round outstanding at its precision.
2. For submitted invoices choose Internal Transfer first then Overdue then Partly Paid for strictly positive outstanding below party total then Unpaid for remaining positive balances due today or later.
3. Next choose Credit Note Issued for a nonreturn with a submitted return, Return for returns, Paid for nonpositive balances and Submitted otherwise.

**Edge cases**

- Submitted is the fallback, for example for a positive balance that is not below the invoice total, has a header due date in the past and is not yet overdue by the payment schedule.

**Evidence** [sales_invoice.py L2844–2869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2844-L2869) `SalesInvoice.set_status`

**Tests cited** `TestSalesInvoice.test_standalone_return_updates_paid_invoice_status`, `TestSalesInvoice.test_internal_transfer_gl_entry`, `TestSalesInvoice.test_payment_statuses`, `TestSalesInvoice.test_update_invoice_status`, `TestSalesInvoice.test_ledger_entries_of_return_pos_invoice`

---

<a id="e-acc-sinv-319"></a>

### E-ACC-SINV-319 · Discounted status suffix

`state` · trigger `validate` · applies to Sales Invoice · confidence high

For Unpaid, Partly Paid or Overdue marked discounted append and Discounted only for Disbursed financing. Search submitted discounting records joined through invoice references for Disbursed or Settled. Disbursed takes precedence over Settled and no match returns null.

**Conditions**

- For Unpaid, Partly Paid or Overdue marked discounted append and Discounted only for Disbursed financing.

**Steps**

1. For Unpaid, Partly Paid or Overdue marked discounted append and Discounted only for Disbursed financing.
2. Search submitted discounting records joined through invoice references for Disbursed or Settled.
3. Disbursed takes precedence over Settled and no match returns null.

**Evidence** [sales_invoice.py L2871–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2871-L2876) `SalesInvoice.set_status`; [sales_invoice.py L2930–2951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2930-L2951) `get_discounting_status`

**Tests cited** `TestPOSInvoice.test_discounted_invoice_status`

---

<a id="e-acc-sinv-321"></a>

### E-ACC-SINV-321 · Party total for status

`calculation` · trigger `called-by:SalesInvoice.set_status` · applies to Sales Invoice · confidence high

Choose grand total when rounding is disabled and rounded total otherwise. Use the base field when party currency differs from invoice currency. Do not fall back on zero. Convert the selected field numerically and round at its own precision.

**Conditions**

- Choose grand total when rounding is disabled and rounded total otherwise.
- Use the base field when party currency differs from invoice currency.

**Steps**

1. Choose grand total when rounding is disabled and rounded total otherwise.
2. Use the base field when party currency differs from invoice currency.
3. Do not fall back on zero.

**Formula**

Party total equals the selected field rounded at its own precision.

**Evidence** [sales_invoice.py L2896–2901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2901) `get_total_in_party_account_currency`

**Tests cited** `TestSalesInvoice.test_multi_currency_gle`, `TestSalesInvoice.test_payment_statuses`

---

<a id="e-acc-sinv-322"></a>

### E-ACC-SINV-322 · Overdue installments

`calculation` · trigger `called-by:SalesInvoice.set_status` · applies to Sales Invoice · confidence high

Nonpositive outstanding rounded at field precision is never overdue. For POS or absent schedule require due date strictly before today. Otherwise sum payments due strictly before today, using base payment when party and document currencies differ. Round the sum and settled amount separately at outstanding precision.

**Conditions**

- For POS or absent schedule require due date strictly before today.
- Otherwise sum payments due strictly before today, using base payment when party and document currencies differ.

**Steps**

1. Nonpositive outstanding rounded at field precision is never overdue.
2. For POS or absent schedule require due date strictly before today.
3. Otherwise sum payments due strictly before today, using base payment when party and document currencies differ.
4. Round the sum and settled amount separately at outstanding precision.

**Formula**

Overdue holds when rounded total less rounded outstanding, rounded again, is strictly below rounded past-due installments.

**Evidence** [sales_invoice.py L2904–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2904-L2927) `is_overdue`

**Tests cited** `TestSalesInvoice.test_payment_statuses`, `TestSalesInvoice.test_update_invoice_status`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-323"></a>

### E-ACC-SINV-323 · Intercompany party match

`validation` · trigger `validate of Sales Invoice, Purchase Invoice, Sales Order and Purchase Order` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Skip absent parties. Pair sales invoices and orders with purchase equivalents and reverse for purchases. With a reference require the party to equal the enabled customer or supplier found representing the other company. The other document’s opposite party must represent the current company. The enabled-party lookup uses only represented company and disabled status, with no internal flag, party name filter or explicit order.

**Conditions**

- Skip absent parties.
- With a reference require the party to equal the enabled customer or supplier found representing the other company.
- The other document’s opposite party must represent the current company.

**Refused when**

- A different enabled representative invalidates the party.
- A reciprocal company mismatch invalidates the company.

**Evidence** [sales_invoice.py L2954–2982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2954-L2982) `validate_inter_company_party`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`

---

<a id="e-acc-sinv-324"></a>

### E-ACC-SINV-324 · Allowed internal companies

`validation` · trigger `validate of Sales Invoice, Purchase Invoice, Sales Order and Purchase Order` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Without a counterpart link check the internal party’s permitted companies by parent type and name. Noninternal parties bypass this branch.

**Conditions**

- Without a counterpart link check the internal party’s permitted companies by parent type and name.

**Refused when**

- A company absent from the allowed list requires changing company or granting it permission.

**Evidence** [sales_invoice.py L2984–2996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2984-L2996) `validate_inter_company_party`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`

---

<a id="e-acc-sinv-325"></a>

### E-ACC-SINV-325 · Write reciprocal reference

`state` · trigger `on_submit of Sales Invoice, Purchase Invoice, Sales Order and Purchase Order` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Pair sales and purchase invoices through `inter_company_invoice_reference` and sales and purchase orders through `inter_company_order_reference`. With a counterpart name directly write the current name on that record.

**Steps**

1. Pair sales and purchase invoices through `inter_company_invoice_reference` and sales and purchase orders through `inter_company_order_reference`.
2. With a counterpart name directly write the current name on that record.

**Evidence** [sales_invoice.py L2999–3006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2999-L3006) `get_inter_company_counterpart`; [sales_invoice.py L3009–3012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3009-L3012) `update_linked_doc`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`

---

<a id="e-acc-sinv-326"></a>

### E-ACC-SINV-326 · Retain amendment linkage

`state` · trigger `on_cancel of Sales Invoice, Purchase Invoice, Sales Order and Purchase Order` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Clear links to this document on cancelled counterparts. Leave this document’s own reference intact. If its target still points here, substitute another submitted record referencing the target or blank. Otherwise leave the target alone. The submitted replacement lookup specifies no ordering and updates only the referenced counterpart.

**Conditions**

- If its target still points here, substitute another submitted record referencing the target or blank.
- Otherwise leave the target alone.

**Steps**

1. Clear links to this document on cancelled counterparts.
2. Leave this document’s own reference intact.
3. If its target still points here, substitute another submitted record referencing the target or blank.
4. Otherwise leave the target alone.

**Evidence** [sales_invoice.py L3015–3027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3015-L3027) `unlink_inter_company_doc`

**Tests cited** `TestSalesInvoice.test_amended_internal_purchase_invoice_keeps_its_sales_invoice`, `TestSalesInvoice.test_amended_sales_invoice_drops_its_cancelled_purchase_invoice`, `TestSalesInvoice.test_cancelling_one_partial_inter_company_pi_keeps_sales_invoice_linked_to_the_other`

---

<a id="e-acc-sinv-327"></a>

### E-ACC-SINV-327 · Authorize tender resolution

`permission` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.get_bank_cash_account` · applies to Sales Invoice · confidence high

Require company select access, then find the mode by exact name in a permission-filtered list or refuse selection. Require its default cash or bank account for the company, raising a configuration error if absent. Require account select access before returning the mapping.

**Conditions**

- The exact name search takes at most one visible mode. Account access is checked only after resolving a default.

**Refused when**

- Company selection denial prevents lookup.
- A missing or invisible method is reported as unavailable for selection.
- An inaccessible resolved account cannot be returned.
- A missing default account for this company stops processing and identifies the payment mode requiring a cash or bank account.

**Evidence** [sales_invoice.py L3046–3052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3046-L3052) `get_bank_cash_account`; [sales_invoice.py L3055–3062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3055-L3062) `check_mode_of_payment_permission`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-328"></a>

### E-ACC-SINV-328 · Company payment destination

`defaulting` · trigger `called-by:get_bank_cash_account, set_account_for_mode_of_payment, POS Invoice payment account lookup and HRMS expense claim and employee advance` · applies to Sales Invoice · confidence high

Find the default account by mode parent and company. Return it under the account key when populated.

**Conditions**

- Return it under the account key when populated.

**Steps**

1. Find the default account by mode parent and company.
2. Return it under the account key when populated.

**Refused when**

- No destination requires a cash or bank default on the named mode.

**Evidence** [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

---

<a id="e-acc-sinv-330"></a>

### E-ACC-SINV-330 · Deliver remaining invoice lines

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.make_delivery_note; client button on Sales Invoice; bulk transaction processing` · applies to Sales Invoice · confidence high

Map a submitted ordinary invoice into a delivery note. Exclude supplier-delivered rows, inward or delivery details and nonpositive remaining quantities. Map invoice and row references, serials, order and detail, center and reset tax values. Add team incentives only to an empty team. Run missing defaults, purchase order numbers and tax totals in order. The source check requires submission and debit-note flag zero, with no explicit return or stock-update exclusion. Supplier delivery excludes specifically the value one.

**Conditions**

- Add team incentives only to an empty team.

**Steps**

1. Map a submitted ordinary invoice into a delivery note.
2. Exclude supplier-delivered rows, inward or delivery details and nonpositive remaining quantities.
3. Map invoice and row references, serials, order and detail, center and reset tax values.
4. Add team incentives only to an empty team.
5. Run missing defaults, purchase order numbers and tax totals in order.

**Refused when**

- Unsubmitted invoices or debit notes fail mapper eligibility.

**Edge cases**

- The form offers the button only for a submitted non-return invoice that does not update stock (`update_stock` not 1), is not a debit note, has no row delivered by the supplier and still has an undelivered row; the server method checks only submission and the debit note flag among the header conditions.

**Formula**

Quantity equals invoiced less delivered. Multiply by conversion factor for stock and by base or document rate for respective amounts.

**Evidence** [sales_invoice.py L3096–3145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3096-L3145) `make_delivery_note`; [sales_invoice.py L3098–3101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3098-L3101) `make_delivery_note.set_missing_values`; [sales_invoice.py L3103–3108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3103-L3108) `make_delivery_note.update_item`; [sales_invoice.js L121–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L121-L141) `<module>`; [bulk_transaction.py L187–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L187-L190) `<module>`

---

<a id="e-acc-sinv-332"></a>

### E-ACC-SINV-332 · Counterparty discovery

`integration` · trigger `called-by:validate_inter_company_transaction` · applies to Sales Invoice · confidence high

For sales invoices, orders and deliveries find enabled internal suppliers representing the source company and take the customer’s represented company as target. In reverse find enabled internal customers and take the supplier’s represented company. Select one candidate and return party and company.

**Steps**

1. For sales invoices, orders and deliveries find enabled internal suppliers representing the source company and take the customer’s represented company as target.
2. In reverse find enabled internal customers and take the supplier’s represented company.
3. Select one candidate and return party and company.

**Refused when**

- No supplier on the sales path requires a representative supplier.
- No customer in reverse requires a representative customer.

**Evidence** [sales_invoice.py L3155–3189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3155-L3189) `get_inter_company_details`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`

---

<a id="e-acc-sinv-333"></a>

### E-ACC-SINV-333 · Resolve multiple internal parties

`defaulting` · trigger `called-by:get_inter_company_details` · applies to Sales Invoice · confidence high

Use the sole candidate directly. With multiple candidates try the address dynamic link of the requested type using company address before shipping address. Use the first candidate when no address or result exists.

**Conditions**

- With multiple candidates try the address dynamic link of the requested type using company address before shipping address.
- Use the first candidate when no address or result exists.

**Steps**

1. Use the sole candidate directly.
2. With multiple candidates try the address dynamic link of the requested type using company address before shipping address.
3. Use the first candidate when no address or result exists.

**Edge cases**

- The address result is not rechecked against the candidate list.

**Evidence** [sales_invoice.py L3192–3213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3192-L3213) `get_internal_party`

**Tests cited** `TestSalesInvoice.test_validate_inter_company_transaction_address_links`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-334"></a>

### E-ACC-SINV-334 · Intercompany list eligibility

`validation` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice · confidence high

Resolve parties and use selling list for sales orders, sales invoices and deliveries or buying list otherwise. Require both buying and selling applicability unless an internal transfer. Also require a resolved party. The missing-party error names Supplier for sales invoices and orders and Customer otherwise, including deliveries.

**Conditions**

- Resolve parties and use selling list for sales orders, sales invoices and deliveries or buying list otherwise.
- Require both buying and selling applicability unless an internal transfer.
- Also require a resolved party.

**Refused when**

- An invalid dual-use price list requires enabling both purposes.
- Missing party requires a supplier for sales orders or invoices and a customer otherwise.

**Evidence** [sales_invoice.py L3216–3230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3216-L3230) `validate_inter_company_transaction`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`

---

<a id="e-acc-sinv-335"></a>

### E-ACC-SINV-335 · Prevent a second sales counterpart

`validation` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice · confidence high

A purchase invoice with a populated intercompany header link cannot generate another sale. No line lookup overrides this rule. Without a link this guard permits mapping.

**Conditions**

- A purchase invoice being mapped to a sale already has a header link.

**Refused when**

- A populated link blocks creation and identifies the linked sale.

**Evidence** [sales_invoice.py L3233–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3233-L3240) `validate_no_counterpart_sales_invoice`

**Tests cited** `TestSalesInvoice.test_no_second_inter_company_si_from_pi`

---

<a id="e-acc-sinv-336"></a>

### E-ACC-SINV-336 · Start purchase counterpart

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.make_inter_company_purchase_invoice` · applies to Sales Invoice · confidence high

Invoke the intercompany mapper from Sales Invoice using the given source name and optional target and return the purchase proposal.

**Evidence** [sales_invoice.py L3243–3245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3243-L3245) `make_inter_company_purchase_invoice`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`, `TestSalesInvoice.test_inter_company_purchase_invoice_uses_buying_company_exchange_rate`, `TestSalesInvoice.test_inter_company_purchase_invoice_keeps_sales_invoice_currency`

---

<a id="e-acc-sinv-337"></a>

### E-ACC-SINV-337 · Regional ledger extension

`integration` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Pass entries and document through the regional override point. Its local default returns the entry collection unchanged.

**Steps**

1. Pass entries and document through the regional override point.
2. Its local default returns the entry collection unchanged.

**Evidence** [sales_invoice.py L3248–3250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3248-L3250) `make_regional_gl_entries`

---

<a id="e-acc-sinv-338"></a>

### E-ACC-SINV-338 · Select intercompany direction

`integration` · trigger `api:make_inter_company_purchase_invoice (Sales Invoice), make_inter_company_sales_invoice (Purchase Invoice), make_inter_company_sales_order (Purchase Order), make_inter_company_purchase_order (Sales Order)` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Load the source. Map sales orders or invoices to corresponding purchases using sales row keys, and purchases to sales with purchase order item keys for orders and an empty received map for purchase invoices. Reverse target warehouse and from warehouse roles by direction. Except for purchase invoices check counterpart origin first. Then validate the transaction and resolve details again.

**Conditions**

- Except for purchase invoices check counterpart origin first.

**Steps**

1. Load the source.
2. Map sales orders or invoices to corresponding purchases using sales row keys, and purchases to sales with purchase order item keys for orders and an empty received map for purchase invoices.
3. Reverse target warehouse and from warehouse roles by direction.
4. Except for purchase invoices check counterpart origin first.
5. Then validate the transaction and resolve details again.

**Evidence** [sales_invoice.py L3253–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3253-L3276) `make_inter_company_transaction`; [purchase_order.py L1113–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1113-L1116) `make_inter_company_sales_order`; [purchase_invoice.py L2442–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2442-L2445) `make_inter_company_sales_invoice`; [sales_order.py L2334–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2334-L2337) `make_inter_company_purchase_order`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction`, `TestSalesInvoice.test_no_inter_company_pi_from_si_made_from_pi`

---

<a id="e-acc-sinv-339"></a>

### E-ACC-SINV-339 · Intercompany header preparation

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Set the reciprocal reference and clear inapplicable terms. On purchase targets set company and supplier, mark internal supplier, suppress pricing rules and use source selling list as buying list. In final default processing zero both exchange rates, apply missing values then populate purchase references. Clear both a selected terms template and its text only when the template’s cached buying flag for purchases or selling flag for sales converts to false.

**Steps**

1. Set the reciprocal reference and clear inapplicable terms.
2. On purchase targets set company and supplier, mark internal supplier, suppress pricing rules and use source selling list as buying list.
3. In final default processing zero both exchange rates, apply missing values then populate purchase references.

**Evidence** [sales_invoice.py L3278–3281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3278-L3281) `make_inter_company_transaction.set_missing_values`; [sales_invoice.py L3296–3305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3296-L3305) `make_inter_company_transaction.update_details`; [terms_and_conditions.py L235–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L235-L241) `clear_inapplicable_terms`; [terms_and_conditions.py L244–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L263) `get_terms_module`

**Tests cited** `TestSalesInvoice.test_inter_company_purchase_invoice_drops_selling_only_terms`, `TestSalesInvoice.test_inter_company_purchase_invoice_uses_buying_company_exchange_rate`, `TestSalesInvoice.test_inter_company_purchase_invoice_keeps_sales_invoice_currency`

---

<a id="e-acc-sinv-340"></a>

### E-ACC-SINV-340 · Address inversion for purchase

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For a purchase target copy only populated address keys linked through Address to the specified party. Company address becomes supplier address for a supplier link. Company-linked dispatch, shipping and customer addresses become dispatch, shipping and billing respectively. Refresh fetched values and displays, then replace the tax template and rows using supplier address as party address and shipping address as company address. The separate shipping parameter is left unset. No independent Address record existence query precedes the dynamic link test.

**Conditions**

- The target is a Purchase Invoice or Purchase Order. Each address needs a populated source field and an Address dynamic link matching the indicated type and name.
- Tax replacement runs independently of whether any addresses passed.

**Evidence** [sales_invoice.py L3284–3294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3284-L3294) `make_inter_company_transaction.update_details._validate_address_link`; [sales_invoice.py L3306–3344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3306-L3344) `make_inter_company_transaction.update_details`; [sales_invoice.py L3299–3304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3299-L3304) `make_inter_company_transaction.update_details`; [sales_invoice.py L3665–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3665-L3689) `update_taxes`; [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`

**Tests cited** `TestSalesInvoice.test_validate_inter_company_transaction_address_links`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-341"></a>

### E-ACC-SINV-341 · Address inversion for sales

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Set target company and customer and copy buying list to selling list. Map supplier address to company address if company linked. Use customer-linked shipping address for both shipping and customer address. Rebuild taxes using customer, company and shipping addresses. Each assignment refreshes fetched values and the formatted display. The party lookup replaces both template and tax rows even when individual address checks failed.

**Conditions**

- Map supplier address to company address if company linked.

**Steps**

1. Set target company and customer and copy buying list to selling list.
2. Map supplier address to company address if company linked.
3. Use customer-linked shipping address for both shipping and customer address.
4. Rebuild taxes using customer, company and shipping addresses.

**Evidence** [sales_invoice.py L3346–3377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3377) `make_inter_company_transaction.update_details`; [sales_invoice.py L3284–3294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3284-L3294) `make_inter_company_transaction.update_details._validate_address_link`; [sales_invoice.py L3665–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3665-L3689) `update_taxes`; [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`

**Tests cited** `TestSalesInvoice.test_validate_inter_company_transaction_address_links`

---

<a id="e-acc-sinv-342"></a>

### E-ACC-SINV-342 · Pending intercompany quantity

`calculation` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

When received stock is false retain numeric source quantity. Otherwise round stock less received at stock precision, clamp below at zero, divide by numeric conversion factor or one and round to quantity precision. A false received sum bypasses both the clamp and rounding, even if linked records exist.

**Conditions**

- When received stock is false retain numeric source quantity.
- Otherwise round stock less received at stock precision, clamp below at zero, divide by numeric conversion factor or one and round to quantity precision.

**Steps**

1. When received stock is false retain numeric source quantity.
2. Otherwise round stock less received at stock precision, clamp below at zero, divide by numeric conversion factor or one and round to quantity precision.

**Formula**

Pending equals rounded nonnegative stock remainder divided by the effective factor, rounded at quantity precision.

**Evidence** [sales_invoice.py L3379–3385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3379-L3385) `make_inter_company_transaction.get_pending_qty`

**Tests cited** `TestSalesInvoice.test_returned_inter_company_pi_can_be_invoiced_again`, `TestSalesInvoice.test_repeat_inter_company_pi_converts_invoiced_qty_to_sales_invoice_uom`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-343"></a>

### E-ACC-SINV-343 · Intercompany item references

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Set pending quantity. For purchase order to sales order preserve purchase parent and line and material request links. Copy populated purchase order and row to purchase invoice order and detail. Enable separate tracking fields if serial or batch exists without bundle. Clear a selected tax template belonging to a different company.

**Conditions**

- Enable separate tracking fields if serial or batch exists without bundle.

**Steps**

1. Set pending quantity.
2. For purchase order to sales order preserve purchase parent and line and material request links.
3. Copy populated purchase order and row to purchase invoice order and detail.
4. Enable separate tracking fields if serial or batch exists without bundle.
5. Clear a selected tax template belonging to a different company.

**Evidence** [sales_invoice.py L3387–3406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3387-L3406) `make_inter_company_transaction.update_item`; [sales_invoice.py L3490–3495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3490-L3495) `clear_item_tax_template_of_other_company`

**Tests cited** `TestSalesInvoice.test_repeat_inter_company_pi_converts_invoiced_qty_to_sales_invoice_uom`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-344"></a>

### E-ACC-SINV-344 · Intercompany line mapping

`integration` · trigger `called-by:make_inter_company_purchase_invoice` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Include only positive pending quantities. Copy rate but suppress income, expense, cost center and ordinary warehouse. Sales sources map their line key to target reference. With stock update map directional warehouses, batch and serial. Without stock update map the source directional warehouse to ordinary warehouse only for a Sales Order target.

**Conditions**

- Include only positive pending quantities.
- Without stock update map the source directional warehouse to ordinary warehouse only for a Sales Order target.

**Steps**

1. Include only positive pending quantities.
2. Copy rate but suppress income, expense, cost center and ordinary warehouse.
3. Sales sources map their line key to target reference.
4. With stock update map directional warehouses, batch and serial.
5. Without stock update map the source directional warehouse to ordinary warehouse only for a Sales Order target.

**Evidence** [sales_invoice.py L3408–3438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3408-L3438) `make_inter_company_transaction`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction_without_default_warehouse`, `TestSalesInvoice.test_sle_for_target_warehouse`, `TestSalesInvoice.test_inter_company_transaction_cost_center`

---

<a id="e-acc-sinv-345"></a>

### E-ACC-SINV-345 · Intercompany header exclusions

`integration` · trigger `called-by:make_inter_company_purchase_invoice` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Map only submitted sources and omit header warehouse default and cost center plus tax category, ID, withholding category, charge template, address and contact displays, mobile, email, contact, shipping and dispatch addresses, payment template and language. Apply header and final default callbacks. Check purchase invoice header duplication after mapping. Return only a nonempty target. A source `set_target_warehouse` is mapped to the target `set_from_warehouse`.

**Conditions**

- Map only submitted sources and omit header warehouse default and cost center plus tax category, ID, withholding category, charge template, address and contact displays, mobile, email, contact, shipping and dispatch addresses, payment template and language.
- Check purchase invoice header duplication after mapping.
- Return only a nonempty target.

**Steps**

1. Map only submitted sources and omit header warehouse default and cost center plus tax category, ID, withholding category, charge template, address and contact displays, mobile, email, contact, shipping and dispatch addresses, payment template and language.
2. Apply header and final default callbacks.
3. Check purchase invoice header duplication after mapping.
4. Return only a nonempty target.

**Refused when**

- A nonsubmitted source fails mapping.
- An empty target reports all items already invoiced or ordered and points to existing counterparts.

**Evidence** [sales_invoice.py L3440–3472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3440-L3472) `make_inter_company_transaction`; [party.py L56–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L56-L70) `<module>`; [sales_invoice.py L3448–3448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3448-L3448) `make_inter_company_transaction`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction_does_not_inherit_party_fields`, `TestSalesInvoice.test_restrict_inter_company_pi_when_sales_invoice_qty_fully_consumed`, `TestSalesInvoice.test_inter_company_transaction_cost_center`

---

<a id="e-acc-sinv-346"></a>

### E-ACC-SINV-346 · Prevent counterpart loops

`validation` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

A header link with no source item key in the received map identifies a document made from its counterpart. A key with zero quantity still counts as present. A reverse-origin document cannot be mapped back to a new counterpart.

**Conditions**

- The source has a counterpart header link but no source item key occurs in the received map.

**Refused when**

- Such reverse-origin documents cannot generate another counterpart and the source link is shown.

**Evidence** [sales_invoice.py L3475–3487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3475-L3487) `validate_not_made_from_counterpart`

**Tests cited** `TestSalesInvoice.test_no_inter_company_pi_from_si_made_from_pi`

---

<a id="e-acc-sinv-347"></a>

### E-ACC-SINV-347 · Constrain received quantity lookup

`permission` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.get_received_items` · applies to Sales Invoice · confidence high

Allow Purchase Invoice against Sales Invoice using `sales_invoice_item`, Purchase Order against Sales Order using `sales_order_item` and Sales Order against Purchase Order using `purchase_order_item`. Check permission on the named source before validating the requested key.

**Conditions**

- Check permission on the named source before validating the requested key.

**Refused when**

- Other target types fail authorization.
- Source access denial prevents reading linked quantities.
- A different key is rejected as invalid for the target.

**Evidence** [sales_invoice.py L3498–3522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3498-L3522) `get_received_items`

**Tests cited** `TestSalesInvoice.test_repeat_inter_company_pi_converts_invoiced_qty_to_sales_invoice_uom`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-348"></a>

### E-ACC-SINV-348 · Net intercompany receipts

`calculation` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.get_received_items` · applies to Sales Invoice · confidence high

The received quantity map is built for a source document. Only target types Purchase Invoice, Purchase Order and Sales Order are accepted, the caller must be permitted on the source document, and the reference field requested must be that target type's own reference field. Submitted target documents that reference the source are selected, and for Purchase Invoice their submitted returns are added. A return row without a reference takes the one of the original row it returns, rows still without a key are ignored, and signed `stock_qty` is summed per key without rounding.

**Conditions**

- The target documents are submitted; their rows are not filtered by status.

**Steps**

1. Select submitted target parents matching the source reference.
2. For purchase invoices also include submitted returns against those parents.
3. Load child rows and supply absent reference keys from the original purchase invoice line.
4. Ignore unkeyed rows and return an empty map if none qualify.

**Refused when**

- A target document type outside the three supported ones is refused as a permission error.
- A caller without permission on the source document is refused.
- A reference field that does not belong to the target type is refused as invalid.

**Formula**

Sum signed numeric `stock_qty` by resulting reference key.

**Evidence** [sales_invoice.py L3524–3532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3524-L3532) `get_received_items`; [sales_invoice.py L3535–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3535-L3556) `get_inter_company_items`; [sales_invoice.py L3524–3532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3524-L3532) `get_received_items`; [sales_invoice.py L3498–3522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3498-L3522) `get_received_items`

**Tests cited** `TestSalesInvoice.test_returned_inter_company_pi_can_be_invoiced_again`, `TestSalesInvoice.test_repeat_inter_company_pi_converts_invoiced_qty_to_sales_invoice_uom`

---

<a id="e-acc-sinv-349"></a>

### E-ACC-SINV-349 · Internal purchase linkage

`integration` · trigger `Sales Invoice intercompany mapping (purchase invoice target) and Delivery Note intercompany mapping (purchase receipt target)` · applies to Sales Invoice · confidence high

Only for internal transfers map purchase receipts through linked delivery order lines to purchase order rows. For purchase invoices use linked sale delivery details to locate receipt rows only when that map is nonempty. The order map retrieved on this path is unused.

**Conditions**

- Only for internal transfers map purchase receipts through linked delivery order lines to purchase order rows.
- For purchase invoices use linked sale delivery details to locate receipt rows only when that map is nonempty.

**Steps**

1. Only for internal transfers map purchase receipts through linked delivery order lines to purchase order rows.
2. For purchase invoices use linked sale delivery details to locate receipt rows only when that map is nonempty.
3. The order map retrieved on this path is unused.

**Edge cases**

- The purchase receipt branch is reached only from the delivery note mapping, where the stored intercompany reference is a delivery note name.

**Evidence** [sales_invoice.py L3559–3589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3559-L3589) `set_purchase_references`; [delivery_note.py L1935–1938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1935-L1938) `make_inter_company_transaction`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction_without_default_warehouse`

---

<a id="e-acc-sinv-350"></a>

### E-ACC-SINV-350 · Set receipt detail on purchase lines

`defaulting` · trigger `called-by:set_purchase_references` · applies to Sales Invoice · confidence high

Resolve purchase invoice detail and parent through the sales item map even if the result is missing. Only for stock updates also replace warehouse, falling back to the order item warehouse when both purchase order keys exist.

**Conditions**

- Resolve purchase invoice detail and parent through the sales item map even if the result is missing.
- Only for stock updates also replace warehouse, falling back to the order item warehouse when both purchase order keys exist.

**Steps**

1. Resolve purchase invoice detail and parent through the sales item map even if the result is missing.
2. Only for stock updates also replace warehouse, falling back to the order item warehouse when both purchase order keys exist.

**Evidence** [sales_invoice.py L3592–3609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3592-L3609) `update_pi_items`

**Tests cited** `TestSalesInvoice.test_inter_company_transaction_without_default_warehouse`

---

<a id="e-acc-sinv-351"></a>

### E-ACC-SINV-351 · Set internal receipt warehouse

`defaulting` · trigger `called-by:set_purchase_references` · applies to Sales Invoice · confidence high

Index linked delivery items with populated order details by row name. Resolve receipt warehouse through that map and the purchase map, falling back to order row warehouse only when missing and both order keys exist.

**Conditions**

- Resolve receipt warehouse through that map and the purchase map, falling back to order row warehouse only when missing and both order keys exist.

**Steps**

1. Index linked delivery items with populated order details by row name.
2. Resolve receipt warehouse through that map and the purchase map, falling back to order row warehouse only when missing and both order keys exist.

**Evidence** [sales_invoice.py L3612–3616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3612-L3616) `update_pr_items`; [sales_invoice.py L3619–3624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3619-L3624) `get_delivery_note_details`

---

<a id="e-acc-sinv-352"></a>

### E-ACC-SINV-352 · Trace internal sale rows

`integration` · trigger `called-by:set_purchase_references` · applies to Sales Invoice · confidence high

Find items under the referenced sale and create independent maps from item name to first populated delivery detail and first populated order detail.

**Evidence** [sales_invoice.py L3627–3643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3627-L3643) `get_sales_invoice_details`

---

<a id="e-acc-sinv-353"></a>

### E-ACC-SINV-353 · Trace internal buying rows

`integration` · trigger `called-by:set_purchase_references` · applies to Sales Invoice · confidence high

Query buying children whose sales detail is in the supplied values. Keep the first name, parent and warehouse per sales detail without an explicit order or status check.

**Conditions**

- Keep the first name, parent and warehouse per sales detail without an explicit order or status check.

**Steps**

1. Query buying children whose sales detail is in the supplied values.
2. Keep the first name, parent and warehouse per sales detail without an explicit order or status check.

**Evidence** [sales_invoice.py L3646–3662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3646-L3662) `get_pd_details`

---

<a id="e-acc-sinv-354"></a>

### E-ACC-SINV-354 · Refresh counterpart taxes

`defaulting` · trigger `called-by:make_inter_company_transaction of Sales Invoice and of Delivery Note` · applies to Sales Invoice · confidence high

Query party details by party, type, company, target type and party, company and shipping addresses. Replace both charge template and tax rows with returned values.

**Steps**

1. Query party details by party, type, company, target type and party, company and shipping addresses.
2. Replace both charge template and tax rows with returned values.

**Evidence** [sales_invoice.py L3665–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3665-L3689) `update_taxes`; [delivery_note.py L1910–1918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1910-L1918) `make_inter_company_transaction`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-355"></a>

### E-ACC-SINV-355 · Render counterpart address

`defaulting` · trigger `called-by:make_inter_company_transaction of Sales Invoice and of Delivery Note` · applies to Sales Invoice · confidence high

Set the named address link, copy every automatically fetched value for that link then render the resulting address into its display field.

**Evidence** [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`; [delivery_note.py L1910–1918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1910-L1918) `make_inter_company_transaction`

**Tests cited** `TestSalesInvoice.test_validate_inter_company_transaction_address_links`

---

<a id="e-acc-sinv-359"></a>

### E-ACC-SINV-359 · Rebuild tender choices

`defaulting` · trigger `api:SalesInvoice.reset_mode_of_payments; set_pos_fields of Sales Invoice and POS Invoice; POS Invoice reset_mode_of_payments` · applies to Sales Invoice, POS Invoice · confidence high

Remember whether payments existed outside direct checkout origin. Clear the table, bulk load eligible modes, then append profile rows in order with profile default, mode, company account and type. Skip missing modes while collecting links. Warn for review after successful refetch of prior non-checkout payments. A matching enabled company row with a blank default account is still a returned mapping here. Missing modes use plural error wording even for a single mode because the list itself is compared with a number.

**Conditions**

- Skip missing modes while collecting links.
- Warn for review after successful refetch of prior non-checkout payments.

**Steps**

1. Remember whether payments existed outside direct checkout origin.
2. Clear the table, bulk load eligible modes, then append profile rows in order with profile default, mode, company account and type.
3. Skip missing modes while collecting links.
4. Warn for review after successful refetch of prior non-checkout payments.

**Refused when**

- Any missing lookup result requires company cash or bank defaults for all listed modes.

**Evidence** [sales_invoice.py L3744–3781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3744-L3781) `update_multi_mode_option`; [sales_invoice.py L3745–3750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3745-L3750) `update_multi_mode_option.append_payment`; [sales_invoice.py L3802–3821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3802-L3821) `get_mode_of_payments_info`; [sales_invoice.py L967–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L967-L971) `SalesInvoice.reset_mode_of_payments`; [sales_invoice.py L1136–1138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1136-L1138) `SalesInvoice.set_pos_fields`

**Tests cited** `TestPOSInvoiceResetModeOfPayments.test_reset_mode_of_payments_does_not_raise_attribute_error`

---

<a id="e-acc-sinv-360"></a>

### E-ACC-SINV-360 · Enabled tender data

`report` · trigger `called-by:add_return_modes` · applies to Sales Invoice · confidence high

Join company mode accounts with enabled payment modes and return default account, mode and type. The all-modes variant uses the document company. The bulk variant restricts to supplied names and groups and indexes by mode. The single variant filters to one mode without grouping. None imposes a nonempty account predicate or ordering. Multiple company accounts in a bulk group have no explicit tie breaker.

**Conditions**

- The single variant filters to one mode without grouping.

**Edge cases**

- The single-mode lookup feeds the return payment modes of POS invoices; no caller of the all-modes variant was found.

**Evidence** [sales_invoice.py L3784–3799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3784-L3799) `get_all_mode_of_payments`; [sales_invoice.py L3802–3821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3802-L3821) `get_mode_of_payments_info`; [sales_invoice.py L3824–3832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3824-L3832) `get_mode_of_payment_info`; [pos_invoice.py L1181–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1181-L1188) `add_return_modes`

---

<a id="e-acc-sinv-361"></a>

### E-ACC-SINV-361 · Select overdue rows

`integration` · trigger `api:create_dunning; Sales Invoice Dunning button; Dunning form action fetching overdue payments` · applies to Sales Invoice · confidence high

Treat a Boolean argument payload as the permission bypass option, otherwise parse JSON or use an empty mapping. Map sale customer address and payment schedule parent and detail references to Dunning. Include only positive outstanding due strictly before today and restrict to selected children when the filter is nonempty. Forward `ignore_permissions` to mapping. The mapping forwards the optional target and has no explicit submitted-invoice validation. The bypass defaults off.

**Conditions**

- Treat a Boolean argument payload as the permission bypass option, otherwise parse JSON or use an empty mapping.
- Include only positive outstanding due strictly before today and restrict to selected children when the filter is nonempty.

**Steps**

1. Treat a Boolean argument payload as the permission bypass option, otherwise parse JSON or use an empty mapping.
2. Map sale customer address and payment schedule parent and detail references to Dunning.
3. Include only positive outstanding due strictly before today and restrict to selected children when the filter is nonempty.
4. Forward `ignore_permissions` to mapping.

**Edge cases**

- The Sales Invoice form shows the button when the invoice has a positive outstanding amount and a schedule row or, for opening invoices, the due date is in the past; the Dunning form offers submitted invoices with status Overdue of the same company.

**Porting notes**

- The callable accepts a permission bypass argument.

**Evidence** [sales_invoice.py L3835–3843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3835-L3843) `create_dunning`; [sales_invoice.py L3886–3907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3886-L3907) `create_dunning`; [sales_invoice.py L3836–3842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3836-L3842) `create_dunning`; [sales_invoice.py L3886–3907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3886-L3907) `create_dunning`; [sales_invoice.js L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L162-L168) `<module>`; [dunning.js L61–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L61-L75) `<module>`; [sales_invoice.js L144–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L144-L144) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-362"></a>

### E-ACC-SINV-362 · Dunning defaults

`calculation` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

When a company default Dunning Type exists set type, interest rate, income account, center and source language. Convert its numeric fee without explicit rounding. Otherwise leave defaults alone. The default lookup specifies no order. A zero conversion rate has no division guard.

**Conditions**

- When a company default Dunning Type exists set type, interest rate, income account, center and source language.
- Convert its numeric fee without explicit rounding.
- Otherwise leave defaults alone.

**Steps**

1. When a company default Dunning Type exists set type, interest rate, income account, center and source language.
2. Convert its numeric fee without explicit rounding.
3. Otherwise leave defaults alone.

**Formula**

Target fee equals type fee divided by target `conversion_rate`.

**Evidence** [sales_invoice.py L3845–3854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3845-L3854) `create_dunning.postprocess_dunning`

---

<a id="e-acc-sinv-363"></a>

### E-ACC-SINV-363 · Apply unallocated funds to installments

`calculation` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

When a schedule exists convert invoice outstanding to document currency by dividing by rate if party currency differs. Allocate the positive excess of summed term balances over invoice outstanding in ascending due date then index order. Update matching sale and schedule rows and remove those nonpositive at row precision. Use all source terms for allocation even if the mapped selection is smaller. Leave unrelated target rows intact and store the unrounded residual before the precision test.

**Conditions**

- When a schedule exists convert invoice outstanding to document currency by dividing by rate if party currency differs.

**Steps**

1. When a schedule exists convert invoice outstanding to document currency by dividing by rate if party currency differs.
2. Allocate the positive excess of summed term balances over invoice outstanding in ascending due date then index order.
3. Update matching sale and schedule rows and remove those nonpositive at row precision.

**Formula**

Each allocation equals the smaller of current term balance and unused excess. Subtract it from both.

**Evidence** [sales_invoice.py L3856–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3856-L3862) `create_dunning.postprocess_dunning`; [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`; [dunning.py L514–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L514-L532) `get_payment_schedule_outstanding`

---

<a id="e-acc-sinv-364"></a>

### E-ACC-SINV-364 · Opening debt and final reminder

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_dunning` · applies to Sales Invoice · confidence high

For an opening without schedule with positive numeric outstanding and a due date before target posting, append the sale, due date and balance in document currency, dividing by conversion rate when currencies differ. Validate the target then generate letter text only with a default type.

**Conditions**

- For an opening without schedule with positive numeric outstanding and a due date before target posting, append the sale, due date and balance in document currency, dividing by conversion rate when currencies differ.
- Validate the target then generate letter text only with a default type.

**Steps**

1. For an opening without schedule with positive numeric outstanding and a due date before target posting, append the sale, due date and balance in document currency, dividing by conversion rate when currencies differ.
2. Validate the target then generate letter text only with a default type.

**Refused when**

- An empty overdue table blocks creation because no overdue amounts remain.

**Evidence** [sales_invoice.py L3864–3884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3864-L3884) `create_dunning.postprocess_dunning`; [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`

---

<a id="e-acc-sinv-365"></a>

### E-ACC-SINV-365 · Multi-invoice payment protection

`validation` · trigger `on_cancel` · applies to Sales Invoice · confidence high

When automatic invoice payment unlinking is active, use the original for a linked return and the current name otherwise. For each negative matching reference of a submitted payment, regardless of reference type, check the whole payment. Block cancellation and link every match with more than one reference, retaining repeats, until the user cancels and amends those payments.

**Conditions**

- Automatic payment unlinking is enabled.
- Only negative matching allocations on submitted payments trigger inspection. A payment with multiple references blocks cancellation.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` defaults on.

**Refused when**

- Any such payment blocks cancellation and the user must cancel and amend the listed payments to release the allocation.

**Evidence** [sales_invoice.py L3910–3951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3910-L3951) `check_if_return_invoice_linked_with_payment_entry`; [sales_invoice.py L732–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L732-L734) `SalesInvoice.on_cancel`; [accounts_settings.json L154–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L154-L159) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-366"></a>

### E-ACC-SINV-366 · POS Closing Entry · record structure

`data-model` · trigger `validate` · applies to POS Closing Entry · confidence high

POS Closing Entry is a submittable document. The schema always marks the following fields as required — `period_start_date`, `period_end_date`, `posting_date`, `company`, `pos_profile`, `user`, `pos_opening_entry`, `posting_time`. Change tracking is enabled.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L3-L3) `<module>`; [pos_closing_entry.json L43–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L43-L184) `<module>`; [pos_closing_entry.json L185–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L185-L255) `<module>`; [pos_closing_entry.json L259–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L259-L259) `<module>`; [pos_closing_entry.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L269-L269) `<module>`; [pos_closing_entry.json L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L316-L319) `<module>`

---

<a id="e-acc-sinv-367"></a>

### E-ACC-SINV-367 · POS Closing Entry · document identifier

`naming` · trigger `autoname` · applies to POS Closing Entry · confidence high

Generate names from `POS-CLO-.YYYY.-.#####` with a year component and a five-place sequence.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L3-L3) `<module>`; [pos_closing_entry.json L259–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L259-L259) `<module>`; [pos_closing_entry.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L269-L269) `<module>`; [pos_closing_entry.json L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L316-L319) `<module>`

---

<a id="e-acc-sinv-368"></a>

### E-ACC-SINV-368 · POS Closing Entry · declared role grants

`permission` · trigger `permission` · applies to POS Closing Entry · confidence high

System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level. Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. No role is granted the amend right at any level, although the definition carries an `amended_from` field.

**Conditions**

- System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level.
- Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L272–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L272-L314) `<module>`; [pos_closing_entry.json L168–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L168-L171) `<module>`

---

<a id="e-acc-sinv-369"></a>

### E-ACC-SINV-369 · POS Closing Entry · Apply the section collapse condition to section_break_13

`data-model` · trigger `client` · applies to POS Closing Entry · confidence high

The shipped POS Closing Entry definition gives the section `section_break_13` a collapse expression (true when `docstatus` equals 0) but does not mark the section collapsible. The form applies collapse expressions only to collapsible sections, so this expression has no effect and the section is never collapsed by it.

**Conditions**

- The section has no collapsible flag.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L122–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L122-L127) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-370"></a>

### E-ACC-SINV-370 · POS Closing Entry · Show failure_description_section

`data-model` · trigger `client` · applies to POS Closing Entry · confidence high

On the POS Closing Entry form, show `failure_description_section`, `error_message` when `error_message` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `error_message` is true or populated.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L201–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L201-L215) `<module>`

---

<a id="e-acc-sinv-371"></a>

### E-ACC-SINV-371 · POS Closing Entry · Apply the section collapse condition to failure_description_section

`data-model` · trigger `client` · applies to POS Closing Entry · confidence high

The section is shown only when `error_message` is populated. The POS Closing Entry Failure Description section (`failure_description_section`) is collapsible. Each time the form refreshes, the section is expanded when `error_message` is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L201-L208) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-372"></a>

### E-ACC-SINV-372 · POS Closing Entry · initial values

`defaulting` · trigger `before_insert` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines initial values. Initialize `grand_total`, `net_total` to `0`. Initialize `period_end_date`, `posting_date` to `Today`. Initialize `status` to `Draft`. Initialize `posting_time` to `Now`.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L52–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L52-L59) `<module>`; [pos_closing_entry.json L64–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L64-L71) `<module>`; [pos_closing_entry.json L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L128-L141) `<module>`; [pos_closing_entry.json L185–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L185-L195) `<module>`; [pos_closing_entry.json L216–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L216-L223) `<module>`

---

<a id="e-acc-sinv-373"></a>

### E-ACC-SINV-373 · POS Closing Entry · linked defaults

`defaulting` · trigger `client, validate` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines linked defaults. Populate `period_start_date` from `pos_opening_entry.period_start_date`. Populate `company` from `pos_opening_entry.company` only if empty. Populate `pos_profile` from `pos_opening_entry.pos_profile` only if empty. Populate `user` from `pos_opening_entry.user`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L43–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L43-L51) `<module>`; [pos_closing_entry.json L77–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L77-L86) `<module>`; [pos_closing_entry.json L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L91-L110) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-374"></a>

### E-ACC-SINV-374 · POS Closing Entry · changes after submission

`data-model` · trigger `validate` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines changes after submission. The schema permits post-submission updates to `status` subject to access and validation.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L185–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L185-L195) `<module>`

---

<a id="e-acc-sinv-375"></a>

### E-ACC-SINV-375 · POS Closing Entry · copy exclusions

`data-model` · trigger `validate` · applies to POS Closing Entry · confidence high

The POS Closing Entry schema defines copy exclusions. Omit `amended_from`, `posting_time` when copying the document.

**Evidence** [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`; [pos_closing_entry.json L168–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L168-L176) `<module>`; [pos_closing_entry.json L216–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L216-L223) `<module>`

---

<a id="e-acc-sinv-376"></a>

### E-ACC-SINV-376 · POS Closing Entry Detail · record structure

`data-model` · trigger `validate` · applies to POS Closing Entry Detail · confidence high

POS Closing Entry Detail is a child table. The schema always marks the following fields as required — `mode_of_payment`, `opening_amount`, `closing_amount`. Change tracking is enabled.

**Evidence** [pos_closing_entry_detail.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.py#L8-L9) `<module>`; [pos_closing_entry_detail.json L15–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L15-L59) `<module>`; [pos_closing_entry_detail.json L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L64-L64) `<module>`; [pos_closing_entry_detail.json L68–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L68-L71) `<module>`

---

<a id="e-acc-sinv-377"></a>

### E-ACC-SINV-377 · POS Closing Entry Detail · initial values

`defaulting` · trigger `before_insert` · applies to POS Closing Entry Detail · confidence high

Count opening, closing, expected and difference amounts in company currency. Only closing is editable among these amounts and defaults to zero.

**Evidence** [pos_closing_entry_detail.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.py#L8-L9) `<module>`; [pos_closing_entry_detail.json L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L48-L56) `<module>`; [pos_closing_entry_detail.json L19–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L19-L56) `<module>`

---

<a id="e-acc-sinv-378"></a>

### E-ACC-SINV-378 · POS Closing Entry Taxes · record structure

`data-model` · trigger `validate` · applies to POS Closing Entry Taxes · confidence high

POS Closing Entry Taxes is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_closing_entry_taxes.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.py#L8-L9) `<module>`; [pos_closing_entry_taxes.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L12-L28) `<module>`; [pos_closing_entry_taxes.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L33-L33) `<module>`; [pos_closing_entry_taxes.json L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L38-L41) `<module>`

---

<a id="e-acc-sinv-379"></a>

### E-ACC-SINV-379 · POS Customer Group · record structure

`data-model` · trigger `validate` · applies to POS Customer Group · confidence high

POS Customer Group is a child table. The schema always marks the following fields as required — `customer_group`.

**Evidence** [pos_customer_group.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.py#L8-L9) `<module>`; [pos_customer_group.json L11–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L11-L20) `<module>`; [pos_customer_group.json L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L25-L25) `<module>`; [pos_customer_group.json L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L29-L30) `<module>`

---

<a id="e-acc-sinv-380"></a>

### E-ACC-SINV-380 · POS Field · record structure

`data-model` · trigger `validate` · applies to POS Field · confidence high

POS Field is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_field.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.py#L9-L10) `<module>`; [pos_field.json L18–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L18-L67) `<module>`; [pos_field.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L72-L72) `<module>`; [pos_field.json L76–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L76-L79) `<module>`

---

<a id="e-acc-sinv-381"></a>

### E-ACC-SINV-381 · POS Field · initial values

`defaulting` · trigger `before_insert` · applies to POS Field · confidence high

The POS Field schema defines initial values. Initialize `reqd`, `read_only` to `0`.

**Evidence** [pos_field.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.py#L9-L10) `<module>`; [pos_field.json L45–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L45-L56) `<module>`

---

<a id="e-acc-sinv-382"></a>

### E-ACC-SINV-382 · POS Invoice · record structure

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

POS Invoice is a submittable document. The schema always marks the following fields as required — `naming_series`, `is_pos`, `company`, `posting_date`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `base_net_total`, `base_grand_total`, `grand_total`, `debit_to`. Change tracking is enabled. The title comes from `customer_name`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L5-L5) `<module>`; [pos_invoice.json L198–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L198-L340) `<module>`; [pos_invoice.json L341–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L341-L483) `<module>`; [pos_invoice.json L484–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L484-L626) `<module>`; [pos_invoice.json L627–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L627-L772) `<module>`; [pos_invoice.json L773–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L773-L915) `<module>`; [pos_invoice.json L916–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L916-L1062) `<module>`; [pos_invoice.json L1063–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1063-L1205) `<module>`; [pos_invoice.json L1206–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1206-L1348) `<module>`; [pos_invoice.json L1349–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1349-L1495) `<module>`; [pos_invoice.json L1496–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1496-L1638) `<module>`; [pos_invoice.json L1643–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1643-L1643) `<module>`; [pos_invoice.json L1698–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1698-L1703) `<module>`

---
