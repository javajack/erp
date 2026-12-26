# E-SELL-ORDER audit 3

## Counts
Rules judged: 30. faithful 26, incomplete 3, inaccurate 1, wrong-citation 0.
Severity of findings: high 0, medium 2 (095, 388), low 2 (209, 222).
Dispositions sampled: 0. Functions checked: 4; behaviours found missing: 2 (get_customer_primary 1, get_valid_items 1).

## High-severity findings
None.

## Medium findings
- E-SELL-ORDER-095: Says records are named from the naming series. The JSON autoname (line 6) is overridden by Customer.autoname (customer.py 127-134): the global default cust_master_name selects the customer name (with collision suffix), the naming series, or the generic naming options of the DocType. This also contradicts rule 004.
- E-SELL-ORDER-388: The price lookup at lines 1377-1381 (get_item_details.py 1315-1318 and insert_item_price 1379 onward) can write the price master. When the buying list has no price, or Stock Settings update_existing_price_list_rate is on, and auto_insert_price_list_rate_if_missing is on, the price list currency equals the order currency and the user may write Item Price, an Item Price is inserted or updated from the line context, whose rate was copied from the sales order row. When no price is found the line rate becomes 0.

## Pattern
- Generated identity rules read the DocType JSON and ignore a controller override (095).
- Side effects or gates inside a called helper are left out (388, 209, 222).

## Noticed outside the sample
E-SELL-ORDER-081 says a row without serial text is checked against the serial list left over from an earlier row. In installation_note.py lines 144-150 the delivery-row lookup and the match are indented inside the "if d.serial_no" block, so rows without serial text are not checked at all. The rule appears inaccurate.
