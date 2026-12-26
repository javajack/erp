---
title: "Remaining selling documents and reports"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 5
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (5,830 lines of logic in 85 files). **248 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **28 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package covers the selling-side pieces that are not quotations, orders or customers themselves: the site-wide selling settings, a few small masters and child tables, the rule that restricts which items a party may be offered, bulk SMS, the sales funnel page, and a set of selling reports. Nothing in the package writes general ledger, stock, payment or tax entries, and no rule in it is specific to India. Most of the content is read-only reporting; the behaviour that changes data is concentrated in saving Selling Settings and in sending SMS.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Delivery Schedule Item | One dated delivery of an item | `item_code`, `qty`, `conversion_factor`, `stock_qty`, `delivery_date`, `warehouse`, `uom`, `stock_uom`, all read-only | Sales Order and its line (`sales_order`, `sales_order_item`) | standalone, system-created, not submittable | ([E-SELL-REST-001](/kb/rules/e-sell-rest-1/#e-sell-rest-001) to [E-SELL-REST-002](/kb/rules/e-sell-rest-1/#e-sell-rest-002)) |
| Industry Type | Industry master | `industry` (mandatory, unique, record name) | referenced by party records | not submittable | ([E-SELL-REST-003](/kb/rules/e-sell-rest-1/#e-sell-rest-003) to [E-SELL-REST-004](/kb/rules/e-sell-rest-1/#e-sell-rest-004)) |
| Party Specific Item | A restriction of items for a party or party group | `party_type`, `party`, `restrict_based_on`, `based_on_value`, all mandatory | Customer, Supplier and their groups; Item, Item Group, Brand | changes tracked | ([E-SELL-REST-005](/kb/rules/e-sell-rest-1/#e-sell-rest-005) to [E-SELL-REST-006](/kb/rules/e-sell-rest-1/#e-sell-rest-006), [E-SELL-REST-055](/kb/rules/e-sell-rest-1/#e-sell-rest-055)) |
| SMS Center | Tool that builds a receiver list and sends SMS | `send_to`, `receiver_list`, `message`, counts | Contact, Lead, Employee, Sales Person | single record | ([E-SELL-REST-007](/kb/rules/e-sell-rest-1/#e-sell-rest-007) to [E-SELL-REST-009](/kb/rules/e-sell-rest-1/#e-sell-rest-009)) |
| Sales Partner Type | Sales partner classification | `sales_partner_type` (mandatory, unique) | Sales Partner | not submittable | ([E-SELL-REST-010](/kb/rules/e-sell-rest-1/#e-sell-rest-010)) |
| Sales Team | One sales person's share in a selling document | `sales_person`, `allocated_percentage`, `allocated_amount`, `commission_rate` (text), `incentives` | child of selling documents | editable after submit | ([E-SELL-REST-011](/kb/rules/e-sell-rest-1/#e-sell-rest-011) to [E-SELL-REST-013](/kb/rules/e-sell-rest-1/#e-sell-rest-013)) |
| Selling Settings | Site-wide selling configuration | see Configuration switches | read by many transactions | single record, changes tracked | ([E-SELL-REST-015](/kb/rules/e-sell-rest-1/#e-sell-rest-015) to [E-SELL-REST-024](/kb/rules/e-sell-rest-1/#e-sell-rest-024)) |
| Supplier Number At Customer | Our supplier number at a customer, per company | `company`, `supplier_number` | child table; its parent is not stated in the package | child table | ([E-SELL-REST-014](/kb/rules/e-sell-rest-1/#e-sell-rest-014)) |

Fixed lists held in code: the order document used per party type ([E-SELL-REST-025](/kb/rules/e-sell-rest-1/#e-sell-rest-025)), the documents and form sections affected by the UTM and commission switches ([E-SELL-REST-026](/kb/rules/e-sell-rest-1/#e-sell-rest-026)), the report field map for contacts and addresses ([E-SELL-REST-027](/kb/rules/e-sell-rest-1/#e-sell-rest-027)), the documents that count as sales ([E-SELL-REST-028](/kb/rules/e-sell-rest-1/#e-sell-rest-028)), the columns summed when the order analysis is grouped ([E-SELL-REST-029](/kb/rules/e-sell-rest-1/#e-sell-rest-029)) and the transaction types of the sales partner reports ([E-SELL-REST-030](/kb/rules/e-sell-rest-1/#e-sell-rest-030)).

## Lifecycle and states

None of the package's document types is submittable and none has a status field or state machine. The points that matter are:

- Delivery Schedule Item cannot be created from the list view and no role may create, change or delete it ([E-SELL-REST-002](/kb/rules/e-sell-rest-1/#e-sell-rest-002)).
- Sales Team rows stay editable after the parent is submitted ([E-SELL-REST-011](/kb/rules/e-sell-rest-1/#e-sell-rest-011), [E-SELL-REST-012](/kb/rules/e-sell-rest-1/#e-sell-rest-012)).
- Selling Settings and SMS Center are single records ([E-SELL-REST-009](/kb/rules/e-sell-rest-1/#e-sell-rest-009), [E-SELL-REST-024](/kb/rules/e-sell-rest-1/#e-sell-rest-024)).
- Reports read the states of other documents: most count only submitted documents, and several treat Closed specially (see Calculations).

## Main flows

### Saving Selling Settings

1. Six values are copied into system-wide defaults ([E-SELL-REST-069](/kb/rules/e-sell-rest-1/#e-sell-rest-069)).
2. The Customer form's naming series field is shown and made mandatory, or hidden, according to the naming mode ([E-SELL-REST-070](/kb/rules/e-sell-rest-1/#e-sell-rest-070)).
3. If the commission or UTM switch changed against the previous saved state, the matching sections are hidden or shown ([E-SELL-REST-071](/kb/rules/e-sell-rest-1/#e-sell-rest-071), [E-SELL-REST-077](/kb/rules/e-sell-rest-1/#e-sell-rest-077), [E-SELL-REST-078](/kb/rules/e-sell-rest-1/#e-sell-rest-078)).
4. A warning appears when price fallback was just switched on while automatic price insertion is also on ([E-SELL-REST-072](/kb/rules/e-sell-rest-1/#e-sell-rest-072)).
5. After the save, the tax ID, packed item rate and discount account field properties are rewritten every time ([E-SELL-REST-073](/kb/rules/e-sell-rest-1/#e-sell-rest-073) to [E-SELL-REST-076](/kb/rules/e-sell-rest-1/#e-sell-rest-076)).

In the browser, the form reveals the Customer naming series controls, lists the naming series of the selling documents and refreshes the session default for editable price list rate ([E-SELL-REST-031](/kb/rules/e-sell-rest-1/#e-sell-rest-031), [E-SELL-REST-032](/kb/rules/e-sell-rest-1/#e-sell-rest-032)).

### Restricting items for a party

1. A restriction is saved; an exact duplicate is refused ([E-SELL-REST-055](/kb/rules/e-sell-rest-1/#e-sell-rest-055)).
2. A transaction or item search asks for the allowed-items condition. With no applicable rule every item is allowed; otherwise at least one rule must cover the item ([E-SELL-REST-056](/kb/rules/e-sell-rest-1/#e-sell-rest-056)).
3. The applicable rules are the party's own plus those of its group and every ancestor group ([E-SELL-REST-057](/kb/rules/e-sell-rest-1/#e-sell-rest-057), [E-SELL-REST-058](/kb/rules/e-sell-rest-1/#e-sell-rest-058)).
4. An item rule covers the item and its variants; an item group rule covers the group and its sub-groups; a brand rule covers the brand's items. All rules combine with OR ([E-SELL-REST-059](/kb/rules/e-sell-rest-1/#e-sell-rest-059), [E-SELL-REST-060](/kb/rules/e-sell-rest-1/#e-sell-rest-060)).

The restriction is applied by callers outside this package.

Restrictions are maintained from the Items tab of the Customer and Supplier forms, which shows the frequently bought items and the restriction rules according to the user's rights and lets a permitted user add or remove the party's own rules ([E-SELL-REST-245](/kb/rules/e-sell-rest-3/#e-sell-rest-245)).

### Party item search and party panel

1. Each request checks that the party type is Customer or Supplier and that the user may read that party ([E-SELL-REST-061](/kb/rules/e-sell-rest-1/#e-sell-rest-061)).
2. The frequently ordered list returns up to 5 items ([E-SELL-REST-062](/kb/rules/e-sell-rest-1/#e-sell-rest-062)), from the order history ([E-SELL-REST-065](/kb/rules/e-sell-rest-1/#e-sell-rest-065)).
3. The search lists ordered items first, then the rest by name, with paging across both parts ([E-SELL-REST-063](/kb/rules/e-sell-rest-1/#e-sell-rest-063), [E-SELL-REST-064](/kb/rules/e-sell-rest-1/#e-sell-rest-064)) and a hint sentence about past orders ([E-SELL-REST-066](/kb/rules/e-sell-rest-1/#e-sell-rest-066)).
4. The restriction rules shown on a party are listed with item names and item counts ([E-SELL-REST-067](/kb/rules/e-sell-rest-1/#e-sell-rest-067), [E-SELL-REST-068](/kb/rules/e-sell-rest-1/#e-sell-rest-068)).

The search does not itself apply the party's restriction rules ([E-SELL-REST-063](/kb/rules/e-sell-rest-1/#e-sell-rest-063)).

### Sending bulk SMS

1. Choose an audience and optional narrowing filter; with a blank audience the build button does nothing. The list only fills the form and is not saved; lines keep database order and repeated numbers are not removed ([E-SELL-REST-079](/kb/rules/e-sell-rest-1/#e-sell-rest-079)).
2. The receiver list is built: contacts ([E-SELL-REST-080](/kb/rules/e-sell-rest-1/#e-sell-rest-080)), open leads ([E-SELL-REST-081](/kb/rules/e-sell-rest-1/#e-sell-rest-081)), active employees ([E-SELL-REST-082](/kb/rules/e-sell-rest-1/#e-sell-rest-082)) or sales persons through their employee record ([E-SELL-REST-083](/kb/rules/e-sell-rest-1/#e-sell-rest-083)). Each line is a name, a spaced hyphen and a number.
3. The user may edit the list. On sending, a message is required; numbers are taken after the last spaced hyphen of each line ([E-SELL-REST-084](/kb/rules/e-sell-rest-1/#e-sell-rest-084)) and passed to the framework SMS gateway using the list and message as they are on the form ([E-SELL-REST-085](/kb/rules/e-sell-rest-1/#e-sell-rest-085)). The framework then checks the sender role, lets an installed `send_sms` hook take over, or cleans the numbers and sends through the configured gateway ([E-SELL-REST-244](/kb/rules/e-sell-rest-3/#e-sell-rest-244)).

The form shows the character and part counts ([E-SELL-REST-033](/kb/rules/e-sell-rest-1/#e-sell-rest-033)). Changing the party type on Party Specific Item only resets the party lookup filter ([E-SELL-REST-034](/kb/rules/e-sell-rest-1/#e-sell-rest-034)).

### Sales funnel page

1. The page applies a company and date filter and a chart choice ([E-SELL-REST-035](/kb/rules/e-sell-rest-1/#e-sell-rest-035)); loading needs a company ([E-SELL-REST-036](/kb/rules/e-sell-rest-1/#e-sell-rest-036)).
2. The server refuses a from date after the to date and a missing company ([E-SELL-REST-086](/kb/rules/e-sell-rest-1/#e-sell-rest-086)).
3. The chosen chart is computed (funnel, pipeline, or opportunities by UTM dimension) ([E-SELL-REST-087](/kb/rules/e-sell-rest-1/#e-sell-rest-087) to [E-SELL-REST-093](/kb/rules/e-sell-rest-1/#e-sell-rest-093)).

## Calculations

### Sales funnel and pipeline

| Figure | How it is computed | Rules |
|---|---|---|
| Active Leads, Opportunities | Leads of the company created in the range (any status); opportunities created in the range that came from a lead | ([E-SELL-REST-087](/kb/rules/e-sell-rest-1/#e-sell-rest-087)) |
| Quotations | Submitted quotations addressed to a lead or linked to a lead opportunity | ([E-SELL-REST-088](/kb/rules/e-sell-rest-1/#e-sell-rest-088)) |
| Converted | Customers created in the range whose source lead belongs to the company; stages are independent of each other | ([E-SELL-REST-089](/kb/rules/e-sell-rest-1/#e-sell-rest-089)) |
| Opportunity value | Amount times conversion rate; the stored company-currency amount if that product is zero | ([E-SELL-REST-090](/kb/rules/e-sell-rest-1/#e-sell-rest-090)) |
| Weighted value | Value times probability divided by 100, over opportunities in status Open, Quotation or Replied; grouped by UTM source, campaign or medium and sales stage, or by stage alone | ([E-SELL-REST-091](/kb/rules/e-sell-rest-1/#e-sell-rest-091) to [E-SELL-REST-093](/kb/rules/e-sell-rest-1/#e-sell-rest-093)) |

### Reports with their own arithmetic

- SMS parts: 1 up to 160 characters, then one per started block of 160; 0 for an empty message ([E-SELL-REST-033](/kb/rules/e-sell-rest-1/#e-sell-rest-033)).
- Packable bundles: per warehouse the minimum over components of projected quantity divided by quantity per bundle, rounded to 9 decimals, floored, never below 0; component units are converted to stock units ([E-SELL-REST-101](/kb/rules/e-sell-rest-1/#e-sell-rest-101), [E-SELL-REST-102](/kb/rules/e-sell-rest-1/#e-sell-rest-102)).
- Credit: balance is limit minus outstanding ([E-SELL-REST-111](/kb/rules/e-sell-rest-1/#e-sell-rest-111)); limit comes from the customer, else the customer group, else the company ([E-SELL-REST-114](/kb/rules/e-sell-rest-1/#e-sell-rest-114)); outstanding is ledger balance plus unbilled orders plus unbilled delivery notes ([E-SELL-REST-115](/kb/rules/e-sell-rest-1/#e-sell-rest-115)).
- New or repeat customer: decided from the first non-return invoice ever, ordered by posting date ([E-SELL-REST-106](/kb/rules/e-sell-rest-1/#e-sell-rest-106)).
- Order analysis: pending quantity, billed quantity, delay, amounts, delivery time and grouping ([E-SELL-REST-198](/kb/rules/e-sell-rest-2/#e-sell-rest-198) to [E-SELL-REST-202](/kb/rules/e-sell-rest-2/#e-sell-rest-202)).
- Pending items for purchase: ordered minus requested minus delivered, after sharing out unlinked request quantity ([E-SELL-REST-158](/kb/rules/e-sell-rest-2/#e-sell-rest-158), [E-SELL-REST-162](/kb/rules/e-sell-rest-2/#e-sell-rest-162), [E-SELL-REST-163](/kb/rules/e-sell-rest-2/#e-sell-rest-163)).
- Payment terms: invoice amounts are applied to schedule terms first in, first out ([E-SELL-REST-152](/kb/rules/e-sell-rest-2/#e-sell-rest-152)).
- Lost quotations: each quotation's net total is split equally over its distinct reasons or competitors; percentages are rounded to 2 decimals ([E-SELL-REST-143](/kb/rules/e-sell-rest-2/#e-sell-rest-143), [E-SELL-REST-144](/kb/rules/e-sell-rest-2/#e-sell-rest-144)).
- Target variance: target per period is the target times the distribution percentage divided by 100; variance is achieved minus target ([E-SELL-REST-212](/kb/rules/e-sell-rest-2/#e-sell-rest-212), [E-SELL-REST-216](/kb/rules/e-sell-rest-2/#e-sell-rest-216) to [E-SELL-REST-220](/kb/rules/e-sell-rest-2/#e-sell-rest-220)).
- Commission: line commission is net amount times header commission rate divided by 100 when the line grants commission ([E-SELL-REST-223](/kb/rules/e-sell-rest-2/#e-sell-rest-223)); sales person contribution is amount times allocated percentage divided by 100 ([E-SELL-REST-229](/kb/rules/e-sell-rest-2/#e-sell-rest-229), [E-SELL-REST-232](/kb/rules/e-sell-rest-2/#e-sell-rest-232)).

## Ledger postings

| Trigger | Debit | Credit | Amount |
|---|---|---|---|
| None | none | none | The package posts nothing. It only reads general ledger entries for the credit balance ([E-SELL-REST-115](/kb/rules/e-sell-rest-1/#e-sell-rest-115)). The discount accounting switch affects field properties here ([E-SELL-REST-076](/kb/rules/e-sell-rest-1/#e-sell-rest-076)); its postings belong to other packages ([E-SELL-REST-020](/kb/rules/e-sell-rest-1/#e-sell-rest-020)). |

## Validations by document

| Document or report | Refusal or warning | Rules |
|---|---|---|
| Party Specific Item | Duplicate of party type, party, basis and value | ([E-SELL-REST-055](/kb/rules/e-sell-rest-1/#e-sell-rest-055)) |
| Selling Settings | Warning only, for price fallback with price auto-insert | ([E-SELL-REST-072](/kb/rules/e-sell-rest-1/#e-sell-rest-072)) |
| SMS Center | Nothing is sent without message text; an empty receiver list gives a message | ([E-SELL-REST-084](/kb/rules/e-sell-rest-1/#e-sell-rest-084), [E-SELL-REST-085](/kb/rules/e-sell-rest-1/#e-sell-rest-085)) |
| SMS sending (framework) | Sender has no permitted role; no usable number; notice only when no gateway address is set | ([E-SELL-REST-244](/kb/rules/e-sell-rest-3/#e-sell-rest-244)) |
| Payment terms lookup | A missing group value or an unknown group name makes the lookup fail | ([E-SELL-REST-146](/kb/rules/e-sell-rest-2/#e-sell-rest-146), [E-SELL-REST-248](/kb/rules/e-sell-rest-3/#e-sell-rest-248)) |
| Party item requests | Party type not Customer or Supplier, no party, or no read permission | ([E-SELL-REST-061](/kb/rules/e-sell-rest-1/#e-sell-rest-061), [E-SELL-REST-062](/kb/rules/e-sell-rest-1/#e-sell-rest-062)) |
| Sales funnel | From date after to date; no company; no company read permission | ([E-SELL-REST-086](/kb/rules/e-sell-rest-1/#e-sell-rest-086), [E-SELL-REST-087](/kb/rules/e-sell-rest-1/#e-sell-rest-087)) |
| Address And Contacts | Choosing a party before a party type (browser) | ([E-SELL-REST-037](/kb/rules/e-sell-rest-1/#e-sell-rest-037)) |
| Customer Acquisition and Loyalty | From date after to date; user restricted away from the chosen company | ([E-SELL-REST-105](/kb/rules/e-sell-rest-1/#e-sell-rest-105), [E-SELL-REST-107](/kb/rules/e-sell-rest-1/#e-sell-rest-107)) |
| Customer-wise Item Price | No customer | ([E-SELL-REST-116](/kb/rules/e-sell-rest-1/#e-sell-rest-116)) |
| Inactive Customers | Document type not Sales Order or Sales Invoice, no access to it, or days not above zero | ([E-SELL-REST-125](/kb/rules/e-sell-rest-2/#e-sell-rest-125), [E-SELL-REST-126](/kb/rules/e-sell-rest-2/#e-sell-rest-126)) |
| Item-wise Sales History | From date after to date | ([E-SELL-REST-134](/kb/rules/e-sell-rest-2/#e-sell-rest-134)) |
| Lost Quotations | Grouping other than lost reason or competitor | ([E-SELL-REST-143](/kb/rules/e-sell-rest-2/#e-sell-rest-143)) |
| Payment Terms Status | Period start after end, or from due date after to due date | ([E-SELL-REST-145](/kb/rules/e-sell-rest-2/#e-sell-rest-145)) |
| Pending SO Items For Purchase Request | From date after to date | ([E-SELL-REST-156](/kb/rules/e-sell-rest-2/#e-sell-rest-156)) |
| Quotation and Sales Order Trends | Missing fiscal year, basis, period or company; basis equal to group by | ([E-SELL-REST-164](/kb/rules/e-sell-rest-2/#e-sell-rest-164)) |
| Sales Analytics | From date after to date; quantity for Payment Entry; unknown tree type or source | ([E-SELL-REST-168](/kb/rules/e-sell-rest-2/#e-sell-rest-168), [E-SELL-REST-170](/kb/rules/e-sell-rest-2/#e-sell-rest-170), [E-SELL-REST-191](/kb/rules/e-sell-rest-2/#e-sell-rest-191), [E-SELL-REST-192](/kb/rules/e-sell-rest-2/#e-sell-rest-192)) |
| Sales Order Analysis | No company, inconsistent dates, or both groupings at once | ([E-SELL-REST-196](/kb/rules/e-sell-rest-2/#e-sell-rest-196)) |
| Sales partner reports | Missing or wrong document type, no company, from date after to date | ([E-SELL-REST-206](/kb/rules/e-sell-rest-2/#e-sell-rest-206)) |
| Sales Person Commission Summary | From date after to date; no document type | ([E-SELL-REST-225](/kb/rules/e-sell-rest-2/#e-sell-rest-225), [E-SELL-REST-226](/kb/rules/e-sell-rest-2/#e-sell-rest-226)) |
| Sales Person-wise Transaction Summary | From date after to date; document type missing or not allowed | ([E-SELL-REST-229](/kb/rules/e-sell-rest-2/#e-sell-rest-229), [E-SELL-REST-230](/kb/rules/e-sell-rest-2/#e-sell-rest-230)) |

## Configuration switches

| Setting (Selling Settings unless said) | Effect | Rules |
|---|---|---|
| `cust_master_name` | Customer naming: Customer Name (default), Naming Series or Auto Name; drives the series field and name columns | ([E-SELL-REST-015](/kb/rules/e-sell-rest-1/#e-sell-rest-015), [E-SELL-REST-016](/kb/rules/e-sell-rest-1/#e-sell-rest-016), [E-SELL-REST-070](/kb/rules/e-sell-rest-1/#e-sell-rest-070), [E-SELL-REST-095](/kb/rules/e-sell-rest-1/#e-sell-rest-095), [E-SELL-REST-112](/kb/rules/e-sell-rest-1/#e-sell-rest-112)) |
| `customer_group`, `territory` | Customer defaults | ([E-SELL-REST-015](/kb/rules/e-sell-rest-1/#e-sell-rest-015), [E-SELL-REST-069](/kb/rules/e-sell-rest-1/#e-sell-rest-069)) |
| `selling_price_list` | Default price list; also the fallback list in the item price report | ([E-SELL-REST-015](/kb/rules/e-sell-rest-1/#e-sell-rest-015), [E-SELL-REST-069](/kb/rules/e-sell-rest-1/#e-sell-rest-069), [E-SELL-REST-117](/kb/rules/e-sell-rest-1/#e-sell-rest-117)) |
| `so_required`, `dn_required` | Whether an order or delivery note is required before later documents | ([E-SELL-REST-017](/kb/rules/e-sell-rest-1/#e-sell-rest-017)) |
| `sales_update_frequency` | Monthly, Each Transaction or Daily (default) refresh of project and company sales figures | ([E-SELL-REST-017](/kb/rules/e-sell-rest-1/#e-sell-rest-017)) |
| `maintain_same_sales_rate`, `maintain_same_rate_action`, `role_to_override_stop_action` | Stop or warn on a changed rate (enforced outside this package) | ([E-SELL-REST-018](/kb/rules/e-sell-rest-1/#e-sell-rest-018), [E-SELL-REST-069](/kb/rules/e-sell-rest-1/#e-sell-rest-069)) |
| `editable_price_list_rate` | Price list rate editable | ([E-SELL-REST-019](/kb/rules/e-sell-rest-1/#e-sell-rest-019), [E-SELL-REST-032](/kb/rules/e-sell-rest-1/#e-sell-rest-032), [E-SELL-REST-069](/kb/rules/e-sell-rest-1/#e-sell-rest-069)) |
| `allow_multiple_items`, `allow_against_multiple_purchase_orders`, `validate_selling_price` | Line and price entry controls | ([E-SELL-REST-019](/kb/rules/e-sell-rest-1/#e-sell-rest-019)) |
| `hide_tax_id` | Hides the customer tax ID on four selling documents | ([E-SELL-REST-019](/kb/rules/e-sell-rest-1/#e-sell-rest-019), [E-SELL-REST-074](/kb/rules/e-sell-rest-1/#e-sell-rest-074)) |
| `editable_bundle_item_rates` | Bundle price from packed items; packed rate editable | ([E-SELL-REST-020](/kb/rules/e-sell-rest-1/#e-sell-rest-020), [E-SELL-REST-075](/kb/rules/e-sell-rest-1/#e-sell-rest-075)) |
| `enable_discount_accounting` | Discount account fields shown and mandatory when a discount exists | ([E-SELL-REST-020](/kb/rules/e-sell-rest-1/#e-sell-rest-020), [E-SELL-REST-076](/kb/rules/e-sell-rest-1/#e-sell-rest-076)) |
| `allow_negative_rates_for_items` | Negative rates permitted | ([E-SELL-REST-020](/kb/rules/e-sell-rest-1/#e-sell-rest-020)) |
| Quotation, return, bulk delivery, expired batch and price fallback checks | See the rule | ([E-SELL-REST-021](/kb/rules/e-sell-rest-1/#e-sell-rest-021)) |
| `fallback_to_default_price_list` | Use the default list when the transaction list has no price | ([E-SELL-REST-021](/kb/rules/e-sell-rest-1/#e-sell-rest-021), [E-SELL-REST-072](/kb/rules/e-sell-rest-1/#e-sell-rest-072), [E-SELL-REST-117](/kb/rules/e-sell-rest-1/#e-sell-rest-117)) |
| `blanket_order_allowance`, zero quantity checks, overproduced and secondary item checks | Blanket order, zero quantity and subcontracting inward behaviour | ([E-SELL-REST-022](/kb/rules/e-sell-rest-1/#e-sell-rest-022)) |
| `use_legacy_js_reactivity` | Legacy client calculation | ([E-SELL-REST-023](/kb/rules/e-sell-rest-1/#e-sell-rest-023)) |
| `enable_tracking_sales_commissions` | Shows the commission and sales team sections | ([E-SELL-REST-023](/kb/rules/e-sell-rest-1/#e-sell-rest-023), [E-SELL-REST-026](/kb/rules/e-sell-rest-1/#e-sell-rest-026), [E-SELL-REST-071](/kb/rules/e-sell-rest-1/#e-sell-rest-071), [E-SELL-REST-077](/kb/rules/e-sell-rest-1/#e-sell-rest-077)) |
| `enable_utm` | Shows campaign tracking sections | ([E-SELL-REST-023](/kb/rules/e-sell-rest-1/#e-sell-rest-023), [E-SELL-REST-026](/kb/rules/e-sell-rest-1/#e-sell-rest-026), [E-SELL-REST-071](/kb/rules/e-sell-rest-1/#e-sell-rest-071), [E-SELL-REST-078](/kb/rules/e-sell-rest-1/#e-sell-rest-078)) |
| `enable_proforma_invoice` and its print format and email template | Proforma invoices against Sales Orders | ([E-SELL-REST-023](/kb/rules/e-sell-rest-1/#e-sell-rest-023)) |
| Buying Settings `supp_master_name` | Supplier name column in the address report | ([E-SELL-REST-095](/kb/rules/e-sell-rest-1/#e-sell-rest-095)) |
| Stock Settings `auto_insert_price_list_rate_if_missing` | Triggers the fallback warning | ([E-SELL-REST-072](/kb/rules/e-sell-rest-1/#e-sell-rest-072)) |

## Scheduled and background work

The package itself schedules and queues nothing. `sales_update_frequency` describes a nightly or monthly refresh that is carried out by code elsewhere ([E-SELL-REST-017](/kb/rules/e-sell-rest-1/#e-sell-rest-017)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_frequently_ordered_items` | Top ordered items of a party | ([E-SELL-REST-062](/kb/rules/e-sell-rest-1/#e-sell-rest-062), [E-SELL-REST-065](/kb/rules/e-sell-rest-1/#e-sell-rest-065)) |
| `party_item_query` | Item search ranked by order history | ([E-SELL-REST-063](/kb/rules/e-sell-rest-1/#e-sell-rest-063) to [E-SELL-REST-066](/kb/rules/e-sell-rest-1/#e-sell-rest-066)) |
| `get_party_specific_items` | Restriction rules of a party | ([E-SELL-REST-067](/kb/rules/e-sell-rest-1/#e-sell-rest-067), [E-SELL-REST-068](/kb/rules/e-sell-rest-1/#e-sell-rest-068)) |
| `SMSCenter.create_receiver_list` | Build the receiver list | ([E-SELL-REST-079](/kb/rules/e-sell-rest-1/#e-sell-rest-079) to [E-SELL-REST-083](/kb/rules/e-sell-rest-1/#e-sell-rest-083)) |
| `SMSCenter.send_sms` | Send the message | ([E-SELL-REST-084](/kb/rules/e-sell-rest-1/#e-sell-rest-084), [E-SELL-REST-085](/kb/rules/e-sell-rest-1/#e-sell-rest-085)) |
| `get_funnel_data` | Funnel counts | ([E-SELL-REST-087](/kb/rules/e-sell-rest-1/#e-sell-rest-087) to [E-SELL-REST-089](/kb/rules/e-sell-rest-1/#e-sell-rest-089)) |
| `get_opp_by_utm_source`, `get_opp_by_utm_campaign`, `get_opp_by_utm_medium` | Weighted opportunities by dimension | ([E-SELL-REST-091](/kb/rules/e-sell-rest-1/#e-sell-rest-091), [E-SELL-REST-092](/kb/rules/e-sell-rest-1/#e-sell-rest-092)) |
| `get_pipeline_data` | Pipeline by stage | ([E-SELL-REST-093](/kb/rules/e-sell-rest-1/#e-sell-rest-093)) |
| `get_customers_or_items` | Lookup for payment terms filters | ([E-SELL-REST-147](/kb/rules/e-sell-rest-2/#e-sell-rest-147), [E-SELL-REST-248](/kb/rules/e-sell-rest-3/#e-sell-rest-248)) |

## India-specific behaviour

None found.

## Reports

Company restrictions on items, customers and suppliers, where a report applies them, follow ([E-SELL-REST-103](/kb/rules/e-sell-rest-1/#e-sell-rest-103)). Permission handling differs from report to report and is stated below.

### Address And Contacts

- Answers: which addresses and contacts each party has.
- Filters: party type (required; Customer, Supplier, Sales Partner or Lead) and optional party ([E-SELL-REST-037](/kb/rules/e-sell-rest-1/#e-sell-rest-037), [E-SELL-REST-096](/kb/rules/e-sell-rest-1/#e-sell-rest-096)).
- Columns: party, grouping value, optional party name, address fields, contact fields ([E-SELL-REST-027](/kb/rules/e-sell-rest-1/#e-sell-rest-027), [E-SELL-REST-094](/kb/rules/e-sell-rest-1/#e-sell-rest-094), [E-SELL-REST-095](/kb/rules/e-sell-rest-1/#e-sell-rest-095)).
- Figures: one row per position; addresses and contacts are paired only by position, padded with blanks ([E-SELL-REST-097](/kb/rules/e-sell-rest-1/#e-sell-rest-097), [E-SELL-REST-098](/kb/rules/e-sell-rest-1/#e-sell-rest-098)).

### Available Stock for Packing Items

- Answers: how many product bundles can be assembled per warehouse. No filters ([E-SELL-REST-038](/kb/rules/e-sell-rest-1/#e-sell-rest-038)).
- Rows: bundle, warehouse and count, with a total row per bundle ([E-SELL-REST-099](/kb/rules/e-sell-rest-1/#e-sell-rest-099), [E-SELL-REST-100](/kb/rules/e-sell-rest-1/#e-sell-rest-100)).
- Count: see ([E-SELL-REST-101](/kb/rules/e-sell-rest-1/#e-sell-rest-101), [E-SELL-REST-102](/kb/rules/e-sell-rest-1/#e-sell-rest-102)); bins are limited by warehouse user permissions ([E-SELL-REST-104](/kb/rules/e-sell-rest-1/#e-sell-rest-104)).

### Customer Acquisition and Loyalty

- Answers: new against repeat customers and their revenue.
- Filters: view (Monthly or Territory Wise), company, from and to date; bold rows highlighted ([E-SELL-REST-039](/kb/rules/e-sell-rest-1/#e-sell-rest-039)).
- Columns: new, repeat and total customers, and the three revenue figures ([E-SELL-REST-105](/kb/rules/e-sell-rest-1/#e-sell-rest-105)).
- Classification and revenue ([E-SELL-REST-106](/kb/rules/e-sell-rest-1/#e-sell-rest-106)); scope through user permissions ([E-SELL-REST-107](/kb/rules/e-sell-rest-1/#e-sell-rest-107), [E-SELL-REST-108](/kb/rules/e-sell-rest-1/#e-sell-rest-108)); every month is listed ([E-SELL-REST-109](/kb/rules/e-sell-rest-1/#e-sell-rest-109)); territory figures roll up to parents ([E-SELL-REST-110](/kb/rules/e-sell-rest-1/#e-sell-rest-110)).

### Customer Credit Balance

- Answers: credit limit, use and remaining credit per customer.
- Filters: company (required) and optional customer ([E-SELL-REST-038](/kb/rules/e-sell-rest-1/#e-sell-rest-038)).
- Columns: customer (and name), limit, outstanding, balance, bypass, frozen, disabled ([E-SELL-REST-111](/kb/rules/e-sell-rest-1/#e-sell-rest-111), [E-SELL-REST-112](/kb/rules/e-sell-rest-1/#e-sell-rest-112)).
- Which customers appear ([E-SELL-REST-113](/kb/rules/e-sell-rest-1/#e-sell-rest-113)); zero limits are hidden ([E-SELL-REST-111](/kb/rules/e-sell-rest-1/#e-sell-rest-111)); limit and outstanding ([E-SELL-REST-114](/kb/rules/e-sell-rest-1/#e-sell-rest-114), [E-SELL-REST-115](/kb/rules/e-sell-rest-1/#e-sell-rest-115)).

### Customer-wise Item Price

- Answers: the price a customer would get for each sales item, with stock.
- Filters: customer (required) and item ([E-SELL-REST-040](/kb/rules/e-sell-rest-1/#e-sell-rest-040), [E-SELL-REST-116](/kb/rules/e-sell-rest-1/#e-sell-rest-116)).
- Columns: item, name, rate, available stock, price list ([E-SELL-REST-116](/kb/rules/e-sell-rest-1/#e-sell-rest-116), [E-SELL-REST-117](/kb/rules/e-sell-rest-1/#e-sell-rest-117), [E-SELL-REST-122](/kb/rules/e-sell-rest-2/#e-sell-rest-122)).
- Rate: first candidate list with a non-zero price ([E-SELL-REST-117](/kb/rules/e-sell-rest-1/#e-sell-rest-117) to [E-SELL-REST-119](/kb/rules/e-sell-rest-1/#e-sell-rest-119)); the customer's price list comes from transaction party details ([E-SELL-REST-121](/kb/rules/e-sell-rest-2/#e-sell-rest-121)); stock is summed over all companies and warehouses ([E-SELL-REST-120](/kb/rules/e-sell-rest-1/#e-sell-rest-120)).

### Customers Without Any Sales Transactions

- Answers: customers with no submitted invoice, order, delivery note or POS invoice.
- Filter: optional company ([E-SELL-REST-038](/kb/rules/e-sell-rest-1/#e-sell-rest-038), [E-SELL-REST-123](/kb/rules/e-sell-rest-2/#e-sell-rest-123), [E-SELL-REST-124](/kb/rules/e-sell-rest-2/#e-sell-rest-124)).
- Columns: customer, name, territory, group ([E-SELL-REST-123](/kb/rules/e-sell-rest-2/#e-sell-rest-123)).

### Inactive Customers

- Answers: customers whose last order or invoice is at least a given number of days old.
- Filters: days (default 60) and document type ([E-SELL-REST-040](/kb/rules/e-sell-rest-1/#e-sell-rest-040), [E-SELL-REST-125](/kb/rules/e-sell-rest-2/#e-sell-rest-125)).
- Columns: customer details, count, total and considered value, last amount, last date, days since ([E-SELL-REST-133](/kb/rules/e-sell-rest-2/#e-sell-rest-133)).
- Figures ([E-SELL-REST-127](/kb/rules/e-sell-rest-2/#e-sell-rest-127), [E-SELL-REST-128](/kb/rules/e-sell-rest-2/#e-sell-rest-128), [E-SELL-REST-132](/kb/rules/e-sell-rest-2/#e-sell-rest-132)); permissions ([E-SELL-REST-126](/kb/rules/e-sell-rest-2/#e-sell-rest-126), [E-SELL-REST-129](/kb/rules/e-sell-rest-2/#e-sell-rest-129) to [E-SELL-REST-131](/kb/rules/e-sell-rest-2/#e-sell-rest-131)).

### Item-wise Sales History

- Answers: what was ordered, by whom, and how much is delivered and billed.
- Filters: company, dates, item group, item, customer ([E-SELL-REST-041](/kb/rules/e-sell-rest-1/#e-sell-rest-041), [E-SELL-REST-139](/kb/rules/e-sell-rest-2/#e-sell-rest-139)).
- Columns: see ([E-SELL-REST-134](/kb/rules/e-sell-rest-2/#e-sell-rest-134)); one row per order line, company and its descendants ([E-SELL-REST-135](/kb/rules/e-sell-rest-2/#e-sell-rest-135)); names from masters ([E-SELL-REST-136](/kb/rules/e-sell-rest-2/#e-sell-rest-136), [E-SELL-REST-137](/kb/rules/e-sell-rest-2/#e-sell-rest-137)); billed amount converted without rounding ([E-SELL-REST-138](/kb/rules/e-sell-rest-2/#e-sell-rest-138)).
- Chart: 30 items with the largest amount ([E-SELL-REST-140](/kb/rules/e-sell-rest-2/#e-sell-rest-140)).

### Lost Quotations

- Answers: why quotations were lost or to whom.
- Filters: company, time span, grouping ([E-SELL-REST-042](/kb/rules/e-sell-rest-1/#e-sell-rest-042), [E-SELL-REST-141](/kb/rules/e-sell-rest-2/#e-sell-rest-141)).
- Columns: reason or competitor, count, count percent, lost value, value percent ([E-SELL-REST-141](/kb/rules/e-sell-rest-2/#e-sell-rest-141), [E-SELL-REST-143](/kb/rules/e-sell-rest-2/#e-sell-rest-143)).
- Population ([E-SELL-REST-142](/kb/rules/e-sell-rest-2/#e-sell-rest-142)); summary cards ([E-SELL-REST-144](/kb/rules/e-sell-rest-2/#e-sell-rest-144)).
- The time span is calendar based, not fiscal, and Last 6 months excludes the current quarter ([E-SELL-REST-249](/kb/rules/e-sell-rest-3/#e-sell-rest-249)).

### Payment Terms Status for Sales Order

- Answers: which order payment terms are paid, partly paid, unpaid or overdue.
- Filters: company, period, customer group, customer, item group, item, due dates, status, upcoming term only ([E-SELL-REST-043](/kb/rules/e-sell-rest-1/#e-sell-rest-043), [E-SELL-REST-148](/kb/rules/e-sell-rest-2/#e-sell-rest-148), [E-SELL-REST-149](/kb/rules/e-sell-rest-2/#e-sell-rest-149)).
- Columns: order, customer, term, due date, portion, amount, paid, invoices, status ([E-SELL-REST-044](/kb/rules/e-sell-rest-1/#e-sell-rest-044), [E-SELL-REST-145](/kb/rules/e-sell-rest-2/#e-sell-rest-145)).
- Selection and initial status ([E-SELL-REST-146](/kb/rules/e-sell-rest-2/#e-sell-rest-146), [E-SELL-REST-150](/kb/rules/e-sell-rest-2/#e-sell-rest-150)); invoice matching ([E-SELL-REST-151](/kb/rules/e-sell-rest-2/#e-sell-rest-151), [E-SELL-REST-152](/kb/rules/e-sell-rest-2/#e-sell-rest-152)); chart for a single order ([E-SELL-REST-153](/kb/rules/e-sell-rest-2/#e-sell-rest-153)); status filter, then upcoming term ([E-SELL-REST-154](/kb/rules/e-sell-rest-2/#e-sell-rest-154), [E-SELL-REST-155](/kb/rules/e-sell-rest-2/#e-sell-rest-155)).

### Pending SO Items For Purchase Request

- Answers: what still has to be requested from purchasing for open orders.
- Filters: company, customer, order, dates, all optional ([E-SELL-REST-045](/kb/rules/e-sell-rest-1/#e-sell-rest-045)).
- Columns: item, order, date, material request, customer, territory, ordered, requested, delivered, pending, company ([E-SELL-REST-156](/kb/rules/e-sell-rest-2/#e-sell-rest-156)).
- Orders considered ([E-SELL-REST-157](/kb/rules/e-sell-rest-2/#e-sell-rest-157)); bundle lines replaced by components ([E-SELL-REST-158](/kb/rules/e-sell-rest-2/#e-sell-rest-158), [E-SELL-REST-161](/kb/rules/e-sell-rest-2/#e-sell-rest-161)); requests counted and allocated ([E-SELL-REST-159](/kb/rules/e-sell-rest-2/#e-sell-rest-159), [E-SELL-REST-160](/kb/rules/e-sell-rest-2/#e-sell-rest-160), [E-SELL-REST-162](/kb/rules/e-sell-rest-2/#e-sell-rest-162)); pending rows ([E-SELL-REST-163](/kb/rules/e-sell-rest-2/#e-sell-rest-163)).

### Quotation Trends and Sales Order Trends

- Answer: amounts per period by the chosen basis.
- Filters: the framework's shared trend set; orders may include closed ones ([E-SELL-REST-046](/kb/rules/e-sell-rest-1/#e-sell-rest-046)).
- Data from the shared trend engine ([E-SELL-REST-164](/kb/rules/e-sell-rest-2/#e-sell-rest-164), [E-SELL-REST-165](/kb/rules/e-sell-rest-2/#e-sell-rest-165)); line charts skip total and subtotal rows ([E-SELL-REST-166](/kb/rules/e-sell-rest-2/#e-sell-rest-166), [E-SELL-REST-167](/kb/rules/e-sell-rest-2/#e-sell-rest-167)).

### Sales Analytics

- Answers: value or quantity per period by customer, item, group, territory, order type or project.
- Filters: tree type, source, measure, dates, company, range, curves, subsidiaries ([E-SELL-REST-047](/kb/rules/e-sell-rest-1/#e-sell-rest-047), [E-SELL-REST-048](/kb/rules/e-sell-rest-1/#e-sell-rest-048), [E-SELL-REST-171](/kb/rules/e-sell-rest-2/#e-sell-rest-171)).
- Columns: entity, names, one column per period, total ([E-SELL-REST-173](/kb/rules/e-sell-rest-2/#e-sell-rest-173)).
- All mode runs six sources and appends them ([E-SELL-REST-168](/kb/rules/e-sell-rest-2/#e-sell-rest-168), [E-SELL-REST-169](/kb/rules/e-sell-rest-2/#e-sell-rest-169)); run order and total row ([E-SELL-REST-172](/kb/rules/e-sell-rest-2/#e-sell-rest-172)).
- Availability per tree and source ([E-SELL-REST-174](/kb/rules/e-sell-rest-2/#e-sell-rest-174)); documents and dates ([E-SELL-REST-170](/kb/rules/e-sell-rest-2/#e-sell-rest-170), [E-SELL-REST-175](/kb/rules/e-sell-rest-2/#e-sell-rest-175)); measure, where header analyses switch between the header net total and item stock quantities ([E-SELL-REST-176](/kb/rules/e-sell-rest-2/#e-sell-rest-176), [E-SELL-REST-250](/kb/rules/e-sell-rest-3/#e-sell-rest-250)); permissions ([E-SELL-REST-177](/kb/rules/e-sell-rest-2/#e-sell-rest-177)).
- Readers per tree type ([E-SELL-REST-178](/kb/rules/e-sell-rest-2/#e-sell-rest-178) to [E-SELL-REST-184](/kb/rules/e-sell-rest-2/#e-sell-rest-184), [E-SELL-REST-193](/kb/rules/e-sell-rest-2/#e-sell-rest-193)); restriction to selected entities ([E-SELL-REST-185](/kb/rules/e-sell-rest-2/#e-sell-rest-185)); flat and tree roll-up ([E-SELL-REST-186](/kb/rules/e-sell-rest-2/#e-sell-rest-186), [E-SELL-REST-187](/kb/rules/e-sell-rest-2/#e-sell-rest-187)); period assignment, labels and boundaries (at most 52) ([E-SELL-REST-188](/kb/rules/e-sell-rest-2/#e-sell-rest-188) to [E-SELL-REST-190](/kb/rules/e-sell-rest-2/#e-sell-rest-190)); trees ([E-SELL-REST-191](/kb/rules/e-sell-rest-2/#e-sell-rest-191), [E-SELL-REST-192](/kb/rules/e-sell-rest-2/#e-sell-rest-192)).
- Chart ([E-SELL-REST-049](/kb/rules/e-sell-rest-1/#e-sell-rest-049), [E-SELL-REST-194](/kb/rules/e-sell-rest-2/#e-sell-rest-194)).

### Sales Order Analysis

- Answers: delivery and billing progress of submitted orders.
- Filters: company, dates, orders, warehouse, status, group by order or item ([E-SELL-REST-050](/kb/rules/e-sell-rest-1/#e-sell-rest-050), [E-SELL-REST-196](/kb/rules/e-sell-rest-2/#e-sell-rest-196)).
- Columns depend on grouping ([E-SELL-REST-204](/kb/rules/e-sell-rest-2/#e-sell-rest-204)).
- Flow ([E-SELL-REST-195](/kb/rules/e-sell-rest-2/#e-sell-rest-195)); order selection ([E-SELL-REST-197](/kb/rules/e-sell-rest-2/#e-sell-rest-197)); line figures ([E-SELL-REST-198](/kb/rules/e-sell-rest-2/#e-sell-rest-198), [E-SELL-REST-199](/kb/rules/e-sell-rest-2/#e-sell-rest-199)); totals and completion ([E-SELL-REST-200](/kb/rules/e-sell-rest-2/#e-sell-rest-200)); grouping ([E-SELL-REST-201](/kb/rules/e-sell-rest-2/#e-sell-rest-201), [E-SELL-REST-202](/kb/rules/e-sell-rest-2/#e-sell-rest-202)); chart ([E-SELL-REST-203](/kb/rules/e-sell-rest-2/#e-sell-rest-203)).

### Sales partner commission and transaction summaries

- Answer: what each sales partner sold and earned.
- Filters ([E-SELL-REST-051](/kb/rules/e-sell-rest-1/#e-sell-rest-051)); common flow, validation, base rows and permissions ([E-SELL-REST-205](/kb/rules/e-sell-rest-2/#e-sell-rest-205) to [E-SELL-REST-209](/kb/rules/e-sell-rest-2/#e-sell-rest-209)).
- Commission summary columns ([E-SELL-REST-210](/kb/rules/e-sell-rest-2/#e-sell-rest-210)); transaction summary columns, line commission and return, brand and item group filters ([E-SELL-REST-222](/kb/rules/e-sell-rest-2/#e-sell-rest-222) to [E-SELL-REST-224](/kb/rules/e-sell-rest-2/#e-sell-rest-224)).

### Sales Person Commission Summary

- Answers: each sales person's share per document ([E-SELL-REST-225](/kb/rules/e-sell-rest-2/#e-sell-rest-225)).
- Filters ([E-SELL-REST-052](/kb/rules/e-sell-rest-1/#e-sell-rest-052), [E-SELL-REST-228](/kb/rules/e-sell-rest-2/#e-sell-rest-228)); columns ([E-SELL-REST-226](/kb/rules/e-sell-rest-2/#e-sell-rest-226)); query without user permissions ([E-SELL-REST-227](/kb/rules/e-sell-rest-2/#e-sell-rest-227)).

### Sales Person-wise Transaction Summary

- Answers: each sales person's quantity and amount per item line.
- Filters ([E-SELL-REST-052](/kb/rules/e-sell-rest-1/#e-sell-rest-052), [E-SELL-REST-230](/kb/rules/e-sell-rest-2/#e-sell-rest-230), [E-SELL-REST-233](/kb/rules/e-sell-rest-2/#e-sell-rest-233), [E-SELL-REST-234](/kb/rules/e-sell-rest-2/#e-sell-rest-234), [E-SELL-REST-235](/kb/rules/e-sell-rest-2/#e-sell-rest-235)).
- Columns ([E-SELL-REST-231](/kb/rules/e-sell-rest-2/#e-sell-rest-231)); rows ([E-SELL-REST-229](/kb/rules/e-sell-rest-2/#e-sell-rest-229)); closed documents count only the fulfilled part ([E-SELL-REST-232](/kb/rules/e-sell-rest-2/#e-sell-rest-232)).

### Target variance by sales partner, sales person and territory

- Answer: target against achieved per item group and period.
- Filters and variance colouring ([E-SELL-REST-053](/kb/rules/e-sell-rest-1/#e-sell-rest-053)).
- Columns ([E-SELL-REST-215](/kb/rules/e-sell-rest-2/#e-sell-rest-215)); entry points and periods ([E-SELL-REST-211](/kb/rules/e-sell-rest-2/#e-sell-rest-211), [E-SELL-REST-212](/kb/rules/e-sell-rest-2/#e-sell-rest-212)); assembly ([E-SELL-REST-213](/kb/rules/e-sell-rest-2/#e-sell-rest-213)); which masters count ([E-SELL-REST-214](/kb/rules/e-sell-rest-2/#e-sell-rest-214)); targets ([E-SELL-REST-216](/kb/rules/e-sell-rest-2/#e-sell-rest-216), [E-SELL-REST-217](/kb/rules/e-sell-rest-2/#e-sell-rest-217), [E-SELL-REST-221](/kb/rules/e-sell-rest-2/#e-sell-rest-221)); actuals and variance ([E-SELL-REST-218](/kb/rules/e-sell-rest-2/#e-sell-rest-218) to [E-SELL-REST-220](/kb/rules/e-sell-rest-2/#e-sell-rest-220)).

### Territory-wise Sales

- Answers: opportunity, quotation, order and billing amounts per territory.
- Filters: transaction date range and company ([E-SELL-REST-054](/kb/rules/e-sell-rest-1/#e-sell-rest-054)).
- Columns ([E-SELL-REST-236](/kb/rules/e-sell-rest-2/#e-sell-rest-236)); chain from opportunity to invoice, each stage limiting the next ([E-SELL-REST-237](/kb/rules/e-sell-rest-2/#e-sell-rest-237), [E-SELL-REST-239](/kb/rules/e-sell-rest-2/#e-sell-rest-239) to [E-SELL-REST-242](/kb/rules/e-sell-rest-3/#e-sell-rest-242)); permissions applied by hand ([E-SELL-REST-238](/kb/rules/e-sell-rest-2/#e-sell-rest-238)); each document counted once per total ([E-SELL-REST-243](/kb/rules/e-sell-rest-3/#e-sell-rest-243)).

## Porting notes

### Framework assumptions

- Group hierarchies (customer group, supplier group, item group, territory, sales person, company) rely on maintained nested set bounds ([E-SELL-REST-058](/kb/rules/e-sell-rest-1/#e-sell-rest-058), [E-SELL-REST-060](/kb/rules/e-sell-rest-1/#e-sell-rest-060), [E-SELL-REST-146](/kb/rules/e-sell-rest-2/#e-sell-rest-146), [E-SELL-REST-214](/kb/rules/e-sell-rest-2/#e-sell-rest-214)).
- Field visibility and mandatory changes are stored as override records on the field definitions ([E-SELL-REST-074](/kb/rules/e-sell-rest-1/#e-sell-rest-074) to [E-SELL-REST-078](/kb/rules/e-sell-rest-1/#e-sell-rest-078)).
- SMS delivery, gateway settings and logging belong to the framework, and the call is synchronous ([E-SELL-REST-085](/kb/rules/e-sell-rest-1/#e-sell-rest-085)).
- Delivery Schedule Item values are expected to be written by server code only ([E-SELL-REST-001](/kb/rules/e-sell-rest-1/#e-sell-rest-001)).

### Concurrency and data hazards

- The duplicate restriction check has no database uniqueness constraint, so two saves can both pass ([E-SELL-REST-055](/kb/rules/e-sell-rest-1/#e-sell-rest-055)).
- The commission rate on Sales Team is stored as text; use a numeric column ([E-SELL-REST-012](/kb/rules/e-sell-rest-1/#e-sell-rest-012)).

### Date, time and database differences

- Inactive Customers takes today from the database server ([E-SELL-REST-128](/kb/rules/e-sell-rest-2/#e-sell-rest-128)); Sales Order Analysis takes it from the application ([E-SELL-REST-198](/kb/rules/e-sell-rest-2/#e-sell-rest-198)).
- The delivery time expression differs between database engines ([E-SELL-REST-199](/kb/rules/e-sell-rest-2/#e-sell-rest-199)); the payment terms status uses database functions ([E-SELL-REST-150](/kb/rules/e-sell-rest-2/#e-sell-rest-150)).
- Weekly analytics labels pair the ISO week with the calendar year; pair it with the ISO year instead ([E-SELL-REST-189](/kb/rules/e-sell-rest-2/#e-sell-rest-189)).

### Behaviour to decide on rather than copy

- Permission handling is uneven: the sales person commission summary applies none ([E-SELL-REST-227](/kb/rules/e-sell-rest-2/#e-sell-rest-227)), the territory report applies it by hand ([E-SELL-REST-238](/kb/rules/e-sell-rest-2/#e-sell-rest-238)), several lookups read all records ([E-SELL-REST-100](/kb/rules/e-sell-rest-1/#e-sell-rest-100), [E-SELL-REST-136](/kb/rules/e-sell-rest-2/#e-sell-rest-136), [E-SELL-REST-137](/kb/rules/e-sell-rest-2/#e-sell-rest-137), [E-SELL-REST-193](/kb/rules/e-sell-rest-2/#e-sell-rest-193), [E-SELL-REST-235](/kb/rules/e-sell-rest-2/#e-sell-rest-235)).
- Inactive Customers and the item price stock figure ignore company ([E-SELL-REST-120](/kb/rules/e-sell-rest-1/#e-sell-rest-120), [E-SELL-REST-128](/kb/rules/e-sell-rest-2/#e-sell-rest-128)).
- Pending item requests are used without regard to request type ([E-SELL-REST-160](/kb/rules/e-sell-rest-2/#e-sell-rest-160)).
- Payment terms matching applies invoices in the order the database returns them, to one order each ([E-SELL-REST-151](/kb/rules/e-sell-rest-2/#e-sell-rest-151), [E-SELL-REST-152](/kb/rules/e-sell-rest-2/#e-sell-rest-152)).
- The package party search does not apply item restrictions ([E-SELL-REST-063](/kb/rules/e-sell-rest-1/#e-sell-rest-063)).

### Performance hot spots

- Sales Analytics in All mode runs the whole analysis six times ([E-SELL-REST-168](/kb/rules/e-sell-rest-2/#e-sell-rest-168)).
- Several reports read whole master tables ([E-SELL-REST-136](/kb/rules/e-sell-rest-2/#e-sell-rest-136), [E-SELL-REST-137](/kb/rules/e-sell-rest-2/#e-sell-rest-137), [E-SELL-REST-235](/kb/rules/e-sell-rest-2/#e-sell-rest-235)).
- Lost Quotations reads with no page limit ([E-SELL-REST-142](/kb/rules/e-sell-rest-2/#e-sell-rest-142)).

## Open questions

- Which document embeds Supplier Number At Customer is not stated in the package ([E-SELL-REST-014](/kb/rules/e-sell-rest-1/#e-sell-rest-014)).
- Whether an unset group filter of the payment terms lookup reaches the server as blank or as a missing value ([E-SELL-REST-147](/kb/rules/e-sell-rest-2/#e-sell-rest-147), [E-SELL-REST-248](/kb/rules/e-sell-rest-3/#e-sell-rest-248)).
- Whether a term with no due date can exist, which would break the upcoming term comparison ([E-SELL-REST-150](/kb/rules/e-sell-rest-2/#e-sell-rest-150), [E-SELL-REST-155](/kb/rules/e-sell-rest-2/#e-sell-rest-155)).
- Whether a disabled default price list is filtered out before the item price report reads its prices ([E-SELL-REST-117](/kb/rules/e-sell-rest-1/#e-sell-rest-117)).
- Whether the funnel counts include the whole of the to date for stages filtered on the creation time ([E-SELL-REST-087](/kb/rules/e-sell-rest-1/#e-sell-rest-087), [E-SELL-REST-089](/kb/rules/e-sell-rest-1/#e-sell-rest-089)).
- How a target row without a Monthly Distribution fails depends on framework document loading that was not traced ([E-SELL-REST-216](/kb/rules/e-sell-rest-2/#e-sell-rest-216)).
- Report role definitions were not reviewed; they are not on the package checklists.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-sell-rest-1/) | E-SELL-REST-001 to E-SELL-REST-120 |
| [Part 2](/kb/rules/e-sell-rest-2/) | E-SELL-REST-121 to E-SELL-REST-240 |
| [Part 3](/kb/rules/e-sell-rest-3/) | E-SELL-REST-241 to E-SELL-REST-250 |
