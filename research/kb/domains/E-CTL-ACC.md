# Accounts controller and tax totals

## Purpose and scope

This chapter describes the shared transaction controller, the tax calculator and the two browser controllers in ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`. The review date is 26 December 2026. The package owns no document definitions, standalone reports or adjacent test functions. The entities below are the records these controllers use. The rules distinguish a document under construction from stored rows, and identify where another service must complete an operation.

Start with E-CTL-ACC-011 through E-CTL-ACC-015 for the order of validation. For an amount discrepancy start with E-CTL-ACC-278 through E-CTL-ACC-281 and follow each pass. For a change to an existing order start with E-CTL-ACC-249. Every numeric rule reference below uses the same package prefix.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Quotation, Supplier Quotation | Proposed sale or purchase | Items, prices, terms, dates | Later orders, requests for quotation | Alternative sales rows, validity, ordered quantities |
| Sales Order, Purchase Order | Commitments in transaction and stock units | Quantity, unit, factor, rate, fulfillment, billing | Blanket Order, quotation, opposite order, project, reservations | Submitted edits, subcontracting, picking, advance payment state |
| Delivery Note, Purchase Receipt | Outward and inward movement references | Item links, quantities, rates | Invoices and internal counterparts | Return, submitted original, rejected units |
| Sales Invoice, Purchase Invoice, POS Invoice | Billing and settlement | Currency, rate, posting date, party account, totals | Payment Schedule, payments, advances, original voucher | Return, update stock, opening, paid, point of sale, consolidated |
| Customer, Supplier, Party Link | Party identity and linked trading roles | Account, currency, frozen or disabled status, hold | Company, contact and address links | Hold type and release date |
| Item, Item Group, Item Tax Template | Product and applicable tax sources | Rate bands, validity, category, account rates | Item hierarchy and company | Disabled, fixed asset, stock, not applicable |
| Sales Taxes and Charges Template, Purchase Taxes and Charges Template | Company charge defaults | Charge type, rate, account, row reference | Ordered sales or purchase tax rows | Default, disabled, inclusive |
| Item Wise Tax Detail | A calculated tax for an individual item | Rate, amount, taxable amount | Item and tax child names | Parent status, pending bulk insertion |
| Payment Terms Template, Payment Term, Payment Schedule | Due dates, discounts and installments | Portion, fixed payment, maturity, settlement | Invoice or upstream document | Automatic fetch, allocation by term |
| Journal Entry, Payment Entry, Payment Request | Funds, applications and exchange adjustments | Party side, allocation, references, rates | Invoice and order detail rows | Advance, submitted, system-generated, separate account |
| GL Entry, Payment Ledger Entry, Advance Payment Ledger Entry, Stock Ledger Entry | Posted values and settlement references | Voucher pair, opposing pair, account amounts | Source and target vouchers | Cancelled or delinked |
| Company, Account, Cost Center, Accounting Dimension | Posting scope and defaults | Currency, ownership, account type, dimensions | Parent and child accounting fields | Group or leaf, enabled defaults |
| Landed Cost Voucher | Expense allocation input | Charges in account and company currencies | Expense account and exchange rate | Supplied versus missing rates |

## Lifecycle and states

1. On load expose the journal-payment option. Build schedules on new quotations of the selling type, orders and both sales and purchase invoices, subject to the opening and point-of-sale exclusions in E-CTL-ACC-146. Before inserting an amendment clear inherited bank clearance dates on both parent and payments. See E-CTL-ACC-003 and E-CTL-ACC-004.
2. During validation reconcile edited discount headers, classify quantities and explicit zero rates, fill missing data for the applicable action, check parties and references, then price, tax and schedule the document. Draft initialization clears item billing and delivery progress. A return keeps its own outstanding balance when the original owes less than the size of the return. See E-CTL-ACC-010 through E-CTL-ACC-020. The closing steps of validation add the regional hooks, transaction-level pricing rules, amounts in words and the last ownership checks (E-CTL-ACC-015). Each lookup of an item's data also requires permission on the Item (E-CTL-ACC-476).
3. On update, persist buffered item taxes only once their parent and child identities exist. On submission reconcile positive allocations for nonreturn purchase invoices and nonreturn sales invoices outside point-of-sale. After submission compare configured accounting fields and dimensions against the previous version before requesting an accounting repost. Posting an invoice itself books no exchange journal: that routine only acts for payments and journals (E-CTL-ACC-489). Terms are also defaulted and rendered on every save (E-CTL-ACC-473). See E-CTL-ACC-005, E-CTL-ACC-166, E-CTL-ACC-167, E-CTL-ACC-262, E-CTL-ACC-351, E-CTL-ACC-428, E-CTL-ACC-437 and E-CTL-ACC-444.
4. Order advances come from the absolute net of active advance ledger entries. Compare the converted advance with paid requests using the larger amount, since they can represent the same payment. At zero, the distinction between no requests and requests with no payment drives Not Requested versus Requested for receivables and Not Initiated versus Initiated for payables. Otherwise use Partially Paid or Fully Paid. A changed state updates overall status and notifies without changing the modification timestamp of the advance status write. See E-CTL-ACC-132 through E-CTL-ACC-135 and E-CTL-ACC-168.
5. Before cancellation call electronic invoice validation. On cancellation detach bank matches, cancel applicable generated note, exchange and common-party journals, then optionally unlink payments. Only when the order advance unlink switch is enabled do sales and purchase orders unlink payments and then refresh advance totals and status. Sales orders release purchase links independently. See E-CTL-ACC-021, E-CTL-ACC-110, E-CTL-ACC-113 through E-CTL-ACC-117 and E-CTL-ACC-405 through E-CTL-ACC-410.
6. Deletion has a separate immutable-ledger barrier. A cancelled repost dependency can also block it. Clean repost and unreconciliation children, bundles and batches before optional physical ledger deletion. Payment ledger rows of the voucher are deleted, plus rows that name it as against voucher and are already delinked. General and stock ledger rows are deleted only where they belong to the voucher itself. Advance deletion also matches the opposing voucher for registered advance types, including Sales Order and Purchase Order. See E-CTL-ACC-022 through E-CTL-ACC-029.
7. Recurrence refreshes foreign rates, resets invoice maturity and moves paired service periods. With all four period dates, pair items strictly and map the old end to the new end. Monthly, quarterly, half-yearly and yearly shifts preserve month ends and cap dates from before the old end at the new end. Other frequencies shift by elapsed days. Repair inversions by setting the end to the day after the new period. Draft printing attempts missing terms. Loading a draft with a company and empty terms also tries the company default for the selling or buying side, and saving does the same for a new document (E-CTL-ACC-472, E-CTL-ACC-473). Printing also attaches the item and tax templates, including compact item columns (E-CTL-ACC-001, E-CTL-ACC-471). Print preparation can change grouping, discount sign and terms in memory. Isolate these changes from persistence. See E-CTL-ACC-042 through E-CTL-ACC-046, E-CTL-ACC-065, E-CTL-ACC-145 and E-CTL-ACC-429. The application wiring behind the scheduled and regional entry points is E-CTL-ACC-470.

## Main flows

### Price, tax and discount a transaction

1. Choose price list and exchange rates. Populate coded items using header and row context. Preserve intentional zero prices. Uncoded rows have a separate unit fallback. Remove obsolete free items only after checking rules still used on other rows. See E-CTL-ACC-049, E-CTL-ACC-063 through E-CTL-ACC-075 and the next list.

   - A row saved without a rate is remembered, so a later zero is not mistaken for a deliberate one (E-CTL-ACC-477).
   - A serial list is replaced only when its count differs from the stock quantity (E-CTL-ACC-478).
   - An empty expense account is filled from the lookup, and Purchase Invoices then run their own expense account assignment (E-CTL-ACC-479, E-CTL-ACC-481).
   - A unit factor is looked up directly, inversely, then through a shared unit (E-CTL-ACC-480).
   - Product discounts update or append free rows (E-CTL-ACC-482).
   - A row follows a pricing rule when its rate is not above the rule rate. The check only warns (E-CTL-ACC-074, E-CTL-ACC-211, E-CTL-ACC-483).
2. Load template tax rows when eligible, then fill missing item accounts. The initial default path, validation path and submitted order addition path differ. The latter uses the returned tax rate and skips inapplicable accounts. See E-CTL-ACC-076 through E-CTL-ACC-082, E-CTL-ACC-182 through E-CTL-ACC-187 and E-CTL-ACC-216.
3. Before combining mapped documents preserve compatible cash discounts or convert different header discounts into per-stock-unit shares. Temporarily isolate appended rows. For repeated mappings count submitted header usage separately from item-level usage, and reverse signs only for same-type returns. A different-type return still includes item consumption. When the source already carries mapped shares, clear only a target header whose rows have lost all mappings, then recalculate either way. Resolve the target child table from its items metadata. See E-CTL-ACC-170 through E-CTL-ACC-181 and E-CTL-ACC-274.
4. Establish working items, omitting quotation alternatives from aggregation. Price the full item collection, validate and refresh tax templates, initialize charge state and solve inclusive prices. Apply mapped discounts, add working totals and calculate charges in table order. Finish with rounding and weight. See E-CTL-ACC-278 through E-CTL-ACC-325 and E-CTL-ACC-414 through E-CTL-ACC-416.
5. Unless mappings own the discount, calculate any header discount and run the necessary distribution pass. A template change during a grand-total discount can trigger one full retry with template validation disabled. The shipping pass skips point-of-sale documents. A selected rule updates the last matching charge or appends a new one. The shipping address used is chosen as in E-CTL-ACC-093. The public application method follows successful application with full tax and total recalculation. Finally calculate invoice advances and itemized output. Sales documents then calculate commission and sales team contribution (E-CTL-ACC-052). See E-CTL-ACC-279, E-CTL-ACC-283, E-CTL-ACC-306, E-CTL-ACC-328 through E-CTL-ACC-344 and E-CTL-ACC-400 through E-CTL-ACC-402.

### Build and reconcile a schedule

1. Select the schedule path by document. Returns clear terms and stop. An opening invoice or point-of-sale sales invoice also exits schedule generation. A paid purchase invoice clears its previous terms but can proceed through generation. See E-CTL-ACC-038 through E-CTL-ACC-041, E-CTL-ACC-062 and E-CTL-ACC-146.
2. Select the first upstream reference and require the same link on every item. Prefer eligible automatic terms over template expansion, then a single full installment where allowed. Copy dates or recompute them from the new basis. Scale fixed discounts only on proportional copied terms. See E-CTL-ACC-147 through E-CTL-ACC-154.
3. Recompute outstanding by installment. Keep settlements only on already submitted documents outside submission. Derive header maturity from the latest scheduled date. Check date ordering, duplicates and both currency totals, observing the template bypass. Build the expected amounts independently from rounded or fallback grand totals less applicable invoice write-offs. Deduct advances on the party side and recompute the opposite amount at its own grand precision. Either absolute difference above 0.1 fails after rounding the operands. See E-CTL-ACC-147. The upper credit limit advances a running date through template rows. Individual term dates instead start from the given bill or posting date. See E-CTL-ACC-155 through E-CTL-ACC-157, E-CTL-ACC-205 through E-CTL-ACC-210, E-CTL-ACC-396 and E-CTL-ACC-156.
4. Automatic allocation on non-POS sales or unpaid purchase invoices clears advances before calculation and again before fetching. Returns stop there. Retrieve journals first, then allocated payment references, then permitted positive unallocated amounts. A nonempty order list constrains even an all-orders request. Keep repeated references and apply limits independently. With no orders and unallocated selection disabled, the payment searches return nothing but the journal query omits reference filtering. Allocate sequentially and calculate again if any rows were appended, even for zero allocations. Reconcile positive rows by source voucher and carry populated invoice dimensions through to exchange booking. See E-CTL-ACC-051 and E-CTL-ACC-199 through E-CTL-ACC-201. Empty advance rows are removed (E-CTL-ACC-091), and the conversions, account choice and party account lookup of each row are E-CTL-ACC-487 and E-CTL-ACC-488. An invoice also warns about order advances it has not used (E-CTL-ACC-101). Recheck freshness and amounts, split sources, book differences and refresh the linked invoice and its schedule. See E-CTL-ACC-094 through E-CTL-ACC-102, E-CTL-ACC-112, E-CTL-ACC-198 through E-CTL-ACC-202 and E-CTL-ACC-437 through E-CTL-ACC-443.

### Edit an existing order or quotation

1. The action is offered by the forms only on submitted documents, with per-type status, billing and delivery limits, and the dialog restricts which items and warehouses can be picked (E-CTL-ACC-502, E-CTL-ACC-503). The server call itself has no document status gate (E-CTL-ACC-499). Treat incoming rows as a replacement collection. Check parent write access, status, child ownership, immutable codes and new item eligibility. For sales and purchase orders aggregate net stock changes per blanket and item. Lock positive increases in sorted order before comparing them with the allowance. Snapshot earlier project, packing, request and blanket links. See E-CTL-ACC-225, E-CTL-ACC-226, E-CTL-ACC-233 through E-CTL-ACC-239, E-CTL-ACC-249 and E-CTL-ACC-412.
2. Omitted identities mean deletion. Both quotation types use stored positive ordered quantities to block repricing and reductions below ordered stock. Only Quotation uses that map to block deletion. Supplier Quotation retains its earlier requests for quotation for status updates. Check retained reservations, issued proformas, opposite orders including components, manufacturing, fulfillment and billing. Cancel and delete eligible rows, repair related schedules and update request quantities before refreshing bins. Removing rows also restores quotation or sales order ordered quantities and refreshes source documents (E-CTL-ACC-495 through E-CTL-ACC-497). See E-CTL-ACC-221 through E-CTL-ACC-231, E-CTL-ACC-411 and E-CTL-ACC-445.
3. New rows require create permission. Resolve warehouse, units and missing list prices. For existing rows normalize factors and skip unchanged order rows only if the date also matches. Enforce stock floors, fulfillment locks, subcontracting and billed amounts. Persist each row and synchronize affected delivery schedules. A new row takes its item tax template as in E-CTL-ACC-213, and its tax rate map, unit factor, price and bin figures as in E-CTL-ACC-492 through E-CTL-ACC-494. On an existing row only quantity, rate, description, unit, factor, finished quantity and dates or bill of materials are written, and an omitted quantity, rate or description counts as zero or empty (E-CTL-ACC-500). See E-CTL-ACC-217 through E-CTL-ACC-220, E-CTL-ACC-232, E-CTL-ACC-240 through E-CTL-ACC-248 and E-CTL-ACC-250 through E-CTL-ACC-255.
4. Reload, recalculate and revalidate parent limits, then save. Refresh upstream quantities and statuses, inspect workflow rights after reload, validate whole units and rebuild reservations only for eligible unpicked sales orders with stock changes. In India the edit also re-runs GST item checks on save (E-CTL-ACC-501). See E-CTL-ACC-256 through E-CTL-ACC-261.

## Calculations

### Quantity and price

The ordinary line extension is rate times billed quantity, rounded at amount precision. A return with no movement outside Purchase Receipt uses the negative rate and a quantity-free debit note uses the rate. A stock-updating purchase invoice may include rejected units when both buying settings permit it and the supplier does not represent this same company. Stock quantity uses the unit factor with a unity fallback. A missing exchange factor is refused (E-CTL-ACC-188), and invoice conversion rules are E-CTL-ACC-164. See E-CTL-ACC-274, E-CTL-ACC-288 through E-CTL-ACC-294 and E-CTL-ACC-399.

### Inclusive charges and cumulative rounding

Represent each included charge as a fraction of exclusive net plus a fixed amount per item unit. A prior-amount percentage scales the referenced pair. A prior-total percentage scales its cumulative pair, which starts with the net itself. Deductions negate both components. Subtract total fixed contributions from the printed amount and divide by unity plus summed slopes. Keep unrounded net for subsequent calculations. Derive the net rate using billed quantity, including eligible rejected units. Account rate overrides are rounded at tax rate precision before forming coefficients. When row rounding is off, carry net rounding discrepancies only among rows sharing the same sorted tax map. See E-CTL-ACC-300 through E-CTL-ACC-304.

Fixed charges use the sum of applicable item nets. The last applicable item absorbs the residue. A zero denominator sends the full charge there. If every item is excluded the final working index is still the remainder target. Preserve unsigned item tax for subsequent amount references before applying valuation and deduction treatment to cumulative totals. Item tax details use successive differences of rounded cumulative company amounts. For each eligible reconciliation reset every sum and last detail index. Skip unlinked details and zero-rate Actual details, and count a blank amount as zero. See E-CTL-ACC-312 through E-CTL-ACC-312. A remaining discrepancy may adjust the last eligible detail by up to 1 for zero-decimal tax amounts or 0.5 otherwise, measured at five decimals. See E-CTL-ACC-307 through E-CTL-ACC-320. The skip applies to each item detail, not to the whole row. An Actual row whose rate is empty or zero records its item details at rate zero; if no item tax template gives that account another rate, reconciliation skips the row and its details may be off by the allocation rounding. If some items carry a non-zero template rate, only their details are summed and compared with the full row tax (E-CTL-ACC-505). Rows that are merged from mapped documents keep their item details only where the item mapper records the source row (E-CTL-ACC-263, E-CTL-ACC-264).

The sales invoice test `TestSalesInvoice.test_inclusive_tax_net_amount_rounding` illustrates the effect of rounding. Two items each have one unit at 379 with 21% tax included on net total. Rounded totals are disabled. The invoice debits receivables for the grand total and credits sales and tax for the separate components below. See E-CTL-ACC-278, E-CTL-ACC-301, E-CTL-ACC-315, E-CTL-ACC-322 and E-CTL-ACC-331 through E-CTL-ACC-332.

| Row rounding | Grand total discount | Net | Tax | Grand total and outstanding |
|---|---:|---:|---:|---:|
| Off | 0% | 626.45 | 131.55 | 758.00 |
| On | 0% | 626.44 | 131.56 | 758.00 |
| Either | 10% | 563.80 | 118.40 | 682.20 |

### Discounts and settlement

For distribution on net use net total. For distribution on grand total remove fixed charges, quantity charges and tracked dependent contributions. Allocate in proportion to the selected net, applying cumulative rounding residue to the current net and its opposite to the discount share. Cash or nontrade discounts on grand total bypass redistribution. Mapped discounts reduce item net directly and derive the header from the shares. See E-CTL-ACC-280, E-CTL-ACC-295, E-CTL-ACC-296 and E-CTL-ACC-328 through E-CTL-ACC-333.

The server tests inclusion numerically but selects excluded rows by raw falsiness. Add excluded discounted charges to gross, omit valuation-only amounts and reverse categorized deductions only on Purchase Order, Purchase Invoice, Purchase Receipt and Supplier Quotation. Subtract the last cumulative total rounded at that row’s total precision, numeric inclusive mapped discounts and any applied document discount. At adjustment precision retain a nonzero difference up to five units of the final tax amount precision. See E-CTL-ACC-321.

Grand total uses the last cumulative tax plus any admissible correction, or net total without charges. Convert total charges even when zero. For each charge field round before conversion and again at its base field precision. See E-CTL-ACC-322 through E-CTL-ACC-324. For sales the base net is retained when the net charge is zero. For all other types reset the two buckets to zero and test their separately rounded sums, so equal offsetting charges can still require conversion. The currency increment rounds an exact halfway remainder down. Reconcile converted rounded amounts against the base grand total. See E-CTL-ACC-321 through E-CTL-ACC-327 and E-CTL-ACC-419 through E-CTL-ACC-426.

Outstanding equals the selected payable total less advances, write-off and payments plus applicable cash change. Use invoice amounts when party and invoice currency agree, company amounts otherwise. For the advance cap, the foreign-party branch converts the chosen transaction total before subtracting the converted write-off. Outstanding itself can use an existing rounded base total. Preserve this distinction. Internal transfers and qualifying linked returns set the outstanding amount to zero. A paid Purchase Invoice pays itself from `paid_amount` or the whole outstanding (E-CTL-ACC-047, E-CTL-ACC-048). Removing a payment from an invoice recalculates its total advance (E-CTL-ACC-144). See E-CTL-ACC-047, E-CTL-ACC-048 and E-CTL-ACC-335 through E-CTL-ACC-343.

### Browser behavior

The tax grid alternates required input between fixed amount and rate. It filters accounts and centers, resets invalid references and reverts failed inclusion toggles. The calculation can fill a missing preceding reference while the server requires it. Changing advance choices can fetch payments. Selecting a tender resolves a company-specific account. The form repairs a bad tax row as well as refusing it (E-CTL-ACC-357, E-CTL-ACC-359). These behaviours exist only on forms that register them (E-CTL-ACC-468). See E-CTL-ACC-355 through E-CTL-ACC-361, E-CTL-ACC-377 and E-CTL-ACC-417.

Preview pricing, shipping, discount, exclusion and rounding run in E-CTL-ACC-362 through E-CTL-ACC-387. A cash or non-trade discount only lowers the grand total (E-CTL-ACC-465), company amounts use a round, multiply, round conversion (E-CTL-ACC-466), and custom charge bases need a browser registration separate from the server one (E-CTL-ACC-467). Client pricing applies across transaction previews. Only the blanket substitution is restricted to Sales Order, Quotation and Purchase Order. The preview defaults only quantities still undefined after Float rounding, which can already turn a missing value into zero. Round rate times effective units at amount precision. Divide mapped net by raw quantity. In each cumulative tax pass use discounted charges, omit valuation-only rows, negate deductions and round each step at that row’s total precision. Store each converted POS payment rounded at its own base amount precision. An automatic write-off suppresses default tender assignment on the repeat calculation while eligible paid fields still update. It skips outstanding changes for submitted, return and internal documents. For point-of-sale returns on Sales Invoice or POS Invoice, a mismatched refund uses the original mode only if the linked lookup returns exactly one payment row. Zero amounts count and two rows sharing a mode still take the default branch. The server replaces amounts only for nonconsolidated point-of-sale Sales Invoice returns past the internal transfer check and only when rounded payable exceeds summed payments at grand precision. A linked return with one current nonzero payment uses that row. Otherwise an available profile default replaces the collection. Both paths recalculate paid totals. See E-CTL-ACC-343, E-CTL-ACC-388 through E-CTL-ACC-394 and E-CTL-ACC-418. Print preview may prompt for missing company details (E-CTL-ACC-504).

## Ledger postings

The shared builder sets voucher and fiscal identity, applies regional and application fields, overlays dimensions and caller arguments, then fills applicable currency values. Company, account and transaction amounts can differ. For eligible foreign accounts without explicit account amounts the account conversion rounds to two decimals, and a missing rate refuses the row (E-CTL-ACC-197). A row inherits the document's against-voucher fields when the caller gives none (E-CTL-ACC-486). A posting date outside every active fiscal year is refused; without any posting date, several active years are refused (E-CTL-ACC-484). See E-CTL-ACC-083 through E-CTL-ACC-087, E-CTL-ACC-090, E-CTL-ACC-169, E-CTL-ACC-197 and E-CTL-ACC-267. Tax amounts grouped by account ignore the add or deduct direction (E-CTL-ACC-118).

| Operation | Debit | Credit | Basis and cancellation | Rules |
|---|---|---|---|---|
| Net precision residual | Round-off account outside purchases | Round-off account on purchase invoices | Signed base net less converted net rounded at net precision. The voucher supplies the remaining entries and reversal. | E-CTL-ACC-103, E-CTL-ACC-403, E-CTL-ACC-444 |
| Item discount | Item discount account | Income or qualifying legacy deferred account | Signed discount per unit times quantity. Convert and round separately. Reverse with invoice. | E-CTL-ACC-119 through E-CTL-ACC-122, E-CTL-ACC-215, E-CTL-ACC-404, E-CTL-ACC-427 |
| Header discount | Additional discount account | Offset arises in other invoice entries | Base discount, reversed with invoice | E-CTL-ACC-122, E-CTL-ACC-444 |
| Positive exchange difference | Party | Exchange account | Absolute company amount. Negative differences exchange sides. A payable journal account swaps sides except against journals or payments. Payments swap for purchase invoices and payable journal or payment targets. The party line references the target and the exchange line references the source. Cancel linked system journals. | E-CTL-ACC-102 through E-CTL-ACC-111 |
| Common-party sales invoice or purchase return | Primary party | Secondary party referencing invoice | Absolute outstanding. Reverse directions for purchase or sales return. Cancel qualifying generated journal when enabled. | E-CTL-ACC-161 through E-CTL-ACC-163, E-CTL-ACC-214, E-CTL-ACC-406 |
| Advance application | Supplier on purchases | Customer on sales | Reassign existing funds and rebuild payment rows after balance checks, except on the separate-account path. Unlinking can restore allocations to an order. | E-CTL-ACC-112, E-CTL-ACC-407 through E-CTL-ACC-410, E-CTL-ACC-437 through E-CTL-ACC-443, E-CTL-ACC-464 |
| Separate advance GL | Purchase reference or payment party offset for sales | Sales reference or payment party offset for purchases | Post on the effective reconciliation date. Convert allocations at the receipt source or payment target rate, round at base paid precision and reverse partially on cancellation. Journal and payment references have their own direction tests. | E-CTL-ACC-442, E-CTL-ACC-443, E-CTL-ACC-463 |

Item income uses ordinary income without deferral and deferred revenue for enabled nonreturns. Deferred returns require original links and membership in the qualifying set. Reuse a supplied empty set. When deriving the set, lock the original for linked candidates and check current postings before historical recognition in both currencies. The discount offset additionally requires a historical excess credit. See E-CTL-ACC-215, E-CTL-ACC-404 and E-CTL-ACC-427.

## Validations by document

Check distinct nonblank suppliers and bypass holds on marked returns. Select the posting date by field existence and use transaction date only if the posting field is absent. A blank selected date skips fiscal validation. See E-CTL-ACC-007 through E-CTL-ACC-009 and E-CTL-ACC-395.

| Scope | Decision | Rules |
|---|---|---|
| Returns against an original | Same party, later posting time, same currency and rate, rows that exist in the original, quantity and rate limits | E-CTL-ACC-434, E-CTL-ACC-435, E-CTL-ACC-474, E-CTL-ACC-475 |
| Shared transactions | Party availability, supplier holds, fiscal date, address ownership, allowed products, currency and dimensions | E-CTL-ACC-007 through E-CTL-ACC-009, E-CTL-ACC-016, E-CTL-ACC-030 through E-CTL-ACC-032, E-CTL-ACC-138 through E-CTL-ACC-143, E-CTL-ACC-395, E-CTL-ACC-398, E-CTL-ACC-476 |
| Invoices | Distinct party and line accounts, service dates, advance references, deferral accounts and totals | E-CTL-ACC-014, E-CTL-ACC-034 through E-CTL-ACC-039, E-CTL-ACC-054, E-CTL-ACC-335 |
| Returns and debit notes | Same source account, stock movement, rates, dates, party, quantities and original row exemptions | E-CTL-ACC-010, E-CTL-ACC-033, E-CTL-ACC-088, E-CTL-ACC-089, E-CTL-ACC-140, E-CTL-ACC-432 through E-CTL-ACC-436 |
| Internal transactions | Outward links, counterpart currency, rate tolerance, override role, transfer pricing and unrealized account | E-CTL-ACC-055 through E-CTL-ACC-061, E-CTL-ACC-159, E-CTL-ACC-160 |
| Delivery and receipt billing | Sum prior submitted and current rows per source. Compare excess strictly beyond one smallest precision unit. Use magnitudes for two negative values. | E-CTL-ACC-123 through E-CTL-ACC-128, E-CTL-ACC-430, E-CTL-ACC-431 |
| Orders and quotations | Status, permissions, units and quantities, deletion dependencies and workflow | E-CTL-ACC-217 through E-CTL-ACC-261 |
| Tax rows | Master eligibility, row ordering, account, cost center, valuation and inclusion | E-CTL-ACC-081, E-CTL-ACC-082, E-CTL-ACC-189 through E-CTL-ACC-196, E-CTL-ACC-284 |
| Assets and landed costs | Choose a finance book when required. Fill missing expense currency and require an exchange rate before conversion. | E-CTL-ACC-165, E-CTL-ACC-352 through E-CTL-ACC-354 |

Support checks used by these validations: stock and fixed asset item subsets (E-CTL-ACC-130, E-CTL-ACC-131), the company default lookup that refuses an empty value (E-CTL-ACC-129), the company abbreviation (E-CTL-ACC-136), the missing party account refusal (E-CTL-ACC-137), and the supplier hold snapshot, which does not judge release dates (E-CTL-ACC-212). Zero quantity and missing accounts raise their own typed errors (E-CTL-ACC-089, E-CTL-ACC-469). Item rows without a reference, a disabled price list, dates and service periods are covered by E-CTL-ACC-001 through E-CTL-ACC-062.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Accounts Settings `add_taxes_from_item_tax_template` | Adds missing tax accounts from item templates. | E-CTL-ACC-077, E-CTL-ACC-079, E-CTL-ACC-216 |
| Accounts Settings `add_taxes_from_taxes_and_charges_template` | Loads header template taxes before item template taxes. | E-CTL-ACC-077 |
| Accounts Settings `allow_multi_currency_invoices_against_single_party_account` | Skips the invoice versus party account currency comparison when no earlier ledger currency exists. | E-CTL-ACC-143 |
| Accounts Settings `automatically_fetch_payment_terms` | Enables upstream schedules. | E-CTL-ACC-146 |
| Accounts Settings `credit_controller` | Permits extended maturity. | E-CTL-ACC-396 |
| Accounts Settings `delete_linked_ledger_entries` | Enables ledger cleanup. | E-CTL-ACC-028 |
| Accounts Settings `enable_common_party_accounting` | Enables linked customer and supplier reconciliation and cancellation of the qualifying generated journal. | E-CTL-ACC-161, E-CTL-ACC-406 |
| Accounts Settings `enable_immutable_ledger` | Blocks deletion of cancelled transactions. | E-CTL-ACC-027 |
| Accounts Settings `maintain_same_internal_transaction_rate` | Compares linked item rates on internal orders and invoices. | E-CTL-ACC-058 |
| Accounts Settings `maintain_same_rate_action` | Stop blocks mismatches unless a role override applies. Other choices warn. | E-CTL-ACC-059 |
| Accounts Settings `make_payment_via_journal_entry` | Controls the exposed payment option. | E-CTL-ACC-003 |
| Accounts Settings `over_billing_allowance` | Supplies the fallback percentage. | E-CTL-ACC-123 |
| Accounts Settings `role_allowed_to_over_bill` | Permits excess billing. A signed aggregate excess above 0.1 still produces a notice. | E-CTL-ACC-124 |
| Accounts Settings `role_to_override_stop_action` | Permits bypass via current user role membership. | E-CTL-ACC-059 |
| Accounts Settings `round_row_wise_tax` | Supplies the per-row rounding flag. | E-CTL-ACC-278, E-CTL-ACC-350 |
| Accounts Settings `show_inclusive_tax_in_print` | Gates inclusive display. | E-CTL-ACC-099 |
| Accounts Settings `show_taxes_as_table_in_print` | Supplies the table choice. | E-CTL-ACC-100 |
| Accounts Settings `unlink_advance_payment_on_cancelation_of_order` | Unlinks payment references before refreshing order advances. | E-CTL-ACC-115, E-CTL-ACC-133 |
| Accounts Settings `unlink_payment_on_cancellation_of_invoice` | Requests payment unlinking on cancellation of either invoice type, Payment Entry or Journal Entry. | E-CTL-ACC-114 |
| Buying Settings `allow_negative_rates_for_items` | Permits negative item rates on the purchase side and exempts Purchase Order from the nonnegative base total check. | E-CTL-ACC-013, E-CTL-ACC-432 |
| Buying Settings `allow_zero_qty_in_purchase_order` | Permits purchase zero quantities. | E-CTL-ACC-240 |
| Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` | Exempts purchase invoice amount checks, uses received units for quantity checks and can include rejected units in the billed quantity. | E-CTL-ACC-124, E-CTL-ACC-294, E-CTL-ACC-430 |
| Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` | Uses quantity in place of amount for the receipt billing comparison. | E-CTL-ACC-430 |
| Buying Settings `set_valuation_rate_for_rejected_materials` | Required together with rejected-unit billing to include rejected units in eligible invoice calculations. | E-CTL-ACC-294 |
| Company `exchange_gain_loss_account` | Supplies the default offset. | E-CTL-ACC-108, E-CTL-ACC-112 |
| Company `reconciliation_takes_effect_on` | Selects payment posting date, today or the later payment and target date for separately booked advances. | E-CTL-ACC-442 |
| Company `role_allowed_for_frozen_entries` | Authorizes frozen transactions. | E-CTL-ACC-138 |
| Company `round_off_account` and `round_off_cost_center` | Provides residual posting defaults. A missing account falls back to the default expense account. | E-CTL-ACC-403 |
| Company `unrealized_profit_loss_account` | Provides the transfer offset. | E-CTL-ACC-159 |
| Currency `smallest_currency_fraction_value` | Supplies the increment for rounding totals. Exact half increments round down. | E-CTL-ACC-424, E-CTL-ACC-425 |
| Global Defaults `disable_rounded_total` | Controls documents lacking the local switch. | E-CTL-ACC-158 |
| POS Profile `write_off_limit` | Bounds automatic settlement. | E-CTL-ACC-339 |
| Payment Terms Template `allocate_payment_based_on_payment_terms` | Permits a fresh fetch of eligible upstream terms when automatic fetch is enabled. | E-CTL-ACC-149 |
| Pricing Rule `dont_enforce_free_item_qty` | Preserves free rows. | E-CTL-ACC-072 |
| Selling Settings `allow_negative_rates_for_items` | Permits negative item rates on the sales side and exempts Sales Order from the nonnegative base total check. | E-CTL-ACC-013, E-CTL-ACC-432 |
| Selling Settings `allow_zero_qty_in_sales_order` | Permits sales zero quantities. | E-CTL-ACC-240 |
| Selling Settings and Buying Settings `blanket_order_allowance` | Supplies the permitted percentage above the blanket quantity for the corresponding order type. | E-CTL-ACC-412 |
| Selling Settings `enable_discount_accounting` | Enables separate item discount entries and affects the accounts used by returns. | E-CTL-ACC-121, E-CTL-ACC-122 |
| Stock Settings `allow_uom_with_conversion_rate_defined_in_item` | Enforces configured units. | E-CTL-ACC-225 |
| Company `default_letter_head` | Provides a missing letterhead. | E-CTL-ACC-019 |
| Company deferred account defaults | Fill empty item deferral accounts where the matching deferral is enabled. | E-CTL-ACC-034 |
| System Settings `float_precision` | Provides fallback precision for ordinary numeric fields. | E-CTL-ACC-419 |
| System Settings `apply_strict_user_permissions` | Removes the automatic allowance for blank dimensions when the payment lookup receives a list of values. | E-CTL-ACC-202 |
| System Settings `use_number_format_from_currency` | Prefers a configured currency number format over the locale format when deriving precision. | E-CTL-ACC-419 |
| System Settings `rounding_method` | Chooses the default rounding algorithm. Legacy banker rounding applies when no method is specified. | E-CTL-ACC-420 through E-CTL-ACC-426 |
| System Settings `currency_precision` | Supplies monetary precision and the fallback for advance allocation comparisons. | E-CTL-ACC-419, E-CTL-ACC-439 |
| Accounts Settings, Repost Allowed Types `document_type` | Only listed invoice types can be reposted after submission. | E-CTL-ACC-428 |
| Item `over_billing_allowance` | A nonzero item allowance takes priority over the accounts setting. | E-CTL-ACC-123 |
| GST Settings `round_off_gst_values` (India) | Rounds GST account taxes to whole units for company-currency documents. | E-CTL-ACC-278, E-CTL-ACC-345 |
| Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` and `allow_to_edit_stock_uom_qty_for_sales` | Change how the sales order ordered quantity is rebuilt after purchase rows are removed. | E-CTL-ACC-496 |
| Buying Settings `disable_last_purchase_rate` | Stops the last purchase rate update after an order edit. | E-CTL-ACC-258 |
| Selling Settings `sales_update_frequency` | Project totals refresh after an edit only for Each Transaction. | E-CTL-ACC-259 |
| Company `default_selling_terms` and `default_buying_terms` | Default terms on load and save. | E-CTL-ACC-472, E-CTL-ACC-473 |
| Invoice `allocate_advances_automatically` and `only_include_allocated_payments` | Refetch advances, and limit them to order-linked payments. | E-CTL-ACC-051, E-CTL-ACC-095, E-CTL-ACC-360 |
| Payment `book_advance_payments_in_separate_party_account` | Selects the party account and the separate advance posting. | E-CTL-ACC-108, E-CTL-ACC-463 |
| POS Profile `set_grand_total_to_default_mop` | Fills the default tender in the form. | E-CTL-ACC-391 |
| Document `write_off_outstanding_amount_automatically` | Writes off the remaining outstanding in the form and server. | E-CTL-ACC-342, E-CTL-ACC-394 |
| Print setting `compact_item_print` | Compact item columns. | E-CTL-ACC-471 |
| Default `allow_sales_order_creation_for_expired_quotation` | Shows the edit button on an expired Quotation, although the server still refuses. | E-CTL-ACC-503 |
| Hooks `fields_for_group_similar_items` and `erpnext_taxable_base_resolvers` | Extend print grouping and custom charge bases. | E-CTL-ACC-145, E-CTL-ACC-316, E-CTL-ACC-467 |

## Scheduled and background work

The application registers `erpnext.controllers.accounts_controller.update_invoice_status` under `daily_maintenance`. Sum installments strictly before today. Compare payments implied by total less outstanding with this sum. Only submitted positive balances starting in the Unpaid or Partly Paid status families qualify. Sales has an additional point-of-sale due-date expression. Preserve the Discounted suffix in the overdue state. This is a bulk update with no symmetric reset here. See E-CTL-ACC-203 and E-CTL-ACC-204.

E-CTL-ACC-167 submits a Repost Accounting Ledger document. Queue handling beyond submission belongs to that service. No other scheduler target was present in the package hook search (E-CTL-ACC-470). Auto Repeat is not scheduled by this package, but its hooks refresh rates and invoice fields (E-CTL-ACC-065, E-CTL-ACC-429).

## Callable methods

The first two methods operate on the supplied transaction. Module methods below use the prefix `erpnext.controllers.accounts_controller` except for the last two, which use `erpnext.controllers.taxes_and_totals`.

| Method | Purpose | Rules |
|---|---|---|
| `AccountsController.apply_shipping_rule` | Apply selected rule and recalculate | E-CTL-ACC-092, E-CTL-ACC-400 through E-CTL-ACC-402 |
| `AccountsController.set_advances` | Require both read rights and rebuild allocations | E-CTL-ACC-094 through E-CTL-ACC-098 |
| `get_tax_rate` | Read permitted account rate and display name | E-CTL-ACC-182 |
| `get_default_taxes_and_charges` | Find an authorized replacement company template | E-CTL-ACC-183 through E-CTL-ACC-185 |
| `get_taxes_and_charges` | Copy selected tax rows without record identities | E-CTL-ACC-186, E-CTL-ACC-187 |
| `get_payment_terms` | Read template and expand installments | E-CTL-ACC-205, E-CTL-ACC-206 |
| `get_payment_term_details` | Calculate one installment and its dates | E-CTL-ACC-207 through E-CTL-ACC-210 |
| `update_child_qty_rate` | Replace order or quotation items with full downstream synchronization | E-CTL-ACC-216 through E-CTL-ACC-261, E-CTL-ACC-445, E-CTL-ACC-492 through E-CTL-ACC-500 |
| `get_missing_company_details` | Decide whether print details can and should be requested | E-CTL-ACC-268 through E-CTL-ACC-270 |
| `update_company_master_and_address` | Accept a POST to fill authorized company details and update the document address | E-CTL-ACC-271 through E-CTL-ACC-273 |
| `get_round_off_applicable_accounts` | Resolve regional whole-unit accounts under company context | E-CTL-ACC-345 |
| `get_rounding_tax_settings` | Expose the row rounding switch | E-CTL-ACC-350 |
| `erpnext.accounts.doctype.sales_invoice.sales_invoice.get_bank_cash_account` | Permission-checked account for a mode of payment | E-CTL-ACC-417 |
| `erpnext.controllers.sales_and_purchase_return.get_payment_data` | Original tenders of a point-of-sale invoice | E-CTL-ACC-418 |

## India-specific behaviour

The sources read here also include India compliance code, and these behaviours come from it.

- GST accounts of the company join the list of accounts whose tax is rounded to whole units, only for an Indian company, with GST Settings `round_off_gst_values` on and a conversion rate that is empty or 1 (E-CTL-ACC-278, E-CTL-ACC-319, E-CTL-ACC-345).
- A filled `company_gstin` of the document is copied onto ledger rows (E-CTL-ACC-084, E-CTL-ACC-267).
- After an order edit, saving re-runs GST item treatment, HSN, account, tax detail and template checks (E-CTL-ACC-501).

## Other regional behaviour

The base electronic invoice extension is empty and the base regional ledger extension does nothing unless a region overrides it. Italy overrides validation and itemized taxes. Saudi Arabia and the United Arab Emirates share the Emirates itemized tax updater. The breakdown requires taxes. Skip missing links and valuation-only charges, then keep the first rate per item key and description. The Gulf updater rounds rates and each tax contribution separately. Italy looks up by code and applies the unrounded sum of retained rates. See E-CTL-ACC-265 through E-CTL-ACC-267, E-CTL-ACC-275 through E-CTL-ACC-277, E-CTL-ACC-346, E-CTL-ACC-347, E-CTL-ACC-413 and E-CTL-ACC-470. Other installed regional applications can supply further implementations.

## Reports

This package defines no reports. The nearest outputs are the printed tax breakdown (E-CTL-ACC-344, E-CTL-ACC-348, E-CTL-ACC-349) and grouped print items (E-CTL-ACC-145).

## Porting notes

- Preserve the distinction between absent, null, empty, numeric zero and an explicitly supplied zero. The price flag, schedule fallback, selected payment and tax exclusion paths depend on it. See E-CTL-ACC-049, E-CTL-ACC-148, E-CTL-ACC-218 and E-CTL-ACC-304.
- Retain before-save snapshots, field metadata, per-row precision and cached company context. A converted cumulative total can differ from the sum of independently converted values. System Settings selects server rounding and the browser uses the boot setting, both defaulting to legacy banker rounding. The server and browser have different negative tie behavior in legacy rounding. See E-CTL-ACC-297, E-CTL-ACC-317 through E-CTL-ACC-319 and E-CTL-ACC-419 through E-CTL-ACC-426.
- Keep child replacement atomic. Explicit locks protect positive blanket increases and historical deferred recognition. Duplicate exchange checks and advance selection involve separate reads and writes. A repeated request can race with another request. Direct writes can precede later workflow rejection. See E-CTL-ACC-104, E-CTL-ACC-226, E-CTL-ACC-260, E-CTL-ACC-404 and E-CTL-ACC-438.
- Keep request-local flags isolated, including temporary company, row rounding, permission bypass and party-validation suppression. Avoid persisting intermediate tax object references. Bulk insert after naming and guard against duplicate processing. See E-CTL-ACC-299, E-CTL-ACC-351 and E-CTL-ACC-443.
- Item-by-tax loops repeat during discounts, shipping and template correction. Cache metadata and master reads, preserve row ordering and test independently rounded totals. Repeated same-day payment candidates lack a secondary ordering key. Grouped print and positional child comparisons require care with repeated item codes and list length changes. See E-CTL-ACC-145, E-CTL-ACC-198, E-CTL-ACC-202, E-CTL-ACC-262 and E-CTL-ACC-307.
- Keep compatibility entry points for inclusive adjustment and make custom tax base resolvers safe to call repeatedly. Regional hooks can change display fields after tax aggregation. See E-CTL-ACC-316, E-CTL-ACC-321 and E-CTL-ACC-344 through E-CTL-ACC-349.
- Several behaviours look accidental and should be decided on purpose. The company currency cache never hits (E-CTL-ACC-002). New order rows are permission-checked only after omitted rows were deleted, so the request must roll back as a whole (E-CTL-ACC-233). The finance book requirement and the tax map helper have no caller (E-CTL-ACC-118, E-CTL-ACC-165). The advance journal query drops its reference filter when neither alternative applies (E-CTL-ACC-198).

## Open questions

- Which remaining item and serial restrictions does the separate return controller enforce? See E-CTL-ACC-013.
- Which defaults does the external item lookup return for each context? See E-CTL-ACC-066.
- Does the database expression enforce the intended point-of-sale date conjunction? See E-CTL-ACC-204.
- Which approval thresholds and rate limits do the parent validators apply? See E-CTL-ACC-256.
- What limits do budget and credit services enforce? See E-CTL-ACC-257.
- Which downstream overflow limits apply under each status updater configuration? See E-CTL-ACC-433.
- Which other rows count as consumers of the relocated stock? See E-CTL-ACC-436.
- Does an external application call the tax map or supplier hold snapshot helpers? See E-CTL-ACC-118 and E-CTL-ACC-212.
- Is the previous-total reference always numeric when its refusal message is built? See E-CTL-ACC-195.
- Does the framework itself stop removal of an ordered Supplier Quotation row, or writes to a cancelled or draft parent? See E-CTL-ACC-223 and E-CTL-ACC-499.
- How do stored item details of non-recomputed tax rows survive a later recalculation? See E-CTL-ACC-299.
- Is the looser discount limit on repeated returns intended? See E-CTL-ACC-328.
- Which subclasses replace the after-save handler without calling the base one? See E-CTL-ACC-351.
- Do customisations or other scripts change which form handlers fire? See E-CTL-ACC-361 and E-CTL-ACC-468.
- What value does an empty Actual rate take in the item tax map on a later pass? See E-CTL-ACC-505.

Two database details merit integration checks. The payment duplicate lookup and the journal creator differ in capitalization of the exchange subtype. Also confirm how grouping of the against-voucher delink condition translates into the target query language. See E-CTL-ACC-028 and E-CTL-ACC-107. The package test checklist is empty. Selected Sales Invoice and Sales Order tests outside the package provide static examples. No source code was executed.
