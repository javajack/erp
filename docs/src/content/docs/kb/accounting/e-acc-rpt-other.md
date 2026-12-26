---
title: "Registers, margin, tax and other accounting reports"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 12
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,713 lines of logic in 53 files). **272 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rules are referred to by their full ids in `research/kb/rules/E-ACC-RPT-OTHER.jsonl`. Ranges written "from one id to another" include every rule between the two.

## Purpose and scope

The package holds read-only reports over ledgers, invoices, delivery and receipt documents, assets and withholding records. None of its rules writes an accounting entry or changes a document.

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

The package also contains the browser helper that adds accounting dimension filters to report screens ([E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)).

## Entities

The package defines no document types (`doctypes.tsv` is empty). It only reads documents owned by other packages:

| Data read | Used by |
|---|---|
| General ledger entries | asset reports, Day Book, Gross and Net Profit, Invalid Ledger Entries, register ledger views |
| Payment ledger entries | Invalid Ledger Entries, payment period report |
| Sales, POS and Purchase Invoices and their lines | registers, Gross Profit, commission, payment summary, unbilled reports |
| Delivery Notes, Purchase Receipts, Sales and Purchase Orders | unbilled reports, Gross Profit, item registers |
| Stock ledger, Product Bundle packed items | Gross Profit costing |
| Asset, Asset Repair, Asset Capitalization | asset reports |
| Payment Entry, Journal Entry | registers, cheque report, payment period and payment summary |
| Tax Withholding Entry | tax reports |
| Version (change history) | Calculated Discount Mismatch |

## Lifecycle and states

The package drives no state. Reports select documents by the state others have set:

- Most reports read submitted documents only. The Calculated Discount Mismatch report also includes drafts ([E-ACC-RPT-OTHER-068](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-068)).
- Invalid Ledger Entries looks for ledger rows that point to a voucher which is draft, cancelled or missing ([E-ACC-RPT-OTHER-146](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-146)).
- Unbilled reports exclude Closed documents and keep Completed ones only when billing moved after the as-on date ([E-ACC-RPT-OTHER-172](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-172)).
- General ledger readers exclude cancelled entries; payment ledger readers exclude delinked entries ([E-ACC-RPT-OTHER-144](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-144), [E-ACC-RPT-OTHER-189](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-189)).

## Main flows

### A report run
1. The browser collects filters and may add accounting dimension filters ([E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001) to [E-ACC-RPT-OTHER-029](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-029)).
2. The server checks required filters and date order, and in some reports company permission ([E-ACC-RPT-OTHER-035](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-035), [E-ACC-RPT-OTHER-044](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-044), [E-ACC-RPT-OTHER-060](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-060), [E-ACC-RPT-OTHER-078](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-078), [E-ACC-RPT-OTHER-143](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-143), [E-ACC-RPT-OTHER-171](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-171), [E-ACC-RPT-OTHER-200](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-200), [E-ACC-RPT-OTHER-263](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-263)).
3. Source rows are read, combined and totalled.
4. Columns are built, often only for accounts or taxes that actually occur ([E-ACC-RPT-OTHER-168](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-168), [E-ACC-RPT-OTHER-215](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-215), [E-ACC-RPT-OTHER-253](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-253)).

### Gross Profit ([E-ACC-RPT-OTHER-093](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-093) to [E-ACC-RPT-OTHER-138](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-138))
1. Load invoice lines, returns included as described in [E-ACC-RPT-OTHER-126](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-126) to [E-ACC-RPT-OTHER-130](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-130).
2. Load drop-ship rates, delivery figures, bundles and packed items ([E-ACC-RPT-OTHER-099](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-099), [E-ACC-RPT-OTHER-120](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-120) to [E-ACC-RPT-OTHER-123](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-123), [E-ACC-RPT-OTHER-131](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-131), [E-ACC-RPT-OTHER-135](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-135) to [E-ACC-RPT-OTHER-138](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-138)).
3. For invoice grouping, build the invoice, line and packed item tree ([E-ACC-RPT-OTHER-132](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-132), [E-ACC-RPT-OTHER-133](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-133)).
4. Allocate returns that lack a line link ([E-ACC-RPT-OTHER-109](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-109) to [E-ACC-RPT-OTHER-111](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-111)).
5. Cost each line ([E-ACC-RPT-OTHER-101](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-101), [E-ACC-RPT-OTHER-102](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-102), [E-ACC-RPT-OTHER-113](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-113) to [E-ACC-RPT-OTHER-125](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-125)).
6. Net returns into lines ([E-ACC-RPT-OTHER-105](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-105)), then group and total ([E-ACC-RPT-OTHER-096](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-096) to [E-ACC-RPT-OTHER-098](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-098), [E-ACC-RPT-OTHER-104](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-104), [E-ACC-RPT-OTHER-106](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-106) to [E-ACC-RPT-OTHER-108](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-108), [E-ACC-RPT-OTHER-112](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-112)).

### Unbilled deliveries and receipts ([E-ACC-RPT-OTHER-032](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-032), [E-ACC-RPT-OTHER-033](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-033), [E-ACC-RPT-OTHER-171](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-171) to [E-ACC-RPT-OTHER-185](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-185))
1. Select submitted lines up to the as-on date ([E-ACC-RPT-OTHER-172](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-172)).
2. Compute billed and returned amounts per line, removing billing dated after the as-on date ([E-ACC-RPT-OTHER-171](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-171), [E-ACC-RPT-OTHER-175](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-175), [E-ACC-RPT-OTHER-176](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-176)).
3. Spread invoices raised against order lines over the deliveries, with and without the date limit, and apply the difference ([E-ACC-RPT-OTHER-173](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-173), [E-ACC-RPT-OTHER-178](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-178) to [E-ACC-RPT-OTHER-185](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-185)).

### Sales Register and Purchase Register ([E-ACC-RPT-OTHER-204](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-204) to [E-ACC-RPT-OTHER-227](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-227), [E-ACC-RPT-OTHER-243](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-243) to [E-ACC-RPT-OTHER-262](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-262))
1. Check dates and, for the ledger view, require the party ([E-ACC-RPT-OTHER-204](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-204), [E-ACC-RPT-OTHER-243](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-243)).
2. Read invoices, and in the ledger view add payments and journals ([E-ACC-RPT-OTHER-216](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-216), [E-ACC-RPT-OTHER-218](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-218) to [E-ACC-RPT-OTHER-220](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-220), [E-ACC-RPT-OTHER-254](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-254), [E-ACC-RPT-OTHER-256](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-256)).
3. Determine which account and tax columns exist ([E-ACC-RPT-OTHER-215](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-215), [E-ACC-RPT-OTHER-253](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-253)).
4. Fill each row, then in the ledger view add the opening row and running balance ([E-ACC-RPT-OTHER-206](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-206), [E-ACC-RPT-OTHER-221](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-221), [E-ACC-RPT-OTHER-248](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-248)).

### Asset movement ([E-ACC-RPT-OTHER-044](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-044) to [E-ACC-RPT-OTHER-059](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-059))
1. Check permission and dates ([E-ACC-RPT-OTHER-044](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-044)).
2. Compute cost movements, depreciation figures and value adjustments per category or asset ([E-ACC-RPT-OTHER-047](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-047), [E-ACC-RPT-OTHER-048](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-048), [E-ACC-RPT-OTHER-051](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-051) to [E-ACC-RPT-OTHER-058](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-058)).
3. Combine into closing figures and net asset values ([E-ACC-RPT-OTHER-046](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-046), [E-ACC-RPT-OTHER-055](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-055)).

## Calculations

### Assets

| Figure | How it is computed | Rules |
|---|---|---|
| Disposed value column | chosen by status Sold, Scrapped or Capitalized | [E-ACC-RPT-OTHER-030](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-030), [E-ACC-RPT-OTHER-047](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-047), [E-ACC-RPT-OTHER-056](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-056) |
| Opening, new and disposed cost | net purchase amount split by purchase and disposal date | [E-ACC-RPT-OTHER-047](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-047), [E-ACC-RPT-OTHER-056](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-056) |
| Closing cost | opening + new - sold - scrapped - capitalized + adjustment | [E-ACC-RPT-OTHER-046](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-046), [E-ACC-RPT-OTHER-055](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-055) |
| Closing accumulated depreciation | opening + period - eliminated by disposal - eliminated by reversal | [E-ACC-RPT-OTHER-046](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-046), [E-ACC-RPT-OTHER-055](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-055) |
| Net asset value | cost minus accumulated depreciation, at each end | [E-ACC-RPT-OTHER-046](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-046) |
| Depreciation figures | debits and credits on the depreciation expense account by date | [E-ACC-RPT-OTHER-048](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-048), [E-ACC-RPT-OTHER-049](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-049), [E-ACC-RPT-OTHER-057](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-057), [E-ACC-RPT-OTHER-058](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-058) |
| Value adjustment | ledger sums on the fixed asset account, before the period, up to the end and per disposal status | [E-ACC-RPT-OTHER-051](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-051) to [E-ACC-RPT-OTHER-054](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-054) |
| Running accumulated depreciation | asset opening amount + earlier depreciation + each entry | [E-ACC-RPT-OTHER-038](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-038), [E-ACC-RPT-OTHER-039](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-039) |
| Value after depreciation | net purchase amount + adjustments to date - accumulated | [E-ACC-RPT-OTHER-040](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-040) to [E-ACC-RPT-OTHER-042](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-042) |

The finance book choice differs by report: see [E-ACC-RPT-OTHER-037](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-037) for the ledger and [E-ACC-RPT-OTHER-050](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-050) for the balances report.

### Gross Profit

- Selling amount is the base net amount rounded to currency precision ([E-ACC-RPT-OTHER-100](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-100)).
- Gross profit is selling minus buying; when buying is negative its absolute value is added instead. The percentage is over the absolute selling amount, 0 when there is none ([E-ACC-RPT-OTHER-096](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-096), [E-ACC-RPT-OTHER-104](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-104), [E-ACC-RPT-OTHER-108](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-108)).
- Precision defaults are 3 for currency and 2 for float ([E-ACC-RPT-OTHER-100](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-100)). Total rows round the percentage to currency precision, 3 when not configured ([E-ACC-RPT-OTHER-096](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-096), [E-ACC-RPT-OTHER-097](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-097)).
- Valuation and selling rates are amounts over quantity, 0 for zero quantity ([E-ACC-RPT-OTHER-103](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-103)).

Buying amount is decided in this order:

| Case | Cost basis | Rules |
|---|---|---|
| Debit note line | zero | [E-ACC-RPT-OTHER-102](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-102) |
| Product bundle | sum of packed item costs, adjusted for the billed share, or full delivery bundle costs | [E-ACC-RPT-OTHER-113](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-113) to [E-ACC-RPT-OTHER-115](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-115) |
| Bundle linked only through the order | unit cost per order line from its deliveries | [E-ACC-RPT-OTHER-116](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-116) |
| Delivery notes made from the invoice line, or linked through the order line | delivery incoming figures | [E-ACC-RPT-OTHER-102](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-102), [E-ACC-RPT-OTHER-119](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-119), [E-ACC-RPT-OTHER-123](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-123), [E-ACC-RPT-OTHER-131](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-131) |
| Supplier delivered line | drop-ship rate from supplier invoices, else purchase orders | [E-ACC-RPT-OTHER-118](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-118), [E-ACC-RPT-OTHER-120](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-120) to [E-ACC-RPT-OTHER-122](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-122) |
| Non-stock item with project or cost center | last purchase rate | [E-ACC-RPT-OTHER-118](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-118), [E-ACC-RPT-OTHER-125](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-125), [E-ACC-RPT-OTHER-138](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-138) |
| Stock ledger row of the voucher | change in stock value per unit | [E-ACC-RPT-OTHER-117](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-117), [E-ACC-RPT-OTHER-119](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-119), [E-ACC-RPT-OTHER-134](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-134) |
| Otherwise | incoming rate from the valuation engine | [E-ACC-RPT-OTHER-119](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-119), [E-ACC-RPT-OTHER-124](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-124) |

Returns reduce the sold line and recompute its cost ([E-ACC-RPT-OTHER-105](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-105)). Payment term grouping scales selling, buying and profit, but not quantity, by the term portion ([E-ACC-RPT-OTHER-107](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-107)). Sales Person grouping repeats a line per person, so totals use distinct invoice items ([E-ACC-RPT-OTHER-098](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-098), [E-ACC-RPT-OTHER-128](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-128)).

### Gross and net profit

Income is read as credit and expense as debit per period, without period closing entries ([E-ACC-RPT-OTHER-086](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-086)). Rows are filtered by the include-in-gross flag, empty groups removed and group totals rebuilt ([E-ACC-RPT-OTHER-089](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-089), [E-ACC-RPT-OTHER-090](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-090)). Gross profit is the first income row minus the first expense row ([E-ACC-RPT-OTHER-091](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-091)). Net profit sums the root rows of both sections ([E-ACC-RPT-OTHER-092](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-092)).

### Registers

| Figure | Rule summary | Rules |
|---|---|---|
| Item purchase amount and rate | base net amount; per stock unit | [E-ACC-RPT-OTHER-147](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-147) |
| Item sales rate | converted to stock unit when units differ | [E-ACC-RPT-OTHER-154](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-154) |
| Tax per line | amounts per tax account, precision default 2; non-Tax accounts count as other charges | [E-ACC-RPT-OTHER-149](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-149), [E-ACC-RPT-OTHER-167](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-167) to [E-ACC-RPT-OTHER-169](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-169) |
| Column identity | scrubbed account name with a hash suffix on collision | [E-ACC-RPT-OTHER-170](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-170) |
| Subtotals and share of total | sums per group; 0 percent when grand total is zero | [E-ACC-RPT-OTHER-155](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-155) to [E-ACC-RPT-OTHER-158](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-158) |
| Net total | sum of income or expense columns, else base net total | [E-ACC-RPT-OTHER-208](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-208), [E-ACC-RPT-OTHER-246](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-246) |
| Internal transfers | expense columns or income columns are zeroed, unrealized column takes base net total | [E-ACC-RPT-OTHER-208](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-208), [E-ACC-RPT-OTHER-212](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-212), [E-ACC-RPT-OTHER-223](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-223), [E-ACC-RPT-OTHER-246](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-246), [E-ACC-RPT-OTHER-258](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-258) |
| Tax on an income or expense account | merged into that account column | [E-ACC-RPT-OTHER-224](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-224), [E-ACC-RPT-OTHER-259](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-259) |
| Debit and credit of invoice rows | from paid, written off, loyalty and rounded figures | [E-ACC-RPT-OTHER-209](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-209), [E-ACC-RPT-OTHER-211](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-211), [E-ACC-RPT-OTHER-213](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-213), [E-ACC-RPT-OTHER-249](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-249), [E-ACC-RPT-OTHER-251](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-251) |
| Outstanding | company currency, precision default 2 | [E-ACC-RPT-OTHER-209](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-209), [E-ACC-RPT-OTHER-210](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-210), [E-ACC-RPT-OTHER-248](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-248), [E-ACC-RPT-OTHER-250](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-250) |
| POS paid amount | base paid less base change; cash line reduced by change | [E-ACC-RPT-OTHER-197](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-197), [E-ACC-RPT-OTHER-198](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-198) |

### Other figures

- Day Book: legs are rounded to the debit field precision; one row per voucher, described by the largest party leg ([E-ACC-RPT-OTHER-079](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-079) to [E-ACC-RPT-OTHER-082](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-082)).
- Payment period: age from invoice date to payment date in ranges 30, 60 and 90, plus delay after the due date ([E-ACC-RPT-OTHER-187](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-187)).
- Commission: average rate is commission as a percentage of the eligible amount, empty when that is zero ([E-ACC-RPT-OTHER-233](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-233)).
- Payment summary: collected amounts from invoice payments, payment entries and journals, less cash change ([E-ACC-RPT-OTHER-236](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-236), [E-ACC-RPT-OTHER-237](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-237), [E-ACC-RPT-OTHER-240](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-240) to [E-ACC-RPT-OTHER-242](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-242)).
- Unbilled: pending is amount less billed less returned; quantity billing also removes Delivery Note lines ([E-ACC-RPT-OTHER-171](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-171), [E-ACC-RPT-OTHER-173](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-173), [E-ACC-RPT-OTHER-174](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-174)). Received quantity for invoices is described in [E-ACC-RPT-OTHER-062](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-062) to [E-ACC-RPT-OTHER-066](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-066).
- Withholding summary: taxable and tax amounts summed by party type, party, category and rate ([E-ACC-RPT-OTHER-271](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-271)).
- Calculated Discount Mismatch: change history is searched for an altered discount amount under an unchanged percentage ([E-ACC-RPT-OTHER-069](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-069) to [E-ACC-RPT-OTHER-071](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-071)).

## Ledger postings

None. No rule in this package creates, changes or reverses a ledger entry, so there is no postings table.

## Validations by report

| Report | Refused when | Rules |
|---|---|---|
| Asset Depreciation Ledger | dates reversed; a non-default finance book while default assets are included | [E-ACC-RPT-OTHER-035](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-035), [E-ACC-RPT-OTHER-037](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-037) |
| Asset Depreciations and Balances | company not permitted; dates reversed | [E-ACC-RPT-OTHER-044](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-044) |
| Billed Items To Be Received | company not permitted | [E-ACC-RPT-OTHER-060](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-060) |
| Delivered and Received Items To Be Billed | company not permitted | [E-ACC-RPT-OTHER-171](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-171) |
| Day Book | no company; dates reversed | [E-ACC-RPT-OTHER-078](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-078) |
| Gross Profit | dates reversed | [E-ACC-RPT-OTHER-093](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-093) |
| Inactive Sales Items | unknown `based_on` value | [E-ACC-RPT-OTHER-140](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-140) |
| Invalid Ledger Entries | no filters, no company, or dates reversed | [E-ACC-RPT-OTHER-143](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-143) |
| Item-wise registers | dates reversed | [E-ACC-RPT-OTHER-147](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-147), [E-ACC-RPT-OTHER-153](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-153) |
| Payment Period Based On Invoice Date | party without party type (browser); payment direction conflicting with party type; dates reversed | [E-ACC-RPT-OTHER-020](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-020), [E-ACC-RPT-OTHER-186](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-186) |
| POS Register | missing company or dates; dates reversed; same field filtered and grouped | [E-ACC-RPT-OTHER-200](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-200), [E-ACC-RPT-OTHER-201](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-201) |
| Purchase Register, Sales Register | dates reversed; ledger view without supplier or customer | [E-ACC-RPT-OTHER-204](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-204), [E-ACC-RPT-OTHER-243](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-243) |
| Ledger view opening balance | user may not read the party | [E-ACC-RPT-OTHER-221](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-221) |
| Sales Partners Commission, Sales Payment Summary | dates reversed | [E-ACC-RPT-OTHER-231](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-231), [E-ACC-RPT-OTHER-235](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-235) |
| Tax Withholding Details | a date missing or reversed; party without type (browser) | [E-ACC-RPT-OTHER-028](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-028), [E-ACC-RPT-OTHER-263](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-263) |
| TDS Computation Summary | dates in different fiscal years; party without type (browser) | [E-ACC-RPT-OTHER-029](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-029), [E-ACC-RPT-OTHER-270](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-270) |

The registers also report that nothing was found when no record matches ([E-ACC-RPT-OTHER-205](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-205), [E-ACC-RPT-OTHER-244](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-244)).

### Permission filtering of rows

User permissions narrow the rows in several reports ([E-ACC-RPT-OTHER-056](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-056), [E-ACC-RPT-OTHER-068](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-068), [E-ACC-RPT-OTHER-079](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-079), [E-ACC-RPT-OTHER-127](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-127), [E-ACC-RPT-OTHER-152](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-152), [E-ACC-RPT-OTHER-164](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-164), [E-ACC-RPT-OTHER-190](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-190), [E-ACC-RPT-OTHER-196](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-196), [E-ACC-RPT-OTHER-216](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-216), [E-ACC-RPT-OTHER-231](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-231), [E-ACC-RPT-OTHER-239](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-239), [E-ACC-RPT-OTHER-254](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-254), [E-ACC-RPT-OTHER-265](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-265)). Others read without record permissions ([E-ACC-RPT-OTHER-036](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-036), [E-ACC-RPT-OTHER-047](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-047), [E-ACC-RPT-OTHER-140](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-140)).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company `default_finance_book` | book used by the asset and Day Book reports | [E-ACC-RPT-OTHER-037](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-037), [E-ACC-RPT-OTHER-050](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-050), [E-ACC-RPT-OTHER-079](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-079) |
| Buying Settings `supp_master_name` with Selling Settings `cust_master_name` | hides the customer name column in Gross Profit when both name masters by name | [E-ACC-RPT-OTHER-094](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-094), [E-ACC-RPT-OTHER-097](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-097) |
| Company account for stock received but not billed | fallback expense account in the item purchase register | [E-ACC-RPT-OTHER-148](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-148) |
| Site currency and float precision | rounding in Gross Profit | [E-ACC-RPT-OTHER-096](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-096), [E-ACC-RPT-OTHER-100](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-100) |

Report filters that act as switches, such as `include_default_book_assets`, `include_returned_invoices`, `include_payments`, `detailed` and `payment_detail`, are listed with each report below.

## Scheduled and background work

None. No entry of the application's event wiring points into this package.

## Callable methods

The package's own files expose no server method. Reports are run through the framework's report mechanism. The browser helper of [E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001) calls `get_dimensions_for_user` and the cheque report's account picker uses `get_account_list` ([E-ACC-RPT-OTHER-007](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-007)); both are defined outside the package. The shared computations of the sales register and unbilled items are reused by other reports ([E-ACC-RPT-OTHER-084](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-084), [E-ACC-RPT-OTHER-228](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-228), [E-ACC-RPT-OTHER-244](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-244)).

## India-specific behaviour

No rule is marked India-specific. The withholding reports ([E-ACC-RPT-OTHER-263](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-263) to [E-ACC-RPT-OTHER-272](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-272)) are generic Tax Withholding reports; their TDS naming reflects Indian usage. The India Compliance application extends the two report classes outside this package, and those columns are not described here.

## Reports

### Asset Depreciation Ledger
- Answers: which depreciation was booked per asset in a period.
- Filters: company, From and To Date, asset, category, cost center, finance book, include default book assets ([E-ACC-RPT-OTHER-002](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-002)).
- Columns and figures: asset details, date, voucher, opening accumulated, depreciation amount, accumulated and value after depreciation ([E-ACC-RPT-OTHER-036](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-036) to [E-ACC-RPT-OTHER-043](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-043)).

### Asset Depreciations and Balances
- Answers: how asset cost and accumulated depreciation moved, by category or asset.
- Filters: company, dates, `group_by`, category or asset, finance book ([E-ACC-RPT-OTHER-003](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-003), [E-ACC-RPT-OTHER-045](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-045)).
- Columns: cost movement, depreciation movement and net asset values ([E-ACC-RPT-OTHER-059](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-059)); figures in [E-ACC-RPT-OTHER-046](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-046) to [E-ACC-RPT-OTHER-058](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-058).

### Billed Items To Be Received
- Answers: which invoiced items have not arrived as on a date.
- Filters: company, as-on date, one Purchase Invoice ([E-ACC-RPT-OTHER-004](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-004)).
- Columns and figures: supplier, item, quantities, rate and amount; a row stays while invoiced exceeds received plus returned ([E-ACC-RPT-OTHER-061](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-061) to [E-ACC-RPT-OTHER-066](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-066)).

### Delivered Items To Be Billed and Received Items To Be Billed
- Answer: what was delivered or received and not yet invoiced.
- Filters: company, as-on date, one document ([E-ACC-RPT-OTHER-005](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-005), [E-ACC-RPT-OTHER-006](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-006)).
- Columns: document, date, party, item, amount, billed, returned, pending, description, project ([E-ACC-RPT-OTHER-085](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-085), [E-ACC-RPT-OTHER-229](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-229)). Figures in [E-ACC-RPT-OTHER-084](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-084), [E-ACC-RPT-OTHER-171](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-171) to [E-ACC-RPT-OTHER-185](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-185), [E-ACC-RPT-OTHER-228](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-228); the project source differs by side ([E-ACC-RPT-OTHER-177](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-177)).

### Calculated Discount Mismatch
- Answers: which documents may carry a discount amount that disagrees with their discount percentage.
- Filters: none ([E-ACC-RPT-OTHER-067](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-067)). Scope is nine document types and a threshold date of 2025-05-30 ([E-ACC-RPT-OTHER-031](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-031)).
- Columns and figures: document, percentage, current amount and suspected previous amount ([E-ACC-RPT-OTHER-068](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-068) to [E-ACC-RPT-OTHER-071](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-071)).

### Cheques and Deposits Incorrectly cleared
- Answers: what was posted after the report date but shows as cleared on or before it.
- Filters: company, bank account, report date, finance book ([E-ACC-RPT-OTHER-007](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-007)).
- Columns: voucher type and number, debit, credit, posting and clearance date ([E-ACC-RPT-OTHER-072](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-072) to [E-ACC-RPT-OTHER-076](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-076)).

### Custom Financial Statement
- Answers: a statement laid out by a report template.
- Filters: shared statement filters plus template, account detail and default book entries ([E-ACC-RPT-OTHER-008](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-008)).
- Figures: produced by the financial report engine outside this package; nothing without a template ([E-ACC-RPT-OTHER-077](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-077)).

### Day Book
- Answers: the vouchers of a day or period.
- Filters: company, dates, voucher type, detailed, show remarks ([E-ACC-RPT-OTHER-009](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-009)).
- Columns: date, particulars, voucher type and number, debit, credit, remarks ([E-ACC-RPT-OTHER-079](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-079) to [E-ACC-RPT-OTHER-083](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-083)).

### Gross Profit
- Answers: margin by invoice, item, warehouse, brand, group, customer, person, project, cost center, territory, month or payment term.
- Filters: company, dates, grouping, invoice, item group, sales person, warehouse, cost centers, projects, stand-alone returns, dimensions ([E-ACC-RPT-OTHER-011](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-011), [E-ACC-RPT-OTHER-012](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-012)).
- Columns: depend on grouping, with a hidden currency ([E-ACC-RPT-OTHER-093](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-093) to [E-ACC-RPT-OTHER-095](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-095), [E-ACC-RPT-OTHER-097](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-097)); display as a tree ([E-ACC-RPT-OTHER-013](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-013)). Figures: see Calculations.

### Gross and Net Profit Report
- Answers: gross and net profit per period.
- Filters: shared statement filters, dimensions, accumulated values ([E-ACC-RPT-OTHER-010](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-010)).
- Layout: gross section, then other income, other expense and net profit ([E-ACC-RPT-OTHER-086](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-086) to [E-ACC-RPT-OTHER-092](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-092)).

### Inactive Sales Items
- Answers: which items have not sold in a territory for more than a chosen number of days.
- Filters: territory, item, item group, `based_on`, days 30, 60 or 90 ([E-ACC-RPT-OTHER-014](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-014)).
- Columns: territory, group, item, and the last customer, date, quantity and days since ([E-ACC-RPT-OTHER-139](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-139) to [E-ACC-RPT-OTHER-142](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-142)).

### Invalid Ledger Entries
- Answers: which ledger rows point to vouchers that are not submitted.
- Filters: company, dates, accounts, voucher number ([E-ACC-RPT-OTHER-015](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-015)).
- Columns: voucher type and number ([E-ACC-RPT-OTHER-143](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-143) to [E-ACC-RPT-OTHER-146](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-146)).

### Item-wise Purchase Register
- Answers: purchases line by line with tax.
- Filters: dates, item, item group, supplier, company, payment mode, grouping ([E-ACC-RPT-OTHER-016](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-016)).
- Columns and figures: item, supplier, account, receipt, quantity, rate, amount, tax pairs, totals ([E-ACC-RPT-OTHER-147](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-147) to [E-ACC-RPT-OTHER-152](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-152), [E-ACC-RPT-OTHER-167](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-167) to [E-ACC-RPT-OTHER-170](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-170)); cell linking in [E-ACC-RPT-OTHER-018](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-018). The expense account and receipt are chosen as in [E-ACC-RPT-OTHER-148](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-148).

### Item-wise Sales Register
- Answers: sales line by line with tax.
- Filters: dates, customer, company, payment mode, warehouse, brand, item, item group, income account, grouping ([E-ACC-RPT-OTHER-017](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-017)).
- Columns and figures: item, customer, delivery note, account, quantity, rate, amount, tax pairs, totals, subtotals and percentage ([E-ACC-RPT-OTHER-153](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-153) to [E-ACC-RPT-OTHER-170](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-170)); cell linking in [E-ACC-RPT-OTHER-019](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-019). [E-ACC-RPT-OTHER-166](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-166) is a helper that totals submitted documents without a company filter.

### Payment Period Based On Invoice Date
- Answers: how long after invoicing payments arrived.
- Filters: company, dates, payment type, party type and party ([E-ACC-RPT-OTHER-020](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-020)).
- Columns: document, party, dates, invoice, amount, age, four ranges, delay ([E-ACC-RPT-OTHER-186](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-186) to [E-ACC-RPT-OTHER-192](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-192)).

### POS Register
- Answers: point-of-sale invoices and their payments.
- Filters: company, dates, profile, cashier, customer, payment mode, returns, grouping ([E-ACC-RPT-OTHER-021](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-021)).
- Columns and figures: invoice, customer, totals, paid amount, payment mode, with subtotals ([E-ACC-RPT-OTHER-193](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-193) to [E-ACC-RPT-OTHER-199](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-199), [E-ACC-RPT-OTHER-202](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-202)).

### Purchase Invoice Trends and Sales Invoice Trends
- Answer: invoiced quantity and amount over periods.
- Filters: shared trend filters; only the purchase report offers a date basis ([E-ACC-RPT-OTHER-022](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-022), [E-ACC-RPT-OTHER-023](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-023)).
- Columns and figures: from the shared trend engine outside this package ([E-ACC-RPT-OTHER-203](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-203), [E-ACC-RPT-OTHER-230](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-230)).

### Purchase Register
- Answers: purchase invoices with account and tax breakdown, optionally as a supplier ledger.
- Filters: dates, supplier, group, company, payment mode, cost center, warehouse, item group, ledger view, dimensions ([E-ACC-RPT-OTHER-024](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-024), [E-ACC-RPT-OTHER-217](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-217)).
- Columns: see [E-ACC-RPT-OTHER-214](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-214) and [E-ACC-RPT-OTHER-215](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-215); figures in [E-ACC-RPT-OTHER-204](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-204) to [E-ACC-RPT-OTHER-227](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-227).

### Sales Register
- Answers: sales invoices with income and tax breakdown, optionally as a customer ledger.
- Filters: dates, customer, group, company, payment mode, owner, cost center, warehouse, brand, item group, ledger view, dimensions ([E-ACC-RPT-OTHER-025](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-025), [E-ACC-RPT-OTHER-217](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-217), [E-ACC-RPT-OTHER-255](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-255)).
- Columns: see [E-ACC-RPT-OTHER-252](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-252) and [E-ACC-RPT-OTHER-253](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-253); figures in [E-ACC-RPT-OTHER-243](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-243) to [E-ACC-RPT-OTHER-262](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-262).

### Sales Partners Commission
- Answers: invoiced amount and commission per partner.
- Filters: company, optional dates ([E-ACC-RPT-OTHER-026](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-026), [E-ACC-RPT-OTHER-232](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-232)).
- Columns: partner, invoiced amount, eligible amount, commission, average rate ([E-ACC-RPT-OTHER-034](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-034), [E-ACC-RPT-OTHER-231](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-231) to [E-ACC-RPT-OTHER-234](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-234)).

### Sales Payment Summary
- Answers: sales, taxes and collections by owner and date.
- Filters: dates, company, owner, POS only, payment detail ([E-ACC-RPT-OTHER-027](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-027), [E-ACC-RPT-OTHER-238](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-238)).
- Columns: date, owner, payment mode, sales and returns, taxes, payments, and for POS warehouse and cost center ([E-ACC-RPT-OTHER-235](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-235) to [E-ACC-RPT-OTHER-242](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-242)).

### Tax Withholding Details
- Answers: each withholding entry with its source document.
- Filters: company, party type, party, dates ([E-ACC-RPT-OTHER-028](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-028)).
- Columns: see [E-ACC-RPT-OTHER-269](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-269); selection and enrichment in [E-ACC-RPT-OTHER-264](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-264) to [E-ACC-RPT-OTHER-268](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-268).

### TDS Computation Summary
- Answers: taxable and tax totals per party, category and rate within one fiscal year.
- Filters: company, party type, party, dates ([E-ACC-RPT-OTHER-029](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-029)).
- Columns: see [E-ACC-RPT-OTHER-272](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-272); figures in [E-ACC-RPT-OTHER-270](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-270) and [E-ACC-RPT-OTHER-271](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-271).

## Porting notes

**Framework assumptions**
- Dimension filters arrive asynchronously in the browser, so a new client must wait for them or load them first ([E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)).
- Translated option values may reach the server from the payment period screen; send stable codes ([E-ACC-RPT-OTHER-020](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-020)).
- Permission conditions come from the framework and are applied by some queries only; see "Permission filtering of rows".
- Change history stores amounts as formatted text, so parsing depends on the current number format ([E-ACC-RPT-OTHER-071](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-071)).
- The received-share allocation relies on an ordered window running total ([E-ACC-RPT-OTHER-065](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-065)).

**Performance hazards**
- The whole stock ledger history of each item and warehouse is loaded ([E-ACC-RPT-OTHER-134](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-134)), and packed items are read without company or date filter ([E-ACC-RPT-OTHER-135](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-135)).
- All submitted invoices of the company are loaded for posting and due dates ([E-ACC-RPT-OTHER-192](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-192)).

**Fragile areas**
- The incoming-rate cache key omits the voucher ([E-ACC-RPT-OTHER-124](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-124), [E-ACC-RPT-OTHER-119](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-119)), and cost recomputation multiplies an already rounded unit rate ([E-ACC-RPT-OTHER-105](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-105)).
- Receipt quantities are summed with no unit conversion ([E-ACC-RPT-OTHER-063](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-063)).
- Depreciation queries in the balances report do not exclude assets capitalized before the period, unlike the cost queries ([E-ACC-RPT-OTHER-048](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-048)). The before-period adjustment sum omits exclusions that the end sum applies ([E-ACC-RPT-OTHER-053](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-053)).
- A profit section with zero gross result in every period appends an empty value ([E-ACC-RPT-OTHER-088](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-088)), and only the first root row is read for gross profit ([E-ACC-RPT-OTHER-091](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-091)).
- A return posted after the To Date is not netted ([E-ACC-RPT-OTHER-109](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-109)).
- Added and deducted tax rows on one non-expense account replace rather than net each other ([E-ACC-RPT-OTHER-224](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-224)).
- Only the first line's receipt or delivery note list is kept on register invoice rows ([E-ACC-RPT-OTHER-226](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-226), [E-ACC-RPT-OTHER-260](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-260)).
- The payment summary takes one warehouse and payment row per invoice ([E-ACC-RPT-OTHER-236](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-236)), counts change once per Cash row ([E-ACC-RPT-OTHER-242](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-242)), dates payments by invoice date ([E-ACC-RPT-OTHER-240](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-240)), and its detail rows carry one more value than the columns ([E-ACC-RPT-OTHER-237](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-237)).
- Purchase and sales ledger views differ in how invoices are restricted to party accounts ([E-ACC-RPT-OTHER-216](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-216), [E-ACC-RPT-OTHER-254](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-254)).
- The order-level billing spread mirrors routines in the delivery and receipt documents and must stay consistent with them ([E-ACC-RPT-OTHER-178](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-178) to [E-ACC-RPT-OTHER-185](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-185)).

## Open questions

- The shared financial statement filters and engines used by [E-ACC-RPT-OTHER-008](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-008), [E-ACC-RPT-OTHER-010](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-010), [E-ACC-RPT-OTHER-077](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-077) and [E-ACC-RPT-OTHER-086](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-086), and the shared trend engine of [E-ACC-RPT-OTHER-203](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-203) and [E-ACC-RPT-OTHER-230](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-230), are outside this package.
- How the discount mismatch threshold date is compared is stated only through [E-ACC-RPT-OTHER-068](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-068) and [E-ACC-RPT-OTHER-069](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-069); [E-ACC-RPT-OTHER-031](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-031) merely defines it.
- No caller was found for a grouped gross margin helper that reads rows invoice grouping never fills ([E-ACC-RPT-OTHER-106](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-106)).
- Whether replacing rather than netting add and deduct tax rows is intended is unknown ([E-ACC-RPT-OTHER-224](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-224)).
- A payment entry advance tax on an account that is also an income or expense column may meet a missing invoice key; no test verifies it ([E-ACC-RPT-OTHER-225](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-225)).
- Whether counting consolidated and POS invoices together double counts consolidated sales in the commission report was not established ([E-ACC-RPT-OTHER-231](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-231)).
- Grouped sales registers key subtotals on the invoice customer group while rows show the current master group ([E-ACC-RPT-OTHER-153](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-153), [E-ACC-RPT-OTHER-164](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-164)).
- The behaviour of the framework permission builders is not visible here.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-rpt-other-1/) | E-ACC-RPT-OTHER-001 to E-ACC-RPT-OTHER-120 |
| [Part 2](/kb/rules/e-acc-rpt-other-2/) | E-ACC-RPT-OTHER-121 to E-ACC-RPT-OTHER-240 |
| [Part 3](/kb/rules/e-acc-rpt-other-3/) | E-ACC-RPT-OTHER-241 to E-ACC-RPT-OTHER-272 |
