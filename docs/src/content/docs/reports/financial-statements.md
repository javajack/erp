---
title: "Financial statements: formats by entity type"
description: "Line-by-line formats of the trial balance and of company balance sheets and profit and loss statements, with the rules common to all financial statements."
sidebar:
  order: 1
---

This page specifies the trial balance and the company formats, and the presentation rules that every financial statement follows. [Part 2](/reports/financial-statements-2/) covers firms, proprietors, LLPs, non-profits, the T-form accounts, the cash flow statement and the income-tax information. The law is stated as on 27 December 2026. Claim ids beginning `R-FS` are recorded with their sources in the research claims for this page.

"Law" means a statute or notified rule prescribes it. "Professional guidance" means the Institute of Chartered Accountants of India (ICAI) prescribes it for its members, though no statute does. "Custom" means accountants and accounting tools expect it, and nothing more.

## Which statement, for whom

| Entity | Statement | Standing | Authority | Format |
|---|---|---|---|---|
| Company (Accounting Standards) | Balance sheet; statement of profit and loss; notes | Law | Companies Act s.2(40) and s.129 (`R-FS-001`, `R-FS-005`) | Schedule III, Division I |
| Company | Cash flow statement | Law, with exemptions | s.2(40) (`R-FS-002`, `R-FS-051`) | AS 3 |
| Company (Ind AS) | Above plus statement of changes in equity | Law | Schedule III (`R-FS-040`) | Division II |
| Company not for profit (section 8) | Income and expenditure account in place of profit and loss | Law | `R-FS-001`, `R-FS-075` | Schedule III, as near as circumstances admit |
| Proprietor, HUF, partnership firm, other non-corporate business | Balance sheet; profit and loss; notes; cash flow where applicable | Professional guidance | ICAI Guidance Note (`R-FS-052`, `R-FS-053`, `R-FS-054`) | Vertical, [part 2](/reports/financial-statements-2/) |
| Proprietor, firm | Trading, profit and loss account and balance sheet, T-form | Custom | `R-FS-076`, `R-FS-081` | Horizontal, part 2 |
| LLP | Statement of Account and Solvency | Law | LLP Act s.34 (`R-FS-066`) | Form 8 |
| LLP | Balance sheet; profit and loss; notes | Professional guidance | ICAI LLP Guidance Note (`R-FS-063`, `R-FS-052`) | Vertical, part 2 |
| Trust, society (not for profit) | Balance sheet; income and expenditure account | Recommended, unless a statute prescribes a format | ICAI Technical Guide (`R-FS-072`) | Part 2 |
| Trust, society (not for profit) | Receipts and payments account | Custom, unless the governing statute or deed asks for it | `04-155` | Part 2 |
| All | Trial balance; day book; ledgers | Custom (a working statement, not a filed one) | `R-FS-084` | This page |

A format prescribed by a regulator or a special statute overrides all professional guidance (`R-FS-053`). Banking, insurance and electricity companies have their own statutory forms (`R-FS-005`); they are outside this page.

## Rules common to all statements

| Subject | Rule | Basis |
|---|---|---|
| Financial year | 1 April to 31 March for companies. The first year of a company formed on or after 1 January ends on the following 31 March | `R-FS-003` |
| Comparatives | Previous year beside every amount, in the face and the notes; not in the first statements | `R-FS-014`, `R-FS-060` |
| Layers | Statutory layer only; consolidated statements add the elimination layer | [Dimensions and books](/core/dimensions-and-books/) |
| Unit and rounding | Below ₹100 crore total income: hundreds, thousands, lakhs or millions, or decimals of them; ₹100 crore or more: lakhs, millions or crores, or decimals. One unit throughout. A company must round (Schedule III says "shall"); the ICAI non-corporate and LLP formats permit rounding | `R-FS-013`, `R-FS-060` |
| Digit grouping | Indian grouping (1,23,45,678) by default. The column heading states the unit, for example "₹ in lakhs" | Design decision |
| Negative figures | In brackets in statutory statements. A debit balance in surplus is shown as a negative figure within reserves | `R-FS-020`; brackets are a design decision |
| Debit and credit | Trial balance and ledgers show Dr and Cr. Balance sheets and profit and loss statements show unsigned amounts on their natural side | Design decision, following the statutory layouts |
| Zero lines | A line that is zero in both years is suppressed, with an option to print the full statutory face | Design decision |
| Note or schedule numbers | Each face line carries the note number; numbers run in face order | `R-FS-012` |
| Heading | Entity name, statement name, "as at" date or "for the year ended" date, unit | `R-FS-008` |
| Signing block (company) | Chairperson if authorised, or two directors (one the managing director, if any), and the CEO, CFO and company secretary where appointed; a one person company needs one director. The auditor reports on the signed statements | `R-FS-006` |
| Signing block (others) | LLP: designated partners (`R-FS-066`). Firms, proprietors and non-profits: partners, proprietor or trustees, and the auditor where audited. The wording is a template | Design decision |
| Drill-down | Figure to note line, to accounts, to ledger lines, to the voucher and its evidence | [Reporting](/workflows/reporting/) |
| Checks | Each check on this page names its level. The entity may raise it. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. | [Flexibility principle](/product/flexibility-principle/) |

Displayed rounding can make a column fail to add. The platform rounds each printed line once from exact paise and never alters a line to force a total. A total is the total of the rounded lines; as an option it is the rounded exact total with an explicit rounding line. This follows the figures rule in [Reporting](/workflows/reporting/#figures-and-periods) (design decision; RPT-R-006).

## Statement mapping keys

The [chart of accounts](/core/chart-of-accounts/) names a Schedule III line for each account role but gives no key. These keys are a design decision. Every posting account resolves to exactly one.

| Key | Statement line | Account roles |
|---|---|---|
| `bs.share_capital` | Share capital | E187, E188 (deducted) |
| `bs.reserves` | Reserves and surplus | E190 to E197, plus the year's profit not yet transferred. E198 and E199 need review under AS |
| `bs.warrants` | Money received against share warrants | No role in the chart today |
| `bs.application_money` | Share application money pending allotment | E189 |
| `bs.lt_borrowings` | Long-term borrowings | L171 to L175, L177 |
| `bs.dtl` / `bs.dta` | Deferred tax, shown net | L165 against A058, A059 |
| `bs.other_lt_liabilities` | Other long-term liabilities | L185, L186; trade payables not current |
| `bs.lt_provisions` | Long-term provisions | L182 to L184 |
| `bs.st_borrowings` | Short-term borrowings | L166 to L170 |
| `bs.tp_msme` / `bs.tp_other` | Trade payables, two lines | L122 to L128, split by the supplier's micro or small status, not by account |
| `bs.other_cl` | Other current liabilities | L129 to L163, L176, L319 to L323 |
| `bs.st_provisions` | Short-term provisions | L164 (net of A054 to A057 where set off), L178 to L181 |
| `bs.ppe` | Property, plant and equipment | A080 to A096; A102 to A104 where a finance lease |
| `bs.intangibles` | Intangible assets | A105 to A112 |
| `bs.cwip` / `bs.iaud` | Capital work-in-progress; intangibles under development | A097 to A100; A113 |
| `bs.nc_investments` / `bs.current_investments` | Investments | A114 to A117; A118, A119 |
| `bs.lt_loans_advances` | Long-term loans and advances | A101, A120, A121 |
| `bs.other_nca` | Other non-current assets | A038 to A040 (security deposits, `R-FS-103`); trade receivables not current |
| `bs.inventories` | Inventories | A060 to A079, A318 |
| `bs.trade_receivables` | Trade receivables | A017 to A024 |
| `bs.cash` | Cash and cash equivalents | A001 to A006; A007 to A009 by lien and maturity |
| `bs.st_loans_advances` | Short-term loans and advances | A028 to A031, A036, A037, A054 to A057 |
| `bs.other_ca` | Other current assets | A010 to A016, A025 to A027, A032 to A035, A041 to A053, A319 to A321 |
| `pl.revenue` | Revenue from operations | R216 to R237 (returns, discounts and rebates deducted) |
| `pl.other_income` | Other income | R238 to R245, R248, R249 |
| `pl.materials` | Cost of materials consumed | X248 to X250 |
| `pl.purchases` | Purchases of stock-in-trade | X251 to X254 |
| `pl.inventory_change` | Changes in inventories | X255 to X257 |
| `pl.employee` | Employee benefits expense | X258 to X266 |
| `pl.finance` | Finance costs | X267 to X270, X324; X314 in firm and LLP formats |
| `pl.depreciation` | Depreciation and amortisation | X271 to X277 |
| `pl.other` | Other expenses | X278 to X311, X323, X325, X326 |
| `pl.partner_remuneration` | Partners' remuneration | X315 |
| `pl.tax_current` / `pl.tax_deferred` | Tax expense | X312; X313 |
| `bs.owner_capital` | Owners' capital (non-company formats) | E200 to E202, E204 to E206; drawings E207, E208 deducted |
| `bs.owner_current` | Partners' current account | E203; drawings E209 deducted |
| `bs.npo_unrestricted` / `bs.npo_restricted` | Non-profit funds | E210 to E212; E213 |
| `bs.coop_reserves` | Reserves of a co-operative | E214, E215 |
| `ie.donations_grants` | Income of a non-profit | R246, R247 |
| `pl.exceptional`, `pl.extraordinary`, `pl.discontinuing` | Lines VI, VIII, XII to XIII | A tag on the journal line or account; no role in the chart today |

Schedule III as amended in 2021 lists security deposits under other non-current assets (`R-FS-103`). The chart maps rental, utility and tender deposits (A038 to A040) there; it mapped them to long-term loans and advances until 27 December 2026.

Internal accounts (A316, A317, L318) are eliminated. X319 to X322 are management recasts and never appear in a statutory line by their own name. A balance on the wrong side moves to the opposite side of the balance sheet: a debtor in credit goes to advances from customers, a bank account overdrawn to short-term borrowings, a creditor in debit to advances to suppliers (design decision).

## Trial balance

| Aspect | Specification |
|---|---|
| Purpose | Prove that debits equal credits, and be the source schedule for the final accounts |
| Who | Every business produces it; no statute prescribes a format |
| Views | Group-wise (opening view) and ledger-wise, as accountants know from TallyPrime (`R-FS-084`) |
| Columns | Opening balance, period debit, period credit, closing debit, closing credit. Options: closing only; net movement |
| Sign | Debit and credit columns; no negative numbers. Opening balance carries a Dr or Cr suffix |
| Periods | Any from and to date; comparative optional |
| Rounding | Paise, never rounded |
| Drill-down | Group to ledger to monthly summary to ledger lines to voucher |
| Source | Journal lines of the statutory layer, by account and chart group; opening balances from the prior year or the opening import |
| Options | Group or ledger view; hide nil balances; closing stock memorandum; branch or dimension filter |

### Ledger-wise layout

A partnership firm, year ended 31 March 2026, after depreciation, partners' remuneration, interest and tax entries, before the closing stock adjustment. Amounts in ₹.

| Ledger | Group | Opening balance | Period debit | Period credit | Closing debit | Closing credit |
|---|---|---:|---:|---:|---:|---:|
| Partner A capital | Capital Account | 8,00,000 Cr | - | - |  | 8,00,000 |
| Partner B capital | Capital Account | 6,00,000 Cr | - | - |  | 6,00,000 |
| Partner A current | Capital Account | 1,20,000 Cr | - | 3,64,000 |  | 4,84,000 |
| Partner B current | Capital Account | 80,000 Cr | - | 2,88,000 |  | 3,68,000 |
| Partner A drawings | Capital Account | - | 3,00,000 | - | 3,00,000 |  |
| Partner B drawings | Capital Account | - | 2,40,000 | - | 2,40,000 |  |
| Term loan from bank | Loans (Liability) | 5,00,000 Cr | 1,00,000 | - |  | 4,00,000 |
| Sundry creditors | Current Liabilities | 4,20,000 Cr | 41,40,000 | 42,00,000 |  | 4,80,000 |
| Outstanding salaries | Current Liabilities | 40,000 Cr | 40,000 | 45,000 |  | 45,000 |
| Provision for income tax | Current Liabilities | - | - | 1,05,000 |  | 1,05,000 |
| Furniture | Fixed Assets | 3,00,000 Dr | - | 30,000 | 2,70,000 |  |
| Plant and machinery | Fixed Assets | 6,00,000 Dr | - | 90,000 | 5,10,000 |  |
| Opening stock | Current Assets | 5,40,000 Dr | - | - | 5,40,000 |  |
| Sundry debtors | Current Assets | 6,20,000 Dr | 66,00,000 | 64,00,000 | 8,20,000 |  |
| Bank | Current Assets | 4,40,000 Dr | 63,80,000 | 62,58,000 | 5,62,000 |  |
| Cash | Current Assets | 60,000 Dr | 6,00,000 | 5,22,000 | 1,38,000 |  |
| Sales | Sales Accounts | - | - | 66,00,000 |  | 66,00,000 |
| Sales returns | Sales Accounts | - | 50,000 | - | 50,000 |  |
| Purchases | Purchase Accounts | - | 42,00,000 | - | 42,00,000 |  |
| Purchase returns | Purchase Accounts | - | - | 40,000 |  | 40,000 |
| Freight inward | Direct Expenses | - | 90,000 | - | 90,000 |  |
| Wages | Direct Expenses | - | 3,60,000 | - | 3,60,000 |  |
| Commission received | Indirect Incomes | - | - | 30,000 |  | 30,000 |
| Salaries | Indirect Expenses | - | 5,25,000 | - | 5,25,000 |  |
| Rent | Indirect Expenses | - | 2,40,000 | - | 2,40,000 |  |
| Electricity | Indirect Expenses | - | 72,000 | - | 72,000 |  |
| Other expenses | Indirect Expenses | - | 1,08,000 | - | 1,08,000 |  |
| Interest on term loan | Indirect Expenses | - | 50,000 | - | 50,000 |  |
| Depreciation | Indirect Expenses | - | 1,20,000 | - | 1,20,000 |  |
| Interest on partners capital | Indirect Expenses | - | 1,12,000 | - | 1,12,000 |  |
| Partners remuneration | Indirect Expenses | - | 5,40,000 | - | 5,40,000 |  |
| Income tax | Indirect Expenses | - | 1,05,000 | - | 1,05,000 |  |
| **Total** | | **25,60,000 Dr, 25,60,000 Cr** | **2,49,72,000** | **2,49,72,000** | **99,52,000** | **99,52,000** |

### Group-wise layout

The same books. Each group shows its net balance, so the closing totals are smaller than the ledger-wise totals. Both balance.

| Group | Opening balance | Period debit | Period credit | Closing debit | Closing credit |
|---|---:|---:|---:|---:|---:|
| Capital Account | 16,00,000 Cr | 5,40,000 | 6,52,000 |  | 17,12,000 |
| Loans (Liability) | 5,00,000 Cr | 1,00,000 | - |  | 4,00,000 |
| Current Liabilities | 4,60,000 Cr | 41,80,000 | 43,50,000 |  | 6,30,000 |
| Fixed Assets | 9,00,000 Dr | - | 1,20,000 | 7,80,000 |  |
| Current Assets | 16,60,000 Dr | 1,35,80,000 | 1,31,80,000 | 20,60,000 |  |
| Sales Accounts | - | 50,000 | 66,00,000 |  | 65,50,000 |
| Purchase Accounts | - | 42,00,000 | 40,000 | 41,60,000 |  |
| Direct Expenses | - | 4,50,000 | - | 4,50,000 |  |
| Indirect Incomes | - | - | 30,000 |  | 30,000 |
| Indirect Expenses | - | 18,72,000 | - | 18,72,000 |  |
| **Grand total** | **25,60,000 Dr, 25,60,000 Cr** | **2,49,72,000** | **2,49,72,000** | **93,22,000** | **93,22,000** |

### Opening stock, closing stock and the profit and loss balance

| Item | Treatment | Basis |
|---|---|---|
| Opening stock | A debit balance under current assets (stock-in-hand) until the closing entry | `R-FS-078` |
| Closing stock | Not a line in the trial balance. It enters the trading account and balance sheet. An option prints it as a memorandum below the totals | `R-FS-086`; the memorandum is a design decision |
| Perpetual inventory | The stock ledger shows its current book value and cost of goods sold shows as an expense; there is no separate opening stock line. The report labels which method applies | [Inventory accounts](/core/chart-of-accounts/#inventory-accounts) |
| Profit and loss balance | One line, "Profit and loss account", holding the earlier years' balance not yet appropriated; income and expense ledgers hold the current year | `R-FS-088` for the familiar ledger |

### The difference check

Posted journals always balance in the [ledger](/core/ledger-kernel/), so only the opening import can leave a difference. It is printed as "Difference in opening balances" on the short side, is included in the totals, and drills to the opening entries (`R-FS-085`). Closing the first period while it is not zero is a check at level ask for a reason by default ([chart rule 6](/core/chart-of-accounts/#rules-the-chart-enforces)). [decision SWEEP-WF-21] A difference arising from any other cause is an integrity fault: the report still opens, shows the difference and marks the fault, and issuing it is a check at level ask for a reason. [decision SWEEP-WF-20]

~~~yaml
report: trial_balance
rows: account_tree(mapping: chart, level: group | ledger)
columns: [opening, period_debit, period_credit, closing_debit, closing_credit]
measures: [balance, debit_sum, credit_sum]
checks: [debits_equal_credits, opening_difference]
filters: { entity: param, from: param, to: param, layers: [statutory], branch: optional, dimensions: optional }
drill: journal_lines
~~~

## Company balance sheet, Schedule III Division I

| Aspect | Specification |
|---|---|
| Purpose | Financial position at the year end |
| Who | Every company following Accounting Standards, including small and one person companies (law) |
| Form | Vertical: equity and liabilities, then assets (`R-FS-008`) |
| Changes to the face | Lines may be added or substituted where relevant or required (`R-FS-011`) |
| Sign | All amounts positive on their natural side; negative reserves in brackets |
| Periods | As at the year end, with the previous year end |
| Rounding | By total income (`R-FS-013`) |
| Drill-down | Line to note to account to ledger lines; receivable and payable lines also to open items |
| Options | Unit; print zero lines; show accounts inside notes; group or branch columns for management copies only |

### Layout

The specimen company is a trader. All amounts are ₹ in thousands.

~~~text
SAMPLE TRADERS PRIVATE LIMITED
Balance Sheet as at 31 March 2026                                   (₹ in thousands)
Particulars                                         Note   31 March 2026  31 March 2025
I.  EQUITY AND LIABILITIES
(1) Shareholders' funds
    (a) Share capital                                  3          10,000         10,000
    (b) Reserves and surplus                           4          19,750         14,200
    (c) Money received against share warrants                          -              -
(2) Share application money pending allotment                          -              -
(3) Non-current liabilities
    (a) Long-term borrowings                           5           6,000          7,500
    (b) Deferred tax liabilities (net)                 6             300            260
    (c) Other long-term liabilities                                    -              -
    (d) Long-term provisions                           7             520            450
(4) Current liabilities
    (a) Short-term borrowings                          8           5,700          6,100
    (b) Trade payables                                 9
        (A) dues of micro and small enterprises                    2,400          1,900
        (B) dues of other creditors                                9,600          8,300
    (c) Other current liabilities                     10           1,850          1,600
    (d) Short-term provisions                          7             640            520
    TOTAL                                                         56,760         50,830

II. ASSETS
(1) Non-current assets
    (a) Property, plant and equipment and intangible assets
        (i)   Property, plant and equipment           11          14,800         14,200
        (ii)  Intangible assets                       11             350            420
        (iii) Capital work-in-progress                12             900              -
        (iv)  Intangible assets under development                      -              -
    (b) Non-current investments                       13             500            500
    (c) Deferred tax assets (net)                                      -              -
    (d) Long-term loans and advances                  14             750            600
    (e) Other non-current assets                      15             400            350
(2) Current assets
    (a) Current investments                           13               -          1,000
    (b) Inventories                                   16          16,500         13,900
    (c) Trade receivables                             17          18,200         15,600
    (d) Cash and cash equivalents                     18           2,810          2,960
    (e) Short-term loans and advances                 14             900            800
    (f) Other current assets                          19             650            500
    TOTAL                                                         56,760         50,830
See accompanying notes to the financial statements.
~~~

The source of each line is its key in [Statement mapping keys](#statement-mapping-keys).

### Current and non-current

| Test | Current if any one is met | Basis |
|---|---|---|
| Asset | Realised, sold or consumed in the normal operating cycle; held for trading; realised within 12 months; or cash not restricted for 12 months | `R-FS-015` |
| Liability | Settled in the operating cycle; held for trading; due within 12 months; or no unconditional right to defer for 12 months | `R-FS-016` |
| Operating cycle | 12 months where it cannot be identified | `04-033` |
| Trade receivable or payable | Only for goods or services in the normal course of business; capital creditors and staff claims are not trade payables | `R-FS-017` |

The split is computed at the reporting date from due dates on [open items](/core/open-items/) and loan schedules, not fixed on the account. A term loan is divided between long-term borrowings and the current maturity inside short-term borrowings (`R-FS-022`). Long-term trade receivables move to other non-current assets, and long-term trade payables to other long-term liabilities.

## Company statement of profit and loss

| Aspect | Specification |
|---|---|
| Purpose | Performance for the year |
| Who | Every company (law). A company not carrying on business for profit prepares an income and expenditure account on the same lines (`R-FS-001`) |
| Form | Vertical; expenses classified by nature (`R-FS-010`) |
| Sign | Income and expenses positive. Inventory change is opening less closing: an increase in stock prints in brackets. A loss prints in brackets |
| Periods | Year with previous year; interim for any period |
| Rounding | As the balance sheet, except earnings per share, in rupees |
| Drill-down | Line to note to account to ledger lines |
| Options | Unit; percentages of revenue on management copies |

~~~text
SAMPLE TRADERS PRIVATE LIMITED
Statement of Profit and Loss for the year ended 31 March 2026       (₹ in thousands)
Particulars                                              Note      2025-26      2024-25
I.     Revenue from operations                             20     1,12,000       96,000
II.    Other income                                        21          600          450
III.   Total income (I + II)                                      1,12,600       96,450
IV.    Expenses
       Cost of materials consumed                                        -            -
       Purchases of stock-in-trade                                  78,000       66,500
       Changes in inventories of finished goods,
       work-in-progress and stock-in-trade                 22       (2,600)      (1,200)
       Employee benefits expense                           23       11,200        9,900
       Finance costs                                       24        1,650        1,580
       Depreciation and amortisation expense               25        1,900        1,750
       Other expenses                                      26       14,300       12,900
       Total expenses                                             1,04,450       91,430
V.     Profit before exceptional and extraordinary items
       and tax (III - IV)                                            8,150        5,020
VI.    Exceptional items                                                 -            -
VII.   Profit before extraordinary items and tax (V - VI)            8,150        5,020
VIII.  Extraordinary items                                               -            -
IX.    Profit before tax (VII - VIII)                                8,150        5,020
X.     Tax expense
       (1) Current tax                                               2,060        1,260
       (2) Deferred tax                                                 40           30
XI.    Profit (loss) for the period from continuing operations       6,050        3,730
XII.   Profit (loss) from discontinuing operations                       -            -
XIII.  Tax expense of discontinuing operations                           -            -
XIV.   Profit (loss) from discontinuing operations after tax             -            -
XV.    Profit (loss) for the period (XI + XIV)                       6,050        3,730
XVI.   Earnings per equity share (₹)
       (1) Basic                                           27         6.05         3.73
       (2) Diluted                                         27         6.05         3.73
~~~

The statutory form prints "(VII-VIII)" against line XI. That reference does not deduct tax; the platform computes XI as IX less X (design decision).

## Notes

Note numbers are generated in face order. Note 1 (the entity) and note 2 (accounting policies) are text.

| Note | Sub-lines the ledger or registers must give | Basis |
|---|---|---|
| Share capital | Per class: authorised, issued, subscribed, paid; par value; share reconciliation; rights; holding company holdings; holders above 5 per cent; reserved shares; five-year history; calls unpaid; forfeited shares | `R-FS-018` |
| Promoter shareholding | Promoter name, number of shares, per cent of total, per cent change in the year, per class | `R-FS-019` |
| Reserves and surplus | Capital; capital redemption; securities premium; debenture redemption; revaluation; share options; other; surplus with appropriations. Opening, additions, deductions | `R-FS-020` |
| Long-term borrowings | Bonds; term loans (banks, others); deferred payment; deposits; related parties; finance lease; others. Secured and unsecured, security, guarantees, repayment terms, defaults | `R-FS-021` |
| Other long-term liabilities | Trade payables not current; others | Schedule III note D |
| Short-term borrowings | Repayable on demand (banks, others); related parties; deposits; others; current maturities of long-term borrowings; secured and unsecured, guarantees, defaults | `R-FS-022` |
| Other current liabilities | Current maturities of finance lease; interest accrued (due, not due); income in advance; unpaid dividends; application money refundable; unpaid matured deposits and debentures; other | Schedule III note G |
| Provisions | Employee benefits; others | Schedule III notes E and H |
| Property, plant and equipment; intangibles | By class, gross to net reconciliation: additions, disposals, revaluation, depreciation, impairment | `R-FS-027`; [fixed assets](/workflows/fixed-assets/) |
| Investments | Class of instrument, body name and relationship, quoted and unquoted, market value, diminution | Schedule III notes K and N |
| Loans and advances | Capital advances; related parties; others; secured good, unsecured good, doubtful; allowance; officers' dues | Schedule III notes L and R |
| Other non-current assets | Long-term trade receivables (secured good, unsecured good, doubtful, allowance, officers' dues, ageing); security deposits; others | `R-FS-103`, `R-FS-025` |
| Inventories | Raw materials; work-in-progress; finished goods; stock-in-trade; stores and spares; loose tools; others; goods in transit; valuation mode | `R-FS-028` |
| Trade receivables | Secured good, unsecured good, doubtful; allowance; officers' dues; ageing | `R-FS-025`, `R-FS-026` |
| Cash and cash equivalents | Banks; cheques and drafts; cash; others; earmarked; margin money; repatriation limits; deposits over 12 months | `R-FS-029` |
| Contingent liabilities and commitments | Claims not acknowledged; guarantees; other; capital contracts; uncalled liability; other | `R-FS-030` |
| Revenue | Products; services; grants or donations (section 8 only); other operating revenue; less excise duty | `R-FS-036` |
| Other income; finance costs | Interest, dividend, investment gain or loss, other. Interest, other borrowing cost, exchange difference | `R-FS-037` |
| Additional expense disclosures | Employee cost in four parts; items above 1 per cent of revenue or ₹1,00,000, whichever is higher; auditor's payments by capacity; CSR; stores, power and fuel, rent, repairs, insurance, rates and taxes, miscellaneous; imports, foreign currency spend and earnings; undisclosed income; crypto holdings; depreciation; interest income, interest expense and dividend income; prior period items; purchases, raw materials, services and work-in-progress under broad heads | `R-FS-038`, `R-FS-039` |
| Other notes | Dividends proposed, per share, and arrears on cumulative preference shares; unused issue proceeds; bank borrowings not used for their purpose; the board's opinion where an asset would not realise its carrying amount | Schedule III notes U, V, VA and W |

## Disclosures that need ledger data

### Trade receivables ageing

Buckets run from the due date; where there is none, from the transaction date (`R-FS-025`). The ICAI guidance adds "Unbilled" and "Not due" columns so that the table agrees with the balance sheet (`R-FS-041`). Specimen at 31 March 2026, ₹ in thousands:

| Particulars | Unbilled | Not due | Less than 6 months | 6 months to 1 year | 1 to 2 years | 2 to 3 years | More than 3 years | Total |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Undisputed, considered good | - | 9,500 | 6,200 | 1,400 | 600 | 200 | - | 17,900 |
| Undisputed, considered doubtful | - | - | - | - | - | 200 | - | 200 |
| Disputed, considered good | - | - | - | - | 300 | - | - | 300 |
| Disputed, considered doubtful | - | - | - | - | - | - | - | - |
| Total | - | 9,500 | 6,200 | 1,400 | 900 | 400 | - | 18,400 |
| Less: allowance for doubtful debts | | | | | | | | (200) |
| Balance sheet figure | | | | | | | | 18,200 |

A comparative table for 31 March 2025 is printed below it. The same ageing is required for long-term trade receivables (`R-FS-025`).

### Trade payables ageing

| Particulars | Unbilled | Not due | Less than 1 year | 1 to 2 years | 2 to 3 years | More than 3 years | Total |
|---|--:|--:|--:|--:|--:|--:|--:|
| MSME | - | 1,800 | 600 | - | - | - | 2,400 |
| Others | 400 | 6,900 | 2,100 | 200 | - | - | 9,600 |
| Disputed dues, MSME | - | - | - | - | - | - | - |
| Disputed dues, others | - | - | - | - | - | - | - |
| Total | 400 | 8,700 | 2,700 | 200 | - | - | 12,000 |

Basis: `R-FS-024`, `R-FS-041`. The face line says "micro and small" while the ageing row says "MSME". The platform keeps the supplier's class (micro, small, medium) so that both can be produced; medium suppliers fall in the face line for other creditors (design decision; see open questions).

### Micro, small and medium enterprise note

Principal and interest unpaid at year end, shown separately; interest paid under section 16 with the late payments; interest due for delay on amounts paid late; interest accrued and unpaid; further interest carried into later years (`R-FS-023`). It reads from supplier status, bill acceptance dates and settlements, as modelled in [company law and entity types](/compliance/company-law-and-entities/#payments-to-micro-and-small-suppliers).

### Capital work-in-progress and intangibles under development

| CWIP | Less than 1 year | 1 to 2 years | 2 to 3 years | More than 3 years | Total |
|---|--:|--:|--:|--:|--:|
| Projects in progress | 900 | - | - | - | 900 |
| Projects temporarily suspended | - | - | - | - | - |

The total must equal the balance sheet figure. Projects overdue or over their original cost need a second table by project showing completion in less than 1, 1 to 2, 2 to 3 and more than 3 years (`R-FS-031`). Intangible assets under development have the same two tables (`R-FS-032`). The source is the project dimension and posting dates of each cost.

### Borrowings against current assets

Where a lender holds current assets as security, the company states whether the quarterly returns filed with the lender agree with the books, and if not, reconciles them (`R-FS-033`). The platform stores each return as filed and compares it with the books as known on that date.

### Ratios

All eleven are required, with the items in numerator and denominator explained and reasons for any change over 25 per cent (`R-FS-034`). The formulas below are ICAI's, not the statute's (`R-FS-042` to `R-FS-045`).

| Ratio | Numerator / denominator | 2025-26 specimen |
|---|---|---|
| Current ratio | Current assets / current liabilities | 39,060 / 20,190 = 1.93 |
| Debt-equity | Total debt / shareholders' equity | 11,700 / 29,750 = 0.39 |
| Debt service coverage | Earnings available for debt service (profit before tax plus non-cash charges plus interest) / (interest and lease payments plus principal repaid) | 11,700 / 3,150 = 3.71 |
| Return on equity | (Profit after tax less preference dividend) / average equity | 6,050 / 26,975 = 22.43% |
| Inventory turnover | Cost of goods sold or sales / average inventory | 75,400 / 15,200 = 4.96 |
| Trade receivables turnover | Net credit sales / average receivables | 1,12,000 / 16,900 = 6.63 |
| Trade payables turnover | Net credit purchases / average payables | 78,000 / 11,100 = 7.03 |
| Net capital turnover | Net sales / average working capital | 1,12,000 / 17,605 = 6.36 |
| Net profit ratio | Profit after tax / net sales | 6,050 / 1,12,000 = 5.40% |
| Return on capital employed | Earnings before interest and tax / (tangible net worth plus total debt plus deferred tax liability) | 9,800 / 41,400 = 23.67% |
| Return on investment | Time weighted rate of return | Gain of 80 on 1,000, no interim flows: 8.00% |

The specimen debt-equity ratio for 2024-25 was 13,600 / 24,200 = 0.56, a fall of about 30 per cent, so the note must give a reason. The net profit ratio (3.89 to 5.40 per cent) and return on capital employed (17.53 to 23.67 per cent) also move by more than 25 per cent. The report raises that prompt; a person writes the reason.

### Other regulatory information

Title deeds not in the company's name; revaluation by a registered valuer; loans to promoters, directors, key managers and related parties repayable on demand or without terms; benami proceedings; wilful defaulter; dealings with struck-off companies; unregistered charges; layers of companies; schemes of arrangement; use of borrowed funds and share premium (`R-FS-035`). Each is a register answer or a party flag; a "nil" answer must be a recorded confirmation, not an absence of data.

~~~yaml
report: balance_sheet_schedule_iii_div1
rows: statutory_mapping(format: sch3_div1, section: balance_sheet)
columns: [note_no, closing(current_year_end), closing(previous_year_end)]
measures: [closing_balance]
classification: { current_split: by_due_date, wrong_side: reclassify }
rounding: { unit: param, rule: total_income }
checks: [assets_equal_equity_and_liabilities, ageing_equals_face, unmapped_accounts_nil]
filters: { entity: param, layers: [statutory] }
drill: notes -> accounts -> journal_lines -> open_items
~~~

~~~yaml
report: profit_and_loss_schedule_iii_div1
rows: statutory_mapping(format: sch3_div1, section: pnl)
columns: [note_no, period(current), period(previous)]
measures: [net_movement]
derived: [total_income, total_expenses, profit_before_tax, profit_for_period, eps]
rounding: { unit: param, rule: total_income }
filters: { entity: param, layers: [statutory], exclude: closing_entries }
drill: notes -> accounts -> journal_lines
~~~

## Division II (Ind AS): how it differs

Few of the platform's customers need it. It is a separate statutory mapping, not a variant of Division I.

| Subject | Division II |
|---|---|
| Order | Assets first, then equity and liabilities (`R-FS-040`) |
| Grouping | Financial assets and financial liabilities are separate blocks; lease liabilities, investment property, goodwill and current tax have their own lines (`R-FS-040`, `04-038`, `04-039`, `04-040`) |
| Equity | A statement of changes in equity with equity share capital and other equity (`R-FS-040`) |
| Performance | Includes other comprehensive income (`04-043`) |
| Applicability | See [company law and entity types](/compliance/company-law-and-entities/#accounting-framework) (`04-254`) |

## Small, one person and dormant companies

| Company | Test | What changes | Basis |
|---|---|---|---|
| Small company | Not public; paid-up capital up to ₹10 crore and turnover (of the preceding financial year) up to ₹100 crore from 1 December 2025; not a holding or subsidiary, section 8 or special Act company | Cash flow statement may be omitted | `R-FS-004`, `R-FS-050`, `R-FS-002` |
| One person company | One member | Cash flow statement may be omitted; one director signs | `R-FS-002`, `R-FS-006` |
| Dormant company | Status obtained from the Registrar | Cash flow statement may be omitted | `R-FS-007`, `R-FS-002` |
| Start-up private company | Recognised start-up with no default in filing | Cash flow statement may be omitted | `R-FS-051` |
| Small and medium sized company (a different test) | Unlisted; not bank, financial institution or insurer; turnover up to ₹250 crore and borrowings up to ₹50 crore; group condition | Reliefs within individual Accounting Standards, not a different balance sheet | `R-FS-046` |

A Bill of 2026 proposes to raise the ceilings in the Act to ₹20 crore and ₹200 crore. It was not found to be enacted by 27 December 2026 (`R-FS-104`).

The relief changes only what must be produced. The balance sheet and profit and loss remain in Division I. The specimen company above would itself be small; its cash flow statement in part 2 is shown for illustration.

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-001 | The platform must choose the statement templates from the entity type, framework and dated size facts, and show why each was chosen | `R-FS-004`, `R-FS-046`; [four size facts](/compliance/company-law-and-entities/#accounting-framework) |
| RPT-R-002 | Each template must carry its standing (law, professional guidance, custom) and its effective dates | Design decision: a user must know what may be altered |
| RPT-R-003 | Every posting account must resolve to one mapping key per format; issuing as final a statement with an unmapped non-zero account is a check at level ask for a reason, and the account is listed on it [decision SWEEP-WF-20] | Design decision: prevents silent omission |
| RPT-R-004 | Company statements must show previous year amounts in face and notes, except for first statements | `R-FS-014` |
| RPT-R-005 | The unit choices offered by default must follow the total income rule and apply to the whole set; another unit is a check at level warn that shows the consequence [decision SWEEP-WF-12] | `R-FS-013` |
| RPT-R-006 | Rounding must be applied only at presentation, once per line; a printed column must add, by totalling rounded lines or by an explicit rounding line, and no line may be altered to force it | Design decision: [Reporting](/workflows/reporting/#figures-and-periods) |
| RPT-R-007 | Amounts must print with Indian digit grouping, with lakh and crore units offered | `R-FS-013`; grouping is a design decision |
| RPT-R-008 | Every printed figure must drill to notes, accounts, ledger lines and vouchers | Design decision: [report engine](/workflows/reporting/) |
| RPT-R-009 | An issued set must be stored as a snapshot with its as-known-on time; later postings must show as differences, not alter it | Design decision: REP-05 |
| RPT-R-010 | The company signing block must follow s.134(1), including the one person company case | `R-FS-006` |
| RPT-R-011 | The trial balance must offer group-wise and ledger-wise views with opening, debit, credit and closing columns | `R-FS-084` |
| RPT-R-012 | The trial balance must exclude closing stock from its totals under periodic inventory | `R-FS-086` |
| RPT-R-013 | An opening difference must print as its own line and be checked at the first period close, at level ask for a reason by default [decision SWEEP-WF-21] | `R-FS-085`; chart rule 6 |
| RPT-R-014 | The company balance sheet and profit and loss must follow the Division I face, order and numbering, with permitted additions only as added lines | `R-FS-008`, `R-FS-010`, `R-FS-011` |
| RPT-R-015 | Current and non-current must be computed at the reporting date from due dates and schedules | `R-FS-015`, `R-FS-016` |
| RPT-R-016 | Trade payables must be split by the supplier's status at the transaction, with its evidence | `R-FS-009`; [supplier model](/compliance/company-law-and-entities/#payments-to-micro-and-small-suppliers) |
| RPT-R-017 | Receivable and payable ageing must use the statutory buckets and rows, with unbilled and not-due columns, and tie to the balance sheet | `R-FS-024`, `R-FS-025`, `R-FS-041` |
| RPT-R-018 | Disputed and doubtful status must be recordable on an open item with a date | `R-FS-024`, `R-FS-025` |
| RPT-R-019 | CWIP and intangible development must be aged by cost date and project, with completion schedules from revised plans | `R-FS-031`, `R-FS-032` |
| RPT-R-020 | The micro, small and medium enterprise note must be computed from acceptance dates, payments and interest | `R-FS-023` |
| RPT-R-021 | The ratio note must show numerator, denominator and both years, and ask for a reason where the change exceeds 25 per cent; issuing without it is a check at level ask for a reason [decision SWEEP-WF-20] | `R-FS-034` |
| RPT-R-022 | Notes must list separately any income or expense item above 1 per cent of revenue or ₹1,00,000, whichever is higher | `R-FS-038` |
| RPT-R-023 | Share, promoter, title, charge and related-party disclosures must read from registers, with recorded nil confirmations | `R-FS-019`, `R-FS-035` |
| RPT-R-024 | Filed lender returns must be stored and reconciled with the books | `R-FS-033` |
| RPT-R-025 | Small, one person, dormant and start-up reliefs must be dated elections; an eligible company may still produce the omitted statement | `R-FS-002`, `R-FS-051` |
| RPT-R-026 | Division II must be a separate statutory mapping and template | `R-FS-040` |
| RPT-R-027 | Security deposits must be shown under other non-current assets, or other current assets where current, and not under loans and advances | `R-FS-103` |

## Not verified and open questions

- The India Code text read is dated 22 October 2026 and shows no Schedule III amendment after March 2021. The Gazette was not searched notification by notification.
- The small company limits and the start-up proviso rest on secondary copies of G.S.R. 880(E) and G.S.R. 583(E); the official copies could not be opened. The ceilings in the Act (₹10 crore, ₹100 crore) were read in the India Code text.
- The Accounting Standards test for a small and medium sized company was read from publisher and ICAI study copies, not the Gazette.
- The notification number of the ITR-3 form for AY 2026-27 rests on one secondary report (`R-FS-090`).
- Whether security deposits that are current belong under other current assets or short-term loans and advances needs a reviewer's view; the Schedule names them only under other non-current assets.
- The ICAI Division I guidance read is the January 2022 revision; a later revision was not found, and none is ruled out.
- Whether medium enterprise dues belong in the payables ageing "MSME" row, given that the face line and the MSME note differ in wording.
- Signature and attestation wording for auditors, including any identifier ICAI requires, was not researched.
- Consolidated statements are not specified here.
- Chart gaps to close: no role for money received against share warrants; no tag for exceptional, extraordinary or discontinuing items; no mapping column for non-corporate, LLP or T-form formats.
- TallyPrime's exact screen labels for opening stock in the trial balance were not confirmed from its help pages.

## Verification

Independent check on 27 December 2026. Claims for this page and its companion (`R-FS`): 100 confirmed, 4 corrected, 2 unconfirmed, including claims added by the check. Verdicts are in the research verification file for financial statements.

- Security deposits (A038 to A040) moved from long-term loans and advances to other non-current assets, as Schedule III lists them.
- Rounding changed: no line is altered to force a total; a printed column adds by rounded lines or an explicit rounding line.
- Line XI wording of the profit and loss matched to the Schedule.
- Notes table gained other long-term liabilities, other non-current assets and the other disclosures the Schedule asks for.
- Ratio note: two more ratios in the specimen move by more than 25 per cent.
- Mapping keys added for owners' capital, partners' current accounts, non-profit funds and co-operative reserves.
- ICAI rounding for non-corporate entities is permissive, not compulsory.

## Sources

- [Companies Act, 2013, India Code consolidated text with Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)
- [ICAI Guidance Note on Division I, Non Ind AS Schedule III, January 2022](https://resource.cdn.icai.org/68981clcgc55147-gnd1.pdf)
- [Companies (Accounting Standards) Rules, 2021, publisher copy](https://cdn.taxguru.in/wp-content/uploads/2021/06/Companies-Accounting-Standards-Rules-2021.pdf)
- [ICAI study material on applicability of Accounting Standards](https://resource.cdn.icai.org/74687bos60485-inter-p1-cp3.pdf)
- [Corporate Laws (Amendment) Bill, 2026, PRS](https://prsindia.org/billtrack/the-corporate-laws-amendment-bill-2026)
- [Small company limits, report of G.S.R. 880(E)](https://taxguru.in/company-law/small-company-thresholds-raised-mca-expands-capital-turnover-limits.html)
- [Exemption to private companies, G.S.R. 583(E), copy](https://ibclaw.in/exemption-to-private-companies-under-section-462-of-ca-2013-mca-notification-no-gsr-583e-dated-13-06-2017/)
- [TallyPrime help: trial balance](https://help.tallysolutions.com/trial-balance-tally/) and [ledgers and groups](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/)
- [Tally.ERP 9 help: display trial balance](https://help.tallysolutions.com/docs/te9rel54/Reports/Display_Financial_Statements/Display_Trial_Balance.htm)
