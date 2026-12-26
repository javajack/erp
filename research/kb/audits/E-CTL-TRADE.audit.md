# E-CTL-TRADE audit

26 December 2026 · Buying, selling, returns and status tracking

**22 of 70 sampled rules need correction.** 14 have high-severity findings. The most consequential errors concern which row controls rounding, when negative stock is allowed, and how repeated costs and cancelled movements change inventory value.

## Rule results

| Verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 48 | 48 |
| incomplete | 11 | 5 | 0 | 0 | 16 |
| inaccurate | 3 | 3 | 0 | 0 | 6 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 14 | 8 | 0 | 48 | 70 |

The input sampled no dispositions. Both agree and disagree have zero results.

## Completeness

The six functions contain 78 distinct behaviours. The linked rules omit 9 of them. Each numbered entry in a function record describes a check, selection, calculation, default, mutation or result. The missing list identifies the gaps in that inventory.

| Function | Linked rule | Found | Missing |
|---|---|---:|---:|
| `BuyingController.create_package_for_transfer` | E-CTL-TRADE-008 | 14 | 2 |
| `get_returned_batches` | E-CTL-TRADE-146 | 15 | 2 |
| `BuyingController._spread_charge_over_items` | E-CTL-TRADE-046 | 11 | 1 |
| `give_back_stock_reservations` | E-CTL-TRADE-227 | 16 | 2 |
| `SellingController.get_other_deliveries_of_order_rows` | E-CTL-TRADE-219 | 12 | 2 |
| `SellingController.get_sle_for_source_warehouse` | E-CTL-TRADE-201 | 10 | 0 |

## Recurring errors

- **Source and target fields get confused.** Rule 092 attributes the rounding decision to the destination. Rule 123 collapses two packed-row links into one. Rule 353 treats a model update as a direct write, losing change handlers.
- **A helper call can have a narrower effect than its name suggests.** Rule 080 describes movement deletion on every purchase invoice. The helper returns early when the invoice does not update stock. Rule 200 mistakes a caller option for the entire negative-stock policy.
- **Final values depend on earlier state.** Rule 046 describes one allocation but leaves out accumulation. Rule 399 omits the treatment of depleted bins and tiny balances. Rule 400 leaves unclear when a zero ends the search.
- **Related rules sometimes carry essential qualifications.** Rule 076 describes the general stock reversal process omitted by 072 and 074. Rule 144 supplies the subcontracting exception to 143. These are gaps in individual sampled rules. They do not establish that the entire package lacks the behaviour.

## High-severity findings

### E-CTL-TRADE-034 · Purchase expense pair

**Incomplete · High**

buying_controller.py 840–851 resolves accounts before testing for zero expense. The empty errors list misses the refusal in 810–826. A stock row missing an account after company fallback can block even a zero-value posting. stock_controller.py 2491–2518 confirms the currency argument is omitted from the map. The debit and credit swaps are supported by general_ledger.py 824–846.

**Corrected statement**

When Accounts Settings enables book_stock_expense_gl_entries, exclude non-stock-updating invoices and skip non-stock rows. Resolve both accounts, filling gaps from Company and failing on either unresolved account before calculating the amount. Subtract separately rounded landed cost from separately rounded valuation times stock quantity at base amount precision. For a nonzero result debit expense and credit contra with the signed amount, reciprocal references, item and row cost center. Pass the item to the GL builder. Cancellation swaps the two sides.

### E-CTL-TRADE-036 · Tax remainder in item valuation

**Incomplete · High**

The validate trigger is too broad for buying transactions. buying_controller.py 96–98 calls this step only for Purchase Receipt and Purchase Invoice. The eligibility test at 926–927 also has an explicit zero-rate branch at 986–987. Skipping an ineligible row can leave a stale valuation.

**Corrected statement**

During purchase receipt or invoice validation precompute valuation taxes and charges. Zero valuation on rows without a code or with both accepted and rejected quantities zero. For other rows use the outstanding net tax at zero-based position maximum index minus one, otherwise calculate and subtract the share. Zero the rate for non-stock, non-asset rows after allocation. For stock and assets round the share plus indexed charges, default zero, at item tax precision.

### E-CTL-TRADE-046 · Allocate a single charge

**Incomplete · High**

buying_controller.py 1140–1147 adds both ordinary shares and the final residual to existing per-index totals, starting at zero only for a missing key. The rule gives standalone shares but omits accumulation. Lines 1093–1097 reuse one map across charges. The helper also runs outside update_valuation_rate at 1201 and return_charges.py 63.

**Corrected statement**

For item valuation, tax capitalization or freight apportionment, allocate into the supplied map. Stop if the charge is zero or there are no items. Start with signed base net weights by index, switching to chargeable quantities when their sum vanishes. Stop if the replacement sum is also zero. In input order skip zero weights. Divide each nonfinal weight by the total, multiply by the charge and round at that row’s tax precision. Subtract each rounded share from the balance. Round the balance for the final participant. Add every share to the existing indexed amount or zero.

### E-CTL-TRADE-051 · Unlinked transit rate

**Incomplete · High**

The row tests and conversion match 1265–1299, but the trigger omits the enclosing restrictions at buying_controller.py 1214–1231. Accounts controller 3435–3450 requires the internal supplier to represent the buying company. An external unlinked purchase does not request a transit cost here.

**Corrected statement**

From set_incoming_rate run this lookup only for internal Purchase Receipts or internal stock-updating Purchase Invoices, including returns. The internal supplier must represent the buying company. If no original return detail, mapped component or direct sales detail applies, request the item rate at the source for negated stock quantity with bundle, company, voucher and row, the row’s allow_zero_valuation flag, posting or transaction date and posting or current time. Suppress missing-rate refusal and multiply by the row factor or one.

### E-CTL-TRADE-072 · Source issue before acceptance

**Incomplete · High**

buying_controller.py 1425–1432 and 1689–1721 tests computed accepted stock units, which can differ from entered units. stock_controller.py 1567–1602 adds dimensions and cancellation tracking. The reversal description stops at sign change, omitting the checks and directional cost recovery in stock_ledger.py 279–306 and stock/utils.py 761–773. Rule 076 covers the general mechanism separately. See stock_ledger.py 175–240 and 401–435 for the refusal and cancellation conditions.

**Corrected statement**

Update ordered and reserved quantities. For stock rows with nonzero source units and either a destination or zero computed accepted units, issue from an existing source first on ordinary submission or return cancellation. Use the row bundle except that internal return cancellation starts from the detail and source ledger lookup. Resolve source tracking. Negate source units and set the row rate as outgoing. Request recalculation and mark the entry dependent on the detail. Apply inventory dimensions and copy populated legacy tracking on cancellation. For standard-cost items, reject entries earlier than the latest submitted cost boundary, except its own revaluation. At equal posting times reject cancellation if the original predates the revaluation by creation time. On cancellation check submitted valuation reposts for this voucher that do not recreate ledgers. Block one in progress and skip and cancel a queued one. Mark active voucher entries cancelled. Refresh future-entry detection. Negate cancelled quantities. If the resulting direction lacks a rate, recover absolute value change per unit from the newest entry matching voucher type, number, detail and item, regardless of warehouse. Default to zero and clear the opposite rate. Skip zero trade movements.

### E-CTL-TRADE-074 · Deferred source reversal

**Incomplete · High**

buying_controller.py 1683–1694, 1764–1792 and 1810–1811 support the deferred order. The rule omits the initially empty bundle outside internal cancellation and the incoming-rate recovery for a reversed issue in stock_ledger.py 279–306. See stock/utils.py 761–773 and companion rule 076. See stock_ledger.py 175–240 and 401–435 for the refusal and cancellation conditions.

**Corrected statement**

For stock rows with a source, nonzero source units and either a destination or zero computed accepted units, defer the source on normal cancellation or return submission. Start without a package. On internal cancellation look up the active bundle at source if rejection has a bundle, otherwise at destination. Resolve reversal tracking, prepare negated source units with recalculation, set the internal return’s incoming return rate and append after any rejection. For standard-cost items, reject entries earlier than the latest submitted cost boundary, except its own revaluation. At equal posting times reject cancellation if the original predates the revaluation by creation time. On cancellation check submitted valuation reposts for this voucher that do not recreate ledgers. Block one in progress and skip and cancel a queued one. Mark active voucher entries cancelled. Refresh future-entry detection. Negate cancelled quantities. If the resulting direction lacks a rate, recover absolute value change per unit from the newest entry matching voucher type, number, detail and item, regardless of warehouse. Default to zero and clear the opposite rate. Skip zero trade movements.

### E-CTL-TRADE-092 · Receipt and return progress rounding

**Inaccurate · High**

buying_controller.py 2290–2318 supplies two independent callbacks. At status_updater.py 659–666 and 707–714 the updater passes the current source child to the callback. Only precision comes from the target. purchase_receipt.py 200 and 274 install different helpers, so the single receipt trigger also misses the return path.

**Corrected statement**

For receipt progress sum quantity times factor, including any second source. For receipt return progress sum negated received quantity times factor. Evaluate rounding on the source child being processed. Use Stock Settings.allow_to_edit_stock_uom_qty_for_purchase or that child’s whole-number stock UOM. For returns also round for a stock or fixed-asset item. When enabled, round the aggregate once to the target field’s precision.

### E-CTL-TRADE-123 · Return mapping contract

**Inaccurate · High**

At sales_and_purchase_return.py 1183–1188 only the packed row name goes to return_against_packed_item. The parent detail has its own destination and is subsequently changed to a target index at 931–938. Direct serial and batch preservation also describes only the initial map, as 1071–1099 can clear or filter them. Frappe mapper.py 92–101, 135–147 and 172–173 add permissions and child selection.

**Corrected statement**

Map a submitted source into the same type or supplied target. Require source read and target create access, with the create check deferred under strict permissions. Respect any selected children. Select nonzero rejected quantity in rejection mode, otherwise quantity or rejection. Initially copy serial, batch, BOM and zero-value permission, negate quantity and clear pricing rules. Run row processing including tracking cleanup. Negate schedule payments. Copy the packed parent detail separately and put only the source packed row name in return_against_packed_item. Document processing rekeys the packed parent to the mapped item index.

### E-CTL-TRADE-143 · Original ledger filters

**Incomplete · High**

sales_and_purchase_return.py 1388–1415 and 1453–1467 describe the initial filter. The unqualified warehouse restriction misses the override immediately before return at 1417–1450. For a referenced Subcontracting Receipt the final filter can force an original warehouse even if the current warehouse is outside the list. Rule 144 separately documents this.

**Corrected statement**

Filter by type, original voucher, item and any original detail resolved from the supplied row or else storage. For purchase receipts, purchase invoices and subcontracting receipts initially add a warehouse filter only if the candidate matches a populated warehouse on the submitted original detail. A supplied row takes precedence and uses rejection when only rejected quantity exists. For a linked subcontracting receipt whose candidate equals the return’s main warehouse, override with original acceptance unless the return is flagged and its populated warehouse equals original rejection, in which case use that rejection warehouse. No cancellation filter is added.

### E-CTL-TRADE-197 · Return cost selection

**Incomplete · High**

selling_controller.py 757–762 restricts the linked current-valuation path to Moving Average returns with neither serial nor batch tracking. Lines 802–819 and 845–850 give different cost sources. The rule leaves the tracking distinction undefined, so a linked tracked return could keep a current cost.

**Corrected statement**

After the earlier zero-cost branches, use current valuation for unlinked rows and linked Moving Average returns without either tracking flag. If that linked lookup leaves no cost, fetch the original return rate. If an unlinked external return still lacks a cost and disallows zero, use its selling rate. Other linked rows, including tracked Moving Average returns, use the return-rate lookup directly.

### E-CTL-TRADE-200 · Sales stock posting sequence

**Inaccurate · High**

The claim that negative stock is allowed only on request is false. selling_controller.py 893 forwards a flag. stock_ledger.py 360–387, 879–912 and 3646–3651 also honor Stock Settings or the Item flag. Lines 1572–1577 and 3470–3473 retain serial and reservation checks. The reversal field also omits cancellation checks and directional rate recovery at 279–306. See stock_ledger.py 175–240 and 401–435 for the refusal and cancellation conditions. Rate recovery uses stock/utils.py 761–773.

**Corrected statement**

Refresh reservations and missing packed bundles. For stock flag one and nonzero expanded quantity repair a zero factor from the item and unit or one. Put an existing source before any target on ordinary submission or return cancellation and after it on ordinary cancellation or return submission. Include any target and forward the negative-stock option. Either Stock Settings or the item can also allow negative stock. Direct serials still invoke balance validation outside landed-cost processing, and drawing reserved stock under settings alone still invokes the future reservation check. For standard-cost items, reject entries earlier than the latest submitted cost boundary, except its own revaluation. At equal posting times reject cancellation if the original predates the revaluation by creation time. On cancellation check submitted valuation reposts for this voucher that do not recreate ledgers. Block one in progress and skip and cancel a queued one. Mark active voucher entries cancelled. Refresh future-entry detection. Negate cancelled quantities. If the resulting direction lacks a rate, recover absolute value change per unit from the newest entry matching voucher type, number, detail and item, regardless of warehouse. Default to zero and clear the opposite rate. Skip zero trade movements.

### E-CTL-TRADE-256 · Percentage limit and bypass

**Incomplete · High**

status_updater.py 480–483 selects the branch by whether the reference field name contains qty and permits three allowance overrides. The rule gives only role settings. Choosing a role by transaction label or always using Stock Settings can change an over-delivery or billing decision. See 491–535 and 943–958.

**Corrected statement**

For a nonzero reference on the allowance path, classify as quantity when the reference field name contains qty, otherwise amount. For quantity checks default to Item and Stock Settings over_delivery_receipt_allowance, honoring item_allowance_field, global_allowance_field and global_allowance_doctype. Amount uses over_billing_allowance from Item or Accounts Settings. Use the nonzero item value or global fallback. If signed excess divided by reference times 100 exceeds allowance by more than 0.01, compute the maximum as reference times (100 plus allowance) divided by 100 and reduction as target less maximum. Use Stock Settings.role_allowed_to_over_deliver_receive only for delivery or receipt quantities and Accounts Settings.role_allowed_to_over_bill for amounts. Alert role holders in orange with the field, reduction, item and role. Otherwise invoke the limit handler, which exempts amounts for internal customers on Sales Invoices or Delivery Notes and internal suppliers on Purchase Invoices or Purchase Receipts.

### E-CTL-TRADE-399 · Queue rate on untracked stock

**Incomplete · High**

stock/utils.py 511–540 and 610–621 delegate the totals and removals. The helpers in stock/valuation.py 33–41, 141–156, 248–263 and 274–282 zero tiny residuals and totals and extend a depleted queue at the last consumed rate. Those steps affect both price and whether a zero result suppresses fallback. The prior lookup uses stock_ledger.py 2843–2847 and 2863–2930. Requested units differ at selling_controller.py 764–788 and buying_controller.py 510–517.

**Corrected statement**

Use the latest active entry through the posting timestamp for the supplied item and warehouse, breaking ties by newest creation without serial filtering. A sales return uses the selected quantity and other sales negate it. A standalone debit note uses row quantity times its conversion factor rounded at stock quantity precision. Moving Average takes its valuation rate. For FIFO or LIFO with a nonempty queue, use all bins for nonnegative or missing quantity. For a negative request consume the absolute quantity in method order, pricing any shortage at the last consumed rate. Treat residual quantities and selected total quantity and value with absolute magnitude below 0.0000001 as zero. Divide selected value by quantity or return zero on zero quantity. Only a null result, including no usable queue, starts fallback.

### E-CTL-TRADE-400 · Missing valuation fallback

**Incomplete · High**

selling_controller.py 709 and 798–800 turns on missing-rate refusal specifically for standalone returns. buying_controller.py 524 and stock/utils.py 415 leave price fallbacks enabled for debit notes. stock_ledger.py 3141–3190 accepts ledger zero immediately but skips zero master prices. The rule leaves the refusal flag for sales and the two zero cases unspecified.

**Corrected statement**

Standalone sales returns request refusal and disable price fallbacks. Other sales and standalone purchase debit notes allow price fallbacks and suppress that refusal. Select the newest active nonnegative item and warehouse rate, excluding the named voucher pair and ordering by posting time then creation descending. Include all earlier posting times. For tied timestamps require earlier creation if a creation cutoff was supplied. Accept even a ledger zero. With no row and fallbacks enabled take the first truthy item valuation, standard rate or company-currency buying price divided by its unit factor. If unresolved, return zero unless refusal is requested, zero is disallowed and perpetual inventory is enabled. In that case stop with an error. Suggest an incoming transaction or explicit zero authorization. Also suggest an item valuation when fallbacks are enabled or an entered incoming rate when disabled.

## Method and scope

The review covered all 148 citations across 137 distinct ranges. It used static reading of ERPNext at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35` and the local Frappe dependency at `1e59ebb8121933131de8bea83d58e8e6c80ac43b`. No application code was imported or executed. Line references use the source filenames or controller names in the pinned trees.

Each verdict covers the sampled behaviour and its material dependencies. A narrow calculation can be faithful even when another rule handles an adjacent check. A missing guard or side effect counts when it changes that calculation, decision or posting. Severity reflects the implementation impact. The function comparisons use only the linked rule IDs. The counts describe the sample.
