---
title: "Trade cycles: order documents, fulfilment, billing status and returns (part 2)"
description: "Item prices, pricing rules, promotions, coupons, loyalty points, shipping charges, tax templates and tax rules, and tax withholding on vouchers."
sidebar:
  order: 41
---

## 1. Scope

This is part 2 of the trade cycles specification. Part 1 (trade-cycles.md) covers order documents, progress, limits, returns, drop shipment and credit. This part covers how a price is found and changed on an order, delivery, receipt or invoice row: item prices, pricing rules, promotional schemes, coupons, loyalty points, freight charges, tax templates, tax category and tax rules, tax row calculation and tax withholding. Posting of invoices, payments and journals is specified in the finance core; this part states the amounts and rows that must exist before posting. Indian statutory withholding and GST content is specified in the compliance pages (withholding tax and GST); this part states the behaviour recorded in the knowledge base for the generic engine.

| Part | File | Covers | Requirement ids |
|---|---|---|---|
| 1 | trade-cycles.md | Quotations, orders, sourcing, fulfilment, billing status, limits, returns, drop shipment, holds and credit | TRD-R-001 onwards |
| 2 (this page) | trade-cycles-2.md | Item prices, pricing rules, promotions, coupons, loyalty, shipping, taxes, withholding | TRD-R-101 onwards |

Every rule package behind this part has been re-read line by line against the code.

Not covered: field layouts and role permissions of the pricing and tax masters beyond what changes behaviour; dashboards and browser form behaviour; South Africa VAT settings; budget checking; posting of loyalty and withholding amounts beyond the rows stated here.

## 2. Concepts and records

| Record | What it represents | Key data | ERPNext name |
|---|---|---|---|
| Price list | A named set of prices for buying, selling or both, with a currency and permitted countries | side, currency, unit independence | Price List |
| Item price | Price of an item on a list | item, unit, rate, validity dates, customer or supplier, batch, packing unit | Item Price |
| Pricing rule | A condition that changes a rate, margin, discount or adds free goods | scope (item, item group, brand, whole document), party filter, quantity and amount bands, validity, priority, benefit | Pricing Rule |
| Promotional scheme | A set of price and gift slabs that generates pricing rules | slabs, parties, dates | Promotional Scheme |
| Coupon | A code that unlocks a rule | type (promotional or gift card), customer, linked rule, maximum and used counts, validity | Coupon Code |
| Loyalty programme | Points earning and redemption terms | tiers, collection factor, conversion factor, expiry days, period | Loyalty Program, Loyalty Program Collection |
| Loyalty point entry | One earning or redemption | points (signed), expiry, invoice | Loyalty Point Entry |
| Shipping rule | A freight charge by fixed amount or band | basis, bands, countries, account | Shipping Rule |
| Tax template | A reusable list of charge rows | company, default flag, disabled flag, tax category | Sales Taxes and Charges Template, Purchase Taxes and Charges Template |
| Item tax template | Per-item override of tax rates | accounts, rate or not-applicable | Item Tax Template |
| Tax category and tax rule | Choose a template from party and address facts | filters, dates, priority | Tax Category, Tax Rule |
| Withholding category and rate row | Threshold, rate, period and account per company | dates, thresholds, group, basis flags | Tax Withholding Category, Tax Withholding Rate |
| Lower deduction certificate | Reduced withholding rate with a limit | supplier identity, category, rate, limit, dates | Lower Deduction Certificate |
| Withholding entry | One line of taxable and withheld amounts on a voucher | taxable and withholding links, rate, status, reason | Tax Withholding Entry |

## 3. Lifecycles

| Object | States | Rules |
|---|---|---|
| Promotional scheme | Saving regenerates its pricing rules; removing a slab deletes unused rules and disables linked ones | E-ACC-PRICE-TAX-231, E-ACC-PRICE-TAX-232 |
| Coupon | Usage counter rises on consumption and falls on cancellation | E-ACC-PRICE-TAX-346, E-ACC-PRICE-TAX-347 |
| Withholding entry | Under Withheld, Over Withheld, Settled, Duplicate, Cancelled | E-ACC-PRICE-TAX-372 |

~~~mermaid
stateDiagram-v2
  [*] --> UnderWithheld: no withholding link and no reason
  [*] --> OverWithheld: no taxable link
  [*] --> Settled: both links
  UnderWithheld --> Settled: matched
  OverWithheld --> Settled: matched
  Settled --> Cancelled
  Settled --> UnderWithheld: counterpart cancelled
  Settled --> OverWithheld: counterpart cancelled
  Settled --> Duplicate: matched by adjustment
~~~

| Transition | Trigger | Effects |
|---|---|---|
| new entry to a status | validation | status derived when none set; a set status is kept (E-ACC-PRICE-TAX-372) |
| old entry to Duplicate | a submitted adjustment matches it | opposite link copied, split if partial (E-ACC-PRICE-TAX-377, E-ACC-PRICE-TAX-378, E-ACC-PRICE-TAX-379) |
| counterparts released | the voucher that matched them is cancelled | links blanked, status reset (E-ACC-PRICE-TAX-381, E-ACC-PRICE-TAX-382, E-ACC-PRICE-TAX-383) |

## 4. Requirements

### 4.1 Price lists and item prices

### TRD-R-101 Who may use a price list
A pricing request is allowed only for supported document types and after permission on the document and each named party. Except on a BOM, a price list must either match the side of the transaction (selling or buying), belong to a readable submitted original being returned with the same party, or the party must be internal. Unsupported types are refused. (E-ACC-PRICE-TAX-268, E-ACC-PRICE-TAX-269, E-ACC-PRICE-TAX-270, E-ACC-PRICE-TAX-271, E-ACC-PRICE-TAX-272, E-CTL-TRADE-477)

### TRD-R-102 Finding the item price
The system must search prices for the item, then its template if nothing is found, matching list, unit (blank or requested), batch (blank or requested), customer or supplier (or general) and inclusive validity dates, ordered by party, batch, start date and unit, newest first. With a quantity it takes the first whose packing unit is absent or divides the quantity exactly; a party price in the stock unit is preferred on retry. Without any row it may retry ignoring party and then the stock unit. A different unit is converted by the factor unless the list is unit-independent. A zero or missing requested quantity yields no price when rows exist. (E-CTL-TRADE-478, E-CTL-TRADE-481, E-ACC-PRICE-TAX-358, E-ACC-PRICE-TAX-463, E-ACC-PRICE-TAX-464)

### TRD-R-103 Currency conversion
Transaction list rate = list price x list conversion rate / document conversion rate. A missing document exchange rate (a domestic one defaults to 1), list currency or list exchange rate must be refused, except that a row with a price but no list exchange rate is skipped entirely outside source locks. Rates come from stored exchange records, with stale records excluded by setting, then the reciprocal, then pegged currencies, then an external provider for system users. (E-CTL-TRADE-480, E-CTL-TRADE-482, E-ACC-PRICE-TAX-357, E-ACC-PRICE-TAX-482, E-ACC-PRICE-TAX-483, E-ACC-PRICE-TAX-484, E-ACC-PRICE-TAX-485, E-ACC-PRICE-TAX-356)

### TRD-R-104 Fallbacks when no price exists
For a buying row with a zero converted price and an external supplier, the last purchase must be used unless disabled. A missing or zero selling price may be taken from the default selling list when the setting allows. (E-CTL-TRADE-482, E-ACC-PRICE-TAX-282, E-ACC-PRICE-TAX-357, E-STK-ITEM-209)

### TRD-R-105 Writing prices back
When price insertion is on and the user may write item prices, a transaction rate (or list rate by setting) must be written for external parties when list and document currency match: per stock unit. With no matching price a new one starting that day is inserted; an existing one is acted on only if updating is enabled and the rate changed (a currently valid one is updated, otherwise a new one is inserted). (E-CTL-TRADE-483, E-ACC-PRICE-TAX-357)

### TRD-R-106 Margin and discount on a row
The rate must be built as: base = a non-zero blanket agreement rate x factor (quotation, sales and purchase order; not when automatic pricing rules drive the totals calculation), otherwise the list rate; add percentage or fixed margin; round; subtract the discount amount; round at rate precision. A percentage discount is converted to money against the margin price. When no automatic pricing rule applies, a typed rate above the base becomes a margin; below it becomes a discount. At item selection, outside internal cost pricing, a row with both a list price and a discount percentage takes the discounted list price, dropping any margin. (E-ACC-PRICE-TAX-468, E-ACC-PRICE-TAX-469, E-CTL-TRADE-446, E-CTL-TRADE-448)

### TRD-R-107 Internal transfers priced at cost
For an internal customer or supplier with the valuation-price setting on, the row rate is the incoming cost x conversion factor. A transfer delivery, receipt or stock-updating invoice takes the source cost or delivered rate and zeroes margin and discounts, unless arms-length pricing is allowed (purchase-side returns keep their prices); pricing rules are switched off for transfers and tax rows lose their included-in-rate flag. (E-CTL-TRADE-448, E-CTL-TRADE-049, E-CTL-TRADE-050, E-CTL-TRADE-051, E-CTL-TRADE-198, E-ACC-PRICE-TAX-510)

### TRD-R-108 Returns and rule-free documents
A mapped return, a document marked to ignore pricing rules and a row locked to its source rate must not have pricing rules applied. A locked row copies the rate, list rate, discounts and margin of its first linked source; if that source is absent or unreadable, the row is not locked. (E-ACC-PRICE-TAX-511, E-ACC-PRICE-TAX-276, E-ACC-PRICE-TAX-277, E-CTL-TRADE-479)

### 4.2 Pricing rules: definition

### TRD-R-109 Mandatory content
A rule must have a direction (buying, selling or both), at least one value for its scope (items, groups or brands; none for transaction scope), the selected party field, the alternate item field when another scope is targeted, and a rate or discount mode for price benefits. Party dimensions must agree with the direction. (E-ACC-PRICE-TAX-243, E-ACC-PRICE-TAX-245, E-ACC-PRICE-TAX-246, E-ACC-PRICE-TAX-247, E-ACC-PRICE-TAX-248, E-ACC-PRICE-TAX-252, E-ACC-PRICE-TAX-253)

### TRD-R-110 Bounds and consistency
The system must refuse: minimum above maximum quantity or amount; duplicate scope values; a variant with its template; a negative rate; a percentage above an item's maximum discount; a rule currency different from the price list currency; cumulative rules without both dates, or an end before start; a condition expression that looks like an assignment; mixed with recursive; recursion on whole-document rules; a recursion offset below zero or above minimum quantity; a successive-discount flag with no priority or priority 1; priority enabled without value. (E-ACC-PRICE-TAX-244, E-ACC-PRICE-TAX-249, E-ACC-PRICE-TAX-250, E-ACC-PRICE-TAX-251, E-ACC-PRICE-TAX-254, E-ACC-PRICE-TAX-255, E-ACC-PRICE-TAX-257, E-ACC-PRICE-TAX-258, E-ACC-PRICE-TAX-261, E-ACC-PRICE-TAX-263, E-ACC-PRICE-TAX-264, E-ACC-PRICE-TAX-265, E-ACC-PRICE-TAX-266, E-ACC-PRICE-TAX-267)

### TRD-R-111 Defaults on save
Fields of inactive scopes, parties and modes must be cleared. A product rule with no free item becomes a same-item rule unless quantities are mixed, when an item is required; mixed rules cannot be same-item. A product rule with a gift and no positive interval gets interval 1. (E-ACC-PRICE-TAX-256, E-ACC-PRICE-TAX-259, E-ACC-PRICE-TAX-260, E-ACC-PRICE-TAX-262)

### 4.3 Pricing rules: selection and application

### TRD-R-112 Candidate search
For each row, rules of the direction must be searched by item code (with variant template), then item group (with ancestors) and then brand, filtered by company, warehouse tree, party filters including tree ancestors, price list (matching or blank), validity on transaction date, unit, coupon and condition expression. The search stops at the first non-empty scope unless the first rule uses priority or all allow stacking. No enabled rule for the direction means no search. (E-ACC-PRICE-TAX-275, E-ACC-PRICE-TAX-301, E-ACC-PRICE-TAX-302, E-ACC-PRICE-TAX-305, E-ACC-PRICE-TAX-306, E-ACC-PRICE-TAX-307, E-ACC-PRICE-TAX-308, E-ACC-PRICE-TAX-309, E-ACC-PRICE-TAX-310, E-ACC-PRICE-TAX-311, E-ACC-PRICE-TAX-326)

### TRD-R-113 Condition expressions
A rule condition must be evaluated against the document in a restricted evaluator with no built-ins; a false result or an error must silently exclude the rule. Unconditional rules and requests without a document pass. (E-ACC-PRICE-TAX-304, E-ACC-PRICE-TAX-498)

### TRD-R-114 Quantity and amount bands
Stock quantity must lie within minimum and maximum scaled by the rule unit factor (9 places; only rules matched by item code are actually scaled), and the amount within the amount bounds, scaled likewise unless the rule unit equals the row unit; a zero maximum is open. Mixed rules use basket totals of the matching non-free rows; cumulative rules add submitted history within the rule validity window; a non-mixed rule targeting other items tests qualifying rows one at a time. The first candidate decides which measurement applies to all. (E-ACC-PRICE-TAX-312, E-ACC-PRICE-TAX-316, E-ACC-PRICE-TAX-317, E-ACC-PRICE-TAX-318, E-ACC-PRICE-TAX-321, E-ACC-PRICE-TAX-322, E-ACC-PRICE-TAX-323, E-ACC-PRICE-TAX-324, E-ACC-PRICE-TAX-325)

### TRD-R-115 Threshold suggestion
When no rule survives the bands but one has a threshold percentage and the quantity or amount is within that tolerance of a limit, the system must advise the user and apply nothing. Tolerance = integer part of limit x percentage / 100. (E-ACC-PRICE-TAX-313)

### TRD-R-116 Choosing one rule
Among survivors: when several exist, keep exact currency matches if any, then those of the highest priority; when all are percentage discounts keep exact price list matches if any. Outside a shopping cart a remaining tie must block pricing and ask for distinct priorities. (E-ACC-PRICE-TAX-314, E-ACC-PRICE-TAX-315)

### TRD-R-117 Stacking
When all candidates allow stacking, each is tested independently with priority 1 if missing and applied in ascending priority order. Otherwise a single winner is chosen for the batch. (E-ACC-PRICE-TAX-303)

### TRD-R-118 Order of application
The system must apply all direct rates first, then margins, then other discounts, keeping order within each pass. Validation-only rules never change the price. A coupon-based rule applies only when the supplied coupon links to it. (E-ACC-PRICE-TAX-284, E-ACC-PRICE-TAX-286)

### TRD-R-119 Rate, margin and discount arithmetic
A rate rule replaces the list rate only for matching currency and a non-zero rate, multiplied by the factor when units differ, and zeroes the percentage. Percentage margins apply in any currency; amount margins only in the same currency. When rules stack, margins add, converting across types against the list rate (otherwise a later margin replaces the earlier). Percentage benefit = (margin-adjusted rate, less prior amount only when the successive flag is set) x percentage / 100; flat amounts accumulate. The effective percentage is amount / margin-adjusted rate x 100. A rule's amount discount is not currency-converted. (E-ACC-PRICE-TAX-287, E-ACC-PRICE-TAX-290, E-ACC-PRICE-TAX-291, E-ACC-PRICE-TAX-292, E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-294, E-ACC-PRICE-TAX-295, E-ACC-PRICE-TAX-465)

### TRD-R-120 Removing and recalculating rules
Rules no longer matching must have their discounts, margin and rate effects reset and the user told (during validation). If a removed rate rule had a coupon and no replacement price exists, processing stops. On submit, previously selected rules are reused only when item, quantity, unit, factor, list rate, warehouse and header pricing facts are unchanged. (E-ACC-PRICE-TAX-280, E-ACC-PRICE-TAX-281, E-ACC-PRICE-TAX-282, E-ACC-PRICE-TAX-283, E-ACC-PRICE-TAX-288, E-ACC-PRICE-TAX-289, E-ACC-PRICE-TAX-296, E-ACC-PRICE-TAX-297, E-ACC-PRICE-TAX-298, E-ACC-PRICE-TAX-299, E-ACC-PRICE-TAX-466)

Architecture-neutral requirement: reuse of stored rule results must compare all the facts above, otherwise submission changes price silently. (E-ACC-PRICE-TAX-280)

### TRD-R-121 Validation-only rules
A rule marked for validation must warn (not block) when the row rate is above the expected rate at save or submit; an expected rate that cannot be computed passes. (E-ACC-PRICE-TAX-295, E-ACC-PRICE-TAX-467)

### TRD-R-122 Free goods
A product rule must add free rows: the configured gift or the same item, with configured rate (not converted), unit and dates; gift quantity defaults to 1. Recursive rules use (net quantity of matching paid rows less offset) x gift / interval, or floor((net quantity less offset) / interval) x gift when rounding is on (a non-positive remainder keeps the configured gift quantity), plus one gift if the non-zero offset equals the minimum quantity; a zero gift is dropped. Existing gift rows are updated; missing ones are added on new documents or when quantity is enforced; unused ones removed (unless the rule waives quantity enforcement). (E-ACC-PRICE-TAX-339, E-ACC-PRICE-TAX-340, E-ACC-PRICE-TAX-341, E-ACC-PRICE-TAX-342, E-CTL-TRADE-447, E-ACC-PRICE-TAX-466)

### TRD-R-123 Whole-document rules
Rules scoped to the transaction must be filtered on total quantity, total and condition, then applied to the header discount (additional percentage before amount). A coupon success ends processing; an unchanged rule-owned discount is removed when no rule applies; a manual change is preserved; unmatched whole-document free rows are removed; payment schedules are revalidated when the total changes. Candidates are applied in query order with no priority check. A price rule restricted to a coupon applies only with its linked coupon; a validation-only price rule whose value exceeds the current header value only warns; gift rules are added without checking coupon or validation-only flags. (E-ACC-PRICE-TAX-327, E-ACC-PRICE-TAX-328, E-ACC-PRICE-TAX-329, E-ACC-PRICE-TAX-330, E-ACC-PRICE-TAX-331, E-ACC-PRICE-TAX-332, E-ACC-PRICE-TAX-333, E-ACC-PRICE-TAX-335, E-ACC-PRICE-TAX-336, E-ACC-PRICE-TAX-337)

### 4.4 Promotional schemes

### TRD-R-124 Scheme validation
A scheme needs a direction, at least one slab, entries for the selected party type, no recursive slab with mixed conditions, and, on an enabled scheme not scoped to the transaction, no two enabled slabs that overlap: same priority, not both stackable, not separated by warehouse or price list, and intersecting on both quantity and amount (shared endpoints count). (E-ACC-PRICE-TAX-221, E-ACC-PRICE-TAX-222, E-ACC-PRICE-TAX-223, E-ACC-PRICE-TAX-224, E-ACC-PRICE-TAX-225, E-ACC-PRICE-TAX-226, E-ACC-PRICE-TAX-227, E-ACC-PRICE-TAX-234)

### TRD-R-125 Generated rules
Saving a scheme must generate one rule per slab and selected party value, overwrite generated fields (manual edits are lost), refuse a change that would invalidate rules already used on live documents, and delete or disable obsolete rules. Any generated rule failing validation must fail the whole save. (E-ACC-PRICE-TAX-228, E-ACC-PRICE-TAX-229, E-ACC-PRICE-TAX-230, E-ACC-PRICE-TAX-231, E-ACC-PRICE-TAX-232, E-ACC-PRICE-TAX-235, E-ACC-PRICE-TAX-236, E-ACC-PRICE-TAX-237, E-ACC-PRICE-TAX-238, E-ACC-PRICE-TAX-239, E-ACC-PRICE-TAX-240, E-ACC-PRICE-TAX-241, E-ACC-PRICE-TAX-242)

### 4.5 Coupons

### TRD-R-126 Coupon definition
Name is trimmed; when no code is supplied, a promotional code is derived from the name (first eight non-space, non-digit characters, upper case, made unique with a hash suffix) and a gift card gets a random ten-character code. The end date must not precede the start. A gift card needs a customer and has a use limit of one. A coupon may not be newly linked to a disabled rule (external-platform coupons are not checked). (E-ACC-PRICE-TAX-131, E-ACC-PRICE-TAX-132, E-ACC-PRICE-TAX-133, E-ACC-PRICE-TAX-134, E-ACC-PRICE-TAX-135, E-ACC-PRICE-TAX-136)

### TRD-R-127 Coupon validity and consumption
A coupon is valid from start to end date inclusive against today, while used is below a non-zero maximum; a gift card must belong to the customer. A quotation validates but never consumes. Orders and qualifying invoices consume on submit and restore on cancel; returns, debit notes, consolidated invoices and invoices entirely drawn from submitted orders with the same coupon, customer and company are skipped. (E-ACC-PRICE-TAX-344, E-ACC-PRICE-TAX-345, E-ACC-PRICE-TAX-346, E-ACC-PRICE-TAX-347, E-ACC-PRICE-TAX-348, E-ACC-PRICE-TAX-349, E-ACC-PRICE-TAX-350, E-ACC-PRICE-TAX-470)

Architecture-neutral requirement: the use counter must be checked and incremented atomically so that the maximum cannot be exceeded. (E-ACC-PRICE-TAX-346)

### 4.6 Loyalty points

### TRD-R-128 Programme and tiers
A programme assigns a customer by selection or automatically when exactly one eligible programme exists (automatic opt-in on, customer group and territory including ancestors, within dates); several ask for a manual choice. Tiers are ordered by minimum spend and the first must start at zero; the tier follows cumulative spend plus the current amount. (E-ACC-PRICE-TAX-149, E-ACC-PRICE-TAX-152, E-ACC-PRICE-TAX-495, E-ACC-PRICE-TAX-496)

### TRD-R-129 Balances
Available points = signed sum of the entries of the customer, programme and company posted on or before the effective date and unexpired on it (redemptions are negative). Spend = sum of purchase amounts of those entries, including redemption entries, which carry the invoice grand total. (E-ACC-PRICE-TAX-147, E-ACC-PRICE-TAX-148, E-ACC-PRICE-TAX-150, E-ACC-PRICE-TAX-151, E-ACC-PRICE-TAX-153, E-ACC-PRICE-TAX-154)

### TRD-R-130 Redemption checks
Redeemed points must be positive and no more than the balance at the effective date (the posting date on sales invoices, today otherwise); value = points x conversion factor must not exceed the document total (rounded total unless rounding is disabled); the programme must belong to the document company. The redemption account and cost centre default from the programme on sales invoices. (E-ACC-PRICE-TAX-155, E-ACC-PRICE-TAX-156, E-ACC-PRICE-TAX-157, E-ACC-PRICE-TAX-158, E-ACC-PRICE-TAX-159, E-ACC-PRICE-TAX-160, E-ACC-PRICE-TAX-161, E-ACC-PRICE-TAX-519)

### TRD-R-131 Earning and reversal
On a qualifying invoice within the programme period, points = truncate((grand total less integer redemption value less returned total) / tier collection factor). Earning entries expire after the programme duration (never when zero). Redemption consumes lots by earliest expiry, one negative entry per lot. A return recalculates the original earnings. Removing an invoice's earnings is blocked while its first entry has been redeemed, until the redeeming invoices are cancelled. A redemption debits the programme's redemption account and credits the customer receivable; cancellation reverses that posting. (E-ACC-PRICE-TAX-351, E-ACC-PRICE-TAX-352, E-ACC-PRICE-TAX-353, E-ACC-PRICE-TAX-354, E-ACC-PRICE-TAX-355)

Architecture-neutral requirement: balance check and lot consumption must be serialised per customer and programme to stop double spending. (E-ACC-PRICE-TAX-159, E-ACC-PRICE-TAX-353)

### 4.7 Shipping charges

### TRD-R-132 Shipping rule definition
Bands of non-fixed rules need non-negative bounds, lower below upper for closed bands, at most one open band, and no overlap (shared endpoints pass); the account must belong to the company; a fixed rule drops its bands. (E-ACC-PRICE-TAX-191, E-ACC-PRICE-TAX-192, E-ACC-PRICE-TAX-193, E-ACC-PRICE-TAX-194, E-ACC-PRICE-TAX-195, E-ACC-PRICE-TAX-196, E-ACC-PRICE-TAX-197)

### TRD-R-133 Applying a shipping rule
The destination country must be allowed. The charge is the fixed amount or the first band in table order whose range contains the net total or net weight (inclusive; an open band matches any value), else zero; for another currency divide by the conversion rate and round to 2 places. It becomes an Actual charge row (purchase side: Valuation and Total when stock or assets exist, else Total), replacing the matching last row or appended. The totals pass applies it after discounted totals, not on point-of-sale documents; applying the chosen rule directly on a document has no point-of-sale exemption. A selling rule on a purchase tax table, or the reverse, is refused. (E-ACC-PRICE-TAX-198, E-ACC-PRICE-TAX-199, E-ACC-PRICE-TAX-200, E-ACC-PRICE-TAX-201, E-ACC-PRICE-TAX-202, E-ACC-PRICE-TAX-462, E-ACC-PRICE-TAX-521, E-CTL-TRADE-449)

### 4.8 Tax templates and selection

### TRD-R-134 Template validation
Each charge row must use a non-group account of the template company that is not receivable or payable, a cost centre, where given, of the company, and valid references: a previous-row charge needs an earlier row; standalone types take no reference; inclusive charges cannot be Actual or pure valuation and their referenced rows must be inclusive (for a previous-row-total charge, every row through the referenced one). On purchase templates a deduction with pure valuation is refused. (E-ACC-PRICE-TAX-184, E-ACC-PRICE-TAX-185, E-ACC-PRICE-TAX-186, E-ACC-PRICE-TAX-187, E-ACC-PRICE-TAX-188, E-ACC-PRICE-TAX-189, E-ACC-PRICE-TAX-190)

### TRD-R-135 Default and uniqueness
Setting a template default clears other defaults of the type and company; a default must be enabled; a template with a tax category is refused (even if itself disabled) while another enabled template of the same type and company has that category. Names get the company abbreviation. (E-ACC-PRICE-TAX-138, E-ACC-PRICE-TAX-179, E-ACC-PRICE-TAX-181, E-ACC-PRICE-TAX-182, E-ACC-PRICE-TAX-183)

### TRD-R-136 Item tax templates
Item tax templates accept only non-group tax, chargeable, income, expense or expenses-included-in-valuation accounts of the company, once each; a not-applicable row carries rate 0 and keeps its marker. (E-ACC-PRICE-TAX-139, E-ACC-PRICE-TAX-140, E-ACC-PRICE-TAX-141, E-ACC-PRICE-TAX-142, E-ACC-PRICE-TAX-143)

### TRD-R-137 Tax category and tax rule
The party tax category is taken from the party, or the POS profile, and overridden by the category of the shipping or billing address according to setting. Tax rules must have a template, ordered dates, and no same-priority duplicate with overlapping dates. A rule matches when the date is within range (without a date only rules with no dates qualify) and every supplied fact equals the rule's value or the rule's value is blank (a customer or supplier group value also matches any descendant group of it; the tax category must match exactly, as must the shopping cart flag when supplied); the winner is the rule with most matching values, then highest priority. A disabled winning template yields none (no next-best). (E-ACC-PRICE-TAX-207, E-ACC-PRICE-TAX-208, E-ACC-PRICE-TAX-209, E-ACC-PRICE-TAX-210, E-ACC-PRICE-TAX-214, E-ACC-PRICE-TAX-215, E-ACC-PRICE-TAX-216, E-ACC-PRICE-TAX-217, E-ACC-PRICE-TAX-218, E-ACC-PRICE-TAX-219, E-ACC-PRICE-TAX-220, E-ACC-PRICE-TAX-447, E-ACC-PRICE-TAX-448)

### TRD-R-138 Loading taxes onto a document
An empty tax table must be filled from the selected or default template of the company; existing rows are never replaced. When item taxes are enabled, missing accounts are appended at zero rate on net total. Public template access needs permission; a disabled selected template is refused, as is a charge account that is receivable, payable or of another company. (E-ACC-PRICE-TAX-442, E-ACC-PRICE-TAX-443, E-ACC-PRICE-TAX-444, E-ACC-PRICE-TAX-445, E-ACC-PRICE-TAX-446, E-ACC-PRICE-TAX-516, E-CTL-TRADE-171, E-CTL-TRADE-022, E-CTL-TRADE-471, E-CTL-TRADE-474)

### TRD-R-139 Item tax template by rate band
The item's templates, then its item group and ancestors, must be considered: enabled, of the company, effective on bill, posting, transaction date or today, and the net rate within the inclusive band unless the maximum is zero. Latest start, then bounded bands, win; only a template whose row carries the transaction tax category is newly chosen; an existing eligible template is kept if it matches that category, or if none of the eligible rows does. Mapped documents clear a template of another company; changed selections that are disabled or of another company are refused. (E-ACC-PRICE-TAX-449, E-ACC-PRICE-TAX-450, E-ACC-PRICE-TAX-451, E-ACC-PRICE-TAX-452, E-ACC-PRICE-TAX-453, E-ACC-PRICE-TAX-454, E-CTL-TRADE-472)

### TRD-R-140 Tax row calculation
Rows are computed in table order. An Actual charge is spread over rows in proportion to net amount with the remainder on the last eligible row. Other types use net total, previous row amount or total, or quantity (rate x quantity). Excluded items bear nothing. Deductions on purchases subtract; valuation rows contribute nothing to totals. With a grand-total discount, totals are rebuilt and the rounding difference is added to the last total to give the grand total. Accounts flagged for whole-unit rounding round the tax, in document and company currency, to whole units. (E-ACC-PRICE-TAX-456, E-ACC-PRICE-TAX-457, E-ACC-PRICE-TAX-458, E-ACC-PRICE-TAX-459, E-ACC-PRICE-TAX-460, E-ACC-PRICE-TAX-461, E-ACC-PRICE-TAX-455, E-CTL-ACC-322)

### TRD-R-141 Non-stock purchases
On a purchase with no stock or asset items, valuation categories must become Total with a notice. A valuation deduction is allowed only on accounts already used that way on the source documents. (E-ACC-PRICE-TAX-492, E-ACC-PRICE-TAX-493, E-CTL-TRADE-025, E-CTL-TRADE-026, E-CTL-TRADE-027)

### 4.9 Tax withholding

### TRD-R-142 Category and rate set-up
Rate rows must have a start before the end date, not overlap within a withholding group, and a cumulative limit not below the single limit when both are set; one account per company, leaf, of that company. The rate row is the first one containing the posting date for the group; no row or account means the voucher is refused. (E-ACC-PRICE-TAX-359, E-ACC-PRICE-TAX-360, E-ACC-PRICE-TAX-361, E-ACC-PRICE-TAX-362, E-ACC-PRICE-TAX-363, E-ACC-PRICE-TAX-364, E-ACC-PRICE-TAX-365, E-ACC-PRICE-TAX-368)

### TRD-R-143 When withholding applies
Invoices need the apply flag, not an opening entry, and at least one row that has both the line apply flag and a category (inherited from item, then party); payments need the flag and a header category; journals need the flag, a debit or credit note type and a category, and different parties on one entry are refused. When an invoice or payment is ineligible, marked rows are zeroed and entries cleared; an ineligible journal clears its entries. (E-ACC-PRICE-TAX-413, E-ACC-PRICE-TAX-417, E-ACC-PRICE-TAX-423, E-ACC-PRICE-TAX-426, E-ACC-PRICE-TAX-428, E-ACC-PRICE-TAX-514, E-ACC-PRICE-TAX-430)

### TRD-R-144 Taxable base
Invoice base = per category, base net amount of enabled rows, plus item taxes when the basis is gross total (withholding taxes excluded), rounded per row. Payment base = (unallocated plus advance allocations) x exchange rate. Journal base = net of non-tax, non-party, non-withholding accounts on the reverse side. A zero base net total skips the invoice. (E-ACC-PRICE-TAX-418, E-ACC-PRICE-TAX-419, E-ACC-PRICE-TAX-424, E-ACC-PRICE-TAX-429)

### TRD-R-145 Threshold test
A document override passes. With cumulative checking off the single threshold decides. With no cumulative threshold, or excess-only taxing, the test passes. Otherwise passes if the settled history sums to a positive amount, or the current amount is at least cumulative threshold less prior under-withheld amount (capped at the single threshold unless disabled). History covers submitted entries of the company, category and party type by tax identity (else party) within the rate period. Payments always pass. (E-ACC-PRICE-TAX-394, E-ACC-PRICE-TAX-395, E-ACC-PRICE-TAX-396)

### TRD-R-146 Below threshold and excess-only
Below threshold, record one entry for the whole amount with no withholding. For excess-only categories, record a Threshold Exemption entry of the smaller of unused allowance (cumulative threshold less settled exempt amount) and the amount, then tax the rest. (E-ACC-PRICE-TAX-391, E-ACC-PRICE-TAX-392, E-ACC-PRICE-TAX-397)

### TRD-R-147 Netting earlier over and under withholding
Before new tax, over-withheld balances must be offset against under-withheld ones at the over-withheld rate, for the categories and party of this voucher, including linked advances, recording only pairs involving this voucher. (E-ACC-PRICE-TAX-398, E-ACC-PRICE-TAX-399, E-ACC-PRICE-TAX-400, E-ACC-PRICE-TAX-401, E-ACC-PRICE-TAX-402, E-ACC-PRICE-TAX-403)

### TRD-R-148 Certificates
A certificate (supplier only) must be within the fiscal year, rate from 0 below 100, limit positive, not overlapping another for the supplier, company and category; once used, its protected terms (not the limit) cannot change and it cannot be deleted. Capacity = limit less the taxable amount of submitted settled or over-withheld entries. The certificate rate applies up to capacity, the rest at the regular rate. A return first restores the original certificate portions. (E-ACC-PRICE-TAX-369, E-ACC-PRICE-TAX-370, E-ACC-PRICE-TAX-371, E-ACC-PRICE-TAX-404, E-ACC-PRICE-TAX-405, E-ACC-PRICE-TAX-406, E-ACC-PRICE-TAX-486, E-ACC-PRICE-TAX-487, E-ACC-PRICE-TAX-488, E-ACC-PRICE-TAX-489, E-ACC-PRICE-TAX-490, E-ACC-PRICE-TAX-491)

Architecture-neutral requirement: consumption of certificate capacity must be serialised per certificate. (E-ACC-PRICE-TAX-370)

### TRD-R-149 Computing and posting rows
Withheld = taxable x rate / 100, to whole units when the category says so, else at money precision. Generated entries must be processed under-withheld first, then over-withheld. Tax rows marked as withholding must be created or updated by account: add on the customer side, deduct otherwise, and removed when zero. Item-wise detail must be split in proportion to effective item base. (E-ACC-PRICE-TAX-385, E-ACC-PRICE-TAX-388, E-ACC-PRICE-TAX-389, E-ACC-PRICE-TAX-390, E-ACC-PRICE-TAX-407, E-ACC-PRICE-TAX-408, E-ACC-PRICE-TAX-409, E-ACC-PRICE-TAX-410, E-ACC-PRICE-TAX-411, E-ACC-PRICE-TAX-412, E-ACC-PRICE-TAX-414, E-ACC-PRICE-TAX-415, E-ACC-PRICE-TAX-416, E-ACC-PRICE-TAX-420, E-ACC-PRICE-TAX-421, E-ACC-PRICE-TAX-422, E-ACC-PRICE-TAX-425)

### TRD-R-150 Journals
For an eligible note journal the system must reverse the earlier adjustment, set the tax account credit, adjust the party line, recompute totals and refuse an unbalanced journal. (E-ACC-PRICE-TAX-427, E-ACC-PRICE-TAX-430, E-ACC-PRICE-TAX-431, E-ACC-PRICE-TAX-432, E-ACC-PRICE-TAX-433, E-ACC-PRICE-TAX-434, E-ACC-PRICE-TAX-435, E-ACC-PRICE-TAX-436)

### TRD-R-151 Manual override, validation and submission
With the override flag, manual entries are kept on an eligible voucher (an ineligible one still discards them). Every entry must have at least one side linked to its voucher and, when it has a withholding link and no under-withholding reason, a withheld amount within 0.5 of taxable x rate. On submit, a payment with a non-zero difference is refused; settled adjustments must consume matching submitted entries or be refused with the shortage. On cancellation, counterparts are released and statuses derived again. (E-ACC-PRICE-TAX-372, E-ACC-PRICE-TAX-373, E-ACC-PRICE-TAX-374, E-ACC-PRICE-TAX-375, E-ACC-PRICE-TAX-376, E-ACC-PRICE-TAX-377, E-ACC-PRICE-TAX-378, E-ACC-PRICE-TAX-379, E-ACC-PRICE-TAX-380, E-ACC-PRICE-TAX-381, E-ACC-PRICE-TAX-382, E-ACC-PRICE-TAX-383, E-ACC-PRICE-TAX-384, E-ACC-PRICE-TAX-386, E-ACC-PRICE-TAX-387, E-ACC-PRICE-TAX-388, E-ACC-PRICE-TAX-413)

Architecture-neutral requirement: matching and releasing entries must be atomic with voucher submission and cancellation. (E-ACC-PRICE-TAX-386, E-ACC-PRICE-TAX-387)

## 5. Calculations in full

Money precision 2 is assumed.

### 5.1 Margin, discount and successive discount

List rate 1,000. A rule adds a 10 percent margin: margin-adjusted rate 1,100 (E-ACC-PRICE-TAX-292). A 5 percent discount rule: amount 55, rate 1,045.00 (E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-468). Two stacked discounts of 10 and 5 percent on 1,000 without the successive flag give 100 + 50 = 150, rate 850. With the flag on the second: 100 + (1,000 - 100) x 5% = 145, rate 855, effective percentage 14.5 (E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-294).

### 5.2 List currency

List price 100 in a list with conversion rate 83, document conversion rate 90: transaction rate = 100 x 83 / 90 = 92.22 (E-CTL-TRADE-482).

### 5.3 Recursive free goods

Gift 1 for every 10, offset 0, 35 paid units. Unrounded gift = 35 x 1 / 10 = 3.5; with rounding on, floor(35 / 10) x 1 = 3 (E-ACC-PRICE-TAX-340).

### 5.4 Loyalty

Invoice grand total 12,350, redemption value 350, no returns, collection factor 100: points = truncate((12,350 - 350) / 100) = 120 (E-ACC-PRICE-TAX-351). Redeeming 200 points at conversion factor 0.5 is worth 100, within the total (E-ACC-PRICE-TAX-160).

### 5.5 Shipping bands

Bands 0 to 1,000 charge 100; 1,000 to 5,000 charge 50; 5,000 onward charge 0. Net total 1,000 takes the first band in table order: 100 (E-ACC-PRICE-TAX-199). In a document currency with conversion rate 83 the charge is 100 / 83 = 1.20 (E-ACC-PRICE-TAX-200).

### 5.6 Apportioning an actual charge

Actual charge 100.00 over three equal net rows: 33.33, 33.33 and the remainder 33.34 on the last (E-ACC-PRICE-TAX-457).

### 5.7 Withholding threshold and catch-up

Single threshold 30,000, cumulative 100,000, prior under-withheld 80,000, current invoice 25,000, rate 2 percent. Required amount = min(100,000 - 80,000, 30,000) = 20,000; 25,000 passes (E-ACC-PRICE-TAX-396). The current amount and the older under-withheld 80,000 are both taxed on this voucher: 500 + 1,600 = 2,100 (E-ACC-PRICE-TAX-399, E-ACC-PRICE-TAX-409, E-ACC-PRICE-TAX-411).

### 5.8 Certificate capacity

Certificate rate 1 percent with 40,000 unused capacity, invoice 50,000, regular rate 2 percent: 400 on 40,000 plus 200 on 10,000 = 600 (E-ACC-PRICE-TAX-404, E-ACC-PRICE-TAX-407).

### 5.9 Excess-only category

Cumulative threshold 100,000, no earlier exemption, invoice 130,000: exemption 100,000, taxed 30,000 (E-ACC-PRICE-TAX-392, E-ACC-PRICE-TAX-397).

## 6. Settings

| Setting (neutral name) | Values and default | Effect | Rules |
|---|---|---|---|
| Fall back to default price list | on/off, off | Price from the default list when the transaction list has none | E-SELL-REST-021, E-ACC-PRICE-TAX-282 |
| Editable list rate | on/off, off | Permits editing | E-SELL-REST-019 |
| Insert missing item price; update existing; based on rate or list rate | on/off and choice | Price write-back | E-CTL-TRADE-483, E-ACC-PRICE-TAX-357 |
| Disable last purchase rate | on/off, off | No buying history fallback | E-CTL-TRADE-482 |
| Allow stale rates; stale days | on/off, days | Exchange record cut-off | E-ACC-PRICE-TAX-483 |
| Allow pegged currency rates; provider enabled | on/off | Further exchange lookup | E-ACC-PRICE-TAX-484, E-ACC-PRICE-TAX-485 |
| Ignore pricing rules (per document) | flag | No rules | E-ACC-PRICE-TAX-277 |
| Do not enforce free quantity (per rule) | off by default | Missing gift rows not re-added | E-ACC-PRICE-TAX-342 |
| Coupon maximum uses | count, zero unlimited | Limit | E-ACC-PRICE-TAX-345 |
| Loyalty automatic opt-in; expiry days; collection and conversion factors | per programme | Enrolment, expiry, points | E-ACC-PRICE-TAX-495, E-ACC-PRICE-TAX-352, E-ACC-PRICE-TAX-351 |
| Shipping basis | Fixed (default), Net Total, Net Weight | Charge calculation | E-ACC-PRICE-TAX-199, E-ACC-PRICE-TAX-095 |
| Tax category address | shipping or billing | Which address sets the category | E-ACC-PRICE-TAX-447 |
| Add taxes from item tax template; from header template | on/off | Automatic rows | E-ACC-PRICE-TAX-445 |
| Rounding method | legacy banker (default), banker, commercial | All money rounding | E-ACC-PRICE-TAX-203, E-ACC-PRICE-TAX-204, E-ACC-PRICE-TAX-205, E-ACC-PRICE-TAX-206 |
| Disable rounded total | per document, else system | Which total is compared and spelt | E-ACC-PRICE-TAX-160 |
| Tax deduction basis | Net total (default) or gross | Withholding base | E-ACC-PRICE-TAX-118, E-ACC-PRICE-TAX-419 |
| Excess-only; disable cumulative or transaction threshold; round off amount | off by default | Threshold and rounding | E-ACC-PRICE-TAX-117, E-ACC-PRICE-TAX-394, E-ACC-PRICE-TAX-411 |
| Ignore threshold; override entries (per voucher) | flags | Force pass; keep manual rows | E-ACC-PRICE-TAX-394, E-ACC-PRICE-TAX-388 |
| Merge similar account heads | on/off | Posting merge | E-ACC-PRICE-TAX-434, E-ACC-PRICE-TAX-476 |

## 7. Architecture-neutral requirements

All items here are architecture-neutral requirements.

- Pricing must run in a fixed order: price lookup, rule selection, application (rate, margin, discount), free rows, whole-document rules, totals, tax templates, shipping charge, withholding (E-ACC-PRICE-TAX-286, E-ACC-PRICE-TAX-462, E-ACC-PRICE-TAX-513, E-ACC-PRICE-TAX-524).
- Scheme generation must be all-or-nothing (E-ACC-PRICE-TAX-235).
- Coupon use, loyalty balance and certificate capacity must be checked and consumed atomically (E-ACC-PRICE-TAX-346, E-ACC-PRICE-TAX-353, E-ACC-PRICE-TAX-370).
- Historical figures for cumulative rules and thresholds count only submitted documents (E-ACC-PRICE-TAX-325, E-ACC-PRICE-TAX-395).
- Cancellation must release matched withholding rows of other vouchers (E-ACC-PRICE-TAX-387).

## 8. India

- [India] Where the Indian compliance override is active, the tax identity used for withholding is the party's PAN; otherwise the generic tax id (E-ACC-PRICE-TAX-366, E-ACC-PRICE-TAX-367).
- [India] Ineligible input tax credit changes purchase valuation; see part 1 (E-CTL-TRADE-501).
- [India] Thresholds, rates, sections and returns belong to the compliance withholding and GST pages, which state their own model (the KB records here are a generic engine).

## 9. What competing products do, and user pain points

- Distribution tools include schemes and outlet exceptions (claim 08-084) and claim and credit note records (claim 08-085).
- One product envisages a supplier record for partner commission payable (claim 08-194), and commission set-up includes a rate and eligible sales basis (claim 08-193).

No usable user complaint about pricing or tax templates was found in the research files.

## 10. Do not copy without a decision

| What the code does | Why doubtful | Rules |
|---|---|---|
| Permission is checked on header values but row values replace them | Price list or party can be swapped | E-ACC-PRICE-TAX-274 |
| A rule matched on several alternate rows can tie with itself | False conflict | E-ACC-PRICE-TAX-315 |
| Whole-document rules have no priority or currency check; later overwrites earlier | Unpredictable | E-ACC-PRICE-TAX-329 |
| Product transaction rules skip coupon and validation-only checks | Free goods given unintentionally | E-ACC-PRICE-TAX-330 |
| Discount amounts and gift rates are not currency-converted | Wrong value in foreign currency | E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-329, E-ACC-PRICE-TAX-341 |
| Other-item amount uses stock quantity x per-unit price | Overstated amount | E-ACC-PRICE-TAX-323 |
| Gift rows are overwritten even when quantity is not enforced | Loses manual edits | E-ACC-PRICE-TAX-342 |
| Only the rate field is checked for negatives | Negative discounts pass | E-ACC-PRICE-TAX-261 |
| Item selection overwrites margin-and-discount rate with list price less percentage | Margin lost | E-CTL-TRADE-446, E-CTL-TRADE-448 |
| Zero requested quantity returns no price | Surprising | E-CTL-TRADE-481 |
| Inserted item price loses customer, supplier and batch | Price applies to everyone | E-CTL-TRADE-483 |
| Item-row repricing reads a row price list that does not exist | Dead path | E-CTL-TRADE-449 |
| Loyalty spend counts redemption grand totals again | Tier inflated by redeeming | E-ACC-PRICE-TAX-150 |
| Back-dated redemption can spend points already spent later | Double spend | E-ACC-PRICE-TAX-159 |
| Combined loyalty lookup fails without a programme argument | Error instead of result (medium confidence) | E-ACC-PRICE-TAX-497 |
| Shortfall of points during lot consumption is silently dropped | Lost redemption | E-ACC-PRICE-TAX-353 |
| Over and under netting loop can fail to end when tax rounds to zero | Hang | E-ACC-PRICE-TAX-402 |
| Split withholding rows are stored as drafts and ignored by later queries (medium confidence) | Lost balances | E-ACC-PRICE-TAX-522 |
| Cancelled rows may keep the old status (medium confidence) | Misleading status | E-ACC-PRICE-TAX-523 |
| First payment save shows after-tax amounts without the withholding row (medium confidence) | Wrong totals shown | E-ACC-PRICE-TAX-524 |
| Return against a positive exemption books whole return as exemption | No tax reversed | E-ACC-PRICE-TAX-392 |
| Tax rule overlap detection tests only the first match and misses some date overlaps | Ambiguous rules can be saved | E-ACC-PRICE-TAX-210 |
| The certificate overlap check compares against only one other certificate, and the lookup does not filter on submission | Overlapping or draft certificates can apply | E-ACC-PRICE-TAX-489, E-ACC-PRICE-TAX-369 |
| The shipping band overlap test treats an open band as a single point | An open band can overlap later bands undetected | E-ACC-PRICE-TAX-197, E-ACC-PRICE-TAX-199 |
| Each cleanup of a multi-account journal can drop the previous account row | Lost tax line | E-ACC-PRICE-TAX-435 |
| Missing or zero exchange rate in journal withholding is divided by | Failure | E-ACC-PRICE-TAX-482 |

Design decision: convert amounts to the document currency and enforce authorisation on every value used, because the recorded behaviour silently misprices; the remaining rows need a product decision.

## 11. Open questions

1. Which restricted constructs the expression evaluator rejects beyond the explicit checks is not established (E-ACC-PRICE-TAX-304, medium confidence).
2. Whether ineligible-voucher zeroing is followed by a totals recalculation was not established (E-ACC-PRICE-TAX-413, medium confidence).
3. Which error reaches the user first in journal validation without a party (E-ACC-PRICE-TAX-426, medium confidence).
4. Whether framework invokes the template rate replacement was not established (E-ACC-PRICE-TAX-180).
5. The compliance pages specify their own threshold and rate model, including a higher rate without a valid tax identity, which these records do not contain; the two need reconciliation.
6. Which buying and selling rounding precision applies to loyalty value when no explicit precision is used (E-ACC-PRICE-TAX-160).

## 12. Traceability

| Requirement | Rules | Test hint |
|---|---|---|
| TRD-R-101 | E-ACC-PRICE-TAX-268, E-ACC-PRICE-TAX-269, E-ACC-PRICE-TAX-270, E-ACC-PRICE-TAX-271, E-ACC-PRICE-TAX-272, E-CTL-TRADE-477 | Price list of the wrong side refused |
| TRD-R-102 | E-CTL-TRADE-478, E-CTL-TRADE-481, E-ACC-PRICE-TAX-358, E-ACC-PRICE-TAX-463, E-ACC-PRICE-TAX-464 | Party price beats general price; packing unit fit |
| TRD-R-103 | E-CTL-TRADE-480, E-CTL-TRADE-482, E-ACC-PRICE-TAX-357, E-ACC-PRICE-TAX-482, E-ACC-PRICE-TAX-483, E-ACC-PRICE-TAX-484, E-ACC-PRICE-TAX-485, E-ACC-PRICE-TAX-356 | Missing exchange rate refused |
| TRD-R-104 | E-CTL-TRADE-482, E-ACC-PRICE-TAX-282, E-ACC-PRICE-TAX-357 | Zero buying price uses last purchase |
| TRD-R-105 | E-CTL-TRADE-483, E-ACC-PRICE-TAX-357 | Price written only with insertion on |
| TRD-R-106 | E-ACC-PRICE-TAX-468, E-ACC-PRICE-TAX-469, E-CTL-TRADE-446 | Margin then discount order |
| TRD-R-107 | E-CTL-TRADE-448, E-CTL-TRADE-049, E-CTL-TRADE-050, E-CTL-TRADE-051, E-CTL-TRADE-198, E-ACC-PRICE-TAX-510 | Internal customer priced at cost |
| TRD-R-108 | E-ACC-PRICE-TAX-511, E-ACC-PRICE-TAX-276, E-ACC-PRICE-TAX-277, E-CTL-TRADE-479 | Mapped return carries no rules |
| TRD-R-109 | E-ACC-PRICE-TAX-243, E-ACC-PRICE-TAX-245, E-ACC-PRICE-TAX-246, E-ACC-PRICE-TAX-247, E-ACC-PRICE-TAX-248, E-ACC-PRICE-TAX-252, E-ACC-PRICE-TAX-253 | Rule without direction refused |
| TRD-R-110 | E-ACC-PRICE-TAX-244, E-ACC-PRICE-TAX-249, E-ACC-PRICE-TAX-250, E-ACC-PRICE-TAX-251, E-ACC-PRICE-TAX-254, E-ACC-PRICE-TAX-255, E-ACC-PRICE-TAX-257, E-ACC-PRICE-TAX-258, E-ACC-PRICE-TAX-261, E-ACC-PRICE-TAX-263, E-ACC-PRICE-TAX-264, E-ACC-PRICE-TAX-265, E-ACC-PRICE-TAX-266, E-ACC-PRICE-TAX-267 | Reversed quantity bounds refused |
| TRD-R-111 | E-ACC-PRICE-TAX-256, E-ACC-PRICE-TAX-259, E-ACC-PRICE-TAX-260, E-ACC-PRICE-TAX-262 | Product rule with no gift becomes same item |
| TRD-R-112 | E-ACC-PRICE-TAX-275, E-ACC-PRICE-TAX-301, E-ACC-PRICE-TAX-302, E-ACC-PRICE-TAX-305, E-ACC-PRICE-TAX-306, E-ACC-PRICE-TAX-307, E-ACC-PRICE-TAX-308, E-ACC-PRICE-TAX-309, E-ACC-PRICE-TAX-310, E-ACC-PRICE-TAX-311, E-ACC-PRICE-TAX-326 | Group rule found through ancestor group |
| TRD-R-113 | E-ACC-PRICE-TAX-304, E-ACC-PRICE-TAX-498 | Failing condition drops the rule silently |
| TRD-R-114 | E-ACC-PRICE-TAX-312, E-ACC-PRICE-TAX-316, E-ACC-PRICE-TAX-317, E-ACC-PRICE-TAX-318, E-ACC-PRICE-TAX-321, E-ACC-PRICE-TAX-322, E-ACC-PRICE-TAX-323, E-ACC-PRICE-TAX-324, E-ACC-PRICE-TAX-325 | Band boundary with unit factor |
| TRD-R-115 | E-ACC-PRICE-TAX-313 | Within tolerance shows suggestion only |
| TRD-R-116 | E-ACC-PRICE-TAX-314, E-ACC-PRICE-TAX-315 | Equal priority tie blocks pricing |
| TRD-R-117 | E-ACC-PRICE-TAX-303 | Two stackable discounts combine |
| TRD-R-118 | E-ACC-PRICE-TAX-284, E-ACC-PRICE-TAX-286 | Rate rule then margin then discount |
| TRD-R-119 | E-ACC-PRICE-TAX-287, E-ACC-PRICE-TAX-290, E-ACC-PRICE-TAX-291, E-ACC-PRICE-TAX-292, E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-294, E-ACC-PRICE-TAX-295, E-ACC-PRICE-TAX-465 | Amount rule in other currency applied as typed |
| TRD-R-120 | E-ACC-PRICE-TAX-280, E-ACC-PRICE-TAX-281, E-ACC-PRICE-TAX-282, E-ACC-PRICE-TAX-283, E-ACC-PRICE-TAX-288, E-ACC-PRICE-TAX-289, E-ACC-PRICE-TAX-296, E-ACC-PRICE-TAX-297, E-ACC-PRICE-TAX-298, E-ACC-PRICE-TAX-299, E-ACC-PRICE-TAX-466 | Removed coupon rule without base price |
| TRD-R-121 | E-ACC-PRICE-TAX-295, E-ACC-PRICE-TAX-467 | Higher rate only warns |
| TRD-R-122 | E-ACC-PRICE-TAX-339, E-ACC-PRICE-TAX-340, E-ACC-PRICE-TAX-341, E-ACC-PRICE-TAX-342, E-CTL-TRADE-447, E-ACC-PRICE-TAX-466 | 35 units, 1 free per 10 |
| TRD-R-123 | E-ACC-PRICE-TAX-327, E-ACC-PRICE-TAX-328, E-ACC-PRICE-TAX-329, E-ACC-PRICE-TAX-330, E-ACC-PRICE-TAX-331, E-ACC-PRICE-TAX-332, E-ACC-PRICE-TAX-333, E-ACC-PRICE-TAX-335, E-ACC-PRICE-TAX-336, E-ACC-PRICE-TAX-337 | Later transaction rule overwrites earlier |
| TRD-R-124 | E-ACC-PRICE-TAX-221, E-ACC-PRICE-TAX-222, E-ACC-PRICE-TAX-223, E-ACC-PRICE-TAX-224, E-ACC-PRICE-TAX-225, E-ACC-PRICE-TAX-226, E-ACC-PRICE-TAX-227, E-ACC-PRICE-TAX-234 | Overlapping slabs refused |
| TRD-R-125 | E-ACC-PRICE-TAX-228, E-ACC-PRICE-TAX-229, E-ACC-PRICE-TAX-230, E-ACC-PRICE-TAX-231, E-ACC-PRICE-TAX-232, E-ACC-PRICE-TAX-235, E-ACC-PRICE-TAX-236, E-ACC-PRICE-TAX-237, E-ACC-PRICE-TAX-238, E-ACC-PRICE-TAX-239, E-ACC-PRICE-TAX-240, E-ACC-PRICE-TAX-241, E-ACC-PRICE-TAX-242 | Removing a used slab disables its rule |
| TRD-R-126 | E-ACC-PRICE-TAX-131, E-ACC-PRICE-TAX-132, E-ACC-PRICE-TAX-133, E-ACC-PRICE-TAX-134, E-ACC-PRICE-TAX-135, E-ACC-PRICE-TAX-136 | Gift card without customer refused |
| TRD-R-127 | E-ACC-PRICE-TAX-344, E-ACC-PRICE-TAX-345, E-ACC-PRICE-TAX-346, E-ACC-PRICE-TAX-347, E-ACC-PRICE-TAX-348, E-ACC-PRICE-TAX-349, E-ACC-PRICE-TAX-350, E-ACC-PRICE-TAX-470 | Coupon at maximum refused; cancel restores |
| TRD-R-128 | E-ACC-PRICE-TAX-149, E-ACC-PRICE-TAX-152, E-ACC-PRICE-TAX-495, E-ACC-PRICE-TAX-496 | Two eligible programmes prompt choice |
| TRD-R-129 | E-ACC-PRICE-TAX-147, E-ACC-PRICE-TAX-148, E-ACC-PRICE-TAX-150, E-ACC-PRICE-TAX-151, E-ACC-PRICE-TAX-153, E-ACC-PRICE-TAX-154 | Redeemed lots reduce balance |
| TRD-R-130 | E-ACC-PRICE-TAX-155, E-ACC-PRICE-TAX-156, E-ACC-PRICE-TAX-157, E-ACC-PRICE-TAX-158, E-ACC-PRICE-TAX-159, E-ACC-PRICE-TAX-160, E-ACC-PRICE-TAX-161, E-ACC-PRICE-TAX-519 | Redemption above total refused |
| TRD-R-131 | E-ACC-PRICE-TAX-351, E-ACC-PRICE-TAX-352, E-ACC-PRICE-TAX-353, E-ACC-PRICE-TAX-354, E-ACC-PRICE-TAX-355, E-ACC-PRICE-TAX-159 | Return recalculates earnings |
| TRD-R-132 | E-ACC-PRICE-TAX-191, E-ACC-PRICE-TAX-192, E-ACC-PRICE-TAX-193, E-ACC-PRICE-TAX-194, E-ACC-PRICE-TAX-195, E-ACC-PRICE-TAX-196, E-ACC-PRICE-TAX-197 | Two open bands refused |
| TRD-R-133 | E-ACC-PRICE-TAX-198, E-ACC-PRICE-TAX-199, E-ACC-PRICE-TAX-200, E-ACC-PRICE-TAX-201, E-ACC-PRICE-TAX-202, E-ACC-PRICE-TAX-462, E-ACC-PRICE-TAX-521, E-CTL-TRADE-449 | First band wins on shared endpoint |
| TRD-R-134 | E-ACC-PRICE-TAX-184, E-ACC-PRICE-TAX-185, E-ACC-PRICE-TAX-186, E-ACC-PRICE-TAX-187, E-ACC-PRICE-TAX-188, E-ACC-PRICE-TAX-189, E-ACC-PRICE-TAX-190 | Previous-row reference in first row refused |
| TRD-R-135 | E-ACC-PRICE-TAX-138, E-ACC-PRICE-TAX-179, E-ACC-PRICE-TAX-181, E-ACC-PRICE-TAX-182, E-ACC-PRICE-TAX-183 | Second default clears the first |
| TRD-R-136 | E-ACC-PRICE-TAX-139, E-ACC-PRICE-TAX-140, E-ACC-PRICE-TAX-141, E-ACC-PRICE-TAX-142, E-ACC-PRICE-TAX-143 | Group account refused |
| TRD-R-137 | E-ACC-PRICE-TAX-207, E-ACC-PRICE-TAX-208, E-ACC-PRICE-TAX-209, E-ACC-PRICE-TAX-210, E-ACC-PRICE-TAX-214, E-ACC-PRICE-TAX-215, E-ACC-PRICE-TAX-216, E-ACC-PRICE-TAX-217, E-ACC-PRICE-TAX-218, E-ACC-PRICE-TAX-219, E-ACC-PRICE-TAX-220, E-ACC-PRICE-TAX-447, E-ACC-PRICE-TAX-448 | Most specific tax rule wins |
| TRD-R-138 | E-ACC-PRICE-TAX-442, E-ACC-PRICE-TAX-443, E-ACC-PRICE-TAX-444, E-ACC-PRICE-TAX-445, E-ACC-PRICE-TAX-446, E-ACC-PRICE-TAX-516, E-CTL-TRADE-171, E-CTL-TRADE-022, E-CTL-TRADE-471, E-CTL-TRADE-474 | Existing tax rows untouched |
| TRD-R-139 | E-ACC-PRICE-TAX-449, E-ACC-PRICE-TAX-450, E-ACC-PRICE-TAX-451, E-ACC-PRICE-TAX-452, E-ACC-PRICE-TAX-453, E-ACC-PRICE-TAX-454, E-CTL-TRADE-472 | Rate band inclusive at both ends |
| TRD-R-140 | E-ACC-PRICE-TAX-456, E-ACC-PRICE-TAX-457, E-ACC-PRICE-TAX-458, E-ACC-PRICE-TAX-459, E-ACC-PRICE-TAX-460, E-ACC-PRICE-TAX-461, E-ACC-PRICE-TAX-455 | Actual charge remainder on last row |
| TRD-R-141 | E-ACC-PRICE-TAX-492, E-ACC-PRICE-TAX-493, E-CTL-TRADE-025, E-CTL-TRADE-026, E-CTL-TRADE-027 | Valuation row converted to total |
| TRD-R-142 | E-ACC-PRICE-TAX-359, E-ACC-PRICE-TAX-360, E-ACC-PRICE-TAX-361, E-ACC-PRICE-TAX-362, E-ACC-PRICE-TAX-363, E-ACC-PRICE-TAX-364, E-ACC-PRICE-TAX-365, E-ACC-PRICE-TAX-368 | Overlapping rate rows refused |
| TRD-R-143 | E-ACC-PRICE-TAX-413, E-ACC-PRICE-TAX-417, E-ACC-PRICE-TAX-423, E-ACC-PRICE-TAX-426, E-ACC-PRICE-TAX-428, E-ACC-PRICE-TAX-514 | Opening entry skips withholding |
| TRD-R-144 | E-ACC-PRICE-TAX-418, E-ACC-PRICE-TAX-419, E-ACC-PRICE-TAX-424, E-ACC-PRICE-TAX-429 | Gross basis includes other taxes |
| TRD-R-145 | E-ACC-PRICE-TAX-394, E-ACC-PRICE-TAX-395, E-ACC-PRICE-TAX-396 | Exactly at required amount passes |
| TRD-R-146 | E-ACC-PRICE-TAX-391, E-ACC-PRICE-TAX-392, E-ACC-PRICE-TAX-397 | Excess-only exemption recorded |
| TRD-R-147 | E-ACC-PRICE-TAX-398, E-ACC-PRICE-TAX-399, E-ACC-PRICE-TAX-400, E-ACC-PRICE-TAX-401, E-ACC-PRICE-TAX-402, E-ACC-PRICE-TAX-403 | Old shortfall collected on current voucher |
| TRD-R-148 | E-ACC-PRICE-TAX-369, E-ACC-PRICE-TAX-370, E-ACC-PRICE-TAX-371, E-ACC-PRICE-TAX-404, E-ACC-PRICE-TAX-405, E-ACC-PRICE-TAX-406, E-ACC-PRICE-TAX-486, E-ACC-PRICE-TAX-487, E-ACC-PRICE-TAX-488, E-ACC-PRICE-TAX-489, E-ACC-PRICE-TAX-490, E-ACC-PRICE-TAX-491 | Capacity split across certificate and regular rate |
| TRD-R-149 | E-ACC-PRICE-TAX-385, E-ACC-PRICE-TAX-388, E-ACC-PRICE-TAX-389, E-ACC-PRICE-TAX-390, E-ACC-PRICE-TAX-407, E-ACC-PRICE-TAX-408, E-ACC-PRICE-TAX-409, E-ACC-PRICE-TAX-410, E-ACC-PRICE-TAX-411, E-ACC-PRICE-TAX-412, E-ACC-PRICE-TAX-414, E-ACC-PRICE-TAX-415, E-ACC-PRICE-TAX-416, E-ACC-PRICE-TAX-420, E-ACC-PRICE-TAX-421, E-ACC-PRICE-TAX-422, E-ACC-PRICE-TAX-425 | Whole-unit rounding when flagged |
| TRD-R-150 | E-ACC-PRICE-TAX-427, E-ACC-PRICE-TAX-430, E-ACC-PRICE-TAX-431, E-ACC-PRICE-TAX-432, E-ACC-PRICE-TAX-433, E-ACC-PRICE-TAX-434, E-ACC-PRICE-TAX-435, E-ACC-PRICE-TAX-436 | Two parties in one journal refused |
| TRD-R-151 | E-ACC-PRICE-TAX-372, E-ACC-PRICE-TAX-373, E-ACC-PRICE-TAX-374, E-ACC-PRICE-TAX-375, E-ACC-PRICE-TAX-376, E-ACC-PRICE-TAX-377, E-ACC-PRICE-TAX-378, E-ACC-PRICE-TAX-379, E-ACC-PRICE-TAX-380, E-ACC-PRICE-TAX-381, E-ACC-PRICE-TAX-382, E-ACC-PRICE-TAX-383, E-ACC-PRICE-TAX-384, E-ACC-PRICE-TAX-386, E-ACC-PRICE-TAX-387 | Difference of 0.5 accepted, 0.51 refused |
