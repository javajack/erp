# E-SELL-REST: remaining selling documents and reports

## Purpose and scope

This package covers the selling-side pieces that are not quotations, orders or customers themselves: the site-wide selling settings, a few small masters and child tables, the rule that restricts which items a party may be offered, bulk SMS, the sales funnel page, and a set of selling reports. Nothing in the package writes general ledger, stock, payment or tax entries, and no rule in it is specific to India. Most of the content is read-only reporting; the behaviour that changes data is concentrated in saving Selling Settings and in sending SMS.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Delivery Schedule Item | One dated delivery of an item | `item_code`, `qty`, `conversion_factor`, `stock_qty`, `delivery_date`, `warehouse`, `uom`, `stock_uom`, all read-only | Sales Order and its line (`sales_order`, `sales_order_item`) | standalone, system-created, not submittable | (E-SELL-REST-001 to E-SELL-REST-002) |
| Industry Type | Industry master | `industry` (mandatory, unique, record name) | referenced by party records | not submittable | (E-SELL-REST-003 to E-SELL-REST-004) |
| Party Specific Item | A restriction of items for a party or party group | `party_type`, `party`, `restrict_based_on`, `based_on_value`, all mandatory | Customer, Supplier and their groups; Item, Item Group, Brand | changes tracked | (E-SELL-REST-005 to E-SELL-REST-006, E-SELL-REST-055) |
| SMS Center | Tool that builds a receiver list and sends SMS | `send_to`, `receiver_list`, `message`, counts | Contact, Lead, Employee, Sales Person | single record | (E-SELL-REST-007 to E-SELL-REST-009) |
| Sales Partner Type | Sales partner classification | `sales_partner_type` (mandatory, unique) | Sales Partner | not submittable | (E-SELL-REST-010) |
| Sales Team | One sales person's share in a selling document | `sales_person`, `allocated_percentage`, `allocated_amount`, `commission_rate` (text), `incentives` | child of selling documents | editable after submit | (E-SELL-REST-011 to E-SELL-REST-013) |
| Selling Settings | Site-wide selling configuration | see Configuration switches | read by many transactions | single record, changes tracked | (E-SELL-REST-015 to E-SELL-REST-024) |
| Supplier Number At Customer | Our supplier number at a customer, per company | `company`, `supplier_number` | child table; its parent is not stated in the package | child table | (E-SELL-REST-014) |

Fixed lists held in code: the order document used per party type (E-SELL-REST-025), the documents and form sections affected by the UTM and commission switches (E-SELL-REST-026), the report field map for contacts and addresses (E-SELL-REST-027), the documents that count as sales (E-SELL-REST-028), the columns summed when the order analysis is grouped (E-SELL-REST-029) and the transaction types of the sales partner reports (E-SELL-REST-030).

## Lifecycle and states

None of the package's document types is submittable and none has a status field or state machine. The points that matter are:

- Delivery Schedule Item cannot be created from the list view and no role may create, change or delete it (E-SELL-REST-002).
- Sales Team rows stay editable after the parent is submitted (E-SELL-REST-011, E-SELL-REST-012).
- Selling Settings and SMS Center are single records (E-SELL-REST-009, E-SELL-REST-024).
- Reports read the states of other documents: most count only submitted documents, and several treat Closed specially (see Calculations).

## Main flows

### Saving Selling Settings

1. Six values are copied into system-wide defaults (E-SELL-REST-069).
2. The Customer form's naming series field is shown and made mandatory, or hidden, according to the naming mode (E-SELL-REST-070).
3. If the commission or UTM switch changed against the previous saved state, the matching sections are hidden or shown (E-SELL-REST-071, E-SELL-REST-077, E-SELL-REST-078).
4. A warning appears when price fallback was just switched on while automatic price insertion is also on (E-SELL-REST-072).
5. After the save, the tax ID, packed item rate and discount account field properties are rewritten every time (E-SELL-REST-073 to E-SELL-REST-076).

In the browser, the form reveals the Customer naming series controls, lists the naming series of the selling documents and refreshes the session default for editable price list rate (E-SELL-REST-031, E-SELL-REST-032).

### Restricting items for a party

1. A restriction is saved; an exact duplicate is refused (E-SELL-REST-055).
2. A transaction or item search asks for the allowed-items condition. With no applicable rule every item is allowed; otherwise at least one rule must cover the item (E-SELL-REST-056).
3. The applicable rules are the party's own plus those of its group and every ancestor group (E-SELL-REST-057, E-SELL-REST-058).
4. An item rule covers the item and its variants; an item group rule covers the group and its sub-groups; a brand rule covers the brand's items. All rules combine with OR (E-SELL-REST-059, E-SELL-REST-060).

The restriction is applied by callers outside this package.

Restrictions are maintained from the Items tab of the Customer and Supplier forms, which shows the frequently bought items and the restriction rules according to the user's rights and lets a permitted user add or remove the party's own rules (E-SELL-REST-245).

### Party item search and party panel

1. Each request checks that the party type is Customer or Supplier and that the user may read that party (E-SELL-REST-061).
2. The frequently ordered list returns up to 5 items (E-SELL-REST-062), from the order history (E-SELL-REST-065).
3. The search lists ordered items first, then the rest by name, with paging across both parts (E-SELL-REST-063, E-SELL-REST-064) and a hint sentence about past orders (E-SELL-REST-066).
4. The restriction rules shown on a party are listed with item names and item counts (E-SELL-REST-067, E-SELL-REST-068).

The search does not itself apply the party's restriction rules (E-SELL-REST-063).

### Sending bulk SMS

1. Choose an audience and optional narrowing filter; with a blank audience the build button does nothing. The list only fills the form and is not saved; lines keep database order and repeated numbers are not removed (E-SELL-REST-079).
2. The receiver list is built: contacts (E-SELL-REST-080), open leads (E-SELL-REST-081), active employees (E-SELL-REST-082) or sales persons through their employee record (E-SELL-REST-083). Each line is a name, a spaced hyphen and a number.
3. The user may edit the list. On sending, a message is required; numbers are taken after the last spaced hyphen of each line (E-SELL-REST-084) and passed to the framework SMS gateway using the list and message as they are on the form (E-SELL-REST-085). The framework then checks the sender role, lets an installed `send_sms` hook take over, or cleans the numbers and sends through the configured gateway (E-SELL-REST-244).

The form shows the character and part counts (E-SELL-REST-033). Changing the party type on Party Specific Item only resets the party lookup filter (E-SELL-REST-034).

### Sales funnel page

1. The page applies a company and date filter and a chart choice (E-SELL-REST-035); loading needs a company (E-SELL-REST-036).
2. The server refuses a from date after the to date and a missing company (E-SELL-REST-086).
3. The chosen chart is computed (funnel, pipeline, or opportunities by UTM dimension) (E-SELL-REST-087 to E-SELL-REST-093).

## Calculations

### Sales funnel and pipeline

| Figure | How it is computed | Rules |
|---|---|---|
| Active Leads, Opportunities | Leads of the company created in the range (any status); opportunities created in the range that came from a lead | (E-SELL-REST-087) |
| Quotations | Submitted quotations addressed to a lead or linked to a lead opportunity | (E-SELL-REST-088) |
| Converted | Customers created in the range whose source lead belongs to the company; stages are independent of each other | (E-SELL-REST-089) |
| Opportunity value | Amount times conversion rate; the stored company-currency amount if that product is zero | (E-SELL-REST-090) |
| Weighted value | Value times probability divided by 100, over opportunities in status Open, Quotation or Replied; grouped by UTM source, campaign or medium and sales stage, or by stage alone | (E-SELL-REST-091 to E-SELL-REST-093) |

### Reports with their own arithmetic

- SMS parts: 1 up to 160 characters, then one per started block of 160; 0 for an empty message (E-SELL-REST-033).
- Packable bundles: per warehouse the minimum over components of projected quantity divided by quantity per bundle, rounded to 9 decimals, floored, never below 0; component units are converted to stock units (E-SELL-REST-101, E-SELL-REST-102).
- Credit: balance is limit minus outstanding (E-SELL-REST-111); limit comes from the customer, else the customer group, else the company (E-SELL-REST-114); outstanding is ledger balance plus unbilled orders plus unbilled delivery notes (E-SELL-REST-115).
- New or repeat customer: decided from the first non-return invoice ever, ordered by posting date (E-SELL-REST-106).
- Order analysis: pending quantity, billed quantity, delay, amounts, delivery time and grouping (E-SELL-REST-198 to E-SELL-REST-202).
- Pending items for purchase: ordered minus requested minus delivered, after sharing out unlinked request quantity (E-SELL-REST-158, E-SELL-REST-162, E-SELL-REST-163).
- Payment terms: invoice amounts are applied to schedule terms first in, first out (E-SELL-REST-152).
- Lost quotations: each quotation's net total is split equally over its distinct reasons or competitors; percentages are rounded to 2 decimals (E-SELL-REST-143, E-SELL-REST-144).
- Target variance: target per period is the target times the distribution percentage divided by 100; variance is achieved minus target (E-SELL-REST-212, E-SELL-REST-216 to E-SELL-REST-220).
- Commission: line commission is net amount times header commission rate divided by 100 when the line grants commission (E-SELL-REST-223); sales person contribution is amount times allocated percentage divided by 100 (E-SELL-REST-229, E-SELL-REST-232).

## Ledger postings

| Trigger | Debit | Credit | Amount |
|---|---|---|---|
| None | none | none | The package posts nothing. It only reads general ledger entries for the credit balance (E-SELL-REST-115). The discount accounting switch affects field properties here (E-SELL-REST-076); its postings belong to other packages (E-SELL-REST-020). |

## Validations by document

| Document or report | Refusal or warning | Rules |
|---|---|---|
| Party Specific Item | Duplicate of party type, party, basis and value | (E-SELL-REST-055) |
| Selling Settings | Warning only, for price fallback with price auto-insert | (E-SELL-REST-072) |
| SMS Center | Nothing is sent without message text; an empty receiver list gives a message | (E-SELL-REST-084, E-SELL-REST-085) |
| SMS sending (framework) | Sender has no permitted role; no usable number; notice only when no gateway address is set | (E-SELL-REST-244) |
| Payment terms lookup | A missing group value or an unknown group name makes the lookup fail | (E-SELL-REST-146, E-SELL-REST-248) |
| Party item requests | Party type not Customer or Supplier, no party, or no read permission | (E-SELL-REST-061, E-SELL-REST-062) |
| Sales funnel | From date after to date; no company; no company read permission | (E-SELL-REST-086, E-SELL-REST-087) |
| Address And Contacts | Choosing a party before a party type (browser) | (E-SELL-REST-037) |
| Customer Acquisition and Loyalty | From date after to date; user restricted away from the chosen company | (E-SELL-REST-105, E-SELL-REST-107) |
| Customer-wise Item Price | No customer | (E-SELL-REST-116) |
| Inactive Customers | Document type not Sales Order or Sales Invoice, no access to it, or days not above zero | (E-SELL-REST-125, E-SELL-REST-126) |
| Item-wise Sales History | From date after to date | (E-SELL-REST-134) |
| Lost Quotations | Grouping other than lost reason or competitor | (E-SELL-REST-143) |
| Payment Terms Status | Period start after end, or from due date after to due date | (E-SELL-REST-145) |
| Pending SO Items For Purchase Request | From date after to date | (E-SELL-REST-156) |
| Quotation and Sales Order Trends | Missing fiscal year, basis, period or company; basis equal to group by | (E-SELL-REST-164) |
| Sales Analytics | From date after to date; quantity for Payment Entry; unknown tree type or source | (E-SELL-REST-168, E-SELL-REST-170, E-SELL-REST-191, E-SELL-REST-192) |
| Sales Order Analysis | No company, inconsistent dates, or both groupings at once | (E-SELL-REST-196) |
| Sales partner reports | Missing or wrong document type, no company, from date after to date | (E-SELL-REST-206) |
| Sales Person Commission Summary | From date after to date; no document type | (E-SELL-REST-225, E-SELL-REST-226) |
| Sales Person-wise Transaction Summary | From date after to date; document type missing or not allowed | (E-SELL-REST-229, E-SELL-REST-230) |

## Configuration switches

| Setting (Selling Settings unless said) | Effect | Rules |
|---|---|---|
| `cust_master_name` | Customer naming: Customer Name (default), Naming Series or Auto Name; drives the series field and name columns | (E-SELL-REST-015, E-SELL-REST-016, E-SELL-REST-070, E-SELL-REST-095, E-SELL-REST-112) |
| `customer_group`, `territory` | Customer defaults | (E-SELL-REST-015, E-SELL-REST-069) |
| `selling_price_list` | Default price list; also the fallback list in the item price report | (E-SELL-REST-015, E-SELL-REST-069, E-SELL-REST-117) |
| `so_required`, `dn_required` | Whether an order or delivery note is required before later documents | (E-SELL-REST-017) |
| `sales_update_frequency` | Monthly, Each Transaction or Daily (default) refresh of project and company sales figures | (E-SELL-REST-017) |
| `maintain_same_sales_rate`, `maintain_same_rate_action`, `role_to_override_stop_action` | Stop or warn on a changed rate (enforced outside this package) | (E-SELL-REST-018, E-SELL-REST-069) |
| `editable_price_list_rate` | Price list rate editable | (E-SELL-REST-019, E-SELL-REST-032, E-SELL-REST-069) |
| `allow_multiple_items`, `allow_against_multiple_purchase_orders`, `validate_selling_price` | Line and price entry controls | (E-SELL-REST-019) |
| `hide_tax_id` | Hides the customer tax ID on four selling documents | (E-SELL-REST-019, E-SELL-REST-074) |
| `editable_bundle_item_rates` | Bundle price from packed items; packed rate editable | (E-SELL-REST-020, E-SELL-REST-075) |
| `enable_discount_accounting` | Discount account fields shown and mandatory when a discount exists | (E-SELL-REST-020, E-SELL-REST-076) |
| `allow_negative_rates_for_items` | Negative rates permitted | (E-SELL-REST-020) |
| Quotation, return, bulk delivery, expired batch and price fallback checks | See the rule | (E-SELL-REST-021) |
| `fallback_to_default_price_list` | Use the default list when the transaction list has no price | (E-SELL-REST-021, E-SELL-REST-072, E-SELL-REST-117) |
| `blanket_order_allowance`, zero quantity checks, overproduced and secondary item checks | Blanket order, zero quantity and subcontracting inward behaviour | (E-SELL-REST-022) |
| `use_legacy_js_reactivity` | Legacy client calculation | (E-SELL-REST-023) |
| `enable_tracking_sales_commissions` | Shows the commission and sales team sections | (E-SELL-REST-023, E-SELL-REST-026, E-SELL-REST-071, E-SELL-REST-077) |
| `enable_utm` | Shows campaign tracking sections | (E-SELL-REST-023, E-SELL-REST-026, E-SELL-REST-071, E-SELL-REST-078) |
| `enable_proforma_invoice` and its print format and email template | Proforma invoices against Sales Orders | (E-SELL-REST-023) |
| Buying Settings `supp_master_name` | Supplier name column in the address report | (E-SELL-REST-095) |
| Stock Settings `auto_insert_price_list_rate_if_missing` | Triggers the fallback warning | (E-SELL-REST-072) |

## Scheduled and background work

The package itself schedules and queues nothing. `sales_update_frequency` describes a nightly or monthly refresh that is carried out by code elsewhere (E-SELL-REST-017).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_frequently_ordered_items` | Top ordered items of a party | (E-SELL-REST-062, E-SELL-REST-065) |
| `party_item_query` | Item search ranked by order history | (E-SELL-REST-063 to E-SELL-REST-066) |
| `get_party_specific_items` | Restriction rules of a party | (E-SELL-REST-067, E-SELL-REST-068) |
| `SMSCenter.create_receiver_list` | Build the receiver list | (E-SELL-REST-079 to E-SELL-REST-083) |
| `SMSCenter.send_sms` | Send the message | (E-SELL-REST-084, E-SELL-REST-085) |
| `get_funnel_data` | Funnel counts | (E-SELL-REST-087 to E-SELL-REST-089) |
| `get_opp_by_utm_source`, `get_opp_by_utm_campaign`, `get_opp_by_utm_medium` | Weighted opportunities by dimension | (E-SELL-REST-091, E-SELL-REST-092) |
| `get_pipeline_data` | Pipeline by stage | (E-SELL-REST-093) |
| `get_customers_or_items` | Lookup for payment terms filters | (E-SELL-REST-147, E-SELL-REST-248) |

## India-specific behaviour

None found.

## Reports

Company restrictions on items, customers and suppliers, where a report applies them, follow (E-SELL-REST-103). Permission handling differs from report to report and is stated below.

### Address And Contacts

- Answers: which addresses and contacts each party has.
- Filters: party type (required; Customer, Supplier, Sales Partner or Lead) and optional party (E-SELL-REST-037, E-SELL-REST-096).
- Columns: party, grouping value, optional party name, address fields, contact fields (E-SELL-REST-027, E-SELL-REST-094, E-SELL-REST-095).
- Figures: one row per position; addresses and contacts are paired only by position, padded with blanks (E-SELL-REST-097, E-SELL-REST-098).

### Available Stock for Packing Items

- Answers: how many product bundles can be assembled per warehouse. No filters (E-SELL-REST-038).
- Rows: bundle, warehouse and count, with a total row per bundle (E-SELL-REST-099, E-SELL-REST-100).
- Count: see (E-SELL-REST-101, E-SELL-REST-102); bins are limited by warehouse user permissions (E-SELL-REST-104).

### Customer Acquisition and Loyalty

- Answers: new against repeat customers and their revenue.
- Filters: view (Monthly or Territory Wise), company, from and to date; bold rows highlighted (E-SELL-REST-039).
- Columns: new, repeat and total customers, and the three revenue figures (E-SELL-REST-105).
- Classification and revenue (E-SELL-REST-106); scope through user permissions (E-SELL-REST-107, E-SELL-REST-108); every month is listed (E-SELL-REST-109); territory figures roll up to parents (E-SELL-REST-110).

### Customer Credit Balance

- Answers: credit limit, use and remaining credit per customer.
- Filters: company (required) and optional customer (E-SELL-REST-038).
- Columns: customer (and name), limit, outstanding, balance, bypass, frozen, disabled (E-SELL-REST-111, E-SELL-REST-112).
- Which customers appear (E-SELL-REST-113); zero limits are hidden (E-SELL-REST-111); limit and outstanding (E-SELL-REST-114, E-SELL-REST-115).

### Customer-wise Item Price

- Answers: the price a customer would get for each sales item, with stock.
- Filters: customer (required) and item (E-SELL-REST-040, E-SELL-REST-116).
- Columns: item, name, rate, available stock, price list (E-SELL-REST-116, E-SELL-REST-117, E-SELL-REST-122).
- Rate: first candidate list with a non-zero price (E-SELL-REST-117 to E-SELL-REST-119); the customer's price list comes from transaction party details (E-SELL-REST-121); stock is summed over all companies and warehouses (E-SELL-REST-120).

### Customers Without Any Sales Transactions

- Answers: customers with no submitted invoice, order, delivery note or POS invoice.
- Filter: optional company (E-SELL-REST-038, E-SELL-REST-123, E-SELL-REST-124).
- Columns: customer, name, territory, group (E-SELL-REST-123).

### Inactive Customers

- Answers: customers whose last order or invoice is at least a given number of days old.
- Filters: days (default 60) and document type (E-SELL-REST-040, E-SELL-REST-125).
- Columns: customer details, count, total and considered value, last amount, last date, days since (E-SELL-REST-133).
- Figures (E-SELL-REST-127, E-SELL-REST-128, E-SELL-REST-132); permissions (E-SELL-REST-126, E-SELL-REST-129 to E-SELL-REST-131).

### Item-wise Sales History

- Answers: what was ordered, by whom, and how much is delivered and billed.
- Filters: company, dates, item group, item, customer (E-SELL-REST-041, E-SELL-REST-139).
- Columns: see (E-SELL-REST-134); one row per order line, company and its descendants (E-SELL-REST-135); names from masters (E-SELL-REST-136, E-SELL-REST-137); billed amount converted without rounding (E-SELL-REST-138).
- Chart: 30 items with the largest amount (E-SELL-REST-140).

### Lost Quotations

- Answers: why quotations were lost or to whom.
- Filters: company, time span, grouping (E-SELL-REST-042, E-SELL-REST-141).
- Columns: reason or competitor, count, count percent, lost value, value percent (E-SELL-REST-141, E-SELL-REST-143).
- Population (E-SELL-REST-142); summary cards (E-SELL-REST-144).
- The time span is calendar based, not fiscal, and Last 6 months excludes the current quarter (E-SELL-REST-249).

### Payment Terms Status for Sales Order

- Answers: which order payment terms are paid, partly paid, unpaid or overdue.
- Filters: company, period, customer group, customer, item group, item, due dates, status, upcoming term only (E-SELL-REST-043, E-SELL-REST-148, E-SELL-REST-149).
- Columns: order, customer, term, due date, portion, amount, paid, invoices, status (E-SELL-REST-044, E-SELL-REST-145).
- Selection and initial status (E-SELL-REST-146, E-SELL-REST-150); invoice matching (E-SELL-REST-151, E-SELL-REST-152); chart for a single order (E-SELL-REST-153); status filter, then upcoming term (E-SELL-REST-154, E-SELL-REST-155).

### Pending SO Items For Purchase Request

- Answers: what still has to be requested from purchasing for open orders.
- Filters: company, customer, order, dates, all optional (E-SELL-REST-045).
- Columns: item, order, date, material request, customer, territory, ordered, requested, delivered, pending, company (E-SELL-REST-156).
- Orders considered (E-SELL-REST-157); bundle lines replaced by components (E-SELL-REST-158, E-SELL-REST-161); requests counted and allocated (E-SELL-REST-159, E-SELL-REST-160, E-SELL-REST-162); pending rows (E-SELL-REST-163).

### Quotation Trends and Sales Order Trends

- Answer: amounts per period by the chosen basis.
- Filters: the framework's shared trend set; orders may include closed ones (E-SELL-REST-046).
- Data from the shared trend engine (E-SELL-REST-164, E-SELL-REST-165); line charts skip total and subtotal rows (E-SELL-REST-166, E-SELL-REST-167).

### Sales Analytics

- Answers: value or quantity per period by customer, item, group, territory, order type or project.
- Filters: tree type, source, measure, dates, company, range, curves, subsidiaries (E-SELL-REST-047, E-SELL-REST-048, E-SELL-REST-171).
- Columns: entity, names, one column per period, total (E-SELL-REST-173).
- All mode runs six sources and appends them (E-SELL-REST-168, E-SELL-REST-169); run order and total row (E-SELL-REST-172).
- Availability per tree and source (E-SELL-REST-174); documents and dates (E-SELL-REST-170, E-SELL-REST-175); measure, where header analyses switch between the header net total and item stock quantities (E-SELL-REST-176, E-SELL-REST-250); permissions (E-SELL-REST-177).
- Readers per tree type (E-SELL-REST-178 to E-SELL-REST-184, E-SELL-REST-193); restriction to selected entities (E-SELL-REST-185); flat and tree roll-up (E-SELL-REST-186, E-SELL-REST-187); period assignment, labels and boundaries (at most 52) (E-SELL-REST-188 to E-SELL-REST-190); trees (E-SELL-REST-191, E-SELL-REST-192).
- Chart (E-SELL-REST-049, E-SELL-REST-194).

### Sales Order Analysis

- Answers: delivery and billing progress of submitted orders.
- Filters: company, dates, orders, warehouse, status, group by order or item (E-SELL-REST-050, E-SELL-REST-196).
- Columns depend on grouping (E-SELL-REST-204).
- Flow (E-SELL-REST-195); order selection (E-SELL-REST-197); line figures (E-SELL-REST-198, E-SELL-REST-199); totals and completion (E-SELL-REST-200); grouping (E-SELL-REST-201, E-SELL-REST-202); chart (E-SELL-REST-203).

### Sales partner commission and transaction summaries

- Answer: what each sales partner sold and earned.
- Filters (E-SELL-REST-051); common flow, validation, base rows and permissions (E-SELL-REST-205 to E-SELL-REST-209).
- Commission summary columns (E-SELL-REST-210); transaction summary columns, line commission and return, brand and item group filters (E-SELL-REST-222 to E-SELL-REST-224).

### Sales Person Commission Summary

- Answers: each sales person's share per document (E-SELL-REST-225).
- Filters (E-SELL-REST-052, E-SELL-REST-228); columns (E-SELL-REST-226); query without user permissions (E-SELL-REST-227).

### Sales Person-wise Transaction Summary

- Answers: each sales person's quantity and amount per item line.
- Filters (E-SELL-REST-052, E-SELL-REST-230, E-SELL-REST-233, E-SELL-REST-234, E-SELL-REST-235).
- Columns (E-SELL-REST-231); rows (E-SELL-REST-229); closed documents count only the fulfilled part (E-SELL-REST-232).

### Target variance by sales partner, sales person and territory

- Answer: target against achieved per item group and period.
- Filters and variance colouring (E-SELL-REST-053).
- Columns (E-SELL-REST-215); entry points and periods (E-SELL-REST-211, E-SELL-REST-212); assembly (E-SELL-REST-213); which masters count (E-SELL-REST-214); targets (E-SELL-REST-216, E-SELL-REST-217, E-SELL-REST-221); actuals and variance (E-SELL-REST-218 to E-SELL-REST-220).

### Territory-wise Sales

- Answers: opportunity, quotation, order and billing amounts per territory.
- Filters: transaction date range and company (E-SELL-REST-054).
- Columns (E-SELL-REST-236); chain from opportunity to invoice, each stage limiting the next (E-SELL-REST-237, E-SELL-REST-239 to E-SELL-REST-242); permissions applied by hand (E-SELL-REST-238); each document counted once per total (E-SELL-REST-243).

## Porting notes

### Framework assumptions

- Group hierarchies (customer group, supplier group, item group, territory, sales person, company) rely on maintained nested set bounds (E-SELL-REST-058, E-SELL-REST-060, E-SELL-REST-146, E-SELL-REST-214).
- Field visibility and mandatory changes are stored as override records on the field definitions (E-SELL-REST-074 to E-SELL-REST-078).
- SMS delivery, gateway settings and logging belong to the framework, and the call is synchronous (E-SELL-REST-085).
- Delivery Schedule Item values are expected to be written by server code only (E-SELL-REST-001).

### Concurrency and data hazards

- The duplicate restriction check has no database uniqueness constraint, so two saves can both pass (E-SELL-REST-055).
- The commission rate on Sales Team is stored as text; use a numeric column (E-SELL-REST-012).

### Date, time and database differences

- Inactive Customers takes today from the database server (E-SELL-REST-128); Sales Order Analysis takes it from the application (E-SELL-REST-198).
- The delivery time expression differs between database engines (E-SELL-REST-199); the payment terms status uses database functions (E-SELL-REST-150).
- Weekly analytics labels pair the ISO week with the calendar year; pair it with the ISO year instead (E-SELL-REST-189).

### Behaviour to decide on rather than copy

- Permission handling is uneven: the sales person commission summary applies none (E-SELL-REST-227), the territory report applies it by hand (E-SELL-REST-238), several lookups read all records (E-SELL-REST-100, E-SELL-REST-136, E-SELL-REST-137, E-SELL-REST-193, E-SELL-REST-235).
- Inactive Customers and the item price stock figure ignore company (E-SELL-REST-120, E-SELL-REST-128).
- Pending item requests are used without regard to request type (E-SELL-REST-160).
- Payment terms matching applies invoices in the order the database returns them, to one order each (E-SELL-REST-151, E-SELL-REST-152).
- The package party search does not apply item restrictions (E-SELL-REST-063).

### Performance hot spots

- Sales Analytics in All mode runs the whole analysis six times (E-SELL-REST-168).
- Several reports read whole master tables (E-SELL-REST-136, E-SELL-REST-137, E-SELL-REST-235).
- Lost Quotations reads with no page limit (E-SELL-REST-142).

## Open questions

- Which document embeds Supplier Number At Customer is not stated in the package (E-SELL-REST-014).
- Whether an unset group filter of the payment terms lookup reaches the server as blank or as a missing value (E-SELL-REST-147, E-SELL-REST-248).
- Whether a term with no due date can exist, which would break the upcoming term comparison (E-SELL-REST-150, E-SELL-REST-155).
- Whether a disabled default price list is filtered out before the item price report reads its prices (E-SELL-REST-117).
- Whether the funnel counts include the whole of the to date for stages filtered on the creation time (E-SELL-REST-087, E-SELL-REST-089).
- How a target row without a Monthly Distribution fails depends on framework document loading that was not traced (E-SELL-REST-216).
- Report role definitions were not reviewed; they are not on the package checklists.
