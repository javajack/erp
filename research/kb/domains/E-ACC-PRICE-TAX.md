# Pricing, promotions, taxes and withholding

## Purpose and scope

This chapter describes the ERPNext version 16 snapshot at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. It follows a transaction from price selection through gifts, discounts, freight, taxes, points and withholding to cancellation. The rules also describe the places where shared transaction controllers, the framework or a regional extension determine the result.

Three distinctions matter throughout. A promotion can create many pricing rules. A tax rule selects a template, while a charge row determines how much tax to calculate. A withholding entry can link two different vouchers, so the document that supplies the taxable value can differ from the document that takes the tax. See E-ACC-PRICE-TAX-238, E-ACC-PRICE-TAX-220 and E-ACC-PRICE-TAX-373.

## Entities

The last column points to the field definitions, conditional requirements, naming and role grants. A field without an unconditional or conditional requirement in those rules is optional in the definition. Server validation and form events can impose further constraints. A child follows its parent’s document status even where the row stores its own business status.

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Applicable On Account | Account affected by a dimension filter | Account, mandatory flag | Accounting Dimension Filter, Account | Child, no submission, tracked | E-ACC-PRICE-TAX-001–E-ACC-PRICE-TAX-002 |
| Campaign Item | Campaign eligible for a promotion | Campaign link | Promotional Scheme, UTM Campaign | Child, no submission, tracked | E-ACC-PRICE-TAX-003–E-ACC-PRICE-TAX-004 |
| Coupon Code | Redeemable code for a promotion or customer gift | Code, type, dates, limit, used count | Customer, Pricing Rule, original Coupon Code | Independent, no submission, tracked, importable | E-ACC-PRICE-TAX-005–E-ACC-PRICE-TAX-009 |
| Item Tax Template | Company-specific item tax treatment | Title, disabled flag, tax rows | Company, Item Tax Template Detail | Independent, no submission, renameable, tracked, importable | E-ACC-PRICE-TAX-010–E-ACC-PRICE-TAX-012 |
| Item Tax Template Detail | Override or exclusion for a tax head | Rate, exclusion flag | Item Tax Template, Account | Child, no submission, tracked | E-ACC-PRICE-TAX-013–E-ACC-PRICE-TAX-014 |
| Loyalty Point Entry | An earning or a negative redemption against an earning | Signed points, purchase value, posting and expiry dates, tier | Customer, program, invoice, original entry | Independent, no submission, tracked | E-ACC-PRICE-TAX-015–E-ACC-PRICE-TAX-019 |
| Loyalty Point Entry Redemption | Redemption detail structure | Invoice text, date, points | Sales invoice identity is stored as data | Child, no submission, tracked | E-ACC-PRICE-TAX-020–E-ACC-PRICE-TAX-021 |
| Loyalty Program | Enrollment, earning and redemption policy | Dates, conversion factor, expiry, automatic enrollment | Company, customer group, territory, collection tiers, expense account and cost center | Independent, no submission, tracked | E-ACC-PRICE-TAX-022–E-ACC-PRICE-TAX-026 |
| Loyalty Program Collection | Threshold for reaching a tier | Tier name, minimum spend, collection factor | Loyalty Program | Child, no submission, tracked | E-ACC-PRICE-TAX-027–E-ACC-PRICE-TAX-028 |
| Pricing Rule | Price, margin, discount or gift policy | Scope, direction, limits, priority, validity, condition and benefit | Party, price list, stock dimensions and source scheme | Independent, no submission, renameable, importable | E-ACC-PRICE-TAX-029–E-ACC-PRICE-TAX-044 |
| Pricing Rule Brand | Brand selection for a price or scheme | Brand and unit | Brand, unit of measure | Child, no submission, tracked | E-ACC-PRICE-TAX-045–E-ACC-PRICE-TAX-046 |
| Pricing Rule Detail | Evidence of an applied rule on a transaction | Rule, item, child name, applied flag | Pricing Rule and optional item row | Child, no submission, tracked | E-ACC-PRICE-TAX-047–E-ACC-PRICE-TAX-049 |
| Pricing Rule Item Code | Individual item selection | Code and unit | Item, unit of measure | Child, no submission, tracked | E-ACC-PRICE-TAX-050–E-ACC-PRICE-TAX-051 |
| Pricing Rule Item Group | Group selection | Group and unit | Item Group, unit of measure | Child, no submission, tracked | E-ACC-PRICE-TAX-052–E-ACC-PRICE-TAX-053 |
| Promotional Scheme | Policy that generates pricing rules | Scope, applicability lists, dates, direction, slabs | Item, group, brand, party dimensions and generated rules | Independent, no submission, renameable, tracked, importable | E-ACC-PRICE-TAX-054–E-ACC-PRICE-TAX-061 |
| Promotional Scheme Price Discount | Monetary benefit band | Quantity and value bounds, rate or discount, priority, stacking | Scheme, price list and warehouse | Child, no submission | E-ACC-PRICE-TAX-062–E-ACC-PRICE-TAX-066 |
| Promotional Scheme Product Discount | Gift benefit band | Bounds, gift, quantity, unit, recursion, rounding | Scheme, Item, warehouse | Child, no submission | E-ACC-PRICE-TAX-067–E-ACC-PRICE-TAX-071 |
| Purchase Taxes and Charges | Purchase charge or valuation component | Basis, direction, category, reference, tax and base amounts | Purchase template or voucher, Account, Cost Center | Child, no submission, tracked | E-ACC-PRICE-TAX-072–E-ACC-PRICE-TAX-077 |
| Purchase Taxes and Charges Template | Reusable purchase charge sequence | Title, default and disabled flags, ordered rows | Company, Tax Category, purchase charges | Independent, no submission, renameable, tracked, importable | E-ACC-PRICE-TAX-078–E-ACC-PRICE-TAX-081 |
| Sales Taxes and Charges | Sales charge component | Basis, reference, inclusion, tax and base amounts | Sales template or voucher, Account, Cost Center | Child, no submission | E-ACC-PRICE-TAX-082–E-ACC-PRICE-TAX-087 |
| Sales Taxes and Charges Template | Reusable sales charge sequence | Title, default and disabled flags, ordered rows | Company, Tax Category, sales charges | Independent, no submission, renameable, tracked, importable | E-ACC-PRICE-TAX-088–E-ACC-PRICE-TAX-091 |
| Shipping Rule | Freight policy | Label, direction, basis, amount, restrictions | Company, Account, Cost Center, Project and bands | Independent, no submission, importable | E-ACC-PRICE-TAX-092–E-ACC-PRICE-TAX-096 |
| Shipping Rule Condition | Freight band | Lower and upper bounds, shipping amount | Shipping Rule | Child, no submission | E-ACC-PRICE-TAX-097–E-ACC-PRICE-TAX-098 |
| Shipping Rule Country | Destination restriction | Country | Shipping Rule, Country | Child, no submission | E-ACC-PRICE-TAX-099–E-ACC-PRICE-TAX-100 |
| South Africa VAT Account | VAT account selection | Account | South Africa VAT Settings, Account | Child, no submission, tracked | E-ACC-PRICE-TAX-101–E-ACC-PRICE-TAX-102 |
| Tax Category | Tax classification used for matching | Title and disabled flag | Tax rules, template and party or address selection | Independent, no submission, renameable, tracked | E-ACC-PRICE-TAX-103–E-ACC-PRICE-TAX-105 |
| Tax Rule | Conditional choice of a transaction tax template | Direction, dates, priority, location and shopping cart flag | Parties, items, groups, category and sales or purchase template | Independent, no submission, renameable, importable | E-ACC-PRICE-TAX-106–E-ACC-PRICE-TAX-112 |
| Tax Withholding Account | Company-specific withholding destination | Company and account | Tax Withholding Category, Account | Child, no submission, tracked | E-ACC-PRICE-TAX-113–E-ACC-PRICE-TAX-114 |
| Tax Withholding Category | Withholding policy | Threshold switches, basis, whole-unit rounding, excess flag | Rate periods, company account mappings and certificates | Independent, no submission, renameable, tracked, importable | E-ACC-PRICE-TAX-115–E-ACC-PRICE-TAX-118 |
| Tax Withholding Entry | A taxable amount, its deduction or collection, and links between them | Signed amounts, rate, status, reason, dates, currency and conversion | Parent voucher, taxable and withholding vouchers, category, group, party and certificate | Child, no submission, renameable | E-ACC-PRICE-TAX-119–E-ACC-PRICE-TAX-124 |
| Tax Withholding Group | Grouping key for period selection | Group name | Tax Withholding Rate and voucher group | Independent, no submission, renameable | E-ACC-PRICE-TAX-125–E-ACC-PRICE-TAX-127 |
| Tax Withholding Rate | Dated percentage and thresholds | Start, end, percentage, single and cumulative limits | Tax Withholding Category and optional group | Child, no submission, tracked | E-ACC-PRICE-TAX-128–E-ACC-PRICE-TAX-130 |

The dimension and VAT account tables also have parent requirements in E-ACC-PRICE-TAX-500–E-ACC-PRICE-TAX-501. The invoice redemption flow writes negative Loyalty Point Entry records referencing earnings. The separate Loyalty Point Entry Redemption definition alone does not establish a second posting path (E-ACC-PRICE-TAX-020–E-ACC-PRICE-TAX-021, E-ACC-PRICE-TAX-353).

## Lifecycle and states

**Configuration.** Coupon names come from the trimmed name, while the redemption code has separate generation and uniqueness rules (E-ACC-PRICE-TAX-131–E-ACC-PRICE-TAX-136). Company-qualified template names use the company abbreviation (E-ACC-PRICE-TAX-138, E-ACC-PRICE-TAX-179). A default template displaces other defaults for the same company and template type. Disabling the current default fails. Removing its default flag does not select a replacement (E-ACC-PRICE-TAX-181–E-ACC-PRICE-TAX-183).

**Generated rules.** A scheme save validates, removes obsolete applicability, retires missing slabs and regenerates the remaining rules. An applicability change affecting live transaction details fails. A removed slab whose rule is still linked can instead leave a disabled rule, including when the link is on a cancelled transaction. Deleting the entire scheme requests deletion of its rules without this fallback (E-ACC-PRICE-TAX-228–E-ACC-PRICE-TAX-242).

**Transaction history.** Saving can replace previously selected rules. Submission can reuse a saved item selection only if the matched row and all tested header values are unchanged (E-ACC-PRICE-TAX-280). A mapped return starts with pricing disabled and tracking empty. Internal transfers also turn off pricing and clear existing inclusive tax flags (E-ACC-PRICE-TAX-510–E-ACC-PRICE-TAX-511). A purchase amendment, return, mapped document or automatic repeat may inherit a legacy tax exception through the source account (E-ACC-PRICE-TAX-492–E-ACC-PRICE-TAX-493).

**Withholding.** A supplied truthy status survives the initial processing pass. Otherwise the first applicable row below decides the result. On cancellation the controller repairs the counterpart before deriving the cancelled child’s status again (E-ACC-PRICE-TAX-372, E-ACC-PRICE-TAX-381–E-ACC-PRICE-TAX-387, E-ACC-PRICE-TAX-389).

| Event or condition | Result | Rules |
|---|---|---|
| The parent has cancelled status. | The derived status is `Cancelled`, but the cancel hook does not save it back, so the stored status can stay as before while `docstatus` is 2. | E-ACC-PRICE-TAX-372, E-ACC-PRICE-TAX-523 |
| There is no withholding name and no reason. | The child is `Under Withheld`, even before checking the taxable link. | E-ACC-PRICE-TAX-372 |
| There is no taxable name after the preceding tests. | The child is `Over Withheld`. | E-ACC-PRICE-TAX-372 |
| Both sides are resolved or the reason covers absent withholding with a taxable link. | The child is `Settled`. Only settled children trigger historical matching at submission. | E-ACC-PRICE-TAX-372, E-ACC-PRICE-TAX-375 |
| A submitted adjustment consumes a historical amount. | The matched historical amount becomes `Duplicate`. A partial match leaves the remaining balance open on the old row. | E-ACC-PRICE-TAX-376–E-ACC-PRICE-TAX-380 |
| Cancellation removes a settlement against another taxable document. | Clear its withholding reference and amount and reopen the matching taxable rows. | E-ACC-PRICE-TAX-381 |
| Cancellation removes a settlement against another withholding document. | Restore the outstanding withholding side for nonnegative amounts. Negative return rows restore the historical self-link and can also create open taxable copies. | E-ACC-PRICE-TAX-382–E-ACC-PRICE-TAX-384 |

## Main flows

### Configure a promotion and calculate the selling or buying price

1. Choose scope and direction. Populate the matching scope table and any selected party list. Compare enabled slabs across both tables unless the scheme is disabled or transaction-wide. Ranges touching at one boundary overlap. Priority, joint stacking permission, distinct warehouse branches or compatible list separation can distinguish slabs (E-ACC-PRICE-TAX-221–E-ACC-PRICE-TAX-227).
2. Expand price slabs before gift slabs, once per selected party value or once without a restriction. Carry the scheme and slab identities forward. Validate every generated Pricing Rule, including direct-price sign, item discount ceilings and the restrictions on recursive gifts (E-ACC-PRICE-TAX-231–E-ACC-PRICE-TAX-267).
3. Authorize client requests before processing their rows. Resolve party and price-list compatibility, including the internal-party and linked-return exceptions. For a server save, build a separate context for each coded item, using the parent’s identity and the row’s child identity (E-ACC-PRICE-TAX-268–E-ACC-PRICE-TAX-279, E-ACC-PRICE-TAX-512–E-ACC-PRICE-TAX-515).
4. Search item code, item group and brand in order. Filter coupon and expression eligibility before deciding whether to continue. A first candidate with priority enabled or a set that can all stack allows further scopes. Ordinary candidates stop expansion. Group matching follows ancestors, while expansion for a basket or history can follow descendants (E-ACC-PRICE-TAX-301–E-ACC-PRICE-TAX-312, E-ACC-PRICE-TAX-321–E-ACC-PRICE-TAX-326, E-ACC-PRICE-TAX-343).
5. Test quantity and amount. Stacking evaluates each rule separately and applies survivors by increasing numeric priority. A single-winner search prefers matching currency, then maximum nonzero priority, then an exact list among percentage-only ties. A shopping cart takes the first remaining candidate. Other unresolved ties fail (E-ACC-PRICE-TAX-303, E-ACC-PRICE-TAX-313–E-ACC-PRICE-TAX-318).
6. Apply direct rates, margins and discounts in that order. Record the selected rules even for a validation-only result. Recover the underlying item price if a rate rule disappears. Keep a manually entered rate where the final rate policy permits it (E-ACC-PRICE-TAX-281–E-ACC-PRICE-TAX-299, E-ACC-PRICE-TAX-356–E-ACC-PRICE-TAX-358, E-ACC-PRICE-TAX-463–E-ACC-PRICE-TAX-469).
7. Match gifts by item and rule. Reuse the first corresponding free row. Remove obsolete gifts only after accounting for rules still in use. Evaluate transaction-wide rules separately using total quantity and total, leave a user-edited header discount alone and recheck payment schedules if the grand total changes (E-ACC-PRICE-TAX-327–E-ACC-PRICE-TAX-343, E-ACC-PRICE-TAX-466). An existing free row is overwritten even when the rule does not enforce the gift quantity (E-ACC-PRICE-TAX-342).
8. Transaction-wide rules are simpler than item rules. They have no priority or conflict resolution and no currency comparison, so a later candidate overwrites an earlier one. A gift rule is added without the coupon-only or validation-only test (E-ACC-PRICE-TAX-329, E-ACC-PRICE-TAX-330).

### Redeem a coupon or loyalty points

On a Sales Invoice the loyalty amount is first written before totals are calculated, with no balance or ceiling check, so that the totals can count it as paid. The full checks run later in the same validation (E-ACC-PRICE-TAX-519, E-ACC-PRICE-TAX-157–E-ACC-PRICE-TAX-161).

1. Resolve the customer, including indirect quotation parties. Check gift ownership, today's date and remaining uses. Orders and qualifying invoices increment the count on submission and decrement it on cancellation. Fully linked partial invoices for the same customer, company and coupon can rely on the order’s use. Returns, debit notes and consolidated invoices skip invoice consumption (E-ACC-PRICE-TAX-344–E-ACC-PRICE-TAX-350, E-ACC-PRICE-TAX-470).
2. The customer can enroll automatically when precisely one current program matches its group and territory. An existing selection survives. Verify the program company, the point balance at the applicable date and the redemption value against the selected invoice total (E-ACC-PRICE-TAX-149–E-ACC-PRICE-TAX-161, E-ACC-PRICE-TAX-495–E-ACC-PRICE-TAX-497). A POS Invoice and a Sales Order are checked against the balance as of today. A back-dated redemption can pass even though later documents have spent the same points (E-ACC-PRICE-TAX-157, E-ACC-PRICE-TAX-159).
3. For an eligible invoice, choose the tier including the current purchase and expired history. Deduct linked returns from the earning basis and record the resulting lot. Spending creates a negative entry against each consumed lot in expiry order. A linked return rebuilds the original earning on both submission and cancellation. Redemption against the first earning found can block deletion (E-ACC-PRICE-TAX-351–E-ACC-PRICE-TAX-355).

### Choose a tax template and price freight

1. Resolve party or profile category, then any preferred address category. A public party lookup checks rights to party and addresses. Internal tax selection uses an address helper without those public checks. Explicit address mode does not fill in the other missing address (E-ACC-PRICE-TAX-211–E-ACC-PRICE-TAX-215, E-ACC-PRICE-TAX-447–E-ACC-PRICE-TAX-448).
2. Apply inclusive date limits, ancestor group tests and exact category matching. Ordinary blank fields can match broadly. Rank by the count of populated matching dimensions and then by descending priority. If the selected template is disabled, this lookup ends without trying the runner-up (E-ACC-PRICE-TAX-216–E-ACC-PRICE-TAX-220).
3. Load ordered charge rows according to the caller and settings. Look up item exceptions before group exceptions. Prefer the latest eligible start, then a positive upper rate bound, retaining ties within the same parent and category. Preserve a still-valid selection under the rules for the current category. Validate changes and remove a seller’s template when it belongs to another company (E-ACC-PRICE-TAX-442–E-ACC-PRICE-TAX-455).
4. Compute each charge in table order across items. Recompute for discounts, correct item template selection if necessary and apply shipping after that pass. Freight uses the first eligible stored band, even though validation constructs a sorted copy. An open upper bound matches without testing its lower bound. Replace only the last matching freight charge, or append an actual charge, and recalculate (E-ACC-PRICE-TAX-191–E-ACC-PRICE-TAX-202, E-ACC-PRICE-TAX-452, E-ACC-PRICE-TAX-456–E-ACC-PRICE-TAX-462). The totals pass skips freight on point-of-sale documents. The on-demand method, run when the user picks a rule or the net weight is recomputed, has no such exemption (E-ACC-PRICE-TAX-521).

### Establish and settle withholding

1. Resolve the category and party for each invoice, payment or journal. The company selects an account. The group and posting date select the first inclusive rate row in stored order. Adjacent rows may share a day. Determine tax identity and supplier certificate availability before accumulating taxable values (E-ACC-PRICE-TAX-359–E-ACC-PRICE-TAX-371, E-ACC-PRICE-TAX-417–E-ACC-PRICE-TAX-419, E-ACC-PRICE-TAX-423–E-ACC-PRICE-TAX-429, E-ACC-PRICE-TAX-514).
2. Clear stale marked taxes where required. Manual mode retains the supplied withholding table. Automatic mode rebuilds it after evaluating each category’s thresholds. A below-threshold taxable entry remains available for later collection. Excess-only categories can produce a separate exempt portion (E-ACC-PRICE-TAX-385–E-ACC-PRICE-TAX-398, E-ACC-PRICE-TAX-413).
3. For invoices and journals put the current taxable row first. Load historical open amounts for the exact party. Give linked advances precedence, adjusting only the available withholding by the allocated fraction. A payment starts with its own over-withheld amount and bypasses threshold and history lookup (E-ACC-PRICE-TAX-398–E-ACC-PRICE-TAX-403, E-ACC-PRICE-TAX-423–E-ACC-PRICE-TAX-425).
4. Offset the fronts of the two queues at the withholding side’s rate. Preserve only the pairs involving this voucher. Consume certificate capacity next or, for linked returns, reverse the original certificate portions at their own rates. Process remaining taxable amounts before remaining over-withheld amounts (E-ACC-PRICE-TAX-402–E-ACC-PRICE-TAX-411).
5. Aggregate by category and account using the withholding name. Update or create marked tax rows, distribute the item detail and remove zero rows. A journal adjusts the party and the withholding account instead. Validate both document links and the amount after updating the parent (E-ACC-PRICE-TAX-373–E-ACC-PRICE-TAX-374, E-ACC-PRICE-TAX-389, E-ACC-PRICE-TAX-412–E-ACC-PRICE-TAX-422, E-ACC-PRICE-TAX-430–E-ACC-PRICE-TAX-436).
6. At submission match settled adjustments to submitted historical rows. Split partial matches, reindex affected parents and refuse an unmatched remainder. Payments adjust before ledger creation and journals after it. Outside test mode the rows inserted by a split are stored as drafts, so later searches for open amounts do not see them (E-ACC-PRICE-TAX-522). On cancellation restore historical links and reverse the voucher in the parent-specific order (E-ACC-PRICE-TAX-375–E-ACC-PRICE-TAX-387, E-ACC-PRICE-TAX-480–E-ACC-PRICE-TAX-481).

## Calculations

### Pricing and points

- For an ordinary row, compare stock quantity and transaction quantity multiplied by list price against the rule bands. Convert limits using the rule unit factor and round both sides of each comparison independently to nine places. Equal transaction and rule units can cancel scaling for amount after quantity succeeds. Both boundaries are inclusive and a zero upper bound is open (E-ACC-PRICE-TAX-312, E-ACC-PRICE-TAX-316–E-ACC-PRICE-TAX-318).
- Mixed conditions aggregate matching nonfree rows. Cumulative pricing adds submitted stock quantities and amounts subject to the rule’s dates and party scope. For mixed history, a zero summed historical quantity suppresses both supplements. The query can count a previously submitted version of the current voucher (E-ACC-PRICE-TAX-321–E-ACC-PRICE-TAX-326).
- A monetary margin adds directly to the base. A percentage margin multiplies the rate by one plus the percentage divided by 100. Convert mixed margin types to money before stacking. For each percentage discount, multiply the margin-inclusive price by the percentage divided by 100. Subtract accumulated discounts from that base first only for successive calculation. A flat discount can make the result amount-only. The final rate uses the row’s rate precision (E-ACC-PRICE-TAX-290–E-ACC-PRICE-TAX-295, E-ACC-PRICE-TAX-468–E-ACC-PRICE-TAX-469). A flat discount amount and a gift price are never converted between currencies (E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-329, E-ACC-PRICE-TAX-341).
- Recursive gifts use eligible nonfree quantity less the offset. For a positive remainder multiply the base gift by the number of intervals, flooring the interval count only if requested. A nonzero offset equal to minimum quantity can supply an additional base gift. Suppress zero results (E-ACC-PRICE-TAX-339–E-ACC-PRICE-TAX-342).
- Points earned equal the truncated quotient of eligible spend and the effective collection factor, which defaults to one. Spend starts from grand total less the integer-converted redemption value. Only the earning calculation also deducts the absolute sum of submitted return totals. Redemption value is points times the program conversion factor. Zero expiry duration produces an expiry of 9999-12-31 (E-ACC-PRICE-TAX-150–E-ACC-PRICE-TAX-161, E-ACC-PRICE-TAX-351–E-ACC-PRICE-TAX-353). The recorded spending used to pick a tier also includes the invoice total stored on each redemption entry, so redeeming raises it (E-ACC-PRICE-TAX-150).

### Charges and withholding

- Freight uses a fixed amount, company-currency net total or net weight. Divide a foreign-currency charge by the document conversion rate and round to two places. A zero result still reaches the charge update (E-ACC-PRICE-TAX-199–E-ACC-PRICE-TAX-202).
- A fixed charge is apportioned by eligible net value. The last eligible item absorbs the remainder. When none qualifies the last row can receive it. An exclusion differs from a numeric zero. Net or previous-row bases use a percentage, while a quantity charge multiplies quantity directly by rate. Prior-row references are one-based (E-ACC-PRICE-TAX-455–E-ACC-PRICE-TAX-459).
- For running totals, valuation alone contributes zero and purchase deductions change sign. Apply field precision before conversion, then round to the target base field precision. A fixed withholding base overrides the round trip through transaction currency. Keep the selectable rounding algorithms distinct, particularly on half values and large floating-point inputs (E-ACC-PRICE-TAX-203–E-ACC-PRICE-TAX-206, E-ACC-PRICE-TAX-459–E-ACC-PRICE-TAX-461).
- Invoice taxable amount starts at item base net. Gross basis adds the applicable item tax details except withholding, accumulated with tax precision after each addition. Round each resulting base at the item base net rate precision. A payment uses unallocated money plus allocations to advance payment document types (orders, and further HRMS documents when that application is installed), multiplied by the source rate for receipts or the target rate otherwise. A journal sums the opposite side less the party’s usual side on eligible accounts (E-ACC-PRICE-TAX-418–E-ACC-PRICE-TAX-419, E-ACC-PRICE-TAX-424, E-ACC-PRICE-TAX-429).
- In the ordinary cumulative test, a positive settled history qualifies immediately. Otherwise the current amount must reach the cumulative threshold less prior under-withheld taxable value, capped by the single threshold when that check is enabled. For excess-only treatment subtract settled exempt value from the cumulative allowance without clamping. History spans the entire selected rate period, including later postings (E-ACC-PRICE-TAX-394–E-ACC-PRICE-TAX-398).
- Withheld money is signed taxable value times percentage divided by 100, rounded at controller precision or to whole units. A nonzero rate lets the matching pass infer the covered taxable value from capped money. At a zero rate it compares taxable amounts directly. On invoice distribution, allocate unused allowance by item share and clamp the reduced base to zero before allocating category money. The stored item rate can remain the ordinary category rate even for a certificate (E-ACC-PRICE-TAX-402–E-ACC-PRICE-TAX-411, E-ACC-PRICE-TAX-421–E-ACC-PRICE-TAX-422).

## Ledger postings

The transaction controllers own the general ledger. Templates, selections, coupon counts and the withholding detail table alone do not create general ledger rows. The table describes the positive-amount case. Signed values are normalized by currency pair and netted only when requested (E-ACC-PRICE-TAX-479). A party balance includes all applicable components of the invoice.

| Event | Debit | Credit | Basis and currency | Reversal and rules |
|---|---|---|---|---|
| Sales invoice, including customer collection | Customer receivable | Sales charge account | The party takes the chosen invoice total. The charge takes the applicable original or discounted amount in company and transaction currency. | Reverse by voucher. Linked returns can reference the original. E-ACC-PRICE-TAX-471, E-ACC-PRICE-TAX-474 |
| Purchase invoice with an additive charge | Purchase charge account | Supplier payable | Use post-discount charge values. Use the selected grand or rounded total for the supplier. | Reverse by voucher. E-ACC-PRICE-TAX-471–E-ACC-PRICE-TAX-472 |
| Supplier deduction | Supplier payable is reduced | Withholding account | The post-discount deduction reduces the invoice total. The additional supplier debit and credit pair is equal and opposite, with the withholding side kept separate. | Reverse both the tax posting and the reporting pair. E-ACC-PRICE-TAX-472–E-ACC-PRICE-TAX-473 |
| Payment tax | Additions on outgoing payments or deductions on receipts | Deductions on outgoing payments or additions on receipts | The tax head must use company currency. For excluded taxes post the opposite side to the payment account with direction-specific conversion. Included taxes contribute to the signed included total. | Cancel the payment batch. E-ACC-PRICE-TAX-475–E-ACC-PRICE-TAX-477 |
| Journal withholding | Increase customer debit or reduce supplier credit | Withholding account | Convert the tax and party sides separately, recalculate from rounded account values and choose the first foreign currency for a multi-currency journal when present. | Cancel the journal batch. E-ACC-PRICE-TAX-432–E-ACC-PRICE-TAX-436, E-ACC-PRICE-TAX-478, E-ACC-PRICE-TAX-482–E-ACC-PRICE-TAX-485 |
| Invoice points redemption | Redemption expense | Customer receivable | Use the loyalty amount on both ordinary and transaction sides, with invoice or program allocation as specified. | Reverse the invoice and handle point entries separately. E-ACC-PRICE-TAX-354–E-ACC-PRICE-TAX-355 |
| Full cancellation | Original credit side | Original debit side | Swap each of company, account and transaction amounts. Payment ledger cancellation precedes the general ledger reversal checks. | Mutable ledgers flag originals and reversals as cancelled. Immutable ledgers keep active reversals, normally dated today. E-ACC-PRICE-TAX-480–E-ACC-PRICE-TAX-481 |

## Validations by document

| Document | Checks and consequences | Rules |
|---|---|---|
| Coupon Code | Reject reversed dates, a newly selected disabled rule outside the external exception, and a gift card without a customer. Enforce the customer, window and capacity again where the voucher consumes a use. | E-ACC-PRICE-TAX-134–E-ACC-PRICE-TAX-137, E-ACC-PRICE-TAX-344–E-ACC-PRICE-TAX-350 |
| Loyalty Program and redemption voucher | The lowest populated tier starts at zero. The single-tier row count is a browser check. Require compatible company, nonnegative request, sufficient balance and value within the chosen total. | E-ACC-PRICE-TAX-149, E-ACC-PRICE-TAX-157–E-ACC-PRICE-TAX-163 |
| Promotional Scheme | Require a trading side, slabs and selected applicability values. Resolve intersections before changing generated rules. Reject mixed recursive gifts and protect live transaction references. | E-ACC-PRICE-TAX-221–E-ACC-PRICE-TAX-234 |
| Pricing Rule | Require applicable tables, selections and price mode. Reject duplicates, simultaneous template and variant, incompatible party direction, inverted bounds, invalid recursion, negative rate, excessive item percentage, currency mismatch, incomplete cumulative dates and assignment-like expressions. | E-ACC-PRICE-TAX-243–E-ACC-PRICE-TAX-267 |
| Pricing request and transaction | Check the transaction type and permissions, both existing parties and applicable list sides. Validation-only price comparisons warn, while a non-cart selection tie fails. | E-ACC-PRICE-TAX-268–E-ACC-PRICE-TAX-274, E-ACC-PRICE-TAX-315, E-ACC-PRICE-TAX-467, E-ACC-PRICE-TAX-513 |
| Item Tax Template | Zero excluded rates. Check company, leaf, classification and uniqueness. A changed transaction selection cannot be disabled or for a different company. | E-ACC-PRICE-TAX-139–E-ACC-PRICE-TAX-145, E-ACC-PRICE-TAX-453–E-ACC-PRICE-TAX-455 |
| Purchase Taxes and Charges Template and Sales Taxes and Charges Template | Require an active default, avoid competing enabled category templates, validate charge chains, ledger ownership, nonparty heads, cost center and inclusive predecessors. The purchase form is stricter about deductions than the server. | E-ACC-PRICE-TAX-175–E-ACC-PRICE-TAX-190, E-ACC-PRICE-TAX-437–E-ACC-PRICE-TAX-441, E-ACC-PRICE-TAX-492–E-ACC-PRICE-TAX-493, E-ACC-PRICE-TAX-516 |
| Tax Rule | Clear the other direction’s fields. Require a template and ordered dates. Compare matching dimensions and overlapping dates before testing the first returned priority. | E-ACC-PRICE-TAX-207–E-ACC-PRICE-TAX-212 |
| Shipping Rule | Check account ownership, nonnegative and increasing bounds, single open band, pairwise overlap, destination country and target tax table. | E-ACC-PRICE-TAX-191–E-ACC-PRICE-TAX-202 |
| Tax Withholding Category | Require strictly increasing dates within each row, compare adjacent periods within group, check unique companies and accounts, validate account ownership and group status, and compare nonzero limits. Missing rate or account fails lookup. | E-ACC-PRICE-TAX-359–E-ACC-PRICE-TAX-365 |
| Tax Withholding Entry | At least one full document identity must match the parent. With a withholding name and no reason, an absolute discrepancy greater than 0.5 fails. Equality passes. The submitted counterpart must cover the adjustment. | E-ACC-PRICE-TAX-373–E-ACC-PRICE-TAX-380 |
| Payment Entry and Journal Entry | Require a balanced payment and company-currency payment tax head. A journal checks party classifications before withholding and rejects multiple party names in the tax update. | E-ACC-PRICE-TAX-386, E-ACC-PRICE-TAX-430, E-ACC-PRICE-TAX-476, E-ACC-PRICE-TAX-499 |
| Lower Deduction Certificate | Check both fiscal endpoints, percentage, positive ceiling, overlap and immutable fields after use. A submitted reference blocks deletion. | E-ACC-PRICE-TAX-486–E-ACC-PRICE-TAX-491 |

## Configuration switches

| Setting or field | Effect | Rules |
|---|---|---|
| System Settings `rounding_method` | Chooses legacy banker, banker or commercial rounding unless a method is specified directly. | E-ACC-PRICE-TAX-193, E-ACC-PRICE-TAX-203–E-ACC-PRICE-TAX-206 |
| Pricing Rule `disable`, `has_priority`, `apply_multiple_pricing_rules` | Controls eligibility, scope expansion and whether to select separately in priority order. | E-ACC-PRICE-TAX-244, E-ACC-PRICE-TAX-301–E-ACC-PRICE-TAX-307, E-ACC-PRICE-TAX-314–E-ACC-PRICE-TAX-315 |
| `mixed_conditions`, `is_cumulative`, `apply_rule_on_other` | Selects basket totals, submitted history or qualification using a different target. | E-ACC-PRICE-TAX-312, E-ACC-PRICE-TAX-321–E-ACC-PRICE-TAX-326 |
| `apply_discount_on_rate`, `validate_applied_rule` | Uses the discounted base for successive benefits or switches to validation behavior. Header validation follows its own assignment test. | E-ACC-PRICE-TAX-249, E-ACC-PRICE-TAX-286, E-ACC-PRICE-TAX-293, E-ACC-PRICE-TAX-328–E-ACC-PRICE-TAX-329, E-ACC-PRICE-TAX-467 |
| `coupon_code_based`, `from_external_ecomm_platform` | Restricts rule selection by coupon, or relaxes local rule-link checks on an external coupon. | E-ACC-PRICE-TAX-007, E-ACC-PRICE-TAX-136, E-ACC-PRICE-TAX-284, E-ACC-PRICE-TAX-328 |
| `is_recursive`, `round_free_qty`, `dont_enforce_free_item_qty` | Enables interval gifts and floors the interval count. The waiver only stops a missing gift row being added again or an orphaned one being removed. Existing gift rows are still overwritten. | E-ACC-PRICE-TAX-256–E-ACC-PRICE-TAX-258, E-ACC-PRICE-TAX-299, E-ACC-PRICE-TAX-340–E-ACC-PRICE-TAX-342, E-ACC-PRICE-TAX-466 |
| Transaction `ignore_pricing_rule` | Skips new pricing and header application, with reset handling for existing item rules. | E-ACC-PRICE-TAX-277, E-ACC-PRICE-TAX-327, E-ACC-PRICE-TAX-510–E-ACC-PRICE-TAX-513 |
| Selling Settings `fallback_to_default_price_list`, `selling_price_list` | Enables the default list retry when recovering a missing selling price. | E-ACC-PRICE-TAX-282 |
| Stock Settings `update_existing_price_list_rate` and Buying Settings `disable_last_purchase_rate` | Request item price maintenance or suppress fallback to the last buying rate. | E-ACC-PRICE-TAX-357–E-ACC-PRICE-TAX-358 |
| Loyalty Program `auto_opt_in`, `expiry_duration`, `conversion_factor` | Controls customer selection, lot expiry and redemption money per point. | E-ACC-PRICE-TAX-160, E-ACC-PRICE-TAX-352, E-ACC-PRICE-TAX-495–E-ACC-PRICE-TAX-496 |
| Invoice `dont_create_loyalty_points`, `redeem_loyalty_points` | Suppresses earning or requests spending. These paths use separate guards. | E-ACC-PRICE-TAX-351–E-ACC-PRICE-TAX-355 |
| Accounts Settings `determine_address_tax_category_from` | Chooses shipping instead of billing when configured. | E-ACC-PRICE-TAX-447 |
| Accounts Settings `add_taxes_from_taxes_and_charges_template`, `add_taxes_from_item_tax_template` | Independently copy header charges and create missing heads for item overrides. | E-ACC-PRICE-TAX-444–E-ACC-PRICE-TAX-445 |
| `round_row_wise_tax`, `round_off_applicable_accounts`, `erpnext_taxable_base_resolvers` | Runtime configuration controls per-item rounding, whole-unit accounts and custom charge bases. | E-ACC-PRICE-TAX-457–E-ACC-PRICE-TAX-461 |
| Selling Settings `enable_discount_accounting` | Can use original sales tax when the grand total discount has a separate account. | E-ACC-PRICE-TAX-474 |
| Voucher `apply_tds`, `override_tax_withholding_entries`, `ignore_tax_withholding_threshold` | Enables withholding, preserves manual detail or forces the threshold decision. Manual entries still undergo processing. | E-ACC-PRICE-TAX-388–E-ACC-PRICE-TAX-394, E-ACC-PRICE-TAX-413, E-ACC-PRICE-TAX-428 |
| Tax Withholding Category `disable_cumulative_threshold`, `disable_transaction_threshold` | Selects the single test or removes the single ceiling. The form clears a disabled column and switches off the other disable flag. | E-ACC-PRICE-TAX-174, E-ACC-PRICE-TAX-394–E-ACC-PRICE-TAX-397 |
| `tax_on_excess_amount`, `round_off_tax_amount`, `tax_deduction_basis` | Controls unused allowance, rounding to whole units and inclusion of item taxes. | E-ACC-PRICE-TAX-392, E-ACC-PRICE-TAX-397, E-ACC-PRICE-TAX-411, E-ACC-PRICE-TAX-419 |
| System Settings `country` | Supplies fallback region for party tax identity. | E-ACC-PRICE-TAX-366–E-ACC-PRICE-TAX-367 |
| Accounts Settings `merge_similar_account_heads`, `enable_immutable_ledger` | Controls journal and payment merging and the treatment of cancellation entries. | E-ACC-PRICE-TAX-434, E-ACC-PRICE-TAX-476, E-ACC-PRICE-TAX-481 |
| Accounts Settings `allow_stale`, `stale_days`, `allow_pegged_currencies_exchange_rates` | Determines the historical rate window and peg fallback. | E-ACC-PRICE-TAX-483–E-ACC-PRICE-TAX-484 |
| Currency Exchange Settings `disabled`, `api_endpoint`, `req_params`, `result_key` and site `currency_exchange_request_timeout` | Ends lookup after stored rates or supplies provider configuration and timeout. | E-ACC-PRICE-TAX-483–E-ACC-PRICE-TAX-485 |

## Scheduled and background work

The extracted application hooks register no scheduled job, document-event handler or method override targeting these package modules. The hooks list Tax Withholding Entry among deletion-link exceptions and register the two tax row types, Shipping Rule and Loyalty Program for accounting dimensions (E-ACC-PRICE-TAX-177–E-ACC-PRICE-TAX-178). Document methods and explicit parent calls run the business operations. In particular, point expiry is a date filter and scheme regeneration runs during update (E-ACC-PRICE-TAX-147–E-ACC-PRICE-TAX-150, E-ACC-PRICE-TAX-231–E-ACC-PRICE-TAX-235). The India extension supplies a separate regional override (E-ACC-PRICE-TAX-367). Loyalty Point Entry is also excluded from linked-document discovery (E-ACC-PRICE-TAX-146).

The Pricing Rule and Loyalty Program forms show fixed help text. It is display only, so take behaviour from the server rules (E-ACC-PRICE-TAX-517, E-ACC-PRICE-TAX-518).

## Callable methods

The first eight methods are the package’s public server endpoints. The remaining methods are external entry points used to explain related behavior. Internal template and party lookups can bypass the permission checks on the corresponding public calls. Preserve that distinction at the service boundary (E-ACC-PRICE-TAX-211–E-ACC-PRICE-TAX-214, E-ACC-PRICE-TAX-442–E-ACC-PRICE-TAX-443).

| Method | Purpose | Rules |
|---|---|---|
| `erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details_with_points` | Checks customer access and combines program, cutoff totals and spending tier. Pass the program explicitly. | E-ACC-PRICE-TAX-150–E-ACC-PRICE-TAX-152, E-ACC-PRICE-TAX-497 |
| `erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details` | Reads the supplied or enrolled program, with a silent option for missing enrollment. | E-ACC-PRICE-TAX-153–E-ACC-PRICE-TAX-154 |
| `erpnext.accounts.doctype.loyalty_program.loyalty_program.get_redeemption_factor` | Checks invoice access and optional customer access, then returns the conversion factor. Preserve the spelling in the method name. | E-ACC-PRICE-TAX-155–E-ACC-PRICE-TAX-156 |
| `erpnext.accounts.doctype.tax_rule.tax_rule.get_party_details` | Checks party and address access before exporting billing and shipping fields. | E-ACC-PRICE-TAX-211–E-ACC-PRICE-TAX-215 |
| `erpnext.accounts.doctype.pricing_rule.pricing_rule.apply_pricing_rule` | Authorizes the transaction, parties and lists and returns results in item order. | E-ACC-PRICE-TAX-268–E-ACC-PRICE-TAX-295, E-ACC-PRICE-TAX-301–E-ACC-PRICE-TAX-326 |
| `erpnext.accounts.doctype.pricing_rule.pricing_rule.remove_pricing_rule_for_item` | Authorizes the parent and resets the benefits of the supplied rules on one row. | E-ACC-PRICE-TAX-296, E-ACC-PRICE-TAX-298–E-ACC-PRICE-TAX-299 |
| `erpnext.accounts.doctype.pricing_rule.pricing_rule.remove_pricing_rules` | Authorizes all distinct parents first and returns resets for rows with references. | E-ACC-PRICE-TAX-297–E-ACC-PRICE-TAX-299 |
| `erpnext.accounts.doctype.pricing_rule.pricing_rule.get_item_uoms` | Finds distinct matching conversion units for visible items in the requested scope, without child groups or a disabled-item filter. | E-ACC-PRICE-TAX-300 |
| `apply_shipping_rule` (method on the transaction document) | Applies the chosen Shipping Rule and recalculates totals. | E-ACC-PRICE-TAX-521 |
| `erpnext.controllers.accounts_controller.get_taxes_and_charges` | Returns ordered template rows stripped of document identity and parent pointers. | E-ACC-PRICE-TAX-442 |
| `erpnext.controllers.accounts_controller.get_default_taxes_and_charges` | Finds an authorized replacement default for a changed company. | E-ACC-PRICE-TAX-443 |
| `erpnext.accounts.party.set_taxes` | Builds the party and address arguments and asks for the winning tax template. | E-ACC-PRICE-TAX-448, E-ACC-PRICE-TAX-216–E-ACC-PRICE-TAX-220 |
| `erpnext.stock.get_item_details.get_item_tax_template` | Resolves an item or group template with date and price band tests. | E-ACC-PRICE-TAX-449–E-ACC-PRICE-TAX-451 |
| `erpnext.stock.get_item_details.get_item_tax_map` | Exports account overrides and exclusions, subject to template access. | E-ACC-PRICE-TAX-455 |
| `erpnext.selling.doctype.customer.customer.get_loyalty_programs` | Returns enrollment candidates for a customer. | E-ACC-PRICE-TAX-495 |
| `erpnext.setup.utils.get_exchange_rate` | Resolves the account conversion used in journal withholding. | E-ACC-PRICE-TAX-482–E-ACC-PRICE-TAX-485 |

## India-specific behaviour

The India Compliance regional override reads the party’s `pan` for Customer and Supplier and returns empty text for other types. Its use depends on the resolved country and registration order. The base implementation reads `tax_id`. A shared identity can combine threshold and certificate history across party names, while matching open advances still requires the exact party (E-ACC-PRICE-TAX-366–E-ACC-PRICE-TAX-371, E-ACC-PRICE-TAX-395, E-ACC-PRICE-TAX-398).

Supplier lower deduction certificates can apply even at a zero rate. The regional certificate document uses the supplier identity, fiscal year and a positive limit. Once submitted withholding entries use it, the identity, company, supplier, category, rate and period are protected. Returns restore capacity using the original certificate and rate, including when another invoice took the deduction later. The general withholding controller itself has no India-only gate on these settlement steps (E-ACC-PRICE-TAX-404–E-ACC-PRICE-TAX-406, E-ACC-PRICE-TAX-486–E-ACC-PRICE-TAX-491). These are software behaviors, with no assumption about statutory rates.

## Reports

There is no report implementation in the package checklist. Eight dashboards declare related-document links without computing figures. Their link fields and target documents are in E-ACC-PRICE-TAX-502–E-ACC-PRICE-TAX-509. For point totals use the cutoff and expiry filters in E-ACC-PRICE-TAX-150. For certificate utilization use the signed history in E-ACC-PRICE-TAX-370.

## Porting notes

- Preserve event order and rollback across documents. Clearing other defaults, updating a scheme and splitting historical withholding rows can precede a later refusal. A partial commit would change the next calculation (E-ACC-PRICE-TAX-181–E-ACC-PRICE-TAX-183, E-ACC-PRICE-TAX-228–E-ACC-PRICE-TAX-235, E-ACC-PRICE-TAX-377–E-ACC-PRICE-TAX-380).
- Serialize competing uses of coupons, certificate limits and historical adjustments in the new implementation. These paths read values before writing changes and do not show an atomic reservation. The full voucher reversal path explicitly locks the original rows when it has to retrieve them (E-ACC-PRICE-TAX-346–E-ACC-PRICE-TAX-347, E-ACC-PRICE-TAX-370–E-ACC-PRICE-TAX-371, E-ACC-PRICE-TAX-377, E-ACC-PRICE-TAX-480).
- Preserve database ordering where specified and test ties where it is absent. Tax conflict detection inspects the first result, the candidate query can duplicate parents, a certificate lookup can overwrite an earlier result for the category and a shipping band uses stored order (E-ACC-PRICE-TAX-196–E-ACC-PRICE-TAX-199, E-ACC-PRICE-TAX-210, E-ACC-PRICE-TAX-219, E-ACC-PRICE-TAX-307, E-ACC-PRICE-TAX-371, E-ACC-PRICE-TAX-489).
- Keep request caches distinct from durable configuration. An enabled-rule shortcut, nested-set ancestry and batched historical totals reduce repeated reads. Scope queries, slab comparisons and discovery of custom links can dominate large transactions. Invalidate derived selections when pricing data changes (E-ACC-PRICE-TAX-224, E-ACC-PRICE-TAX-233, E-ACC-PRICE-TAX-280, E-ACC-PRICE-TAX-301, E-ACC-PRICE-TAX-308–E-ACC-PRICE-TAX-309, E-ACC-PRICE-TAX-324–E-ACC-PRICE-TAX-326).
- Preserve the distinction between missing, zero and false. This affects rate replacement, open bounds, typed prices, zero-rate certificates and whole-unit tax rounding. A zero exchange rate can still reach division on the journal path (E-ACC-PRICE-TAX-180, E-ACC-PRICE-TAX-194, E-ACC-PRICE-TAX-282, E-ACC-PRICE-TAX-404, E-ACC-PRICE-TAX-469, E-ACC-PRICE-TAX-482–E-ACC-PRICE-TAX-485).
- Preserve separate balance and lot calculations for loyalty. The lot loop subtracts an already negative redemption sum, which increases its computed availability. The balance query sums signed entries with different date guards. Compare both when reconciling historical spending (E-ACC-PRICE-TAX-147–E-ACC-PRICE-TAX-150, E-ACC-PRICE-TAX-353).
- Test the form and server separately. A single-tier row limit, mutually exclusive threshold switches, purchase deduction controls and immediate correction of invalid inclusive charges are browser behaviors. Conditional display alone does not establish a server refusal (E-ACC-PRICE-TAX-162–E-ACC-PRICE-TAX-176, E-ACC-PRICE-TAX-190, E-ACC-PRICE-TAX-437–E-ACC-PRICE-TAX-441, E-ACC-PRICE-TAX-494).

### Behaviour to decide on before copying

These follow from the code and are not obviously intended. Each should be kept or changed deliberately.

| Behaviour | Rules |
|---|---|
| Pricing permission checks cover header values only. A row value with the same name replaces them unchecked. | E-ACC-PRICE-TAX-274 |
| A rule matched through its alternate scope can appear several times and then tie with itself. | E-ACC-PRICE-TAX-315 |
| Tax Rule date overlap misses a same-start case in one saving order, and a dated and an undated rule can coexist. | E-ACC-PRICE-TAX-210 |
| An empty upper bound on a shipping band is treated as a point during the overlap test. | E-ACC-PRICE-TAX-197 |
| On a return the unused exemption can absorb the whole negative amount, so no tax is reversed. | E-ACC-PRICE-TAX-392 |
| A zero single threshold that is still enabled lets every non-negative amount pass. | E-ACC-PRICE-TAX-396 |
| The pairing loop has no exit when the tax on a small remainder rounds to zero. | E-ACC-PRICE-TAX-402 |
| One adjustment row matched with several old rows writes its full opposite amount on each. | E-ACC-PRICE-TAX-378 |
| An ineligible voucher has its withholding tax rows zeroed without a recalculation of totals in this code. | E-ACC-PRICE-TAX-413 |
| An ineligible journal, or one with only below-threshold rows, keeps earlier tax rows and the party reduction. | E-ACC-PRICE-TAX-428, E-ACC-PRICE-TAX-430 |
| Payment amounts after tax are computed before withholding rewrites the tax rows. | E-ACC-PRICE-TAX-524 |
| Whole-unit rounding of flagged tax heads rounds halves to even, not by the configured method. | E-ACC-PRICE-TAX-461 |

## Open questions

- Which additional expression constructs does the installed restricted compiler disallow beyond the explicit syntax and namespace guards? The observed pricing behavior on evaluation failure is exclusion without a message (E-ACC-PRICE-TAX-304, E-ACC-PRICE-TAX-498).
- Which error is surfaced first for an otherwise eligible withholding journal without a qualifying Customer or Supplier row? Journal account validation and party discovery use different criteria (E-ACC-PRICE-TAX-426–E-ACC-PRICE-TAX-430, E-ACC-PRICE-TAX-499).
- Does any later step fill the withholding group on generated entries? Rate lookup uses the voucher group, but the category detail map never carries it, so the generated entries are built with it empty (E-ACC-PRICE-TAX-364, E-ACC-PRICE-TAX-368, E-ACC-PRICE-TAX-390).
- Do split rows really stay draft on a running system, and does any caller save the cancelled rows' status later? (E-ACC-PRICE-TAX-522, E-ACC-PRICE-TAX-523)
- Does a later step recalculate totals after withholding rows are zeroed, or refresh payment amounts after tax? (E-ACC-PRICE-TAX-413, E-ACC-PRICE-TAX-524)
- No caller was found for the two rule-comparison helpers or for the sales template's missing-rate method (E-ACC-PRICE-TAX-180, E-ACC-PRICE-TAX-319, E-ACC-PRICE-TAX-320).
- Does the framework escape wildcard characters typed into the unit search? (E-ACC-PRICE-TAX-300)
