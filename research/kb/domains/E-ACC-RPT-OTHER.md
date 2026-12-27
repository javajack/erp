# E-ACC-RPT-OTHER: Registers, margin, tax and other accounting reports

Rules are referred to by their full ids in `research/kb/rules/E-ACC-RPT-OTHER.jsonl`. Ranges written "from one id to another" include every rule in between. A few numbers are unused because duplicate rules were merged.

## Purpose and scope

The package holds reports over ledgers, invoices, delivery and receipt documents, assets and withholding records. They only read: none of its rules writes an accounting entry or changes a document.

| Group | Reports |
|---|---|
| Registers | Sales Register, Purchase Register, Item-wise Sales Register, Item-wise Purchase Register, POS Register, Day Book |
| Margin and profit | Gross Profit, Gross and Net Profit Report |
| Assets | Asset Depreciation Ledger, Asset Depreciations and Balances |
| Unbilled or unreceived items | Delivered Items To Be Billed, Received Items To Be Billed, Billed Items To Be Received |
| Tax | Tax Withholding Details, TDS Computation Summary |
| Sales analysis | Sales Partners Commission, Sales Payment Summary, Inactive Sales Items, Sales Invoice Trends, Purchase Invoice Trends |
| Payments and controls | Payment Period Based On Invoice Date, Cheques and Deposits Incorrectly cleared, Invalid Ledger Entries, Calculated Discount Mismatch |
| Template driven | Custom Financial Statement |

The package also has the browser helper that adds accounting dimension filters to report screens E-ACC-RPT-OTHER-001.

## Entities

The package defines no document types (`doctypes.tsv` has no entries). It reads documents owned by other packages.

| Data read | What it supplies | Used by |
|---|---|---|
| General ledger entries | posted debits and credits | asset reports, Day Book, Invalid Ledger Entries, register ledger views |
| Payment ledger entries | payments against invoices | Payment Period, Invalid Ledger Entries |
| Sales, POS and Purchase Invoices with lines, taxes and payment rows | amounts, accounts, parties | registers, Gross Profit, commission, payment summary, unbilled reports |
| Delivery Notes, Purchase Receipts, Sales and Purchase Orders | delivered, received and billed figures | unbilled reports, Gross Profit, registers |
| Stock ledger entries, Packed Items | costs and bundle contents | Gross Profit |
| Assets, Asset Repairs, Asset Capitalizations | cost, depreciation, disposal | asset reports |
| Tax Withholding Entries | withheld tax by party | withholding reports |
| Version history | changes of discount fields | Calculated Discount Mismatch |
| Payment Entries, Journal Entries | money movement | register ledger views, cheque report, payment summary |

## Lifecycle and states

No document changes state here. What matters is which states are read:

- Most reports read submitted documents only, for example the POS Register E-ACC-RPT-OTHER-201, commission E-ACC-RPT-OTHER-241 and the invoice registers E-ACC-RPT-OTHER-221, E-ACC-RPT-OTHER-263.
- The Calculated Discount Mismatch report also reads drafts E-ACC-RPT-OTHER-069.
- Ledger reports exclude cancelled general ledger rows E-ACC-RPT-OTHER-036, E-ACC-RPT-OTHER-080, and delinked payment ledger rows E-ACC-RPT-OTHER-147, E-ACC-RPT-OTHER-194.
- Invalid Ledger Entries finds ledger rows whose voucher is not submitted E-ACC-RPT-OTHER-149.
- "As on date" reports rebuild the position at a past date from the posting dates of later or earlier invoices, returns and receipts E-ACC-RPT-OTHER-062, E-ACC-RPT-OTHER-176.
- The sales and purchase line registers list returns and opening entries E-ACC-RPT-OTHER-157, E-ACC-RPT-OTHER-169; Gross Profit leaves out opening entries E-ACC-RPT-OTHER-130.

## Main flows

### Register reports (Sales Register and Purchase Register)

1. The date order is checked, and the ledger view requires a customer or supplier E-ACC-RPT-OTHER-209, E-ACC-RPT-OTHER-252.
2. Invoices are selected under the user's permissions E-ACC-RPT-OTHER-221, E-ACC-RPT-OTHER-263, with the common header and line filters E-ACC-RPT-OTHER-222.
3. In the ledger view, payment entries and journal entries of the party are added E-ACC-RPT-OTHER-223, E-ACC-RPT-OTHER-224, E-ACC-RPT-OTHER-225, E-ACC-RPT-OTHER-265.
4. When nothing is found, only the columns are returned with a message E-ACC-RPT-OTHER-210, E-ACC-RPT-OTHER-253.
5. Account columns are built from the accounts actually used E-ACC-RPT-OTHER-220, E-ACC-RPT-OTHER-262.
6. Amounts are collected per invoice and account E-ACC-RPT-OTHER-226, E-ACC-RPT-OTHER-227, E-ACC-RPT-OTHER-228, E-ACC-RPT-OTHER-229, E-ACC-RPT-OTHER-266, E-ACC-RPT-OTHER-267, E-ACC-RPT-OTHER-268, and related documents are gathered E-ACC-RPT-OTHER-230, E-ACC-RPT-OTHER-269, E-ACC-RPT-OTHER-270, E-ACC-RPT-OTHER-271.
7. Rows are filled E-ACC-RPT-OTHER-212 to E-ACC-RPT-OTHER-216, E-ACC-RPT-OTHER-254 to E-ACC-RPT-OTHER-260; the ledger view gets an opening row and a running balance E-ACC-RPT-OTHER-211, E-ACC-RPT-OTHER-237, E-ACC-RPT-OTHER-257.

### Gross Profit

1. The date order is checked and the column set of the grouping is chosen E-ACC-RPT-OTHER-094.
2. Lines, drop-ship rates, delivery figures, bundles, non-stock items and returns are loaded in a fixed order E-ACC-RPT-OTHER-100, E-ACC-RPT-OTHER-129 to E-ACC-RPT-OTHER-141.
3. Returns without a line link are spread over lines E-ACC-RPT-OTHER-113, E-ACC-RPT-OTHER-114, E-ACC-RPT-OTHER-115.
4. Lines are processed in reverse list order E-ACC-RPT-OTHER-104: a buying amount is found E-ACC-RPT-OTHER-106, returns are netted E-ACC-RPT-OTHER-109 and profit is computed E-ACC-RPT-OTHER-108.
5. Lines are merged into groups E-ACC-RPT-OTHER-110, E-ACC-RPT-OTHER-111, E-ACC-RPT-OTHER-112 or laid out as an invoice tree E-ACC-RPT-OTHER-096, E-ACC-RPT-OTHER-135, E-ACC-RPT-OTHER-136.
6. A total row is added E-ACC-RPT-OTHER-097, E-ACC-RPT-OTHER-098, E-ACC-RPT-OTHER-099.

### Unbilled delivery and receipt items

1. The calling report passes its document type, party field, date field, ordering and reference filter E-ACC-RPT-OTHER-085, E-ACC-RPT-OTHER-232.
2. The company permission is checked, and each line's billed, returned and pending amounts are computed E-ACC-RPT-OTHER-176, E-ACC-RPT-OTHER-180, E-ACC-RPT-OTHER-181.
3. Lines that qualify are kept E-ACC-RPT-OTHER-177, E-ACC-RPT-OTHER-179.
4. Billing raised against order lines after the as-on date is removed from the figures E-ACC-RPT-OTHER-178, E-ACC-RPT-OTHER-183 to E-ACC-RPT-OTHER-190, E-ACC-RPT-OTHER-233.

### Billed items to be received

1. The company permission is checked E-ACC-RPT-OTHER-060.
2. For each invoice row the quantity received as on the date is netted E-ACC-RPT-OTHER-062, E-ACC-RPT-OTHER-063, E-ACC-RPT-OTHER-064, E-ACC-RPT-OTHER-065, E-ACC-RPT-OTHER-067.
3. Rows still short are listed E-ACC-RPT-OTHER-061.

### Tax withholding

1. Both dates are required E-ACC-RPT-OTHER-272; the summary also requires one fiscal year E-ACC-RPT-OTHER-282.
2. Submitted withholding entries are selected E-ACC-RPT-OTHER-273 and filtered by party permission E-ACC-RPT-OTHER-274.
3. Party and reference document details are added and rows sorted E-ACC-RPT-OTHER-275, E-ACC-RPT-OTHER-276, E-ACC-RPT-OTHER-277.
4. The summary groups the same rows E-ACC-RPT-OTHER-283.

## Calculations

### Gross Profit

| Figure | How it is computed | Rules |
|---|---|---|
| Selling amount | Line base net amount at currency precision | E-ACC-RPT-OTHER-104 |
| Buying amount | By source: debit note 0; product bundle; delivery from the invoice; delivery through the sales order; single item | E-ACC-RPT-OTHER-106 |
| Single item cost | Drop-ship rate; last purchase rate for non-stock items with project or cost center; stock ledger of the voucher; delivery note figures; sales order delivery average; incoming rate at the line date | E-ACC-RPT-OTHER-121, E-ACC-RPT-OTHER-122, E-ACC-RPT-OTHER-123, E-ACC-RPT-OTHER-126, E-ACC-RPT-OTHER-127, E-ACC-RPT-OTHER-128 |
| Drop-ship rate | From supplier invoices, else from purchase orders | E-ACC-RPT-OTHER-124, E-ACC-RPT-OTHER-125 |
| Bundle cost | Sum of packed item costs, scaled by the billed share | E-ACC-RPT-OTHER-105, E-ACC-RPT-OTHER-117 to E-ACC-RPT-OTHER-120 |
| Unit rates | Amounts over quantity at float precision; no valuation rate for supplier-delivered lines | E-ACC-RPT-OTHER-107 |
| Profit and percentage | Selling less buying (plus the absolute value when buying is negative); percentage over absolute selling | E-ACC-RPT-OTHER-108, E-ACC-RPT-OTHER-112 |
| Sales person share | Allocated percentage of base net amount | E-ACC-RPT-OTHER-131 |
| Payment term share | Amounts scaled by the term portion | E-ACC-RPT-OTHER-111 |
| Totals | Not rounded profit; percentage rounded to currency precision; sales person totals count a line once | E-ACC-RPT-OTHER-097, E-ACC-RPT-OTHER-098, E-ACC-RPT-OTHER-099 |

### Gross and net profit

| Figure | How it is computed | Rules |
|---|---|---|
| Inputs | Income and Expense balances per period | E-ACC-RPT-OTHER-087 |
| Account selection | By the include-in-gross flag, then group totals recomputed | E-ACC-RPT-OTHER-090, E-ACC-RPT-OTHER-091 |
| Gross profit | First gross income row minus first gross expense row | E-ACC-RPT-OTHER-092 |
| Net profit | Total income minus total expense | E-ACC-RPT-OTHER-093 |

### Assets

- Depreciation ledger: running accumulated depreciation E-ACC-RPT-OTHER-038, E-ACC-RPT-OTHER-039, value after depreciation E-ACC-RPT-OTHER-040, cost adjustments including repair stock E-ACC-RPT-OTHER-041, E-ACC-RPT-OTHER-042.
- Balances by category: cost roll-forward E-ACC-RPT-OTHER-046, E-ACC-RPT-OTHER-047; depreciation movement E-ACC-RPT-OTHER-048, E-ACC-RPT-OTHER-049; value adjustments E-ACC-RPT-OTHER-051, E-ACC-RPT-OTHER-053, E-ACC-RPT-OTHER-054.
- Balances by asset: E-ACC-RPT-OTHER-052, E-ACC-RPT-OTHER-055 to E-ACC-RPT-OTHER-058.
- Finance book choice: E-ACC-RPT-OTHER-037 for the ledger, E-ACC-RPT-OTHER-050 for the balances.

### As-on-date billing and receipt

- Pending amount = base amount less billed (net of later billing) times conversion rate, less returned value E-ACC-RPT-OTHER-176.
- Order-level billing is spread first in, first out for deliveries E-ACC-RPT-OTHER-189 and by quantity or amount for receipts E-ACC-RPT-OTHER-190; the change after the date is converted and rounded E-ACC-RPT-OTHER-183.
- Invoice credits reduce delivery lines made from invoices E-ACC-RPT-OTHER-184.
- One receipt row is shared among invoices in posting order E-ACC-RPT-OTHER-065.

### Registers

- Item-wise: rate per stock unit E-ACC-RPT-OTHER-150, E-ACC-RPT-OTHER-159; taxes per line E-ACC-RPT-OTHER-154, E-ACC-RPT-OTHER-172, E-ACC-RPT-OTHER-173, E-ACC-RPT-OTHER-174; percentages and subtotals E-ACC-RPT-OTHER-160, E-ACC-RPT-OTHER-161, E-ACC-RPT-OTHER-162.
- Purchase Register: net total and tax E-ACC-RPT-OTHER-213, debit E-ACC-RPT-OTHER-218, credit E-ACC-RPT-OTHER-216, outstanding in company currency E-ACC-RPT-OTHER-214, E-ACC-RPT-OTHER-215.
- Sales Register: net total E-ACC-RPT-OTHER-255, tax E-ACC-RPT-OTHER-256, debit E-ACC-RPT-OTHER-258, credit E-ACC-RPT-OTHER-260, outstanding E-ACC-RPT-OTHER-259.
- Payment entry rows: grand total includes non-exchange deductions converted by the exchange rate E-ACC-RPT-OTHER-224.

### Other

- Payment age and delay, with ranges at 30, 60 and 90 days E-ACC-RPT-OTHER-192.
- Paid amount of POS invoices E-ACC-RPT-OTHER-202; grand total counted once E-ACC-RPT-OTHER-203; subtotals E-ACC-RPT-OTHER-204.
- Commission totals and average rate E-ACC-RPT-OTHER-240, E-ACC-RPT-OTHER-242.
- Collected amounts per payment mode, less cash change E-ACC-RPT-OTHER-250, E-ACC-RPT-OTHER-251.
- Day Book leg balances E-ACC-RPT-OTHER-081.
- Parsing a formatted amount from history E-ACC-RPT-OTHER-072.

## Ledger postings

| Posting | Accounts | Reversal |
|---|---|---|
| None: the package posts nothing | not applicable | not applicable |

## Validations by document

No document is validated or saved. The refusals are on report runs.

| Report | Refused when | Rules |
|---|---|---|
| Asset Depreciation Ledger | From Date after To Date; a different finance book while default book assets are included | E-ACC-RPT-OTHER-035, E-ACC-RPT-OTHER-037 |
| Asset Depreciations and Balances | no access to company; wrong date order | E-ACC-RPT-OTHER-044 |
| Billed Items To Be Received | no access to company | E-ACC-RPT-OTHER-060 |
| Unbilled delivery and receipt reports | no access to company | E-ACC-RPT-OTHER-176 |
| Day Book | no company; wrong date order | E-ACC-RPT-OTHER-079 |
| Gross Profit | wrong date order | E-ACC-RPT-OTHER-094 |
| Inactive Sales Items | `based_on` not Sales Order or Sales Invoice | E-ACC-RPT-OTHER-143 |
| Invalid Ledger Entries | no filters or company; wrong date order | E-ACC-RPT-OTHER-146 |
| Item-wise registers | wrong date order | E-ACC-RPT-OTHER-150, E-ACC-RPT-OTHER-158 |
| Payment Period | wrong date order; payment type and party type disagree | E-ACC-RPT-OTHER-191 |
| POS Register | missing company or dates; wrong date order; filtering and grouping on the same field | E-ACC-RPT-OTHER-205, E-ACC-RPT-OTHER-206 |
| Purchase Register and Sales Register | wrong date order; ledger view without a party | E-ACC-RPT-OTHER-209, E-ACC-RPT-OTHER-252 |
| Sales Register ledger view | user may not read the party | E-ACC-RPT-OTHER-237 |
| Sales Partners Commission | wrong date order | E-ACC-RPT-OTHER-240 |
| Sales Payment Summary | wrong date order | E-ACC-RPT-OTHER-244 |
| Tax Withholding Details | a date missing or wrong order | E-ACC-RPT-OTHER-272 |
| TDS Computation Summary | dates in different fiscal years | E-ACC-RPT-OTHER-282 |
| Trend reports | required trend filters missing or conflicting | E-ACC-RPT-OTHER-208, E-ACC-RPT-OTHER-239 |

Screen-only checks: a party cannot be entered before a party type E-ACC-RPT-OTHER-020, E-ACC-RPT-OTHER-028, E-ACC-RPT-OTHER-029.

Permission filtering of rows is uneven. It is applied in, for example, the Day Book E-ACC-RPT-OTHER-080, Gross Profit lines E-ACC-RPT-OTHER-130, POS Register E-ACC-RPT-OTHER-201, payment rows E-ACC-RPT-OTHER-195, payment summary E-ACC-RPT-OTHER-248, withholding entries E-ACC-RPT-OTHER-274 and the registers E-ACC-RPT-OTHER-157, E-ACC-RPT-OTHER-169, E-ACC-RPT-OTHER-221, E-ACC-RPT-OTHER-263. It is absent or partial in the depreciation ledger E-ACC-RPT-OTHER-036, the category grouping of balances E-ACC-RPT-OTHER-047, Inactive Sales Items E-ACC-RPT-OTHER-142, E-ACC-RPT-OTHER-143, returns in Gross Profit E-ACC-RPT-OTHER-113 and the Day Book party names E-ACC-RPT-OTHER-081.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `default_finance_book` | Default book for asset reports and the Day Book | E-ACC-RPT-OTHER-037, E-ACC-RPT-OTHER-050, E-ACC-RPT-OTHER-080 |
| Buying Settings `supp_master_name` with Selling Settings `cust_master_name` | Together hide the Gross Profit customer name | E-ACC-RPT-OTHER-095, E-ACC-RPT-OTHER-096, E-ACC-RPT-OTHER-098 |
| System defaults `currency_precision`, `float_precision` | Rounding in Gross Profit | E-ACC-RPT-OTHER-097, E-ACC-RPT-OTHER-104 |
| Company `default_bank_account` | Preset account of the cheque report | E-ACC-RPT-OTHER-007 |
| Report filter `show_zero_values` | Keeps accounts with no value | E-ACC-RPT-OTHER-087 |
| Invoice flags that update billed amounts in delivery or receipt | Whether a return counts as billing | E-ACC-RPT-OTHER-180, E-ACC-RPT-OTHER-186 |

## Scheduled and background work

None was found for this package.

## Callable methods

The package exposes no whitelisted method and no hook entry points into it. Reports run through the framework report mechanism. The only server call recorded from its client code is the dimension lookup, which lives outside the package.

| Method | Purpose | Rules |
|---|---|---|
| `get_dimensions_for_user` (outside the package) | Dimensions to add as report filters | E-ACC-RPT-OTHER-001 |

Shared code used by other reports: the Electronic Invoice Register reuses the Sales Register E-ACC-RPT-OTHER-253, the VAT Audit Report uses the tax detail query E-ACC-RPT-OTHER-172, and India reports extend the withholding reports E-ACC-RPT-OTHER-272, E-ACC-RPT-OTHER-284.

## India-specific behaviour

No rule is flagged as India-specific. The India versions of the two withholding reports live outside this package; they inherit the date checks E-ACC-RPT-OTHER-272, and the India summary adds income tax columns E-ACC-RPT-OTHER-284.

## Reports

For each report: what it answers, filters, columns and figures.

### Asset Depreciation Ledger
- Answers: each depreciation entry per asset in a period.
- Filters: E-ACC-RPT-OTHER-002; date check E-ACC-RPT-OTHER-035; finance book E-ACC-RPT-OTHER-037.
- Columns: E-ACC-RPT-OTHER-066, with asset details E-ACC-RPT-OTHER-043.
- Figures: entry selection E-ACC-RPT-OTHER-036; accumulated and remaining value E-ACC-RPT-OTHER-038 to E-ACC-RPT-OTHER-042.

### Asset Depreciations and Balances
- Answers: cost, depreciation and net value of assets from the start to the end of a period.
- Filters: E-ACC-RPT-OTHER-003; grouping E-ACC-RPT-OTHER-045.
- Columns: E-ACC-RPT-OTHER-059; disposal columns E-ACC-RPT-OTHER-030.
- Figures: E-ACC-RPT-OTHER-046 to E-ACC-RPT-OTHER-058.

### Billed Items To Be Received
- Answers: stock or asset items invoiced but not yet received on a date.
- Filters: E-ACC-RPT-OTHER-004.
- Columns: E-ACC-RPT-OTHER-101.
- Figures: E-ACC-RPT-OTHER-061 to E-ACC-RPT-OTHER-065, E-ACC-RPT-OTHER-067.

### Calculated Discount Mismatch
- Answers: documents whose discount amount still equals an older value although history shows it changed.
- Filters: none used E-ACC-RPT-OTHER-068. Scope and threshold: E-ACC-RPT-OTHER-031.
- Columns: E-ACC-RPT-OTHER-102.
- Figures: candidates E-ACC-RPT-OTHER-069, history E-ACC-RPT-OTHER-070, flagging E-ACC-RPT-OTHER-071, parsing E-ACC-RPT-OTHER-072.

### Cheques and Deposits Incorrectly cleared
- Answers: what was posted after the report date but shows as cleared on or before it.
- Filters: E-ACC-RPT-OTHER-007.
- Columns: E-ACC-RPT-OTHER-077.
- Figures: E-ACC-RPT-OTHER-073 to E-ACC-RPT-OTHER-076.

### Custom Financial Statement
- Answers: a statement laid out by a report template.
- Filters: E-ACC-RPT-OTHER-008.
- Columns and figures: from the financial report engine; nothing without a template E-ACC-RPT-OTHER-078.

### Day Book
- Answers: the vouchers of a day or period.
- Filters and tree display: E-ACC-RPT-OTHER-009.
- Columns: E-ACC-RPT-OTHER-084.
- Figures: ledger legs E-ACC-RPT-OTHER-080, balances E-ACC-RPT-OTHER-081, describing leg E-ACC-RPT-OTHER-082, voucher and detail rows E-ACC-RPT-OTHER-083.

### Delivered Items To Be Billed
- Answers: delivered amounts not yet billed on a date.
- Filters: E-ACC-RPT-OTHER-005. Arguments: E-ACC-RPT-OTHER-085.
- Columns: E-ACC-RPT-OTHER-086; project source E-ACC-RPT-OTHER-182.
- Figures: E-ACC-RPT-OTHER-176 to E-ACC-RPT-OTHER-190, E-ACC-RPT-OTHER-233.

### Received Items To Be Billed
- Answers: received amounts not yet billed on a date.
- Filters: E-ACC-RPT-OTHER-006. Arguments: E-ACC-RPT-OTHER-232.
- Columns: E-ACC-RPT-OTHER-238.
- Figures: the same computation as above, with the link fields of E-ACC-RPT-OTHER-033 (delivery links are in E-ACC-RPT-OTHER-032).

### Gross Profit
- Answers: margin by invoice, item, warehouse, brand, group, customer, sales person, project, cost center, territory, month or payment term.
- Filters: E-ACC-RPT-OTHER-011, E-ACC-RPT-OTHER-012; server matching E-ACC-RPT-OTHER-132, E-ACC-RPT-OTHER-133.
- Columns and display: E-ACC-RPT-OTHER-094, E-ACC-RPT-OTHER-095, E-ACC-RPT-OTHER-096, E-ACC-RPT-OTHER-013.
- Figures: see Calculations.

### Gross and Net Profit Report
- Answers: gross and net profit per period.
- Filters: E-ACC-RPT-OTHER-010.
- Columns: E-ACC-RPT-OTHER-103; layout E-ACC-RPT-OTHER-088, E-ACC-RPT-OTHER-089.
- Figures: E-ACC-RPT-OTHER-087, E-ACC-RPT-OTHER-090 to E-ACC-RPT-OTHER-093.

### Inactive Sales Items
- Answers: items not sold in a territory for more than a chosen number of days.
- Filters: E-ACC-RPT-OTHER-014.
- Columns: E-ACC-RPT-OTHER-151.
- Figures: E-ACC-RPT-OTHER-142 to E-ACC-RPT-OTHER-145.

### Invalid Ledger Entries
- Answers: ledger rows pointing to vouchers that are not submitted.
- Filters: E-ACC-RPT-OTHER-015, E-ACC-RPT-OTHER-148.
- Columns: E-ACC-RPT-OTHER-152.
- Figures: E-ACC-RPT-OTHER-147, E-ACC-RPT-OTHER-149.

### Item-wise Purchase Register
- Answers: purchases line by line with tax.
- Filters: E-ACC-RPT-OTHER-016, E-ACC-RPT-OTHER-156.
- Columns: E-ACC-RPT-OTHER-155; cell display E-ACC-RPT-OTHER-018.
- Figures: E-ACC-RPT-OTHER-150, E-ACC-RPT-OTHER-153, E-ACC-RPT-OTHER-154, E-ACC-RPT-OTHER-157, E-ACC-RPT-OTHER-168; tax columns as in the sales version E-ACC-RPT-OTHER-172 to E-ACC-RPT-OTHER-175.

### Item-wise Sales Register
- Answers: sales line by line with tax.
- Filters: E-ACC-RPT-OTHER-017, E-ACC-RPT-OTHER-166, E-ACC-RPT-OTHER-167.
- Columns: E-ACC-RPT-OTHER-165; cell display E-ACC-RPT-OTHER-019.
- Figures: E-ACC-RPT-OTHER-158 to E-ACC-RPT-OTHER-164, E-ACC-RPT-OTHER-169, E-ACC-RPT-OTHER-170, E-ACC-RPT-OTHER-172 to E-ACC-RPT-OTHER-175. A grand total helper has no caller E-ACC-RPT-OTHER-171.

### Payment Period Based On Invoice Date
- Answers: how long after invoicing payments arrived.
- Filters: E-ACC-RPT-OTHER-020, E-ACC-RPT-OTHER-191.
- Columns: E-ACC-RPT-OTHER-193.
- Figures: E-ACC-RPT-OTHER-192, E-ACC-RPT-OTHER-194 to E-ACC-RPT-OTHER-197.

### POS Register
- Answers: point-of-sale invoices and their payments.
- Filters: E-ACC-RPT-OTHER-021, E-ACC-RPT-OTHER-205, E-ACC-RPT-OTHER-206, E-ACC-RPT-OTHER-207.
- Columns: invoice, customer, totals, paid amount and payment mode; the grouping column moves first E-ACC-RPT-OTHER-198.
- Figures: flow E-ACC-RPT-OTHER-198, grouping E-ACC-RPT-OTHER-199, combining E-ACC-RPT-OTHER-200, selection E-ACC-RPT-OTHER-201, amounts E-ACC-RPT-OTHER-202 to E-ACC-RPT-OTHER-204.

### Purchase Invoice Trends and Sales Invoice Trends
- Answer: invoiced quantity and amount over periods.
- Filters: E-ACC-RPT-OTHER-022, E-ACC-RPT-OTHER-023; only the purchase report offers a date basis.
- Columns and figures: the shared trend engine E-ACC-RPT-OTHER-208, E-ACC-RPT-OTHER-239.

### Purchase Register
- Answers: purchase invoices with account and tax breakdown, optionally as a supplier ledger.
- Filters: E-ACC-RPT-OTHER-024, E-ACC-RPT-OTHER-221, E-ACC-RPT-OTHER-222.
- Columns: E-ACC-RPT-OTHER-219, E-ACC-RPT-OTHER-220.
- Figures: E-ACC-RPT-OTHER-209 to E-ACC-RPT-OTHER-218, E-ACC-RPT-OTHER-223 to E-ACC-RPT-OTHER-231. The parent account helper has no caller E-ACC-RPT-OTHER-231.

### Sales Register
- Answers: sales invoices with income and tax breakdown, optionally as a customer ledger.
- Filters: E-ACC-RPT-OTHER-025, E-ACC-RPT-OTHER-263, E-ACC-RPT-OTHER-264, E-ACC-RPT-OTHER-222.
- Columns: E-ACC-RPT-OTHER-261, E-ACC-RPT-OTHER-262.
- Figures: E-ACC-RPT-OTHER-252 to E-ACC-RPT-OTHER-260, E-ACC-RPT-OTHER-265 to E-ACC-RPT-OTHER-271.

### Sales Partners Commission
- Answers: invoiced amount and commission per partner.
- Filters: company is required, the dates are optional E-ACC-RPT-OTHER-240; which invoices count E-ACC-RPT-OTHER-241.
- Columns: E-ACC-RPT-OTHER-243; money fields E-ACC-RPT-OTHER-034.
- Figures: E-ACC-RPT-OTHER-240, E-ACC-RPT-OTHER-242.

### Sales Payment Summary
- Answers: sales, taxes and collections by owner and date.
- Filters: E-ACC-RPT-OTHER-027, E-ACC-RPT-OTHER-247.
- Columns: the two views E-ACC-RPT-OTHER-244.
- Figures: E-ACC-RPT-OTHER-245, E-ACC-RPT-OTHER-246, E-ACC-RPT-OTHER-249 to E-ACC-RPT-OTHER-251; permission limit E-ACC-RPT-OTHER-248.

### Tax Withholding Details
- Answers: each withholding entry with its source document.
- Filters: E-ACC-RPT-OTHER-028.
- Columns: E-ACC-RPT-OTHER-281.
- Figures: E-ACC-RPT-OTHER-273 to E-ACC-RPT-OTHER-277.

### TDS Computation Summary
- Answers: taxable and tax totals per party, category and rate within one fiscal year.
- Filters: E-ACC-RPT-OTHER-029, E-ACC-RPT-OTHER-282.
- Columns: E-ACC-RPT-OTHER-284.
- Figures: E-ACC-RPT-OTHER-283.

## Porting notes

**Framework assumptions**
- Dimension filters arrive asynchronously in the browser, so wait for them or load them first E-ACC-RPT-OTHER-001.
- Translated option values may reach the server from the payment period screen; send stable codes E-ACC-RPT-OTHER-020.
- Currency columns without a currency source fall back to default formatting, which can mislabel foreign amounts E-ACC-RPT-OTHER-077, E-ACC-RPT-OTHER-101.
- Change history stores formatted text, so parsing depends on the number format E-ACC-RPT-OTHER-072.
- Receipt sharing relies on a window running total E-ACC-RPT-OTHER-065.
- The POS view query selects ungrouped columns, which a strict database rejects E-ACC-RPT-OTHER-245.

**Performance hazards**
- The whole stock ledger history per item and warehouse is loaded E-ACC-RPT-OTHER-137, and packed items are read with no company or date limit E-ACC-RPT-OTHER-138.
- All submitted invoices of the company are loaded for ageing E-ACC-RPT-OTHER-197.
- One query runs per line without a receipt or delivery note E-ACC-RPT-OTHER-230, E-ACC-RPT-OTHER-269.

**Fragile areas**
- The incoming rate cache key omits quantity and voucher E-ACC-RPT-OTHER-127.
- Return netting changes shared records, so line order matters E-ACC-RPT-OTHER-109.
- The payment term fallback portion suits only single-line invoices E-ACC-RPT-OTHER-111.
- Receipt quantities are summed with no unit conversion E-ACC-RPT-OTHER-063, E-ACC-RPT-OTHER-067.
- The before-period asset adjustment sum omits exclusions that the end sum applies E-ACC-RPT-OTHER-053.
- A zero gross profit in every period appends an empty value E-ACC-RPT-OTHER-089; only the first gross rows are read E-ACC-RPT-OTHER-092.
- Grouped item registers depend on query ordering E-ACC-RPT-OTHER-160.
- Invoice names are pasted into SQL text in the payment summary E-ACC-RPT-OTHER-250; the permitted list is passed as one list E-ACC-RPT-OTHER-248.
- Only the first receipt or delivery note list found per invoice is kept E-ACC-RPT-OTHER-230, E-ACC-RPT-OTHER-269.
- Sales and purchase registers differ for internal transfers: purchase credit is zeroed E-ACC-RPT-OTHER-216, sales debit is not E-ACC-RPT-OTHER-258.
- The order billing spread must stay consistent with the billing allocation of the delivery and receipt documents E-ACC-RPT-OTHER-183 to E-ACC-RPT-OTHER-190.
- The gross margin helper by the code would fail and has no caller E-ACC-RPT-OTHER-100.

## Open questions

- Whether returns should net only once across sales person or payment term copies of a line E-ACC-RPT-OTHER-109.
- Without a company filter the Purchase Register currency lookup may return nothing, so every outstanding would be converted E-ACC-RPT-OTHER-215.
- The shared financial statement filters and engines E-ACC-RPT-OTHER-008, E-ACC-RPT-OTHER-010, E-ACC-RPT-OTHER-078, E-ACC-RPT-OTHER-087 and the trend engine E-ACC-RPT-OTHER-208, E-ACC-RPT-OTHER-239 are outside this package and are only partly described.
- The behaviour of the framework permission builders is not visible here.
