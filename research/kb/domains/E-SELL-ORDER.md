# Sales orders, quotations and related selling documents (E-SELL-ORDER)

## Purpose and scope

This package covers the pre-delivery side of selling: the customer master with its credit controls, quotations, sales orders, proforma invoices, product bundles and installation notes. It owns no accounting or stock ledger entries of its own. It records commitments (ordered, reserved, to be billed, to be delivered), checks credit, and creates the draft documents that later post to the ledgers.

Numbers on the server are converted and rounded by one shared routine whose behaviour, including the three rounding methods, matters for every comparison below (E-SELL-ORDER-001).

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Customer | A buying party (E-SELL-ORDER-095 to E-SELL-ORDER-106) | naming series or name, type, group, territory, accounts, credit limits, sales team, portal users, hold and frozen flags | Lead, Opportunity, Prospect, contacts, addresses, loyalty programme | Not submittable; renameable; `disabled`, `on_hold` with `release_date` (E-SELL-ORDER-003) |
| Customer Credit Limit | Per company limit row on a customer or customer group (E-SELL-ORDER-107, E-SELL-ORDER-108) | company, `credit_limit`, overdue threshold, bypass for Sales Order | Customer, Customer Group | Child table |
| Quotation | A price offer to a Customer, Lead, Prospect or CRM Deal (E-SELL-ORDER-128 to E-SELL-ORDER-141) | party, validity date, order type, items, alternatives, taxes, status, lost reasons | Opportunity, Lead, Sales Order, Sales Invoice | Submittable; status Draft, Open, Replied, Partially Ordered, Ordered, Lost, Cancelled, Expired |
| Quotation Item | One quoted line (E-SELL-ORDER-142 to E-SELL-ORDER-149) | item, quantity, unit, conversion factor, ordered quantity, alternative flags | Quotation; linked from order rows | Child table |
| Sales Order | A confirmed customer order (E-SELL-ORDER-150 to E-SELL-ORDER-168) | customer, order type, delivery date, items, taxes, percentages delivered, billed and picked, status | Quotation, Delivery Note, Sales Invoice, Purchase Order, Material Request, Work Order, Pick List | Submittable; editable in parts after submission |
| Sales Order Item | One ordered line (E-SELL-ORDER-169 to E-SELL-ORDER-180) | quantity, warehouse, delivery date, supplier for drop ship, reservation flags, finished good data, fulfilment quantities | Quotation row, Purchase Order row, Material Request row | Child table |
| Proforma Invoice | A non-accounting advance bill drawn from one Sales Order (E-SELL-ORDER-121 to E-SELL-ORDER-125) | basis (quantity or amount), rows, grand total, PDF, send details | Sales Order, File | Submittable; Draft, Issued, Cancelled; cannot be amended (E-SELL-ORDER-254) |
| Proforma Invoice Item | One proforma line (E-SELL-ORDER-126, E-SELL-ORDER-127) | order row (`so_detail`), quantity, rate, amount | Sales Order Item | Child table |
| Product Bundle | A parent sales item made of component items (E-SELL-ORDER-116 to E-SELL-ORDER-118) | parent item (also the record key), components, `disabled` | Item; packed rows on transactions | Not submittable |
| Product Bundle Item | One component (E-SELL-ORDER-119, E-SELL-ORDER-120) | item, quantity, unit | Product Bundle | Child table |
| Installation Note | Record that delivered goods were installed (E-SELL-ORDER-109 to E-SELL-ORDER-113) | customer, installation date, items, status | Delivery Note rows | Submittable; Draft, Submitted, Cancelled |
| Installation Note Item | One installed line (E-SELL-ORDER-114, E-SELL-ORDER-115) | item, quantity, serial numbers, source delivery references | Delivery Note Item | Child table |

Role rights are listed for Customer (E-SELL-ORDER-096, E-SELL-ORDER-097), Installation Note (E-SELL-ORDER-110), Product Bundle (E-SELL-ORDER-117), Proforma Invoice (E-SELL-ORDER-122), Quotation (E-SELL-ORDER-129) and Sales Order (E-SELL-ORDER-151). The child tables declare none.

## Lifecycle and states

**Customer.** A hold blocks selling transactions while it has no release date or until that date is reached; turning the hold off clears the date (E-SELL-ORDER-003), (E-SELL-ORDER-273). Quotations, consolidated documents and returns are not blocked (E-SELL-ORDER-273). Creating a customer from a lead converts the lead and repoints its quotations and opportunities (E-SELL-ORDER-028); deleting one resets the lead to Interested (E-SELL-ORDER-034).

**Quotation.** Draft, then submitted as Open. The ordered state is derived from the quantities placed on submitted orders, counting one row set per alternative group (E-SELL-ORDER-301), (E-SELL-ORDER-302). A user with write permission can mark it Lost while nothing is ordered (E-SELL-ORDER-305). A daily job expires overdue quotations (E-SELL-ORDER-321). Cancelling removes lost reasons and reopens the sources (E-SELL-ORDER-307). Status changes are pushed to opportunities and the lead (E-SELL-ORDER-304).

**Sales Order.** Initial billing, delivery and advance states are filled on validation (E-SELL-ORDER-329). A submitted order can be put On Hold, Closed or returned to Draft (which means recompute) (E-SELL-ORDER-418), (E-SELL-ORDER-359); a bulk action closes and re-opens through the same routine (E-SELL-ORDER-450). The stale form check applies first (E-SELL-ORDER-358). Closing is refused while stock is reserved (E-SELL-ORDER-360) and closes subcontracting inward orders (E-SELL-ORDER-361). A Closed order cannot be cancelled (E-SELL-ORDER-352). Percentages: delivered for drop shipments (E-SELL-ORDER-365), picked (E-SELL-ORDER-367), billed (E-SELL-ORDER-368).

**Proforma Invoice.** Set to Issued at submission with a generated PDF; Cancelled on cancellation, keeping the file (E-SELL-ORDER-256).

**Installation Note.** Draft on save, Submitted or Cancelled, with write-back to delivery rows (E-SELL-ORDER-082).

## Main flows

### Creating and maintaining a customer
1. Pick the record key by the configured naming method, adding a numeric suffix on a name clash (E-SELL-ORDER-004), (E-SELL-ORDER-005).
2. Validate in a fixed order (E-SELL-ORDER-006): group, lead and prospect reuse, party accounts and currencies, price list, sales team, internal customer, credit limit rows.
3. After saving, create the primary contact and address, convert the lead, inherit contacts, addresses and history, propagate a group change and link portal contacts (E-SELL-ORDER-021), (E-SELL-ORDER-017), (E-SELL-ORDER-023 to E-SELL-ORDER-030).
4. Optionally copy defaults from the customer group, which clears the existing values first and saves (E-SELL-ORDER-016); from the form this save also stores other unsaved edits (E-SELL-ORDER-439). A loyalty tier from the previous snapshot is restored when the programme is unchanged and no new tier is set (E-SELL-ORDER-014).
5. From the customer, create unsaved Quotation, Opportunity or Payment Entry drafts (E-SELL-ORDER-037 to E-SELL-ORDER-040), (E-SELL-ORDER-287). The quotation draft leaves address and contact to the quotation itself (E-SELL-ORDER-440).

### From quotation to order or invoice
1. Prepare and validate the quotation (E-SELL-ORDER-292), (E-SELL-ORDER-293), rewriting the customer name from the party on each validation (E-SELL-ORDER-303); after first insert, carry over history (E-SELL-ORDER-295).
2. On submit, run the approval check and update opportunities (E-SELL-ORDER-306); mark alternative groups before that (E-SELL-ORDER-299).
3. Make a Sales Order: only the unordered balance, with chosen alternatives (E-SELL-ORDER-312 to E-SELL-ORDER-314); carry customer and team data (E-SELL-ORDER-315) and build the payment schedule if configured (E-SELL-ORDER-316).
4. If the party is not yet a customer, find or create one (E-SELL-ORDER-318 to E-SELL-ORDER-320).
5. Or invoice the quotation directly at full quantity (E-SELL-ORDER-317).
6. Ordering feeds the quoted line's ordered quantity and status (E-SELL-ORDER-323), (E-SELL-ORDER-344), (E-SELL-ORDER-345). Over-ordering only warns (E-SELL-ORDER-323).

Declaring a quotation lost checks permission, submission and ordered state before the reasons, and writes the status before the reasons are validated (E-SELL-ORDER-442).

### Submitting and cancelling a sales order
Before validation the order aligns subcontracting quantities, recomputes the unit price flag and clears unticked blanket order data (E-SELL-ORDER-327). Defaulting gives rows the header delivery date (E-SELL-ORDER-378), and leaving the Maintenance order type clears the skip delivery flag (E-SELL-ORDER-332).

1. Submit effects, in the order given by (E-SELL-ORDER-347): quotation quantities, credit check, reserved quantity, orphan delivery schedules, approval authority, projects, quotation status, blanket orders, inter company link, coupon use, optional reservation.
2. Cancel effects (E-SELL-ORDER-353): refuse if Closed or if draft invoices exist (E-SELL-ORDER-352), (E-SELL-ORDER-355); reverse quantities, delete schedules (E-SELL-ORDER-354), release reservations, unlink inter company order and coupon.
3. Edits after submission re-run selected checks (E-SELL-ORDER-363), (E-SELL-ORDER-364), (E-SELL-ORDER-269).

### Fulfilment documents made from a sales order

| Target | What is taken | Rules |
|---|---|---|
| Delivery Note | Undelivered quantity, optionally filtered by date or taken from reservations | (E-SELL-ORDER-392 to E-SELL-ORDER-395), (E-SELL-ORDER-390), (E-SELL-ORDER-391) |
| Sales Invoice | Billable rows net of invoices and returns; unbilled subcontracting materials | (E-SELL-ORDER-396 to E-SELL-ORDER-405) |
| Material Request | Remaining quantity, bundles by components | (E-SELL-ORDER-386 to E-SELL-ORDER-388) |
| Raw material request | Exploded materials, submitted immediately | (E-SELL-ORDER-419) |
| Purchase Order | Per supplier, drafts | (E-SELL-ORDER-409 to E-SELL-ORDER-414) |
| Pick List | Unpicked, warehouse delivered quantity | (E-SELL-ORDER-421 to E-SELL-ORDER-426) |
| Work Order, Production Plan | Rows with a BOM still to produce | (E-SELL-ORDER-416), (E-SELL-ORDER-417), (E-SELL-ORDER-428), (E-SELL-ORDER-427) |
| Project, Maintenance Schedule, Maintenance Visit | Header or all rows | (E-SELL-ORDER-389), (E-SELL-ORDER-406), (E-SELL-ORDER-407) |
| Inter company Purchase Order | Shared mapper | (E-SELL-ORDER-420) |
| Subcontracting Inward Order | Quantity not yet subcontracted | (E-SELL-ORDER-430), (E-SELL-ORDER-431) |

Details of the mappers:
- Delivery Note: needs a submitted order and both permissions; which options apply depends on the caller (E-SELL-ORDER-452). Row cost centers come from the project, then item and item group buying cost centers (E-SELL-ORDER-453). Bulk creation skips On Hold and Closed orders, isolates each order and inserts drafts without validation (E-SELL-ORDER-454).
- Sales Invoice: arguments and permission handling (E-SELL-ORDER-457); cost center and deferred revenue flag (E-SELL-ORDER-455); advances, bundle components and reserved serials (E-SELL-ORDER-456).
- Material Request: the remaining quantity formula for ordinary and packed rows (E-SELL-ORDER-451).
- Raw materials and production: how materials are determined (E-SELL-ORDER-461), request values of Work Orders (E-SELL-ORDER-459), header values and the open-order test of a Production Plan (E-SELL-ORDER-460), and how Work Order output is counted against a row (E-SELL-ORDER-462).
- Inter company Purchase Order: checks of the shared routine (E-SELL-ORDER-466).
- Subcontracting Inward Order: finished good and service quantities (E-SELL-ORDER-463).

### Stock reservation
Reservation is offered only when enabled (E-SELL-ORDER-192), (E-SELL-ORDER-372). Rows with an unreserved quantity are found (E-SELL-ORDER-373), (E-SELL-ORDER-374); reserving needs write permission on the order (E-SELL-ORDER-375) and follows (E-SELL-ORDER-376); unreserving is in (E-SELL-ORDER-377). The unreserved quantity action relies on the framework read check only (E-SELL-ORDER-445), the reserve action passes the source mode of its caller through (E-SELL-ORDER-446), and the feature flag method is open to any caller (E-SELL-ORDER-468). The browser dialogs are in (E-SELL-ORDER-194 to E-SELL-ORDER-198).

### Delivery schedules
Lines are read, created and capped at the row quantity (E-SELL-ORDER-379), (E-SELL-ORDER-380); reading relies on access to the order (E-SELL-ORDER-447); the row date follows the earliest line (E-SELL-ORDER-381); lines are rescaled when a row changes (E-SELL-ORDER-382); orphans and cancelled orders are cleaned (E-SELL-ORDER-351), (E-SELL-ORDER-354). Client generation is in (E-SELL-ORDER-199), (E-SELL-ORDER-200).

### Proforma invoice
1. The order form learns whether the feature is on (E-SELL-ORDER-325), offers the rows with figures already issued (E-SELL-ORDER-263), (E-SELL-ORDER-264) and runs the dialog (E-SELL-ORDER-222 to E-SELL-ORDER-225).
2. Creation inserts and submits in one call (E-SELL-ORDER-265).
3. Validation (E-SELL-ORDER-249 to E-SELL-ORDER-255), then PDF generation at submission (E-SELL-ORDER-256 to E-SELL-ORDER-261).
4. Email on request (E-SELL-ORDER-262), (E-SELL-ORDER-266).

### Installation note
Fill party data (E-SELL-ORDER-074), map income accounts (E-SELL-ORDER-075), check dates and references (E-SELL-ORDER-076 to E-SELL-ORDER-078), check serials and ceiling on submit (E-SELL-ORDER-079 to E-SELL-ORDER-081), (E-SELL-ORDER-084), write installed quantities back (E-SELL-ORDER-082), (E-SELL-ORDER-083). A negative quantity is refused on submit and cancel (E-SELL-ORDER-441).

## Calculations

| Calculation | Essence | Rules |
|---|---|---|
| Numeric conversion and rounding | Comma stripping, failure to zero, banker or commercial rounding | (E-SELL-ORDER-001) |
| Loyalty eligibility | Date window and group or territory trees | (E-SELL-ORDER-036), (E-SELL-ORDER-277) |
| Effective credit and overdue limits | Customer row, then group, then company | (E-SELL-ORDER-042), (E-SELL-ORDER-052) |
| Credit exposure | Ledger balance plus unbilled orders plus unbilled independent deliveries | (E-SELL-ORDER-043 to E-SELL-ORDER-048) |
| Overdue amount | Open invoices against past due instalments | (E-SELL-ORDER-053 to E-SELL-ORDER-055) |
| Customer overview figures | Sales, trend, backlog, unpaid, collection days, ageing | (E-SELL-ORDER-058 to E-SELL-ORDER-064), (E-SELL-ORDER-067 to E-SELL-ORDER-070); returns reduce the trend (E-SELL-ORDER-443) |
| Proforma row, total and share | Rate or amount by basis; share of order scales fixed discount and actual charges | (E-SELL-ORDER-253), (E-SELL-ORDER-255), (E-SELL-ORDER-259 to E-SELL-ORDER-261) |
| Quotation ordered state | Row coverage with alternatives | (E-SELL-ORDER-301), (E-SELL-ORDER-302) |
| Order percentages | Drop ship delivered, picked, billed | (E-SELL-ORDER-365 to E-SELL-ORDER-368) |
| Reserved and unreserved quantity | Bin refresh and per row residue | (E-SELL-ORDER-362), (E-SELL-ORDER-374) |
| Billing from orders | Headroom with over billing allowance, returns, pending quantity | (E-SELL-ORDER-396 to E-SELL-ORDER-402), (E-SELL-ORDER-432 to E-SELL-ORDER-434) |
| Purchase from orders | Quantity still to order per row and component | (E-SELL-ORDER-410), (E-SELL-ORDER-411), (E-SELL-ORDER-216) |
| Pick quantities | Unpicked stock and component surplus | (E-SELL-ORDER-423), (E-SELL-ORDER-424), (E-SELL-ORDER-426) |
| Material request, raw material and production quantities | Remaining to request, shortage against availability, Work Order output and process loss | (E-SELL-ORDER-451), (E-SELL-ORDER-461), (E-SELL-ORDER-462) |
| Subcontracting inward quantities | Finished good and service quantities from the unplaced stock quantity | (E-SELL-ORDER-463) |
| Bundle units | Conversion search and whole number test | (E-SELL-ORDER-090), (E-SELL-ORDER-092) |
| Installation progress | Capped installed against delivered | (E-SELL-ORDER-083), (E-SELL-ORDER-084) |
| Client side previews | Row availability, schedule splitting, subcontract quantity sync, proforma dialog | (E-SELL-ORDER-182), (E-SELL-ORDER-200), (E-SELL-ORDER-203), (E-SELL-ORDER-224) |

## Ledger postings

| Event | Ledger effect |
|---|---|
| Quotation, Sales Order, Proforma Invoice, Installation Note submit or cancel | No general or stock ledger entry is made by this package. |
| Sales Order submit, cancel, status change, item update | Reserved quantity on stock bins is recomputed, not posted as a ledger row (E-SELL-ORDER-362). |
| Sales Order reservation | Stock Reservation Entry records are created or cancelled by other services (E-SELL-ORDER-376), (E-SELL-ORDER-377). |

No rule of this package is of kind posting; postings happen in the delivery, invoice and payment documents.

## Validations by document

**Customer.** Leaf group (E-SELL-ORDER-007); lead and prospect reuse on insert (E-SELL-ORDER-008), (E-SELL-ORDER-009); party account rows and ledger currency (E-SELL-ORDER-010 to E-SELL-ORDER-012); selling price list (E-SELL-ORDER-013); sales allocation total (E-SELL-ORDER-015); company bank account (E-SELL-ORDER-018); unique internal representation (E-SELL-ORDER-019); primary contact and address links (E-SELL-ORDER-020); portal role (E-SELL-ORDER-022); name against Customer Group (E-SELL-ORDER-031); one limit row per company and new limit not below exposure (E-SELL-ORDER-032), (E-SELL-ORDER-033); merge currency consistency (E-SELL-ORDER-035); company restrictions (E-SELL-ORDER-275).

**Credit, overdue and hold, applied to transactions.** Comparison and override (E-SELL-ORDER-048 to E-SELL-ORDER-051); blocked customers (E-SELL-ORDER-273); when each document checks: Sales Order (E-SELL-ORDER-268), (E-SELL-ORDER-269), Sales Invoice (E-SELL-ORDER-270), Delivery Note (E-SELL-ORDER-271), Journal Entry (E-SELL-ORDER-272).

**Product Bundle.** Order of checks (E-SELL-ORDER-085); parent neither stock nor asset (E-SELL-ORDER-086); no nesting either way (E-SELL-ORDER-087), (E-SELL-ORDER-088); convertible units (E-SELL-ORDER-089); positive and whole quantities (E-SELL-ORDER-091), (E-SELL-ORDER-092); no deletion once used in submitted documents (E-SELL-ORDER-093).

**Installation Note.** (E-SELL-ORDER-076 to E-SELL-ORDER-081), (E-SELL-ORDER-084), (E-SELL-ORDER-441).

**Proforma Invoice.** Feature switch (E-SELL-ORDER-249); submitted and readable order (E-SELL-ORDER-250); one line per order line (E-SELL-ORDER-251); values copied from the order (E-SELL-ORDER-252); positive quantity and amount (E-SELL-ORDER-253); no amendment (E-SELL-ORDER-254). The open quantity on the order is not enforced on the server; the dialog only warns (E-SELL-ORDER-224), (E-SELL-ORDER-253).

**Quotation.** Sequence (E-SELL-ORDER-293); coupon (E-SELL-ORDER-294); validity date (E-SELL-ORDER-296), (E-SELL-ORDER-297); disabled lead (E-SELL-ORDER-298); expiry on conversion (E-SELL-ORDER-312); missing data when auto creating a customer (E-SELL-ORDER-320); client party checks (E-SELL-ORDER-243).

**Sales Order.** Sequence (E-SELL-ORDER-328); subcontracting data (E-SELL-ORDER-330); purchase order date and number (E-SELL-ORDER-334), (E-SELL-ORDER-335); projected quantity (E-SELL-ORDER-336); warehouses (E-SELL-ORDER-337); order type warning (E-SELL-ORDER-338); delivery dates (E-SELL-ORDER-339); project customer (E-SELL-ORDER-340); quotation consistency and rate (E-SELL-ORDER-341), (E-SELL-ORDER-342); drop ship supplier (E-SELL-ORDER-346), (E-SELL-ORDER-364); coupon (E-SELL-ORDER-349), (E-SELL-ORDER-348); serial number delivery (E-SELL-ORDER-371); reservation flags (E-SELL-ORDER-372); Update Items blocking (E-SELL-ORDER-326).

**Actions.** Status requests, checked in the order status value, permission, submitted state (E-SELL-ORDER-418); delivery schedule totals (E-SELL-ORDER-380); bulk close and re-open (E-SELL-ORDER-385); raw material request and work orders (E-SELL-ORDER-419), (E-SELL-ORDER-416); subcontracting inward (E-SELL-ORDER-430).

**Browser only.** Delivery date mandatory on rows (E-SELL-ORDER-212); warehouse and picker restrictions (E-SELL-ORDER-188), (E-SELL-ORDER-230), (E-SELL-ORDER-238), (E-SELL-ORDER-240). These have no guaranteed server counterpart.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| System Settings `rounding_method` | Rounding arithmetic | (E-SELL-ORDER-001) |
| `cust_master_name` | Customer naming and display name on rename | (E-SELL-ORDER-004), (E-SELL-ORDER-035), (E-SELL-ORDER-232) |
| CRM Settings `carry_forward_communication_and_comments` | History inheritance to customers and quotations | (E-SELL-ORDER-030), (E-SELL-ORDER-295) |
| CRM Settings `default_valid_till` | Days of default quotation validity | (E-SELL-ORDER-296) |
| System default `quotation_valid_till` | Browser default validity | (E-SELL-ORDER-244) |
| Accounts Settings `credit_controller` | Who may override and who receives requests | (E-SELL-ORDER-049), (E-SELL-ORDER-050) |
| Accounts Settings `enable_overdue_billing_threshold`, `role_allowed_to_bypass_overdue_billing` | Overdue billing block and exception | (E-SELL-ORDER-051) |
| Customer and group `bypass_credit_limit_check` | Moves the credit check from order to delivery and invoice | (E-SELL-ORDER-042), (E-SELL-ORDER-268), (E-SELL-ORDER-270), (E-SELL-ORDER-271) |
| Accounts Settings `over_billing_allowance` (item value first) | Billing headroom and payment actions | (E-SELL-ORDER-398), (E-SELL-ORDER-433), (E-SELL-ORDER-210) |
| Accounts Settings `automatically_fetch_payment_terms` | Payment schedule on mapped documents | (E-SELL-ORDER-316), (E-SELL-ORDER-405) |
| Item and Stock Settings `over_delivery_receipt_allowance` | Installation tolerance | (E-SELL-ORDER-084) |
| Stock Settings `enable_stock_reservation`, `auto_reserve_stock` | Reservation availability and default | (E-SELL-ORDER-331), (E-SELL-ORDER-372), (E-SELL-ORDER-192), (E-SELL-ORDER-468) |
| Stock Settings `over_picking_allowance` | Picking above ordered quantity | (E-SELL-ORDER-367) |
| Stock Settings `use_serial_batch_fields` | How reserved serials reach delivery rows | (E-SELL-ORDER-390) |
| UOM `must_be_whole_number` | Integer quantities | (E-SELL-ORDER-092), (E-SELL-ORDER-293) |
| Selling Settings `allow_zero_qty_in_quotation`, `allow_zero_qty_in_sales_order` | Unit price rows | (E-SELL-ORDER-300), (E-SELL-ORDER-333) |
| Selling Settings `allow_sales_order_creation_for_expired_quotation` | Ordering from expired quotations | (E-SELL-ORDER-312), (E-SELL-ORDER-245) |
| Selling Settings `allow_against_multiple_purchase_orders` | Duplicate customer order number warns only | (E-SELL-ORDER-335) |
| Selling Settings `maintain_same_sales_rate`, `maintain_same_rate_action`, `role_to_override_stop_action` | Holding the quoted rate | (E-SELL-ORDER-342) |
| Selling Settings `sales_update_frequency` | Project total refresh on each transaction | (E-SELL-ORDER-356) |
| Selling Settings `dont_reserve_sales_order_qty_on_sales_return` | Reserved quantity computation | (E-SELL-ORDER-362) |
| Selling Settings `enable_cutoff_date_on_bulk_delivery_note_creation` | Date prompt in bulk delivery | (E-SELL-ORDER-384), (E-SELL-ORDER-220), (E-SELL-ORDER-449) |
| Selling Settings `enable_proforma_invoice`, `default_proforma_print_format`, `proforma_email_template` | Proforma feature, print and mail | (E-SELL-ORDER-249), (E-SELL-ORDER-262), (E-SELL-ORDER-265), (E-SELL-ORDER-249) |
| Buying Settings `buying_price_list` | Rate of material request lines | (E-SELL-ORDER-388) |
| Accounts Settings `allocate_advances_automatically` flag on the invoice | Advances pulled onto a mapped invoice | (E-SELL-ORDER-456) |
| Manufacturing `complete_work_order_based_on` | Whether recorded process loss is counted | (E-SELL-ORDER-462) |
| Manufacturing Settings `overproduction_percentage_for_sales_order` | Extra quantity offered for production | (E-SELL-ORDER-428) |

## Scheduled and background work

| Job | Behaviour | Rules |
|---|---|---|
| Daily quotation expiry | Submitted quotations past validity with no submitted order become Expired; opportunities recompute | (E-SELL-ORDER-321) |
| Auto Repeat copies | A quotation loses its validity date; order delivery dates are shifted | (E-SELL-ORDER-309), (E-SELL-ORDER-370) |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_customer_group_details` | Copy group defaults and save | (E-SELL-ORDER-016) |
| `make_quotation`, `make_opportunity`, `make_payment_entry` (customer) | Unsaved drafts from a customer | (E-SELL-ORDER-037 to E-SELL-ORDER-040), (E-SELL-ORDER-037), (E-SELL-ORDER-287) |
| `get_loyalty_programs` | Eligible programmes, no permission check of its own | (E-SELL-ORDER-036), (E-SELL-ORDER-277) |
| `get_customer_primary` | Contact and address search | (E-SELL-ORDER-041), (E-SELL-ORDER-281) |
| `send_emails` | Ask a credit controller for more credit | (E-SELL-ORDER-050) |
| `get_customer_overview` and overview helpers | Dashboard sections | (E-SELL-ORDER-057), (E-SELL-ORDER-282) |
| `get_customer_receivables`, `get_customer_transactions`, `get_customer_companies` | Dashboard data | (E-SELL-ORDER-065), (E-SELL-ORDER-071), (E-SELL-ORDER-073), (E-SELL-ORDER-283), (E-SELL-ORDER-444) |
| `get_new_item_code` | Bundle parent search | (E-SELL-ORDER-094), (E-SELL-ORDER-286) |
| `get_sales_order_items`, `make_proforma_invoice`, `send_proforma_email` | Proforma dialog, creation and mail | (E-SELL-ORDER-263), (E-SELL-ORDER-265), (E-SELL-ORDER-266) |
| `declare_enquiry_lost` | Mark a quotation Lost | (E-SELL-ORDER-305) |
| `make_sales_order`, `make_sales_invoice` (quotation) | Conversion | (E-SELL-ORDER-312 to E-SELL-ORDER-320) |
| `has_unreserved_stock`, `create_stock_reservation_entries`, `cancel_stock_reservation_entries`, `get_stock_reservation_status` | Reservation | (E-SELL-ORDER-373), (E-SELL-ORDER-375), (E-SELL-ORDER-377), (E-SELL-ORDER-192), (E-SELL-ORDER-445), (E-SELL-ORDER-446), (E-SELL-ORDER-468) |
| `get_delivery_schedule`, `create_delivery_schedule` | Schedule lines | (E-SELL-ORDER-379 to E-SELL-ORDER-381), (E-SELL-ORDER-447) |
| `update_status`, `close_or_unclose_sales_orders` | Status changes | (E-SELL-ORDER-418), (E-SELL-ORDER-359), (E-SELL-ORDER-385), (E-SELL-ORDER-450) |
| `is_enable_cutoff_date_on_bulk_delivery_note_creation` | Reads the bulk delivery switch | (E-SELL-ORDER-384) |
| `make_delivery_note`, `make_sales_invoice`, `make_material_request`, `make_raw_material_request` | Fulfilment drafts and requests | (E-SELL-ORDER-387), (E-SELL-ORDER-392), (E-SELL-ORDER-397), (E-SELL-ORDER-419), (E-SELL-ORDER-451 to E-SELL-ORDER-457), (E-SELL-ORDER-461) |
| `make_purchase_order`, `make_inter_company_purchase_order`, `create_pick_list` | Procurement and picking | (E-SELL-ORDER-409), (E-SELL-ORDER-420), (E-SELL-ORDER-421), (E-SELL-ORDER-466) |
| `make_work_orders`, `make_production_plan`, `get_work_order_items` | Production | (E-SELL-ORDER-416), (E-SELL-ORDER-417), (E-SELL-ORDER-428), (E-SELL-ORDER-459), (E-SELL-ORDER-460) |
| `make_project`, `make_maintenance_schedule`, `make_maintenance_visit`, `make_subcontracting_inward_order` | Other drafts | (E-SELL-ORDER-389), (E-SELL-ORDER-406), (E-SELL-ORDER-407), (E-SELL-ORDER-430), (E-SELL-ORDER-431) |
| `get_events`, `get_potentially_billable_sales_orders` | Calendar and invoice search | (E-SELL-ORDER-408), (E-SELL-ORDER-435), (E-SELL-ORDER-464) |

## India-specific behaviour

No rule in this package is India specific, and none of the rules records GST or other statutory behaviour for these documents. Any India localisation that hooks into selling documents is described in the India packages.

## Reports

The package defines no report document type. It does provide report-like views.

| View | Question answered | Filters | Figures | Rules |
|---|---|---|---|---|
| Customer overview | Position, trend and pipeline of one customer | Company, period (four choices) | Net sales against prior year; monthly net sales and average; open quotations, order backlog, unpaid invoices | (E-SELL-ORDER-056 to E-SELL-ORDER-064), (E-SELL-ORDER-282) |
| Receivables panel | What the customer owes | Company, today and 30 days earlier | Outstanding, overdue and change, days to pay, advances, credit, ageing buckets | (E-SELL-ORDER-065 to E-SELL-ORDER-070), (E-SELL-ORDER-283) |
| Recent transactions | Latest invoices, orders and payments | Company, type, limit up to 100 | Amounts, status, outstanding | (E-SELL-ORDER-071), (E-SELL-ORDER-072), (E-SELL-ORDER-284) |
| Company list | Which companies dealt with the customer | None | Distinct companies of submitted records | (E-SELL-ORDER-073), (E-SELL-ORDER-444) |
| Customer form figures | Billing and unpaid by company | Customer | Fiscal year billing, unpaid or advance, loyalty points | (E-SELL-ORDER-274) |
| Indicators and calendar | State at a glance | List and calendar filters | Status colours and delivery dates | (E-SELL-ORDER-219), (E-SELL-ORDER-221), (E-SELL-ORDER-235), (E-SELL-ORDER-239), (E-SELL-ORDER-248), (E-SELL-ORDER-291), (E-SELL-ORDER-369), (E-SELL-ORDER-408), (E-SELL-ORDER-464) |

The browser form behaviour that supports these documents (menus, buttons, dialogs, defaults) is in (E-SELL-ORDER-181 to E-SELL-ORDER-248). Portal lists, dashboards, links, print helpers and index definitions are in (E-SELL-ORDER-276), (E-SELL-ORDER-308), (E-SELL-ORDER-310), (E-SELL-ORDER-311), (E-SELL-ORDER-383), (E-SELL-ORDER-436), (E-SELL-ORDER-437). Flags prepared on load are in (E-SELL-ORDER-002), (E-SELL-ORDER-324), (E-SELL-ORDER-434). Shared helpers reused elsewhere are (E-SELL-ORDER-278), (E-SELL-ORDER-322), (E-SELL-ORDER-415). One helper has no known caller (E-SELL-ORDER-343). A quotation row button opens the Stock Balance report for its item (E-SELL-ORDER-438).

## Porting notes

**Framework assumptions.** Document status moves from draft to submitted to cancelled, hooks run before and after each step, and mapped documents are unsaved drafts unless a rule says they are inserted (E-SELL-ORDER-256), (E-SELL-ORDER-347), (E-SELL-ORDER-353), (E-SELL-ORDER-413). Keep all submit and cancel effects in one transaction (E-SELL-ORDER-082), (E-SELL-ORDER-347).

**Concurrency hazards.** Customer name suffix allocation takes no lock (E-SELL-ORDER-005). The group change flag is request scoped (E-SELL-ORDER-017). Status changes use a modification time comparison; an explicit version number is safer (E-SELL-ORDER-358). Reserved quantity should be recomputed from sources rather than adjusted by deltas (E-SELL-ORDER-362). Lost status and reasons should be written atomically (E-SELL-ORDER-305). The inter company back reference needs both sides updated together (E-SELL-ORDER-350).

**Performance hot spots.** Credit exposure sums ledger, order and delivery data on every check (E-SELL-ORDER-043 to E-SELL-ORDER-047). The overview runs the receivables report twice (E-SELL-ORDER-283). Collection days scans a year of invoices (E-SELL-ORDER-067).

**Fragile areas.** Expiry is not enforced on every route to an order (E-SELL-ORDER-312). Invoicing straight from a quotation does not track invoiced quantity (E-SELL-ORDER-317). Alternative grouping depends on row order (E-SELL-ORDER-299). Proforma quantities are not limited on the server (E-SELL-ORDER-253). Installation rows without serial text are not checked against the delivery serial numbers (E-SELL-ORDER-081). Several actions check permission weakly or on a different object than one would expect (E-SELL-ORDER-277), (E-SELL-ORDER-419), (E-SELL-ORDER-375). The raw material and work order requests should be validated against the order on the server (E-SELL-ORDER-416). Purchase selection by item code can be ambiguous (E-SELL-ORDER-409). Delivery schedule dates and quantities are not validated beyond the total (E-SELL-ORDER-380), and the schedule is built from the row values the browser sent (E-SELL-ORDER-380). Bulk delivery drafts skip validation (E-SELL-ORDER-454). Some public methods have no permission test of their own (E-SELL-ORDER-445), (E-SELL-ORDER-447), (E-SELL-ORDER-449), (E-SELL-ORDER-468). Never save the shaped order copy used to print a proforma (E-SELL-ORDER-260).

## Open questions

- Which measures the shared party service returns for each role (E-SELL-ORDER-002).
- What further prospect changes the Lead controller makes (E-SELL-ORDER-028).
- How ties among default contacts and addresses are broken (E-SELL-ORDER-040).
- The company restriction logic itself (E-SELL-ORDER-275).
- The Lead and Opportunity status tests in CRM (E-SELL-ORDER-304).
- External callers of the charge list and enquiry status helpers (E-SELL-ORDER-308), (E-SELL-ORDER-343).
- Whether a recurring quotation copy is validated after its date is cleared (E-SELL-ORDER-309).
- Behaviour of the PostgreSQL variant of the expiry statement (E-SELL-ORDER-321).
- The framework routine that computes the next schedule date (E-SELL-ORDER-370).
- Pick List and bulk creation callers of the order mappers belong to those documents (E-SELL-ORDER-405).
