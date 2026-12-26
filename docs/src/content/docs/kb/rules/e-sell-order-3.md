---
title: "E-SELL-ORDER: rules 241 to 368"
description: "Rule catalogue for Sales orders, quotations and related selling documents, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Sales orders, quotations and related selling documents](/kb/trade/e-sell-order/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-order-241"></a>

### E-SELL-ORDER-241 · Quotation party type change and labels

`defaulting` · trigger `client` · applies to Quotation · confidence high

Changing `quotation_to` clears `customer_name` (but keeps `party_name`), relabels the customer address and the party field with the party type, and switches the party search: the customer query for Customer, the lead query for Lead and the default search for other types. `party_name` is mandatory once a party type is chosen, and both address pickers use the address query.

**Evidence** [quotation.js L73–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L73-L83) `<module>`; [quotation.js L204–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L204-L227) `<module>`

---

<a id="e-sell-order-242"></a>

### E-SELL-ORDER-242 · Quotation party details

`defaulting` · trigger `client` · applies to Quotation · confidence high

Choosing `party_name` fetches party details and then reapplies the price list. Nothing is fetched without a party; the choice is undone and refused when the quotation has no `transaction_date` (needed to apply taxes) or no `company`, and the price list is reapplied only after details have been returned. For a Lead with a party name the lead details are also fetched for the transaction date and company and written to the form while party-change handlers are suppressed.

**Refused when**

- The transaction date is missing when the party is chosen.
- The company is missing when the party is chosen.

**Evidence** [quotation.js L93–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L93-L102) `<module>`; [quotation.js L259–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L259-L283) `<module>`; [party.js L56–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L56-L104) `<module>`; [party.js L121–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L121-L148) `<module>`

---

<a id="e-sell-order-243"></a>

### E-SELL-ORDER-243 · Quotation party checks and address filter

`validation` · trigger `client` · applies to Quotation · confidence high

Addresses are limited to those linked to the quotation party. Before actions that need company and party, a quotation without `quotation_to` is refused with a message; for a Lead the check passes, and other party types use the standard selling check.

**Refused when**

- A missing `quotation_to` stops the action with a message asking for it.

**Evidence** [quotation.js L233–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L233-L257) `<module>`

---

<a id="e-sell-order-244"></a>

### E-SELL-ORDER-244 · Default validity date of a new quotation

`defaulting` · trigger `client` · applies to Quotation · confidence high

A new quotation without `valid_till` gets the transaction date plus the system default number of validity days (`quotation_valid_till`), or, when that default is not set, the transaction date plus one month.

**Settings**

- The system default `quotation_valid_till` gives the number of days.

**Evidence** [quotation.js L113–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L113-L125) `<module>`

---

<a id="e-sell-order-245"></a>

### E-SELL-ORDER-245 · Actions on a submitted quotation

`permission` · trigger `client` · applies to Quotation · confidence high

On a submitted quotation whose status is neither Lost nor Ordered, Sales Order creation and Update Items are offered when the user may create sales orders and either expired quotations are allowed, or `valid_till` is empty or not before today. Set as Lost is offered to users with write permission regardless of expiry.

**Settings**

- The system default `allow_sales_order_creation_for_expired_quotation` permits ordering from an expired quotation.
- The system default `allow_sales_order_creation_for_expired_quotation` keeps the Sales Order action available after `valid_till`.

**Edge cases**

- A Partially Ordered quotation still shows Set as Lost, but the server refuses the request (rule [E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305)).

**Evidence** [quotation.js L127–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L127-L150) `<module>`

---

<a id="e-sell-order-246"></a>

### E-SELL-ORDER-246 · Get items from opportunities

`integration` · trigger `client` · applies to Quotation · confidence high

A draft quotation lets users who may read Opportunity pull from opportunities of the quotation's company whose status is neither Lost nor Closed. The search presets the party to the quotation's `party_name`, searched in the document type named by `quotation_to`, and presets the opportunity type with the quotation's `order_type` value.

**Evidence** [quotation.js L152–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L152-L187) `<module>`

---

<a id="e-sell-order-247"></a>

### E-SELL-ORDER-247 · Alternative item selection before ordering

`integration` · trigger `client` · applies to Quotation, Quotation Item · confidence high

When a quotation has any alternative row, creating a Sales Order first shows the rows that are alternatives or have an alternative; the user selects rows, which cannot be added or removed, and the selection is passed as `selected_items` to the mapping. Without alternative rows the mapping opens directly.

**Edge cases**

- The browser does not check that exactly one item of each alternative set is selected; the selection is passed to the server mapping as made.

**Evidence** [quotation.js L190–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L190-L202) `<module>`; [quotation.js L330–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L330-L376) `<module>`

---

<a id="e-sell-order-248"></a>

### E-SELL-ORDER-248 · Quotation list bulk actions and indicator

`report` · trigger `client` · applies to Quotation · confidence high

The quotation list filter on recipient type offers Customer and Lead only. Users with create permission can bulk create Sales Orders or Sales Invoices from selected quotations. Indicators are Open (orange), Partially Ordered (yellow), Ordered (green), Lost and Expired (gray).

**Evidence** [quotation_list.js L2–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation_list.js#L2-L39) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-249"></a>

### E-SELL-ORDER-249 · Proforma validation order and feature switch

`validation` · trigger `validate` · applies to Proforma Invoice · confidence high

Saving or submitting a Proforma Invoice first requires the Selling Settings switch `enable_proforma_invoice`, then runs in this order: the amendment check, the order state check, the duplicate line check, copying of line values from the order, the total quantity and the clearing of generated values. The same switch guard is applied when a proforma is made from an order. Emailing an issued proforma and listing the order lines for the dialog do not call it.

**Settings**

- Selling Settings `enable_proforma_invoice` switches the whole feature on.

**Refused when**

- Saving is refused when proforma invoices are not enabled in Selling Settings.

**Evidence** [proforma_invoice.py L47–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L47-L54) `ProformaInvoice.validate`; [proforma_invoice.py L264–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L264-L264) `make_proforma_invoice`; [proforma_invoice.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L352-L354) `validate_feature_enabled`

---

<a id="e-sell-order-250"></a>

### E-SELL-ORDER-250 · Proforma requires a submitted, readable sales order

`validation` · trigger `validate` · applies to Proforma Invoice · confidence high

The Sales Order named on the proforma is loaded with a read permission check for the current user, and it must be submitted (document status 1).

**Refused when**

- A draft or cancelled order is refused.
- A user without read access to the order is refused by the permission check.

**Evidence** [proforma_invoice.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L56-L60) `ProformaInvoice.validate_sales_order`

---

<a id="e-sell-order-251"></a>

### E-SELL-ORDER-251 · One proforma line per sales order line

`validation` · trigger `validate` · applies to Proforma Invoice · confidence high

Each Sales Order line (`so_detail`) may appear only once on a proforma, because the printed document and its totals are keyed by it.

**Refused when**

- A second row for the same order line is refused, naming both row numbers.

**Evidence** [proforma_invoice.py L62–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L62-L72) `ProformaInvoice.validate_duplicate_lines`

---

<a id="e-sell-order-252"></a>

### E-SELL-ORDER-252 · Copy proforma line details from the order

`defaulting` · trigger `validate` · applies to Proforma Invoice · confidence high

For every proforma row the matching line of the named order supplies `item_code`, `item_name` and `uom`, overwriting what the client sent. The row `description` is kept when filled and otherwise copied from the order line. The order line rate is then used for pricing the row.

**Refused when**

- A row whose `so_detail` is not a line of the named order is refused.

**Evidence** [proforma_invoice.py L74–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L74-L96) `ProformaInvoice.set_item_values`

---

<a id="e-sell-order-253"></a>

### E-SELL-ORDER-253 · Proforma row rate and amount by basis

`calculation` · trigger `validate` · applies to Proforma Invoice · confidence high

Every proforma row must have a positive quantity. In Amount basis (`based_on`) the amount must also be positive and the rate becomes amount divided by quantity. In any other basis the rate is the Sales Order line rate and the amount is quantity times that rate. No explicit rounding is applied here, and neither basis compares the figures with the quantity or amount still open on the order.

**Refused when**

- A zero or negative quantity is refused.
- In Amount basis a zero or negative amount is refused.

**Evidence** [proforma_invoice.py L98–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L98-L108) `ProformaInvoice.set_rate_and_amount`

---

<a id="e-sell-order-254"></a>

### E-SELL-ORDER-254 · Proforma cannot be amended

`validation` · trigger `validate` · applies to Proforma Invoice · confidence high

A proforma that carries `amended_from` cannot be saved; a new proforma has to be created instead of amending a cancelled one.

**Refused when**

- Any amendment of a Proforma Invoice is refused.

**Evidence** [proforma_invoice.py L110–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L110-L116) `ProformaInvoice.validate_amended_doc`

---

<a id="e-sell-order-255"></a>

### E-SELL-ORDER-255 · Proforma total quantity and reset of generated values

`calculation` · trigger `validate` · applies to Proforma Invoice · confidence high

`total_qty` is the sum of the row quantities. On every validation `proforma_pdf` is emptied and `grand_total` set to 0, so values sent by a client are never kept; both are filled again only at submission.

**Evidence** [proforma_invoice.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L127-L128) `ProformaInvoice.set_total_qty`; [proforma_invoice.py L130–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L130-L133) `ProformaInvoice.clear_generated_values`

---

<a id="e-sell-order-256"></a>

### E-SELL-ORDER-256 · Proforma status lifecycle

`state` · trigger `on_submit` · applies to Proforma Invoice · confidence high

Before submission the status is set to Issued, on submission the PDF is generated and attached, and on cancellation the status is written as Cancelled. The attached file is not removed by cancellation.

**Evidence** [proforma_invoice.py L118–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L118-L119) `ProformaInvoice.before_submit`; [proforma_invoice.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L121-L122) `ProformaInvoice.on_submit`; [proforma_invoice.py L124–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L124-L125) `ProformaInvoice.on_cancel`

---

<a id="e-sell-order-257"></a>

### E-SELL-ORDER-257 · Attach the proforma PDF

`integration` · trigger `on_submit` · applies to Proforma Invoice · confidence high

At submission an adjusted in-memory copy of the order is built, its grand total is stored in the proforma `grand_total`, and it is rendered as a Sales Order print with the proforma `print_format` and `letter_head`, using the proforma name as file name. The file is saved as a private attachment of the proforma and its address stored in `proforma_pdf`.

**Evidence** [proforma_invoice.py L135–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L135-L138) `ProformaInvoice.generate_and_attach_pdf`; [proforma_invoice.py L140–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L140-L151) `ProformaInvoice.render_pdf`

---

<a id="e-sell-order-258"></a>

### E-SELL-ORDER-258 · Build the in-memory order copy for a proforma

`calculation` · trigger `on_submit` · applies to Proforma Invoice · confidence high

The order is loaded afresh and never saved. Order level fixed charges are scaled first, while all order lines are still present; then only the lines named on the proforma are kept. Each kept line takes the proforma quantity, rate and description, its `price_list_rate` is set to the same rate, and pricing rules, margin type and value, discount amount and discount percentage are cleared so nothing can recompute the rate. Totals are recalculated with the standard tax engine, and the proforma number, date and `hide_item_qty` flag are put on the copy for printing.

**Refused when**

- A negative resulting grand total is refused, which stops the submission.

**Evidence** [proforma_invoice.py L153–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L153-L171) `ProformaInvoice.get_sales_order_copy`; [proforma_invoice.py L328–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L328-L338) `set_proforma_line`

---

<a id="e-sell-order-259"></a>

### E-SELL-ORDER-259 · Proforma share of the order

`calculation` · trigger `on_submit` · applies to Proforma Invoice · confidence high

The share of the order covered by a proforma is the sum of the proforma row amounts divided by the order `total`. When the order total is zero the share is 1.

**Evidence** [proforma_invoice.py L173–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L173-L177) `ProformaInvoice.get_order_share`

---

<a id="e-sell-order-260"></a>

### E-SELL-ORDER-260 · Scale fixed discount and actual charges to the share

`calculation` · trigger `on_submit` · applies to Proforma Invoice · confidence high

On the in-memory order copy, when no additional discount percentage is set, the fixed `discount_amount` is multiplied by the proforma share and rounded to its field precision. Every tax row of charge type Actual has its `tax_amount` multiplied by the share and rounded to its precision. Percentage based discounts and taxes are not scaled here and follow from the recalculation. The stored Sales Order is not changed.

**Evidence** [proforma_invoice.py L341–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L341-L349) `prorate_fixed_charges`; [proforma_invoice.py L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L153-L161) `ProformaInvoice.get_sales_order_copy`

---

<a id="e-sell-order-261"></a>

### E-SELL-ORDER-261 · Keep the entered amounts in proforma totals

`calculation` · trigger `on_submit` · applies to Proforma Invoice · confidence high

The proforma variant of the tax engine first computes item values the standard way and then, unless a discount amount is being applied in that calculation pass, overwrites each line `amount` and `net_amount` with the proforma row amount rounded to the amount precision. The company currency values of both are the transaction values times `conversion_rate`, rounded to their field precision. This avoids a difference between the entered amount and the rounded rate times quantity.

**Evidence** [proforma_invoice.py L165–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L165-L165) `ProformaInvoice.get_sales_order_copy`; [proforma_invoice.py L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L194-L196) `ProformaTotals.__init__`; [proforma_invoice.py L198–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L198-L204) `ProformaTotals.calculate_item_values`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-sell-order-262"></a>

### E-SELL-ORDER-262 · Proforma email subject and body

`integration` · trigger `called-by:send_proforma_email` · applies to Proforma Invoice · confidence high

The mail subject and body come from the Selling Settings email template `proforma_email_template`, rendered with the proforma as `doc`; without a template a default subject naming the proforma and a short default message are used.

**Settings**

- Selling Settings `proforma_email_template` selects the template.

**Evidence** [proforma_invoice.py L179–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L179-L185) `ProformaInvoice.get_email_content`

---

<a id="e-sell-order-263"></a>

### E-SELL-ORDER-263 · Order lines offered to the proforma dialog

`report` · trigger `api:erpnext.selling.doctype.proforma_invoice.proforma_invoice.get_sales_order_items` · applies to Proforma Invoice · confidence high

The method requires read permission on the named Sales Order (including user permission restrictions) and returns every order line with item code, name, description, unit, line id, quantity, rate and amount, plus the quantity and amount already on issued proformas, all numbers defaulting to 0. It does not check that proforma invoices are enabled or that the order is submitted.

**Evidence** [proforma_invoice.py L208–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L208-L228) `get_sales_order_items`

---

<a id="e-sell-order-264"></a>

### E-SELL-ORDER-264 · Totals already issued per order line

`calculation` · trigger `called-by:get_sales_order_items` · applies to Proforma Invoice · confidence high

Already proformed figures are the sums of quantity and amount, grouped by order line, over the rows of submitted proformas of that order. Draft and cancelled proformas do not count, and an order without submitted proformas gives no entries.

**Evidence** [proforma_invoice.py L231–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L231-L245) `get_proformed_totals`

---

<a id="e-sell-order-265"></a>

### E-SELL-ORDER-265 · Create and submit a proforma from the order

`integration` · trigger `api:erpnext.selling.doctype.proforma_invoice.proforma_invoice.make_proforma_invoice` · applies to Proforma Invoice · confidence high

The method requires the feature switch, then builds a proforma for the order with the given basis (default Quantity). `hide_item_qty` is honoured only in Amount basis. The naming series is applied when given; the print format is the argument, else Selling Settings `default_proforma_print_format`, else Proforma Invoice. Rows are taken from the JSON list with order line, quantity, amount and description, and the document is inserted and submitted in one call, so normal create and submit permissions apply. It returns the name.

**Settings**

- Selling Settings `default_proforma_print_format` is the fallback print format.

**Refused when**

- An empty row list is refused, asking for a quantity or amount.

**Evidence** [proforma_invoice.py L248–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L248-L276) `make_proforma_invoice`; [proforma_invoice.py L278–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L278-L294) `make_proforma_invoice`

---

<a id="e-sell-order-266"></a>

### E-SELL-ORDER-266 · Email an issued proforma

`integration` · trigger `api:erpnext.selling.doctype.proforma_invoice.proforma_invoice.send_proforma_email` · applies to Proforma Invoice · confidence high

On a POST request the caller needs email permission on the proforma, which must be submitted, have a PDF address and have the matching File record attached to this proforma. The recipients text is split on commas, trimmed and empty parts dropped, and the mail is queued with the PDF attached. Then `sent_on` is set to the current time and `emailed_to` to the recipients text as entered, overwriting any earlier send, so no history is kept. The feature switch is not checked.

**Refused when**

- The proforma is not submitted.
- The proforma has no PDF address.
- No File record for the PDF is attached to the proforma.

**Edge cases**

- A recipients text of only commas or blanks gives an empty recipient list, which the method does not refuse itself.

**Evidence** [proforma_invoice.py L297–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L297-L325) `send_proforma_email`

---

<a id="e-sell-order-268"></a>

### E-SELL-ORDER-268 · When a Sales Order checks the customer credit limit

`validation` · trigger `on_submit` · applies to Sales Order, Customer · confidence high

A Sales Order runs the customer credit limit check on submission, on every update after submission, and when a submitted order has its status set to Draft, which is how it is re-opened. The check is skipped entirely when the Sales Order bypass is on for the customer: the flag on the customer credit limit row of the company, or, only when the customer has no limit amount of its own, the flag on the customer group row.

**Conditions**

- A limit applies from the customer row, else the group row, else the company credit_limit; with no limit nothing is checked.

**Settings**

- Accounts Settings `credit_controller`

**Edge cases**

- An exceeded limit refuses the action unless the user holds the role named as credit_controller in Accounts Settings.

**Evidence** [sales_order.py L680–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L680-L682) `SalesOrder.check_credit_limit`; [sales_order.py L718–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L718-L722) `SalesOrder.update_status`; [sales_order.py L776–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L776-L777) `SalesOrder.on_update_after_submit`; [sales_order.py L599–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L599-L601) `SalesOrder.on_submit`; [customer.py L1072–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1072-L1101) `get_credit_limit_settings`; [customer.py L715–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L737) `check_credit_limit`

---

<a id="e-sell-order-269"></a>

### E-SELL-ORDER-269 · Credit check after items of a submitted order are updated

`validation` · trigger `api:update_child_qty_rate` · applies to Sales Order · confidence high

Updating the item rows of a submitted Sales Order runs the order credit limit check again, with the same bypass rule.

**Evidence** [accounts_controller.py L5407–5408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5407-L5408) `update_child_qty_rate`; [sales_order.py L680–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L680-L682) `SalesOrder.check_credit_limit`

---

<a id="e-sell-order-270"></a>

### E-SELL-ORDER-270 · When a sales invoice checks credit and overdue limits

`validation` · trigger `on_submit` · applies to Sales Invoice, Customer · confidence high

A submitted Sales Invoice that is not a return and not an opening entry checks both limits. The credit limit is checked only when the customer bypasses the check at Sales Order, or some row refers to neither a sales order nor a delivery note; the bypass flag is passed on so that only delivered order amounts count. The overdue threshold check runs in all these invoices.

**Evidence** [sales_invoice.py L619–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L624) `SalesInvoice.on_submit`; [sales_invoice.py L890–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L890-L903) `SalesInvoice.check_credit_limit`; [sales_invoice.py L921–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L921-L924) `SalesInvoice.check_overdue_billing_threshold`; [customer.py L715–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L731) `check_credit_limit`

---

<a id="e-sell-order-271"></a>

### E-SELL-ORDER-271 · When a delivery note checks the credit limit

`validation` · trigger `on_submit` · applies to Delivery Note, Customer · confidence high

A submitted non-return Delivery Note checks the credit limit unless `per_billed` equals 100. Without the Sales Order bypass it checks only when some row refers to neither a sales order nor a sales invoice. With the bypass it checks when some row has no sales invoice reference. In that case a note with a zero net total adds its whole base grand total as extra exposure, at any document status, because such notes are absent from the outstanding figure; a note still in draft with a net total adds each uninvoiced row's share of the base grand total.

**Edge cases**

- On submission the note is already submitted, so the draft share is not added there.

**Evidence** [delivery_note.py L516–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L516-L517) `DeliveryNote.on_submit`; [delivery_note.py L579–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L579-L597) `DeliveryNote.check_credit_limit`; [delivery_note.py L598–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L598-L607) `DeliveryNote.check_credit_limit`; [customer.py L715–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L731) `check_credit_limit`

---

<a id="e-sell-order-272"></a>

### E-SELL-ORDER-272 · When a journal entry checks the credit limit

`validation` · trigger `on_submit` · applies to Journal Entry, Customer · confidence high

After posting its ledger entries, a submitted Journal Entry checks the credit limit of every distinct customer party that has a row with a positive debit, using that customer bypass setting for order exposure.

**Evidence** [journal_entry.py L217–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L220) `JournalEntry.on_submit`; [journal_entry.py L665–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L665-L681) `JournalEntry.check_credit_limit`; [customer.py L715–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L731) `check_credit_limit`

---

<a id="e-sell-order-273"></a>

### E-SELL-ORDER-273 · Blocked customers cannot transact

`validation` · trigger `called-by:ensure_customer_is_not_blocked` · applies to all selling transactions, Customer · confidence high

Selling transactions refuse a customer that is on hold: `on_hold` is set and either `release_date` is empty or today is before it. The check is skipped for Quotations, consolidated documents and returns.

**Refused when**

- A transaction for a blocked customer is refused.

**Evidence** [selling_controller.py L648–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L648-L654) `SellingController.ensure_customer_is_not_blocked`; [customer.py L708–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L708-L712) `is_customer_blocked`

---

<a id="e-sell-order-274"></a>

### E-SELL-ORDER-274 · Figures loaded with the customer form

`report` · trigger `client` · applies to Customer · confidence high

The dashboard figures of a customer are empty when the user may not read Sales Invoice (shares are not enough). Otherwise, for each company with submitted invoices of the customer, they hold the current fiscal year billing (company-currency total when the party account currency is the company currency, else transaction-currency total), the unpaid amount as account-currency debits less credits of uncancelled ledger rows of all dates, and unexpired loyalty points. A negative unpaid amount is labelled as an advance received and shown as a positive figure.

**Edge cases**

- The billing figure needs a fiscal year covering today; the lookup is not told to tolerate its absence.

**Evidence** [party.py L995–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1025) `get_dashboard_info`; [party.py L1029–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1029-L1060) `get_dashboard_info`; [party.py L1062–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1099) `get_dashboard_info`; [customer.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L119-L121) `Customer.load_dashboard_info`

---

<a id="e-sell-order-275"></a>

### E-SELL-ORDER-275 · Company restrictions on customers

`permission` · trigger `validate` · applies to Customer · confidence high

The application wiring applies company restriction logic to Customer: its list query conditions and per-record permission come from the company restriction module, and each validation also checks the allowed companies of the record.

**Open questions**

- The exact restriction rules belong to the company restriction module and are not described here.

**Evidence** [hooks.py L356–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L356-L356) `<module>`; [hooks.py L377–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L377-L377) `<module>`; [hooks.py L443–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L443-L445) `<module>`; [customer.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L38) `Customer`

---

<a id="e-sell-order-276"></a>

### E-SELL-ORDER-276 · Customer dashboard connections

`data-model` · trigger `client` · applies to Customer · confidence high

The customer page groups connected documents as Opportunity and Quotation; Sales Order, Delivery Note and Sales Invoice; Payment Entry, Bank Account and Dunning; Issue, Maintenance Visit, Installation Note and Warranty Claim; Project; Pricing Rule; and Subscription. Links use the `customer` field except Payment Entry, Bank Account and Subscription (`party`) and Quotation and Opportunity (`party_name`), with the party type read from `quotation_to` or `party_type`.

**Evidence** [customer_dashboard.py L4–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_dashboard.py#L4-L30) `get_data`

---

<a id="e-sell-order-277"></a>

### E-SELL-ORDER-277 · Loyalty programme lookup entry points

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.get_loyalty_programs` · applies to Customer · confidence high

The customer module exposes its eligibility lookup as a callable method that performs no permission check of its own. The Sales Invoice variant requires read permission on the customer and returns only the customer own `loyalty_program` when one is set, otherwise the eligible automatic programmes.

**Evidence** [customer.py L675–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L675-L688) `get_loyalty_programs`; [sales_invoice.py L3702–3712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3702-L3712) `get_loyalty_programs`

---

<a id="e-sell-order-278"></a>

### E-SELL-ORDER-278 · Supplier reuses the contact and address helpers

`integration` · trigger `called-by:Supplier` · applies to Customer, Supplier · confidence high

The primary contact and address helpers of this module are also used when a Supplier is created; for suppliers the party type comes from `supplier_type` and the display name from `supplier_name`.

**Evidence** [customer.py L1111–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1111-L1112) `make_contact`; [customer.py L1162–1162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1162-L1162) `make_address`; [supplier.py L255–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L255-L259) `Supplier.create_primary_contact`; [supplier.py L267–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L267-L270) `Supplier.create_primary_address`

---

<a id="e-sell-order-281"></a>

### E-SELL-ORDER-281 · Primary contact and address search scope

`report` · trigger `api:erpnext.selling.doctype.customer.customer.get_customer_primary` · applies to Customer · confidence high

The typed text filters only the record name of the contact or address, not the displayed name or email.

**Refused when**

- A type other than Contact or Address is refused with a permission error.
- A customer without permission is refused.

**Edge cases**

- The join to the Dynamic Link rows matches only the parent name, without a condition on the parent type and without removing duplicates, so a link row held by a record of another type with the same name can add a result, and several matching link rows list the same contact or address more than once.

**Evidence** [customer.py L1196–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1196-L1220) `get_customer_primary`

---

<a id="e-sell-order-282"></a>

### E-SELL-ORDER-282 · Overview section gating by access

`permission` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_overview` · applies to Customer · confidence high

The overview computes accounting access once. Without it the position section is an empty object, the trend section is null and the pipeline carries no invoice tile; the access check itself runs before any section.

**Evidence** [customer_overview.py L17–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L17-L41) `get_customer_overview`; [customer_overview.py L171–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L171-L173) `position`; [customer_overview.py L290–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L290-L292) `trend`; [customer_overview.py L330–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L330-L331) `pipeline`

---

<a id="e-sell-order-283"></a>

### E-SELL-ORDER-283 · Receivables panel inputs

`calculation` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_receivables` · applies to Customer · confidence high

The panel runs the receivables figures twice, for today and for 30 days earlier, and takes unpaid invoice count, days to pay (from today outstanding), advances, credit position and ageing from their helpers.

**Evidence** [customer_overview.py L58–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L58-L75) `get_customer_receivables`

---

<a id="e-sell-order-284"></a>

### E-SELL-ORDER-284 · Each transaction type is limited before merging

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_transactions` · applies to Customer · confidence high

Each readable type is fetched with the full limit before the rows are merged and cut again, so the result holds the newest rows overall, up to the limit.

**Evidence** [customer_overview.py L428–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L428-L437) `get_customer_transactions`

---

<a id="e-sell-order-286"></a>

### E-SELL-ORDER-286 · Disabled bundles do not reserve their parent item

`report` · trigger `api:erpnext.selling.doctype.product_bundle.product_bundle.get_new_item_code` · applies to Product Bundle · confidence high

The parent item search excludes only items named by enabled bundles. An item whose bundle is disabled is offered again even though a bundle record with that name already exists.

**Evidence** [product_bundle.py L157–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L157-L168) `get_new_item_code`

---

<a id="e-sell-order-287"></a>

### E-SELL-ORDER-287 · Opportunity and payment entry mappings from a customer are unsaved

`integration` · trigger `client` · applies to Customer, Opportunity, Payment Entry · confidence high

The Opportunity and Payment Entry mappings from a customer return unsaved documents and are reached from the Create menu of the customer form.

**Evidence** [customer.py L607–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L607-L628) `make_opportunity`; [customer.py L631–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L631-L653) `make_payment_entry`

---

<a id="e-sell-order-291"></a>

### E-SELL-ORDER-291 · Portal indicator of a quotation

`state` · trigger `client` · applies to Quotation · confidence high

A submitted quotation is shown with a blue Submitted indicator. If the validity date is earlier than today, the indicator becomes a gray Expired one, which also overrides the submitted label.

**Edge cases**

- The expiry test does not look at the document state, so a draft with a past validity date also shows Expired.

**Evidence** [quotation.py L134–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L134-L140) `Quotation.set_indicator`

---

<a id="e-sell-order-292"></a>

### E-SELL-ORDER-292 · Preparation of a quotation before validation

`defaulting` · trigger `before_validate` · applies to Quotation · confidence high

Before validation the quotation recomputes its unit price flag, allows zero quantity rows when that flag is set, and clears the blanket order link and rate from every row that is not ticked as against a blanket order.

**Evidence** [quotation.py L142–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L142-L145) `Quotation.before_validate`

---

<a id="e-sell-order-293"></a>

### E-SELL-ORDER-293 · Quotation validation sequence

`validation` · trigger `validate` · applies to Quotation · confidence high

After the shared selling checks, the quotation sets its status, requires whole numbers for units that demand them in both stock and entered quantity, defaults and checks the validity date, checks the lead, validates any coupon, fills the customer name, checks blanket orders, marks that it has items and rebuilds the packed item rows for bundles.

**Edge cases**

- For a coupon the customer is resolved from the party; a Lead or Prospect without a customer yields none, so a gift card coupon bound to a customer is refused.

**Porting notes**

- The with items marker is only ever set, never cleared, by this step.

**Evidence** [quotation.py L147–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L147-L166) `Quotation.validate`

---

<a id="e-sell-order-294"></a>

### E-SELL-ORDER-294 · Coupon check on a quotation

`validation` · trigger `validate` · applies to Quotation · confidence high

When a quotation carries a coupon code, it is checked against the customer that already exists for the quotation party. A Gift Card coupon must belong to that customer, today must not be before `valid_from` or after `valid_upto`, and a coupon with a `maximum_use` must have `used` below it. The quotation does not count the coupon as used.

**Refused when**

- A gift card belongs to another customer, or no customer exists.
- The coupon validity has not started.
- The coupon validity has expired.
- The coupon usage limit is reached.

**Evidence** [quotation.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L154-L157) `Quotation.validate`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`; [utils.py L955–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L955-L965) `validate_coupon_code`

---

<a id="e-sell-order-295"></a>

### E-SELL-ORDER-295 · Packed rows and opportunity history follow a new quotation

`automation` · trigger `after_insert` · applies to Quotation, Opportunity, Lead · confidence high

When a quotation is first saved and the CRM Settings switch is on, comments and communications are carried over from the header opportunity, or else from the lead when the quotation is addressed to a lead. Nothing is carried when the user may not read the source (unless permissions are ignored). Each comment of type Comment is copied as a new comment on the quotation, and each communication linked to the source gets an extra link to the quotation.

**Conditions**

- The quotation names a header opportunity, or is addressed to a Lead with a party name.

**Settings**

- CRM Settings `carry_forward_communication_and_comments`

**Edge cases**

- Opportunities named only on item rows are not used.
- Quotations to a Customer, Prospect or CRM Deal without a header opportunity carry nothing over.

**Evidence** [quotation.py L168–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L168-L169) `Quotation.after_insert`; [quotation.py L363–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L363-L375) `Quotation.carry_forward_communication`; [utils.py L52–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L52-L78) `copy_comments`

---

<a id="e-sell-order-296"></a>

### E-SELL-ORDER-296 · Default validity date of a new quotation

`defaulting` · trigger `validate` · applies to Quotation · confidence high

A new quotation with no validity date gets the transaction date plus the number of days configured in CRM Settings, when that number is positive.

**Conditions**

- The document is new.
- No validity date was entered.
- The configured number of days is above zero.

**Settings**

- CRM Settings `default_valid_till`

**Edge cases**

- A later save never refills a validity date the user cleared.

**Evidence** [quotation.py L174–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L174-L177) `Quotation.set_default_valid_till`

---

<a id="e-sell-order-297"></a>

### E-SELL-ORDER-297 · Validity date cannot precede the quotation date

`validation` · trigger `validate` · applies to Quotation · confidence high

A quotation is refused when its validity date is earlier than its transaction date. The same day is allowed and an empty validity date is not checked.

**Refused when**

- Valid till date is before the transaction date.

**Evidence** [quotation.py L179–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L179-L181) `Quotation.validate_valid_till`

---

<a id="e-sell-order-298"></a>

### E-SELL-ORDER-298 · Disabled lead cannot receive a new quotation

`validation` · trigger `validate` · applies to Quotation, Lead · confidence high

A new quotation addressed to a lead is refused when that lead is disabled. Amendments and later saves of an existing quotation are not checked.

**Conditions**

- Quotation addressed to a Lead with a party name.
- The document is new and not an amendment.

**Refused when**

- Refused when the lead is disabled.

**Evidence** [quotation.py L183–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L183-L187) `Quotation.validate_lead`; [lead.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L475-L480) `validate_lead_is_enabled`

---

<a id="e-sell-order-299"></a>

### E-SELL-ORDER-299 · Main rows followed by alternatives are marked before submit

`state` · trigger `before_submit` · applies to Quotation · confidence high

Before submit, when any row is an alternative, each non alternative row that is immediately followed by an alternative row is flagged as having an alternative. The flag groups a main row with the alternatives listed directly after it.

**Edge cases**

- The last row can never be a main row with alternatives.
- An alternative placed as the first row has no main row and is grouped with nothing.
- The flag is only set here and never cleared by this step.

**Porting notes**

- Grouping depends purely on row order; keep that order stable or store an explicit group key.

**Evidence** [quotation.py L171–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L171-L172) `Quotation.before_submit`; [quotation.py L189–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L189-L197) `Quotation.set_has_alternative_item`; [quotation.py L390–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L390-L404) `Quotation.get_rows_with_alternatives`

---

<a id="e-sell-order-300"></a>

### E-SELL-ORDER-300 · Quotation unit price flag follows zero quantity rows when permitted

`defaulting` · trigger `before_validate` · applies to Quotation · confidence high

When Selling Settings allows zero quantity in quotations, the quotation is marked as having unit price items if any row with an item has no quantity, and unmarked otherwise. When the setting is off the flag is left as it was.

**Settings**

- Selling Settings `allow_zero_qty_in_quotation`

**Edge cases**

- A flag set while the setting was on survives after the setting is turned off.
- Rows without an item code are ignored.

**Evidence** [quotation.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L199-L208) `Quotation.set_has_unit_price_items`

---

<a id="e-sell-order-301"></a>

### E-SELL-ORDER-301 · Ordered state of a quotation

`calculation` · trigger `other` · applies to Quotation · confidence high

The ordered state of a quotation is Open while no row has a positive `ordered_qty`. Otherwise it is Partially Ordered if any relevant row is missing from the ordered map or has `stock_qty` above its ordered quantity, and Ordered if every relevant row is covered. With alternatives, each group counts only as described in [E-SELL-ORDER-302](/kb/rules/e-sell-order-3/#e-sell-order-302). In the status recomputation of a quotation, Cancelled is tested first, then Ordered, Partially Ordered, a stored Lost status, submitted (Open) and Draft, so the ordered states override Lost.

**Edge cases**

- A zero quantity unit price row never ordered keeps the quotation Partially Ordered.
- Over-ordering still counts as Ordered.
- Expired is not one of the recomputed states, so recomputing an expired quotation makes it Open again.

**Evidence** [quotation.py L210–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L210-L226) `Quotation.get_ordered_status`; [quotation.py L738–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L738-L746) `get_ordered_items`; [quotation.py L262–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L262-L266) `Quotation`; [status_updater.py L40–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L40-L47) `<module>`; [status_updater.py L260–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L264) `StatusUpdater.get_status`

---

<a id="e-sell-order-302"></a>

### E-SELL-ORDER-302 · Alternative groups collapse to the ordered row

`calculation` · trigger `other` · applies to Quotation, Sales Order · confidence high

For status purposes each group made of a main row and its alternatives is reduced to the rows of the group that appear on a submitted Sales Order with the same item. If none was ordered, only the main row is kept. Rows outside any group are always kept. Groups are formed by row order: a row with `has_alternative_item` opens a new group, only the `is_alternative` rows that follow it without interruption join it, and any other row closes it.

**Edge cases**

- More than one row of a group can be kept when several were ordered.
- A submitted order row counts even if it came through any order, because only the row link, item code and submitted state are matched.
- An `is_alternative` row that does not directly continue a group starts a set of its own, of which the first row is kept when none was ordered.

**Evidence** [quotation.py L228–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L228-L260) `Quotation.get_valid_items`; [quotation.py L242–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L242-L246) `Quotation.get_valid_items.collapse_set`

---

<a id="e-sell-order-303"></a>

### E-SELL-ORDER-303 · Customer name taken from the quotation party

`defaulting` · trigger `validate` · applies to Quotation · confidence high

The customer name is rewritten on each validation from the party: the customer record name for a Customer, the company name or else the lead name for a Lead, the party identifier for a Prospect, and the organization for a CRM Deal.

**Conditions**

- A party name is set.

**Edge cases**

- A manual edit of the customer name is overwritten on save.
- Other party types leave the name untouched.

**Evidence** [quotation.py L272–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L272-L283) `Quotation.set_customer_name`

---

<a id="e-sell-order-304"></a>

### E-SELL-ORDER-304 · Quotation events recompute opportunity and lead status

`automation` · trigger `other` · applies to Quotation, Opportunity, Lead · confidence high

On quotation events every distinct opportunity on the item rows (`prevdoc_docname`), and the header opportunity, is asked to recompute its status starting from a requested value, and a Lead party recomputes its own status. For an opportunity the outcome is, in order of precedence: Closed if the requested value is Closed; Converted if a linked submitted quotation is Ordered or Partially Ordered; Quotation if a linked submitted quotation is not Lost, Cancelled or Expired; Lost if a submitted header-linked quotation is Lost and none is active; Lost if the requested value is Lost; Open if the requested value is Quotation; otherwise the requested value. When the status changes, `lost_on` is set to today for Lost and cleared otherwise.

**Edge cases**

- An opportunity named both on rows and in the header is processed twice with the same result.
- A request of Lost does not take effect while another quotation is still active.
- Linked quotations are those that name the opportunity in the header or on an item row.

**Evidence** [quotation.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L268-L270) `Quotation.update_lead`; [quotation.py L285–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L285-L291) `Quotation.update_opportunity`; [quotation.py L293–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L293-L298) `Quotation.update_opportunity_status`; [status_updater.py L32–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L32-L39) `<module>`; [opportunity.py L256–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L256-L268) `Opportunity`; [opportunity.py L429–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L429-L456) `Opportunity`; [opportunity.py L458–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L458-L473) `Opportunity`

---

<a id="e-sell-order-305"></a>

### E-SELL-ORDER-305 · Declaring a submitted quotation as lost

`state` · trigger `client` · applies to Quotation · confidence high

A user with write permission can mark a submitted quotation Lost only while nothing on it is ordered. At least one lost reason is required, each must be an existing Quotation Lost Reason visible to the user, competitors and a detailed reason are optional. The status is set to Lost, the opportunities and lead are updated, and the quotation is saved.

**Conditions**

- The quotation is submitted.
- It is neither fully nor partially ordered.

**Refused when**

- Refused when the quotation is not submitted.
- Refused when no lost reason is given.
- Refused when a reason is not in the Quotation Lost Reason list.
- Refused when a Sales Order has been made against the quotation.

**Edge cases**

- The status is written before the reasons are checked; the refusal relies on the transaction being rolled back.

**Porting notes**

- Make the status change and the reason rows one atomic operation.

**Evidence** [quotation.py L300–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L300-L338) `Quotation.declare_enquiry_lost`; [sales_common.js L667–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L667-L694) `set_as_lost`

---

<a id="e-sell-order-306"></a>

### E-SELL-ORDER-306 · Approval limit and opportunity update on quotation submit

`permission` · trigger `on_submit` · applies to Quotation · confidence high

Submitting a quotation runs the approval authority check on its base grand total for the company, which does nothing when no Authorization Rule record exists. It then asks its opportunities to move to the Quotation state and refreshes the lead.

**Evidence** [quotation.py L340–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L340-L348) `Quotation.on_submit`; [authorization_control.py L163–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L163-L165) `AuthorizationControl.validate_approving_authority`

---

<a id="e-sell-order-307"></a>

### E-SELL-ORDER-307 · Cancelling a quotation clears lost reasons and reopens sources

`state` · trigger `on_cancel` · applies to Quotation · confidence high

Before cancellation the recorded lost reasons are removed. On cancellation the quotation status is recomputed, its opportunities are set back to Open and the lead status is refreshed.

**Edge cases**

- Competitors and the detailed reason are not cleared by this step.

**Evidence** [quotation.py L350–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L350-L353) `Quotation.before_cancel`; [quotation.py L355–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L355-L361) `Quotation.on_cancel`

---

<a id="e-sell-order-308"></a>

### E-SELL-ORDER-308 · Charge list helper for printing a quotation

`data-model` · trigger `client` · applies to Quotation · confidence high

A helper returns, for each tax row, its description and running total as a list of pairs.

**Edge cases**

- The document name argument is ignored.
- No caller was found in the application code.

**Open questions**

- It may be used from print formats or custom scripts outside the repository.

**Evidence** [quotation.py L377–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L377-L384) `Quotation.print_other_charges`

---

<a id="e-sell-order-309"></a>

### E-SELL-ORDER-309 · Recurring copy of a quotation drops the validity date

`defaulting` · trigger `other` · applies to Quotation · confidence high

When a quotation is generated by auto repeat, the shared recurring handling first refreshes the exchange rates of the copy for its transaction date, and then the quotation clears the copied `valid_till`.

**Open questions**

- Whether the framework validates the copy after clearing the date was not traced here.

**Evidence** [quotation.py L386–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L386-L388) `Quotation.on_recurring`; [accounts_controller.py L1322–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1322-L1323) `AccountsController.on_recurring`; [accounts_controller.py L1329–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1329-L1330) `AccountsController.refresh_exchange_rates`

---

<a id="e-sell-order-310"></a>

### E-SELL-ORDER-310 · Portal list settings for quotations

`data-model` · trigger `client` · applies to Quotation · confidence high

The customer portal list of quotations uses the shared contact based list, adds a sidebar and search, hides breadcrumbs and uses the generic list template.

**Evidence** [quotation.py L407–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L407-L421) `get_list_context`

---

<a id="e-sell-order-311"></a>

### E-SELL-ORDER-311 · Dashboard links of a quotation

`data-model` · trigger `client` · applies to Quotation · confidence high

The quotation dashboard lists related Sales Orders through the row field prevdoc_docname and Auto Repeat subscriptions through reference_document.

**Evidence** [quotation_dashboard.py L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation_dashboard.py#L4-L14) `get_data`

---

<a id="e-sell-order-312"></a>

### E-SELL-ORDER-312 · Expired quotations cannot be converted unless allowed

`validation` · trigger `api:erpnext.selling.doctype.quotation.quotation.make_sales_order, api:erpnext.selling.doctype.quotation.quotation.make_sales_invoice` · applies to Quotation, Sales Order, Sales Invoice · confidence high

Making a Sales Order or Sales Invoice from a quotation is refused when its validity has ended: it has a `valid_till` that is before today or before its `transaction_date`. The Selling Settings switch turns the check off, and a quotation without a validity date never expires. The check is made by the two callable entry points, not by the internal mappers or by Sales Order validation.

**Settings**

- Selling Settings `allow_sales_order_creation_for_expired_quotation`

**Refused when**

- Validity period of the quotation has ended.

**Edge cases**

- The last valid day is still accepted.

**Porting notes**

- Enforce expiry on the order side too if conversions can happen by other routes.

**Evidence** [quotation.py L424–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L424-L434) `validate_quotation_expiry`; [quotation.py L438–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L438-L440) `make_sales_order`; [quotation.py L607–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L607-L613) `make_sales_invoice`

---

<a id="e-sell-order-313"></a>

### E-SELL-ORDER-313 · Sales Order from a quotation maps only the unordered balance

`integration` · trigger `api:erpnext.selling.doctype.quotation.quotation.make_sales_order` · applies to Quotation, Sales Order · confidence high

The mapper takes a submitted quotation and gives each order row the stock quantity not yet ordered: `stock_qty` minus the `ordered_qty` of the quotation row and minus what the unsaved target already holds for that row, never below zero. The row quantity is that figure divided by `conversion_factor`. Blanket order flag, link and rate are carried from rows ticked as against a blanket order, the payment terms template is not copied, taxes are copied as reset values and the sales team only when the target has none. The result is unsaved.

**Edge cases**

- Nothing is reserved on the quotation until the order is submitted.

**Evidence** [quotation.py L449–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L449-L453) `_make_sales_order`; [quotation.py L490–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L490-L498) `_make_sales_order.update_item`; [quotation.py L531–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L531-L552) `_make_sales_order`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`; [quotation.py L738–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L738-L746) `get_ordered_items`

---

<a id="e-sell-order-314"></a>

### E-SELL-ORDER-314 · Which quotation rows go to the Sales Order

`validation` · trigger `api:erpnext.selling.doctype.quotation.quotation.make_sales_order, client` · applies to Quotation, Sales Order · confidence high

A row is mapped only when it still has unordered quantity, or is a zero quantity unit price row not already in the target. With no selection all non alternative rows are taken. With a selection, alternative rows and rows that have alternatives are taken only when selected, while plain rows are always taken. A row filter from the Get Items dialog is then applied.

**Edge cases**

- The quotation form asks the user to choose from alternative sets before mapping when any row is an alternative.
- The selection is read from the request flags, the row filter from the args parameter.

**Evidence** [quotation.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L455-L461) `_make_sales_order`; [quotation.py L500–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L500-L520) `_make_sales_order.can_map_row`; [quotation.py L522–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L522-L525) `_make_sales_order.select_item`; [quotation.py L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L538-L545) `_make_sales_order`; [quotation.js L190–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L190-L202) `<module>`; [quotation.js L365–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L365-L372) `<module>`

---

<a id="e-sell-order-315"></a>

### E-SELL-ORDER-315 · Customer details carried to the order made from a quotation

`defaulting` · trigger `api:erpnext.selling.doctype.quotation.quotation.make_sales_order` · applies to Quotation, Sales Order · confidence high

The order made from a quotation receives the customer and customer name when a customer exists or was created for the party. When the order has no sales team yet, the customer sales team is copied with person, allocation and commission rate. A `referral_sales_partner` on the quotation becomes the order `sales_partner` with that partner commission rate. Missing values are then filled and taxes and totals recalculated on the unsaved order.

**Edge cases**

- A zero allocation percentage on the customer team is carried as empty.

**Evidence** [quotation.py L463–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L463-L488) `_make_sales_order.set_missing_values`

---

<a id="e-sell-order-316"></a>

### E-SELL-ORDER-316 · Payment schedule built for orders made from quotations

`automation` · trigger `client` · applies to Sales Order · confidence high

When Accounts Settings asks to fetch payment terms automatically, the mapped order immediately builds its payment schedule.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms`

**Evidence** [quotation.py L527–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L527-L557) `_make_sales_order`

---

<a id="e-sell-order-317"></a>

### E-SELL-ORDER-317 · Direct invoicing of a quotation

`integration` · trigger `api:erpnext.selling.doctype.quotation.quotation.make_sales_invoice` · applies to Quotation, Sales Invoice · confidence high

A submitted quotation that is not Lost and not expired can be mapped to an unsaved Sales Invoice. All non alternative rows are taken at their full quotation quantity, optionally narrowed by a row filter; the row cost center is blanked so it is defaulted again, and stock quantity is quantity times conversion factor. Taxes and sales team are carried over.

**Refused when**

- Refused when the quotation status is Lost.

**Edge cases**

- Quantities already ordered or invoiced are not subtracted, so the same quotation can be invoiced repeatedly.
- A selection of alternative rows cannot be invoiced by this route.

**Porting notes**

- Track invoiced quantity per quotation row if repeat invoicing must be prevented.

**Evidence** [quotation.py L608–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L608-L613) `make_sales_invoice`; [quotation.py L616–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L616-L660) `_make_sales_invoice`; [quotation.py L624–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L624-L631) `_make_sales_invoice.set_missing_values`; [quotation.py L637–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L637-L640) `_make_sales_invoice.select_item`

---

<a id="e-sell-order-318"></a>

### E-SELL-ORDER-318 · Customer resolved or created when a quotation is converted

`automation` · trigger `client` · applies to Quotation, Customer, Lead, Prospect · confidence high

On conversion, the customer is the quotation party itself for a Customer quotation, otherwise the customer already linked to that Lead, Prospect or CRM Deal. If none exists, one is created from the lead or prospect. A CRM Deal without a customer leaves the target without one.

**Edge cases**

- Creating the customer is a saved side effect of merely opening the mapped order or invoice.
- With several customers linked to one source, the lookup returns one of them without a defined rule.

**Porting notes**

- Consider creating the customer only when the target document is saved.

**Evidence** [quotation.py L663–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L663-L681) `_make_customer`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`

---

<a id="e-sell-order-319"></a>

### E-SELL-ORDER-319 · Creating a customer from a lead or prospect during conversion

`integration` · trigger `client` · applies to Customer, Lead, Prospect · confidence high

The new customer is built by the CRM mapper for the source record and inserted at once, respecting the caller permission flag. A missing mandatory field is turned into a guidance message.

**Edge cases**

- Only mandatory field failures are translated; other validation errors pass through unchanged.

**Evidence** [quotation.py L698–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L698-L708) `create_customer_from_lead`; [quotation.py L711–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L711-L721) `create_customer_from_prospect`

---

<a id="e-sell-order-320"></a>

### E-SELL-ORDER-320 · Friendly refusal when the customer cannot be auto created

`validation` · trigger `client` · applies to Customer, Lead · confidence high

When automatic customer creation lacks mandatory data, earlier messages are cleared and the user is shown the labels of the missing fields with a link to create the customer from the lead.

**Refused when**

- Customer could not be created because mandatory fields are missing.

**Edge cases**

- The same text and a Lead form link are used for a prospect source, so that link points to the wrong document type.

**Evidence** [quotation.py L724–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L724-L735) `handle_mandatory_error`

---

<a id="e-sell-order-321"></a>

### E-SELL-ORDER-321 · Daily expiry of overdue quotations

`automation` · trigger `scheduler:daily_maintenance` · applies to Quotation, Opportunity · confidence high

A daily job sets to Expired every submitted quotation whose `valid_till` is before today, whose status is neither Expired nor Lost and which has no submitted Sales Order row (of a submitted order) pointing to it through `prevdoc_docname`. The status is written directly and the affected opportunities then recompute their status.

**Edge cases**

- No document hooks or comments run for the quotation.
- Expired is not part of the computed quotation statuses, so a later recomputation can turn it back into Open.
- The PostgreSQL variant of the update joins the order tables differently and may not select the same rows.

**Open questions**

- The behaviour of the PostgreSQL statement was not verified.

**Evidence** [quotation.py L560–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L560-L588) `set_expired_status`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L587–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L587-L587) `<module>`; [status_updater.py L40–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L40-L47) `<module>`

---

<a id="e-sell-order-322"></a>

### E-SELL-ORDER-322 · Opportunities linked to a set of quotations

`data-model` · trigger `other` · applies to Quotation, Opportunity · confidence high

A quotation links to opportunities both in its header and on item rows. The helper returns the distinct union of both for the given quotations.

**Edge cases**

- An empty input returns an empty set without querying.

**Evidence** [quotation.py L591–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L591-L604) `get_opportunities_of_quotations`

---

<a id="e-sell-order-323"></a>

### E-SELL-ORDER-323 · Sales Order fulfilment feeds quotation ordered quantity

`data-model` · trigger `other` · applies to Sales Order, Quotation · confidence high

Each Sales Order row linked to a quotation row adds its stock quantity to the ordered quantity of that quotation row, measured against the quoted stock quantity. Ordering more than quoted is allowed and only warned about.

**Porting notes**

- A quotation is a price offer, so do not cap order quantity at the quoted quantity.

**Evidence** [sales_order.py L229–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L229-L243) `SalesOrder.__init__`

---

<a id="e-sell-order-324"></a>

### E-SELL-ORDER-324 · Flags prepared for the Sales Order form

`data-model` · trigger `on_load` · applies to Sales Order · confidence high

On load the order passes proforma settings to the form. A subcontracted order only reports whether items can still be updated. Otherwise the form is told whether there is unreserved stock when reservation is enabled, whether reserved stock exists and, for a submitted order that is not Closed or On Hold, whether anything can still be billed.

**Conditions**

- Subcontracted orders return early after the update items flag.

**Settings**

- Stock Settings `enable_stock_reservation`

**Evidence** [sales_order.py L245–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L245-L264) `SalesOrder.onload`

---

<a id="e-sell-order-325"></a>

### E-SELL-ORDER-325 · Proforma settings sent with a submitted order

`data-model` · trigger `on_load` · applies to Sales Order, Proforma Invoice · confidence high

For a non draft order, when proforma invoicing is switched on, the form receives that fact and the default print format, because sales users cannot read Selling Settings.

**Settings**

- Selling Settings `enable_proforma_invoice`
- Selling Settings `default_proforma_print_format`

**Evidence** [sales_order.py L266–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L266-L278) `SalesOrder.set_proforma_onload`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-326"></a>

### E-SELL-ORDER-326 · Update Items is blocked once subcontracting inward work exists

`permission` · trigger `on_load` · applies to Sales Order · confidence high

A subcontracted Sales Order can have its items updated only while no submitted Subcontracting Inward Order refers to it. The same test drives a form flag and refuses the Update Items action. Other orders are not restricted by it.

**Conditions**

- Order is subcontracted.

**Refused when**

- Refused Update Items when Subcontracting Inward Orders exist for the subcontracted order.

**Evidence** [sales_order.py L280–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L280-L287) `SalesOrder.can_update_items`; [accounts_controller.py L5441–5447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5441-L5447) `update_child_qty_rate`

---

<a id="e-sell-order-327"></a>

### E-SELL-ORDER-327 · Sales Order preparation before validation

`defaulting` · trigger `before_validate` · applies to Sales Order · confidence high

Before validation the order keeps service and finished good quantities aligned for subcontracting, recomputes the unit price flag and allows zero quantities accordingly, and clears blanket order data from rows not ticked against one.

**Evidence** [sales_order.py L289–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L289-L293) `SalesOrder.before_validate`

---

<a id="e-sell-order-328"></a>

### E-SELL-ORDER-328 · Sales Order validation sequence

`validation` · trigger `validate` · applies to Sales Order · confidence high

After the shared selling checks the order clears a stale skip delivery flag, then checks delivery dates, project customer, customer purchase order, whole number units, projected quantities, warehouses, drop ship suppliers, reservation flags, serial number delivery and blanket orders, then inter company party, coupon, packed items, quotation consistency and subcontracting data.

**Edge cases**

- The quantity overflow warning against quotations is shown only on drafts.

**Evidence** [sales_order.py L295–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L295-L334) `SalesOrder.validate`

---

<a id="e-sell-order-329"></a>

### E-SELL-ORDER-329 · Initial states and header warehouse of an order

`defaulting` · trigger `validate` · applies to Sales Order · confidence high

At the end of validation, empty billing, delivery and advance payment states start as Not Billed, Not Delivered and Not Requested. The header set_warehouse is then reconciled with the rows: if it was changed since the last save and no saved row or packed row changed its warehouse, the new value is copied onto them; and if the rows end up with more than one warehouse the header value is cleared.

**Edge cases**

- Drop shipped rows are ignored for both the copy and the comparison.
- The copy happens only on an already saved order and repeats the write permission check.

**Evidence** [sales_order.py L325–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L325-L334) `SalesOrder.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-sell-order-330"></a>

### E-SELL-ORDER-330 · Finished good data required on subcontracted orders

`validation` · trigger `validate` · applies to Sales Order · confidence high

Every row of a subcontracted order must name a finished good item that is flagged as subcontracted and has a BOM, either the finished good BOM of an active Subcontracting BOM or a default BOM, and must carry a finished good quantity. On other orders the finished good item and quantity are wiped from every row.

**Refused when**

- Finished good item is missing on a service row.
- Finished good is not a subcontracted item.
- No BOM is found for the finished good.
- Finished good quantity is zero.

**Edge cases**

- The default BOM must be submitted, active and default; a variant without one falls back to the BOM of its template.
- An active Subcontracting BOM with an empty BOM field does not satisfy the check by itself.

**Evidence** [sales_order.py L336–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L336-L365) `SalesOrder.validate_fg_item_for_subcontracting`; [get_item_details.py L2129–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2143) `get_default_bom`

---

<a id="e-sell-order-331"></a>

### E-SELL-ORDER-331 · Auto reservation switched on for new orders

`defaulting` · trigger `validate` · applies to Sales Order · confidence high

A new, non subcontracted order gets Reserve Stock ticked when Stock Settings enables automatic reservation.

**Settings**

- Stock Settings `auto_reserve_stock`

**Edge cases**

- The user cannot keep it unticked on the first save while the setting is on.
- Later saves do not force it again.

**Evidence** [sales_order.py L367–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L367-L369) `SalesOrder.enable_auto_reserve_stock`

---

<a id="e-sell-order-332"></a>

### E-SELL-ORDER-332 · Skip delivery flag cleared when leaving Maintenance order type

`defaulting` · trigger `validate` · applies to Sales Order · confidence high

When a saved Maintenance order that skips delivery is changed to another order type, the skip delivery flag is turned off.

**Conditions**

- The previous version was Maintenance with the flag set.
- The new order type is not Maintenance.

**Evidence** [sales_order.py L371–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L371-L380) `SalesOrder.reset_skip_delivery_note`

---

<a id="e-sell-order-333"></a>

### E-SELL-ORDER-333 · Sales Order unit price flag follows zero quantity rows when permitted

`defaulting` · trigger `before_validate` · applies to Sales Order · confidence high

When Selling Settings allows zero quantity in sales orders, the unit price flag of the order is recomputed on every save: on if any row with an item has no quantity, off otherwise. With the setting off the flag is left as stored, and zero quantities are accepted only if it is set.

**Settings**

- Selling Settings `allow_zero_qty_in_sales_order`

**Evidence** [sales_order.py L382–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L382-L391) `SalesOrder.set_has_unit_price_items`; [sales_order.py L289–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L289-L293) `SalesOrder.before_validate`

---

<a id="e-sell-order-334"></a>

### E-SELL-ORDER-334 · Delivery date cannot precede the customer purchase order date

`validation` · trigger `validate` · applies to Sales Order · confidence high

When a customer purchase order date is given and delivery is not skipped, no row may have an expected delivery date before it. The check also runs on updates after submit.

**Refused when**

- A row delivery date is before the purchase order date.

**Evidence** [sales_order.py L393–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L393-L402) `SalesOrder.validate_po`; [sales_order.py L782–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L782-L787) `SalesOrder.before_update_after_submit`

---

<a id="e-sell-order-335"></a>

### E-SELL-ORDER-335 · Duplicate customer purchase order number is blocked or warned

`validation` · trigger `validate` · applies to Sales Order · confidence high

If another draft or submitted order of the same customer carries the same customer purchase order number, the save is refused, or only warned when Selling Settings allows several orders per purchase order. Orders that skip delivery are not checked.

**Settings**

- Selling Settings `allow_against_multiple_purchase_orders`

**Refused when**

- Warning that another Sales Order already exists for the customer purchase order.
- Refused because another Sales Order already exists for the customer purchase order.

**Edge cases**

- The match spans all companies.
- Cancelled orders are ignored.

**Porting notes**

- Decide whether the uniqueness scope should include the company.

**Evidence** [sales_order.py L404–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L404-L433) `SalesOrder.validate_po`

---

<a id="e-sell-order-336"></a>

### E-SELL-ORDER-336 · Row projected quantity and date refreshed on save

`defaulting` · trigger `validate` · applies to Sales Order · confidence high

Each validation copies the order date to every row and stores the projected quantity of the row item and warehouse from the stock bin, or zero when there is none.

**Edge cases**

- The value is a snapshot for information and planning, not a stock check.

**Evidence** [sales_order.py L435–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L435-L445) `SalesOrder.validate_for_items`

---

<a id="e-sell-order-337"></a>

### E-SELL-ORDER-337 · Source warehouse required for stock rows

`validation` · trigger `validate` · applies to Sales Order · confidence high

After the shared warehouse checks, every row that is a stock item, or a product bundle with at least one stock component, must have a source warehouse unless the supplier delivers it directly.

**Refused when**

- Source warehouse is missing for a stock item.

**Edge cases**

- A bundle made only of non stock components needs no warehouse.

**Evidence** [sales_order.py L506–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L506-L523) `SalesOrder.validate_warehouse`; [sales_order.py L447–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L447-L456) `SalesOrder.product_bundle_has_stock_item`

---

<a id="e-sell-order-338"></a>

### E-SELL-ORDER-338 · Warning when quotation order type differs

`validation` · trigger `validate` · applies to Sales Order, Quotation · confidence high

For every row taken from a quotation, a warning is shown when the quotation order type differs from the order type. The save continues.

**Refused when**

- Warning that the quotation is not of the order type.

**Edge cases**

- The warning repeats once per row.
- It runs for every order type and also on updates after submit, because the delivery date check ends by calling it.

**Evidence** [sales_order.py L458–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L458-L468) `SalesOrder.validate_sales_mntc_quotation`; [sales_order.py L492–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L492-L492) `SalesOrder.validate_delivery_date`; [sales_order.py L782–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L782-L787) `SalesOrder.before_update_after_submit`

---

<a id="e-sell-order-339"></a>

### E-SELL-ORDER-339 · Delivery dates of a sales type order

`validation` · trigger `validate` · applies to Sales Order · confidence high

For order type Sales without skipped delivery, the header delivery date is set to the latest row date, rows without a date inherit the header date, and no row date may be earlier than the order date. An order with no delivery date at all is refused.

**Conditions**

- Order type is Sales and delivery is not skipped.

**Refused when**

- A delivery date earlier than the order date is refused.
- Delivery date is missing.

**Edge cases**

- Delivery on the order date is allowed.
- Also enforced on updates after submit.

**Evidence** [sales_order.py L470–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L470-L490) `SalesOrder.validate_delivery_date`; [sales_order.py L782–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L782-L787) `SalesOrder.before_update_after_submit`

---

<a id="e-sell-order-340"></a>

### E-SELL-ORDER-340 · Project must belong to the order customer

`validation` · trigger `validate` · applies to Sales Order · confidence high

When the order header names a project, the project must be for the same customer or have no customer.

**Refused when**

- The customer does not belong to the project.

**Edge cases**

- Only the header project is checked, not row projects.

**Evidence** [sales_order.py L494–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L494-L504) `SalesOrder.validate_proj_cust`

---

<a id="e-sell-order-341"></a>

### E-SELL-ORDER-341 · Consistency with the source quotation

`validation` · trigger `validate` · applies to Sales Order, Quotation · confidence high

Rows taken from a quotation must keep its company, item, unit and conversion factor. Several order rows may refer to the same quotation row.

**Edge cases**

- A rate consistency check follows when enabled.

**Evidence** [sales_order.py L525–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L525-L538) `SalesOrder.validate_with_previous_doc`

---

<a id="e-sell-order-342"></a>

### E-SELL-ORDER-342 · Order rate held to the quoted rate when configured

`validation` · trigger `validate` · applies to Sales Order, Quotation · confidence high

When Selling Settings asks to maintain the same rate, a row from a quotation whose rate differs by at least one hundredth is refused if the action is Stop and the user lacks the override role; with other actions a warning is shown.

**Settings**

- Selling Settings `maintain_same_sales_rate`
- Selling Settings `maintain_same_rate_action`
- Selling Settings `role_to_override_stop_action`

**Refused when**

- Rate must be the same as the quotation rate.
- Warning that the rate differs from the quotation.

**Edge cases**

- With the Stop action, a user holding the override role passes silently.

**Evidence** [sales_order.py L540–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L540-L542) `SalesOrder.validate_maintain_same_rate`; [transaction_base.py L183–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L183-L211) `TransactionBase.validate_rate_with_reference_doc`

---

<a id="e-sell-order-343"></a>

### E-SELL-ORDER-343 · Unused helper that writes the opportunity status of a quotation

`data-model` · trigger `other` · applies to Sales Order, Opportunity · confidence high

A helper sets the status of the opportunity referenced by the first row of a given quotation directly in the database. No caller was found in the application.

**Edge cases**

- Opportunity status is instead maintained through the quotation status update.

**Open questions**

- Custom apps outside the repository may call it.

**Evidence** [sales_order.py L544–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L544-L550) `SalesOrder.update_enquiry_status`

---

<a id="e-sell-order-344"></a>

### E-SELL-ORDER-344 · Quotation status refreshed from the order

`automation` · trigger `on_submit` · applies to Sales Order, Quotation, Opportunity · confidence high

On submit and cancel the order first updates quotation ordered quantities, then for every quotation named on its rows recomputes the status and pushes Converted on submit, or Quotation on cancel, to its opportunities. A cancelled quotation stops the operation.

**Refused when**

- The referenced quotation is cancelled.

**Edge cases**

- Update Items calls the same routine with a flag that also recomputes the ordered quantities; exceeding the quoted quantity is not refused there either.

**Evidence** [sales_order.py L552–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L552-L565) `SalesOrder.update_prevdoc_status`; [sales_order.py L599–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L599-L609) `SalesOrder.on_submit`; [sales_order.py L643–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L643-L649) `SalesOrder.on_cancel`; [accounts_controller.py L5451–5455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5451-L5455) `update_child_qty_rate`; [sales_order.py L229–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L229-L243) `SalesOrder.__init__`

---

<a id="e-sell-order-345"></a>

### E-SELL-ORDER-345 · Ordered quantity restored when order rows are removed

`automation` · trigger `other` · applies to Sales Order, Quotation · confidence high

When rows are removed through Update Items, the ordered quantity of each linked quotation row is recomputed from the remaining submitted order rows and the affected quotations recompute their status.

**Evidence** [sales_order.py L567–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L567-L592) `SalesOrder.update_ordered_qty_in_quotation_for_removed_items`; [accounts_controller.py L4903–4904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4903-L4904) `validate_and_delete_children`

---

<a id="e-sell-order-346"></a>

### E-SELL-ORDER-346 · Drop ship rows need a supplier

`validation` · trigger `validate` · applies to Sales Order · confidence high

Every row marked as delivered by supplier must name the supplier, both on save and on update after submit.

**Refused when**

- Supplier is missing on a drop ship row.

**Evidence** [sales_order.py L594–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L594-L597) `SalesOrder.validate_drop_ship`; [sales_order.py L782–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L782-L787) `SalesOrder.before_update_after_submit`

---

<a id="e-sell-order-347"></a>

### E-SELL-ORDER-347 · Effects of submitting a Sales Order

`automation` · trigger `on_submit` · applies to Sales Order · confidence high

Submission updates quotation quantities, checks the customer credit limit, updates reserved bin quantity, removes orphan delivery schedules, checks approval authority, updates projects, quotation status and blanket orders, links an inter company purchase order, counts a coupon use and reserves stock when requested.

**Edge cases**

- A refusal at any step rolls the submission back.

**Evidence** [sales_order.py L599–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L599-L620) `SalesOrder.on_submit`

---

<a id="e-sell-order-348"></a>

### E-SELL-ORDER-348 · Coupon use counted with the order

`state` · trigger `on_submit` · applies to Sales Order, Coupon Code · confidence high

Submitting an order with a coupon adds one use, refused once the maximum is reached; cancelling subtracts one, never below zero.

**Refused when**

- The coupon allowance is exhausted.

**Edge cases**

- A coupon without a maximum can be used without limit.

**Evidence** [sales_order.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L614-L617) `SalesOrder.on_submit`; [sales_order.py L657–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L657-L660) `SalesOrder.on_cancel`; [utils.py L968–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L968-L987) `update_coupon_code_count`

---

<a id="e-sell-order-349"></a>

### E-SELL-ORDER-349 · Coupon validity on the order

`validation` · trigger `validate` · applies to Sales Order, Coupon Code · confidence high

A coupon on the order must be inside its validity dates, not used up, and for a gift card belong to the order customer.

**Refused when**

- Gift card cannot be used by this customer.
- Coupon validity has not started.
- Coupon validity has expired.
- Coupon is no longer valid.

**Evidence** [sales_order.py L315–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L315-L316) `SalesOrder.validate`; [utils.py L955–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L955-L965) `validate_coupon_code`

---

<a id="e-sell-order-350"></a>

### E-SELL-ORDER-350 · Inter company link maintained by submit and cancel

`integration` · trigger `on_submit` · applies to Sales Order, Purchase Order · confidence high

The order checks that its customer is a valid inter company party. On submit the referenced Purchase Order is linked back to it. On cancel, links held by cancelled counterparts are blanked, and if the referenced Purchase Order still points at this order it is re-pointed to another submitted order with the same reference, or blanked when none exists. The cancelled order keeps its own reference so an amendment stays linked.

**Porting notes**

- Keep the two way reference consistent in one transaction.

**Evidence** [sales_order.py L311–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L311-L313) `SalesOrder.validate`; [sales_order.py L613–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L613-L613) `SalesOrder.on_submit`; [sales_order.py L656–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L656-L656) `SalesOrder.on_cancel`; [sales_invoice.py L3009–3012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3009-L3012) `update_linked_doc`; [sales_invoice.py L3015–3027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3015-L3027) `unlink_inter_company_doc`

---

<a id="e-sell-order-351"></a>

### E-SELL-ORDER-351 · Delivery schedules without a row are purged on submit

`data-model` · trigger `on_submit` · applies to Sales Order, Delivery Schedule Item · confidence high

At submit, schedule lines of the order that refer to rows no longer on the order are deleted.

**Evidence** [sales_order.py L622–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L622-L627) `SalesOrder.delete_removed_delivery_schedule_items`

---

<a id="e-sell-order-352"></a>

### E-SELL-ORDER-352 · Closed orders cannot be cancelled

`validation` · trigger `on_cancel` · applies to Sales Order · confidence high

An order whose status is Closed must be re-opened before it can be cancelled.

**Refused when**

- A closed order cannot be cancelled until unclosed.

**Evidence** [sales_order.py L638–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L638-L640) `SalesOrder.on_cancel`

---

<a id="e-sell-order-353"></a>

### E-SELL-ORDER-353 · Effects of cancelling a Sales Order

`automation` · trigger `on_cancel` · applies to Sales Order · confidence high

Cancellation is refused for a closed order. Otherwise it reverses quotation quantities, deletes delivery schedules, checks for draft invoices, releases reserved quantity, updates projects and quotation status, sets status Cancelled, refreshes blanket orders, cancels stock reservations, unlinks the inter company order and returns the coupon use. Ledger records of other documents do not block it.

**Refused when**

- A closed order cannot be cancelled.

**Evidence** [sales_order.py L629–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L629-L660) `SalesOrder.on_cancel`

---

<a id="e-sell-order-354"></a>

### E-SELL-ORDER-354 · Delivery schedules removed with the order

`data-model` · trigger `on_cancel` · applies to Sales Order, Delivery Schedule Item · confidence high

All delivery schedule lines of an order are deleted when it is cancelled or the order record is deleted. When a row is removed through Update Items, only the lines of that row are deleted. The routine can also keep a list of named lines.

**Evidence** [sales_order.py L662–663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L662-L663) `SalesOrder.on_trash`; [sales_order.py L645–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L645-L645) `SalesOrder.on_cancel`; [sales_order.py L1208–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1208-L1220) `SalesOrder.delete_delivery_schedule_items`; [accounts_controller.py L4897–4899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4897-L4899) `validate_and_delete_children`

---

<a id="e-sell-order-355"></a>

### E-SELL-ORDER-355 · Draft invoices block cancellation

`validation` · trigger `on_cancel` · applies to Sales Order, Sales Invoice · confidence high

Cancellation is refused while any draft Sales Invoice refers to the order; those drafts must be deleted first.

**Refused when**

- Draft sales invoices must be deleted before cancelling.

**Edge cases**

- Submitted invoices are blocked by the general link check, not by this rule.

**Evidence** [sales_order.py L684–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L684-L698) `SalesOrder.check_nextdoc_docstatus`

---

<a id="e-sell-order-356"></a>

### E-SELL-ORDER-356 · Project sales totals refreshed from the order

`automation` · trigger `other` · applies to Sales Order, Project · confidence high

When Selling Settings asks for updates on each transaction, every project named in the header or on rows recomputes its sales amount on submit, cancel and update after submit, including projects the order named before the change.

**Settings**

- Selling Settings `sales_update_frequency`

**Edge cases**

- With any other frequency the order does not touch projects.

**Evidence** [sales_order.py L665–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L665-L674) `SalesOrder.update_project`; [sales_order.py L676–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L676-L678) `SalesOrder.get_projects`; [sales_order.py L778–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L778-L780) `SalesOrder.on_update_after_submit`

---

<a id="e-sell-order-358"></a>

### E-SELL-ORDER-358 · Stale form guard on status changes

`validation` · trigger `other` · applies to Sales Order · confidence high

Before a status change, the stored modification time is compared with the one in memory and the change is refused when they differ.

**Refused when**

- The order has been modified and must be refreshed.

**Edge cases**

- The status change endpoint loads the order fresh just before it calls the status routine, so the guard can only catch a change made in between; it protects callers that hold an older copy.

**Porting notes**

- Use an explicit version number for optimistic locking; the time difference query is database specific.

**Evidence** [sales_order.py L700–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L700-L704) `SalesOrder.check_modified_date`; [sales_order.py L711–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L711-L711) `SalesOrder.update_status`; [sales_order.py L2265–2265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2265-L2265) `update_status`; [sales_order.py L2269–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2269-L2269) `update_status`

---

<a id="e-sell-order-359"></a>

### E-SELL-ORDER-359 · Hold, close and re-open of an order

`state` · trigger `client` · applies to Sales Order · confidence high

A status change needs submit permission and a submitted order, and only Draft, On Hold or Closed can be requested. Closing first requires no reserved stock; leaving Closed re-checks the blanket order room. The status is recomputed, the credit limit is checked on re-open, reserved quantity and blanket orders are refreshed and closing also closes subcontracting inward orders.

**Refused when**

- The requested status is not allowed.
- Only a submitted order can change status.

**Edge cases**

- Requesting Draft means re-open; the computed status replaces it from delivery and billing progress.

**Evidence** [sales_order.py L706–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L706-L729) `SalesOrder.update_status`; [sales_order.py L2261–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2261-L2269) `update_status`

---

<a id="e-sell-order-360"></a>

### E-SELL-ORDER-360 · Closing requires unreserved stock

`validation` · trigger `client` · applies to Sales Order · confidence high

An order that still holds stock reservations cannot be closed until the user unreserves them.

**Refused when**

- Reserved stock must be unreserved before closing.

**Evidence** [sales_order.py L731–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L731-L738) `SalesOrder.validate_no_reserved_stock`; [sales_order.py L712–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L712-L713) `SalesOrder.update_status`

---

<a id="e-sell-order-361"></a>

### E-SELL-ORDER-361 · Closing an order closes its subcontracting inward orders

`automation` · trigger `client` · applies to Sales Order, Subcontracting Inward Order · confidence high

Closing a subcontracted order sets every submitted inward order of it to Closed. Holding or re-opening leaves inward orders unchanged.

**Evidence** [sales_order.py L740–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L740-L749) `SalesOrder.close_inward_orders`; [sales_order.py L724–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L724-L726) `SalesOrder.update_status`

---

<a id="e-sell-order-362"></a>

### E-SELL-ORDER-362 · Reserved bin quantity recomputed from open order rows

`calculation` · trigger `other` · applies to Sales Order, Bin · confidence high

On submit, cancel, status change and item update, the order collects the distinct stock item and warehouse pairs of its rows, taking the packed rows instead of a bundle row and skipping drop ship rows, and stores a fresh reserved quantity on each bin. That quantity sums, over all submitted orders not On Hold or Closed, each row quantity in stock units times the share still open: ordered less delivered, less returned when the setting says so, never below zero, divided by ordered.

**Settings**

- Selling Settings `dont_reserve_sales_order_qty_on_sales_return`

**Edge cases**

- Rows delivered beyond the ordered quantity are left out altogether.
- For packed components the open share is that of the parent order row.

**Porting notes**

- Recompute from source documents rather than applying deltas.

**Formula**

reserved = sum(row stock qty * max(ordered - delivered - returned, 0) / ordered), returned counted only under the setting

**Evidence** [sales_order.py L751–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L751-L774) `SalesOrder.update_reserved_qty`; [stock_balance.py L94–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L94-L98) `get_reserved_qty`; [stock_balance.py L99–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L99-L134) `get_reserved_qty`; [stock_balance.py L135–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L135-L152) `get_reserved_qty`

---

<a id="e-sell-order-363"></a>

### E-SELL-ORDER-363 · Follow up after editing a submitted order

`automation` · trigger `on_update_after_submit` · applies to Sales Order · confidence high

Updates to a submitted order first run the shared selling checks, which recompute commission and contribution unless the sales team is unchanged, then the purchase order, drop ship, supplier and delivery date checks, and afterwards the credit limit and project totals.

**Evidence** [sales_order.py L776–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L776-L780) `SalesOrder.on_update_after_submit`; [sales_order.py L782–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L782-L787) `SalesOrder.before_update_after_submit`; [selling_controller.py L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L85-L90) `SellingController.before_update_after_submit`

---

<a id="e-sell-order-364"></a>

### E-SELL-ORDER-364 · Supplier locked once a purchase order exists

`validation` · trigger `before_update_after_submit` · applies to Sales Order, Purchase Order · confidence high

After submit, the supplier of a row that already has ordered quantity cannot be changed. All offending rows are reported together.

**Refused when**

- Supplier cannot change because a Purchase Order already exists.

**Edge cases**

- Clearing the supplier altogether is not caught, because only rows with a supplier are examined.

**Evidence** [sales_order.py L789–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L789-L804) `SalesOrder.validate_supplier_after_submit`

---

<a id="e-sell-order-365"></a>

### E-SELL-ORDER-365 · Delivered quantity and percentage for drop shipments

`calculation` · trigger `other` · applies to Sales Order, Purchase Order · confidence high

When a drop shipping Purchase Order is cancelled, has its status changed or has its received quantity updated, and when Sales Order items are updated, each drop ship row gets its delivered quantity from the purchase side. The order delivery percentage is the sum over all rows of delivered quantity capped at the ordered quantity, divided by the total quantity, times 100. The caller then recomputes the order status.

**Edge cases**

- The percentage is left unchanged when the total quantity is zero.
- Over delivery on one row cannot offset another.
- The percentage is stored unrounded and neither write touches the modified time.

**Formula**

per_delivered = sum(min(delivered_qty, qty)) / sum(qty) * 100

**Evidence** [sales_order.py L806–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L806-L818) `SalesOrder.update_delivery_status`; [purchase_order.py L682–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L682-L694) `PurchaseOrder.update_delivered_qty_in_sales_order`; [accounts_controller.py L5456–5456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5456-L5456) `update_child_qty_rate`; [purchase_order.py L616–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L616-L619) `PurchaseOrder.on_cancel`; [purchase_order.py L1108–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1108-L1109) `update_status`; [purchase_order.py L761–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L761-L763) `PurchaseOrder.update_dropship_received_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-366"></a>

### E-SELL-ORDER-366 · Drop ship received quantity in the order unit

`calculation` · trigger `other` · applies to Sales Order, Purchase Order · confidence high

The delivered quantity of a drop ship row is the total received stock quantity on submitted purchase order rows linked to it, divided by the sales conversion factor and rounded.

**Evidence** [sales_order.py L820–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L820-L830) `SalesOrder.get_drop_ship_delivered_qty`

---

<a id="e-sell-order-367"></a>

### E-SELL-ORDER-367 · Picked percentage and over picking limit

`calculation` · trigger `other` · applies to Sales Order, Pick List · confidence high

Pick Lists update the order picked percentage from stock items and bundles as total picked over total stock quantity. Picking more than the ordered quantity plus the over picking allowance percentage is refused.

**Settings**

- Stock Settings `over_picking_allowance`

**Refused when**

- Picked quantity exceeds the ordered quantity plus allowance.

**Edge cases**

- The limit is on totals, so one row may be over picked while another is short.
- The stored percentage can exceed one hundred within the allowance.

**Evidence** [sales_order.py L832–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L832-L858) `SalesOrder.update_picking_status`; [pick_list.py L628–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L628-L635) `PickList.update_sales_order_picking_status`

---

<a id="e-sell-order-368"></a>

### E-SELL-ORDER-368 · Billing percentage of an order

`calculation` · trigger `other` · applies to Sales Order · confidence high

The billed percentage is the sum over order rows of the absolute billed amount capped at the absolute row amount, divided by the sum of absolute row amounts, times 100, rounded to six decimals and zero when that sum is zero. From 99.999999 it counts as 100. The billing status is Not Billed below 0.001, Fully Billed at completion and Partly Billed between, and the order status is recomputed with it.

**Edge cases**

- Over billing one row cannot make up for another.
- When asked not to touch the modified time and nothing changed, nothing is written.

**Formula**

per_billed = round(sum(min(abs(billed_amt), abs(amount))) / sum(abs(amount)) * 100, 6)

**Evidence** [sales_order.py L860–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L860-L873) `SalesOrder.update_billing_percentage`; [status_updater.py L729–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L767) `StatusUpdater`; [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `StatusUpdater._update_percent_field`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

---
