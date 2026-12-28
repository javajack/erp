---
title: "Books, registers, outstanding and ageing"
description: "Layouts, sources, rules and requirements for the day book, registers, ledgers, cash and bank books, party statements, outstanding and ageing, and tax summaries."
sidebar:
  order: 3
---

[core] Report engine and standard views. [pack] Sector layouts use the same source positions and grants.

This page specifies the accounting books and the receivable and payable reports. An accountant who knows Tally-class tools must recognise each one at once. All of them are views over the [ledger](/core/ledger-kernel/) and [open items](/core/open-items/), built by the one report engine in [Reporting](/workflows/reporting/). Financial statements and the trial balance are specified separately in [Financial statements](/reports/financial-statements/).

Rule ids such as (E-ACC-RPT-CORE-1-085) describe how a mature open-source ERP computes a report. They are evidence of logic, not our design. Where they differ from our core pages, the core pages win.

## The specimen data

Every layout below uses one set of books: **Sample Traders**, one registration in Karnataka, intra-state trade, April 2026. All names, numbers and tax rates are illustrative.

| Opening balance on 1 April 2026 | Amount (₹) | Bill detail |
|---|---:|---|
| Cash | 45,000 Dr | |
| Bank current account | 6,20,000 Dr | |
| Asha Stores (customer) | 1,18,000 Dr | ST/25-26/0912, 10 March, due 9 April |
| Bharat Retail (customer) | 2,36,000 Dr | ST/25-26/0874, 5 February, due 7 March |
| Vimal Supplies (supplier) | 1,77,000 Cr | VS/455, 12 March, due 26 April |
| Kiran Packaging (supplier, micro) | 59,000 Cr | KP/88, 10 February, due 12 March |

This is an extract. Capital, stock and the other balances of the books are not shown.

## Conventions common to all books

| Subject | Rule |
|---|---|
| Entity and registration | One legal entity per report. Branch and tax registration are filters |
| Period | From and to dates, inclusive. The default is the current financial year, April to March. A period may not cross a financial year in a book that shows an opening balance, unless the user asks for it |
| Date | Posting date. Back-dated entries are visible through recorded time |
| Order | Posting date, then voucher type series, then voucher number; ties by recorded sequence |
| Opening balance | Count each opening entry once. Use the prior cutoff balance plus later posted movements before the range or replay from origin. Treat a start-date opening import as opening only. Restart income and expense each year, marking year breaks [review S2-51] |
| Dr and Cr | Balances carry a Dr or Cr suffix. Debit and credit columns hold positive figures only. A zero balance is blank |
| Digit grouping | Indian: 12,34,567.00. Paise are kept. Books are never rounded to thousands or lakhs |
| Voucher number | Display the actual series and number or provisional id. Explain gaps, reservations and unused blocks by device and registration. [review S2-51] Cancelled numbers stay on record |
| Narration | Printed under the line when the option is on |
| Particulars | The opposite account. With several, show the party or largest opposite account and "(as per details)", which expands to all lines |
| Cancellation | Posted lines are never removed. The original and its reversal both appear, marked and linked |
| Provisional entries | Exclude unposted proposals by default. Always include posted estimates and holding-account entries in the books, labelled separately [review S2-51] |
| Drill-down | Every figure opens the ledger lines behind it, then the voucher, then the source document and evidence |

[review S2-51] Apply the [statement run contract](/reports/financial-statements/#reproducible-runs-and-issue) through the last page, print, drill and export. Use numeric order within a series, then recorded sequence and immutable line id. A cursor carries the last key and running balance at the same snapshot. Suppress misleading balances on partial filters. Test a back-dated voucher inserted between pages. Refresh shows the new row once and pagination of the original run stays unchanged.

### Print and export header

~~~text
SAMPLE TRADERS
[Registered address]
GSTIN: 29XXXXX0000X1Z0        PAN: XXXXX0000X
Ledger: Asha Stores           Period: 1-Apr-2026 to 30-Apr-2026
Basis: statutory books        Printed: 1-May-2026 10:15        Page 1 of 1
~~~

Multi-page prints repeat the header and column titles and show "carried forward" and "brought forward" totals. Exports carry the same header, keep dates and amounts as typed values, and keep Dr or Cr in a separate column.

## Books of account the law requires

The reports are how the books are read and produced. The platform must hold the underlying records for the longest period that applies.

| Law | Who | What must be kept | Form | Retention |
|---|---|---|---|---|
| Companies Act | Every company | Money received and spent, sales and purchases, assets and liabilities, cost items where prescribed (`R-BK-001`); relevant vouchers | Accrual and double entry at the registered office or another notified place in India (`R-BK-002`); electronic books allowed (`R-BK-004`) with India access, daily backup and audit trail (`02-153`, `02-154`, `02-156`) | At least eight preceding financial years (`R-BK-003`) |
| LLP Act and Rules | Every LLP | Money, assets and liabilities, cost and inventory statements (`R-BK-006`) | Cash or accrual, double entry, registered office (`R-BK-005`) | Eight years (`R-BK-007`) |
| Income-tax Act 2025, section 62 and rule 46 | Specified professions, threshold cases and specified lower-than-deemed income cases [review S2-52] (`R-BK-009`, `R-BK-010`) | Whatever lets total income be computed. The professions listed in rule 46(2) also have a named list (`R-BK-012`) | Written, electronic, cloud or print-out (`R-BK-008`). Electronic books of anyone under rule 46: India access and daily backup (`R-BK-013`) | Seven tax years from year end for the records in rule 46(1), (4) and (6) (`R-BK-014`, `R-SW-028`) [review S2-52] |
| Income-tax Rules, rule 187 | Registered non-profit organisations | Its own list (`R-BK-015`) | As the rule says | See the rule |
| CGST Act and Rules | Registered persons | Section 35 accounts (`R-BK-016`) and rule 56 accounts below | Principal and additional places of business (`R-BK-024`); edit log (`R-BK-023`); digital signature (`R-BK-025`); back-up (`R-BK-026`) | 72 months from the annual return due date, longer in disputes (`R-BK-017`) |

A company that is also registered under GST follows all the rows that apply to it. Obligations that arose under the earlier income-tax law are preserved (`02-357`). See also [Company law and entities](/compliance/company-law-and-entities/).

[review S2-52] Test specified professions separately. Also check lower profit claims in the circumstances listed in section 62(2)(c) even below turnover limits. Show each trigger and evidence. Use professional review for unresolved thresholds. `R-SW-041`

| Person | Income from business or profession over | Or turnover over | Test |
|---|---:|---:|---|
| Individual or HUF (non-specified) | 2,50,000 | 25,00,000 | Either limit, in any one of three preceding tax years; likely figure if newly set up. Show both tests and their evidence. The reading that both must be crossed is listed in the open questions (`R-BK-009`, `R-SW-042`) [review S2-52] |
| Others (non-specified) | 1,20,000 | 10,00,000 | Same. The Gazette and the department's section extract give ₹1,20,000 (`R-SW-040`, `R-SW-042`). One searchable copy of the amended Act displays 12,00,000, which is a transcription error. The 2026 amendments did not change the figure (`S-LIT-016`) [review S2-52] [review L2-048] |
| Specified professions | No limit in the Act | No limit | Rule 46 gives a ₹1,50,000 receipts exception for its named list (`02-317`) |

The list in rule 46(2) is not the same as the specified professions of section 62(4). It names authorised representatives and film artists, and does not name information technology or company secretaries (`R-BK-010`, `R-BK-012`). A medical practitioner on the list also keeps a daily case register and an inventory of drugs and consumables (`R-BK-083`).

### GST accounts and the reports that serve them

| Rule 56 record | Report on this page | Basis |
|---|---|---|
| Imports, exports, reverse-charge supplies and their documents | Sales and purchase registers with filters | `R-BK-018` |
| Stock: opening, receipt, supply, lost, stolen, destroyed, written off, gifts, samples, balance | Stock registers in [Inventory](/domain-specs/inventory-core/) | `R-BK-019` |
| Advances received, paid and adjusted | Advance register (below) | `R-BK-020` |
| Tax payable, collected and paid, input tax and credit claimed; register of invoices, notes and challans | Tax account and document registers | `R-BK-021` |
| Names and addresses of suppliers, recipients, storage places | Party and location lists | `R-BK-022` |
| Agents: stock and dealings for each principal. Manufacturers: monthly production accounts. Service suppliers: goods used and services supplied. Works contractors: accounts for each contract | Stock, job and project reports, outside this page | `R-BK-078` |

For rule 14B retain separate books per registration at the home State principal place and provide a registration-specific rule 56 evidence export on demand (`R-BK-080`, `R-SW-030`). [review S2-53]

## Day book

**Purpose.** One chronological list of all vouchers for a day or period. **Who.** Every business reads it daily; no law names this layout. **Lines.** All posted journals, whatever their accounts. **Periods.** Any range; default the current date. No comparative. **Rounding.** Paise. **Drill-down.** Row to voucher to source document.

~~~text
SAMPLE TRADERS                                   Day Book   1-Apr-2026 to 30-Apr-2026
Date    Particulars        Vch Type     Vch No.      Debit Amount    Credit Amount
02-Apr  Asha Stores        Sales        ST/0001         1,18,000
03-Apr  Asha Stores        Receipt      RC/0001                           1,18,000
05-Apr  Vimal Supplies     Purchase     PU/0001                           2,36,000
07-Apr  Cash               Sales        ST/0002           23,600
08-Apr  Vimal Supplies     Payment      PY/0001         1,77,000
10-Apr  Bank current a/c   Contra       CT/0001           40,000
12-Apr  Bharat Retail      Sales        ST/0003           63,000
15-Apr  Asha Stores        Credit Note  CN/0001                             11,800
18-Apr  Vimal Supplies     Debit Note   DN/0001           23,600
20-Apr  Bharat Retail      Receipt      RC/0002                           1,00,000
22-Apr  Electricity        Payment      PY/0002            6,500
25-Apr  Asha Stores        Receipt      RC/0003                             50,000
28-Apr  Rent               Journal      JV/0001           30,000
30-Apr  Bank charges       Payment      PY/0003              590
                           Total                        4,82,290          5,15,800
~~~

Each voucher shows one amount, its total, on the side taken by the account named. The two column totals therefore need not agree. The detailed view shows every line, and there debits equal credits.

| Sign and options | Detail |
|---|---|
| Particulars | The party line with the largest amount; else the largest debit; else the largest line (E-ACC-RPT-OTHER-082). The source ERP shows that line's net amount, not the voucher total (E-ACC-RPT-OTHER-083); showing the total is our design |
| Options | Detailed, narration, voucher type filter, accounting vouchers only or all (`R-BK-050`, `R-BK-051`), entered-by, altered or reversed only, stock vouchers |
| Columns | Date, particulars, voucher type, number, debit, credit (`R-BK-052`, low confidence) |

~~~yaml
report: day_book
rows: vouchers
columns: [date, particulars, voucher_type, number, debit, credit]
measures: [voucher_total]
filters: { entity: param, from: param, to: param, voucher_type: optional, branch: optional, layers: [statutory] }
order: [posting_date, series, voucher_number, recorded_sequence, line_id]  # [review S2-51]
options: [detailed, narration, include_provisional]
drill: voucher
~~~

## Registers and voucher lists

**Purpose.** All vouchers of one kind, to check, file and reconcile. **Who.** Usual practice; the GST document register is required of registered persons other than composition taxpayers (`R-BK-021`). **Views.** Month-wise summary, then voucher list, then columnar (`R-BK-058`, `R-BK-059`, `R-BK-060`). **Periods.** Month-wise within a financial year, with the previous year as an optional comparative column. **Rounding.** Paise; the invoice round-off is its own column.

### Month-wise view

~~~text
SAMPLE TRADERS                    Sales Register   1-Apr-2026 to 30-Apr-2026
Particulars            Debit          Credit       Closing Balance
April                 11,800        2,04,600          1,92,800 Cr
Grand Total           11,800        2,04,600          1,92,800 Cr
~~~

The figures include tax and net off the credit note, because the specimen shows document totals. An option shows taxable value only: 10,000 debit, 1,80,000 credit, 1,70,000 Cr, which equals the sales ledgers.

### Sales register, columnar

| Date | Particulars | GSTIN | Vch No. | Value | Sales | CGST | SGST | Round-off | Total |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| 02-Apr | Asha Stores | 29XXXXX1111X1Z1 | ST/0001 | 1,00,000 | 1,00,000 | 9,000 | 9,000 | - | 1,18,000 |
| 07-Apr | Cash | - | ST/0002 | 20,000 | 20,000 | 1,800 | 1,800 | - | 23,600 |
| 12-Apr | Bharat Retail | 29XXXXX2222X1Z2 | ST/0003 | 60,000 | 60,000 | 1,500 | 1,500 | - | 63,000 |
| | **Total** | | | **1,80,000** | **1,80,000** | **12,300** | **12,300** | **-** | **2,04,600** |

### Credit note, purchase and debit note registers

| Register | Date | Party | Vch No. | Party's document | Original | Taxable | CGST | SGST | Total |
|---|---|---|---|---|---|---:|---:|---:|---:|
| Credit note | 15-Apr | Asha Stores | CN/0001 | - | ST/0001 | 10,000 | 900 | 900 | 11,800 |
| Purchase | 05-Apr | Vimal Supplies | PU/0001 | VS/512, 05-Apr | - | 2,00,000 | 18,000 | 18,000 | 2,36,000 |
| Debit note | 18-Apr | Vimal Supplies | DN/0001 | - | VS/512 | 20,000 | 1,800 | 1,800 | 23,600 |

Each register has its own totals. The purchase register also shows the supplier's GSTIN, expense or stock ledger columns, reverse-charge flag, input-credit eligibility and tax withheld. Columns for ledgers with no amount in the period are dropped.

### Journal register

| Date | Vch No. | Particulars | Debit | Credit | Narration |
|---|---|---|---:|---:|---|
| 28-Apr | JV/0001 | Rent | 30,000 | | Rent for April |
| | | Rent payable | | 30,000 | |
| | | **Total** | **30,000** | **30,000** | |

### Voucher list by type

| Voucher type | Count | Value (₹) |
|---|---:|---:|
| Sales | 3 | 2,04,600 |
| Purchase | 1 | 2,36,000 |
| Receipt | 3 | 2,68,000 |
| Payment | 3 | 1,84,090 |
| Contra | 1 | 40,000 |
| Journal | 1 | 30,000 |
| Credit note | 1 | 11,800 |
| Debit note | 1 | 23,600 |
| **Total** | **14** | **9,98,090** |

[review S2-53] Show first and last numbers, issued, cancelled and net per series. Bridge only reportable document classes to the outward return. A receipt, contra or journal in this list need not be an outward document. Show reserved numbers and voids separately. For shift summaries drill to individual bills. Count the journal once in day book totals and the individual documents once in registers. Keep stock-only events separately identifiable.

### Verification

Independent check on 27 December 2026. Claims (`R-BK`): 67 confirmed, 5 corrected, 0 unconfirmed, including claims added by the check. The eight rule ids then cited existed and said what was stated. The rule records were later consolidated; the citations on this page were re-checked against the current records on 27 December 2026.

- Seven tax years retention applies to every person keeping books under rule 46, not only the listed professions.
- The rule 46(2) profession list differs from section 62(4).
- MSMED position updated for the 2026 Act: sections 15, 16, 22 and 23 unchanged, penalty section replaced.
- Added the rule 56 accounts for agents, manufacturers, service suppliers and works contractors.
- Bills receivable specimen put in date order; ledger specimen given the opening balance footer line.
- Tax ledger ranges now include cess (L150, A047).

## Sources, signs and options

| Register | Source | Normal side |
|---|---|---|
| Sales | Sales invoices: revenue (`pl.revenue`) and output tax lines | Credit |
| Credit note | Credit notes to customers: returns and discounts (roles R235, R236) and tax | Debit |
| Purchase | Purchase bills: `pl.purchases`, `pl.materials`, expense or asset lines and input tax (A043 to A047) | Debit |
| Debit note | Debit notes to suppliers: purchase returns (X253) and tax reversal | Credit |
| Journal | Journals not made by another document type | Both |

[review S2-53] Distinguish supplier-issued debit notes increasing purchases, supplier credit notes reducing them and the buyer's internal debit notes. Match DN/0001 to supplier evidence. The specimen assumes the tax reduction is supported. Prevent a second credit reversal on import. Keep commercial-only adjustments out of tax totals. Show original reference, amendment version, document and posting dates, counterparty GSTIN, place of supply, IRN status, tax period, taxable value, tax by component and gross. Count documents distinctly when expanding lines.

Options: month-wise or voucher-wise, columnar, extract, narration, item lines, party GSTIN, ledger or group as a column, include reversed. Drill-down: month to voucher list to voucher.

~~~yaml
report: register
parameters: { register: sales | purchase | credit_note | debit_note | journal | voucher_list }
rows: month | voucher
columns: [date, party, gstin, number, reference, taxable, tax_by_component, round_off, total]
measures: [line_amount, voucher_total, count]
filters: { entity: param, from: param, to: param, registration: optional, branch: optional }
options: [columnar_by_ledger, narration, item_lines, include_reversed]
drill: voucher
~~~

## Ledger account

**Purpose.** Every entry in one account with its running balance. **Who.** Every business. Income-tax rule 46 names the ledger for specified professions (`R-BK-012`). **Lines.** One account: any role in [the chart](/core/chart-of-accounts/), or one party across its control accounts. **Periods.** Any range; comparative through the monthly summary. **Rounding.** Paise. **Drill-down.** Row to voucher.

~~~text
SAMPLE TRADERS                          Ledger: Asha Stores (Sundry Debtors)
                                        1-Apr-2026 to 30-Apr-2026
Date    Particulars                 Vch Type     Vch No.       Debit      Credit      Balance
01-Apr  To Opening Balance                                  1,18,000                1,18,000 Dr
02-Apr  To Sales (as per details)   Sales        ST/0001    1,18,000                2,36,000 Dr
03-Apr  By Bank current a/c         Receipt      RC/0001                1,18,000    1,18,000 Dr
15-Apr  By Sales returns (as per details) Credit Note CN/0001             11,800    1,06,200 Dr
25-Apr  By Bank current a/c         Receipt      RC/0003                  50,000      56,200 Dr
        Opening Balance                                     1,18,000
        Current Total                                       1,18,000    1,79,800
        Closing Balance                                                               56,200 Dr
~~~

| Item | Rule |
|---|---|
| Opening balance | Net before the range, counting the opening exactly once [review S2-51] (E-ACC-RPT-CORE-2-135) |
| Running balance | Previous balance plus debit less credit; positive is shown as Dr (E-ACC-RPT-CORE-2-139). The running balance is shown on request in TallyPrime (`R-BK-054`); we default it on |
| To and By | Optional prefixes: To for a debit line, By for a credit line. Design decision: familiar book-keeping usage |
| Foreign currency | A party or account in another currency shows that currency and its own running balance beside the rupee columns. Both are summed separately and never converted afresh |
| Bill-wise view | The same ledger can show pending bills (see outstanding) |
| Options | Narration, bill references, debit or credit entries only, running balance, consolidated by voucher, reversed entries, dimensions, cheque or UTR number, bank date |

With debit-only or credit-only filters the report hides the running and closing balances.

~~~yaml
report: ledger_account
rows: journal_lines
columns: [date, particulars, voucher_type, number, debit, credit, running_balance]
measures: [opening, debit_sum, credit_sum, closing]
filters: { entity: param, account_or_party: param, from: param, to: param, branch: optional, dimensions: optional }
options: [narration, bill_refs, to_by_prefix, account_currency, consolidate_by_voucher]
drill: voucher
~~~

### Monthly summary

~~~text
Ledger Monthly Summary: Bank current a/c            1-Apr-2026 to 31-May-2026
Particulars            Debit          Credit       Closing Balance
Opening Balance                                        6,20,000 Dr
April               3,08,000        1,77,590           7,50,410 Dr
May                 1,00,000          80,000           7,70,410 Dr
Grand Total         4,08,000        2,57,590           7,70,410 Dr
~~~

May is illustrative only. A month opens the ledger account for that month. A quarter view is an option.

### Group summary

~~~text
Group Summary: Sundry Debtors                       1-Apr-2026 to 30-Apr-2026
Particulars        Opening        Debit         Credit        Closing
Asha Stores        1,18,000 Dr    1,18,000      1,79,800        56,200 Dr
Bharat Retail      2,36,000 Dr      63,000      1,00,000      1,99,000 Dr
Grand Total        3,54,000 Dr    1,81,000      2,79,800      2,55,200 Dr
~~~

A group shows its sub-groups and ledgers. A customer with a credit balance stays in this book with Cr; the balance sheet moves it to advances from customers, as [Financial statements](/reports/financial-statements/) says. TallyPrime reaches the ledger from here through the monthly summary (`R-BK-053`, `R-BK-073`).

~~~yaml
report: account_summary
parameters: { view: monthly | group }
rows: month | account_tree(root: param)
columns: [opening, debit, credit, closing]
measures: [opening, debit_sum, credit_sum, closing]
filters: { entity: param, from: param, to: param, branch: optional }
drill: ledger_account
~~~

## Cash book and bank book

**Purpose.** All receipts and payments in cash and through each bank. **Who.** Every business; for the rule 46 list a cash book must give the balance day by day or at intervals of not more than a month (`R-BK-011`). **Lines.** Cash roles A001 to A003; bank roles A004 and A005, overdraft and cash credit L166 and L167. These map to `bs.cash` or `bs.st_borrowings`. **Sign.** Receipts on the debit side, payments on the credit side (`R-BK-055`). **Periods.** Any range; daily totals. **Rounding.** Paise. **Drill-down.** Line to voucher.

### Cash book with bank column

~~~text
SAMPLE TRADERS                        Cash Book (with bank column)   April 2026
Receipts (Dr)
Date    Particulars            Vch No.      Cash (₹)     Bank (₹)
01-Apr  To Opening Balance                    45,000      6,20,000
03-Apr  To Asha Stores         RC/0001                    1,18,000
07-Apr  To Sales               ST/0002        23,600
10-Apr  To Cash (C)            CT/0001                      40,000
20-Apr  To Bharat Retail       RC/0002                    1,00,000
25-Apr  To Asha Stores         RC/0003                      50,000
        Total                                 68,600      9,28,000

Payments (Cr)
Date    Particulars            Vch No.      Cash (₹)     Bank (₹)
08-Apr  By Vimal Supplies      PY/0001                    1,77,000
10-Apr  By Bank current a/c (C) CT/0001       40,000
22-Apr  By Electricity         PY/0002         6,500
30-Apr  By Bank charges        PY/0003                         590
30-Apr  By Closing Balance                    22,100      7,50,410
        Total                                 68,600      9,28,000
~~~

"(C)" marks a contra: money moving between the entity's own cash and bank. A single-column cash book or bank book drops the other column and lays out like the ledger account. Several banks give one column each. BUSY asks the user to choose the single-column form, among others (`R-BK-074`). A discount column is an option for users who keep it; it is memorandum only unless a discount line was posted.

### Cash and bank summary

| Account | Opening | Receipts | Payments | Closing |
|---|---:|---:|---:|---:|
| Cash | 45,000 | 23,600 | 46,500 | 22,100 |
| Bank current account | 6,20,000 | 3,08,000 | 1,77,590 | 7,50,410 |
| **Total** | **6,65,000** | **3,31,600** | **2,24,090** | **7,72,510** |

| Check or option | Detail |
|---|---|
| Negative cash | Show in red and list the days (`R-BK-056`); offer the daily breakup (`R-BK-057`) |
| Overdraft | A credit bank balance prints as Cr, not as a minus figure |
| Bank date | [core] Expand each bank leg into dated matches with statement ID, amount, value date, reversal link and balance at the report cut. Show multiple dates for partial clearance. Of 100 booked with 60 cleared, 40 stays outstanding. See [bank reconciliation](/workflows/banking-and-cash/) |
| Post-dated vouchers | Excluded until their date; an option lists them below the closing balance (`04-354`) |

~~~yaml
report: cash_bank_book
rows: journal_lines(account_role: cash | bank)
columns: [date, particulars, number, amount_per_account, side]
measures: [opening, receipts, payments, closing, daily_balance]
filters: { entity: param, accounts: param, from: param, to: param, branch: optional }
options: [single_or_columnar, contra_marker, daily_totals, bank_date, narration]
drill: voucher
~~~

## Party statement and balance confirmation

**Purpose.** A statement tells a customer or supplier what is outstanding. A confirmation asks them to agree the balance. **Who.** Usual practice; auditors send or control their own confirmation requests. **Lines.** All control-account lines of the party: receivable or payable and advances. **Periods.** A range, or open items as on a date. **Currency.** The party's currency, with a separate statement per currency. **Drill-down.** Line to document.

### Statement of account

~~~text
SAMPLE TRADERS                                   STATEMENT OF ACCOUNT
[Address]   GSTIN 29XXXXX0000X1Z0
To: Asha Stores   GSTIN 29XXXXX1111X1Z1          Period: 1-Apr-2026 to 30-Apr-2026

Opening balance        1,18,000 Dr
Billed                 1,18,000
Received               1,68,000
Credit notes             11,800
Balance due              56,200 Dr

Date    Particulars                         Debit      Credit      Balance
01-Apr  Opening balance                                            1,18,000 Dr
02-Apr  Invoice ST/0001 (due 02-May)     1,18,000                  2,36,000 Dr
03-Apr  Receipt RC/0001, against 0912                 1,18,000     1,18,000 Dr
15-Apr  Credit note CN/0001, on ST/0001                 11,800     1,06,200 Dr
25-Apr  Receipt RC/0003, on account                     50,000       56,200 Dr

Pending bills as on 30-Apr-2026
Bill       Bill date   Due date    Amount      Pending    Overdue days
ST/0001    02-Apr      02-May     1,18,000    1,06,200             -
On account 25-Apr                              50,000 Cr
Net balance                                     56,200 Dr
~~~

The statement shows, for each credit note, whether it reduced a bill or stands as its own item, as [open items](/core/open-items/) requires. It adds bank and UPI details for payment, and an optional ageing strip. A period summary with dated lines and a running balance is also the Zoho form (`R-BK-075`).

### Confirmation of balance

~~~text
SAMPLE TRADERS                                        Date: 1-May-2026
To: Asha Stores
Subject: Confirmation of Accounts

Our books show a balance of ₹56,200 (Dr, receivable from you) as on 30-Apr-2026.
The statement of account and pending bills are attached.
Please tick one, sign and return by 15-May-2026:
  [ ] We agree with the balance.
  [ ] We do not agree. Our balance is ₹________. Details of differences attached.

For Sample Traders                              Confirmed by: ______________
Authorised signatory                            Name, seal and date
~~~

| Option | Detail |
|---|---|
| Positive request | Asks for a reply either way (`R-BK-038`). Default |
| Negative request | Reply only if in disagreement (`R-BK-039`) |
| Bulk | By group of parties, with per-party status: sent, agreed, disputed, no reply |
| Auditor request | The auditor's name and return address replace ours, and the auditor controls sending and replies |
| Familiar form | Tally prints a ledger as Confirmation of Accounts (`R-BK-069`) |

~~~yaml
report: party_statement
rows: journal_lines(party: param) + open_items(as_on: to)
columns: [date, document, debit, credit, balance, due_date, pending, overdue_days]
measures: [opening, debit_sum, credit_sum, closing, unallocated]
filters: { entity: param, party: param, from: param, to: param, currency: param }
options: [open_items_only, ageing_strip, payment_details, confirmation_letter]
drill: source_document
~~~

## Outstanding, bill-wise

**Purpose.** Which bills are unpaid, since when, and what is unallocated. **Who.** Every business on credit. **Lines.** Open items and settlements on trade receivables (`bs.trade_receivables`), trade payables (`bs.tp_msme`, `bs.tp_other`) and party advances. **Sign.** Receivable bills are Dr and payable bills Cr (`R-BK-064`); advances, on-account money and unadjusted notes show on the opposite side. **Periods.** As on a date. **Rounding.** Paise. **Drill-down.** Bill to its settlements to vouchers.

Bill references follow the familiar four: new reference, against reference, advance and on account (`R-BK-077`), which map to [the matching methods](/core/open-items/#ways-of-matching).

### Receivables, by due date

~~~text
SAMPLE TRADERS                              Bills Receivable as on 30-Apr-2026
Date    Ref. No.      Party's Name    Opening Amt   Pending Amt      Due On    Overdue days
05-Feb  ST/25-26/0874 Bharat Retail      2,36,000   1,36,000 Dr      07-Mar              54
02-Apr  ST/0001       Asha Stores        1,18,000   1,06,200 Dr      02-May               -
12-Apr  ST/0003       Bharat Retail        63,000     63,000 Dr      12-May               -
25-Apr  On Account    Asha Stores          50,000     50,000 Cr           -               -
        Total                                       2,55,200 Dr
~~~

The columns are those of Tally's bills receivable and ledger outstandings (`R-BK-061`, `R-BK-062`).

### By party

| Party | Pending bills (Dr) | Unallocated (Cr) | Net | Of which overdue |
|---|---:|---:|---:|---:|
| Asha Stores | 1,06,200 | 50,000 | 56,200 | - |
| Bharat Retail | 1,99,000 | - | 1,99,000 | 1,36,000 |
| **Total** | **3,05,200** | **50,000** | **2,55,200** | **1,36,000** |

The view by bill groups the settlements of one bill under it. Payables use the same layouts:

| Date | Ref. No. | Party | Pending (Cr) | Due on | Overdue days |
|---|---|---|---:|---|---:|
| 10-Feb | KP/88 | Kiran Packaging | 59,000 | 12-Mar | 49 |
| 05-Apr | VS/512 | Vimal Supplies | 2,12,400 | 05-May | - |
| | **Total** | | **2,71,400** | | |

| Rule | Detail |
|---|---|
| Overdue | Due date before the as-on date and balance above zero; a bill due today is not overdue ([open items](/core/open-items/#instalments-and-overdue)) |
| Instalments | One row per instalment when the option is on; earliest first |
| Past date | Built from settlements effective on or before the date, not from today's paid amounts (E-ACC-RPT-CORE-1-087, E-ACC-RPT-CORE-1-075) |
| Credit note | Reduces its bill up to the open balance; the excess stays as its own item. The source ERP folds a linked return, and payments booked against it, into the original invoice unless the return keeps its own outstanding (E-ACC-RPT-CORE-1-058, E-ACC-RPT-CORE-1-083); ours follows open items |
| Foreign currency | Show bill currency pending and rupee carrying value; revaluation differences appear as their own column |
| Unbalanced books | The report total must equal the control account balances; show any difference. Sharing a report that shows one is a check at level ask for a reason (E-ACC-RPT-CORE-1-114 computes such a difference) [decision SWEEP-WF-20] |
| Options | By party, bill or due date; only overdue (`R-BK-065`); post-dated receipts as a separate column; disputed and on-hold flags; salesperson and branch grouping |

### Daily collections and settlement workbench

[core] The four views belong to the core, not to a module or a pack; a pack only sets labels and groupings. Collections is RPT-R-276, field cash RPT-R-277, settlement RPT-R-278 and funding RPT-R-279. [decision OPUS-9]

[review S2-54] Offer the following as saved report definitions and scoped MCP and API queries. Drill right from a phone to the outstanding bill and next action.

| View | Rows and actions |
|---|---|
| Collections | Group instalments by collector, beat, broker, town, site, flat, student, season, traveller or cost centre. Show promise date, last contact, proof of delivery, dispute, retention, withholding and genuine collectible remainder. A promise or post-dated cheque does not settle a bill. Propose a reminder with a preview of recipient and amount |
| Field cash | Roll custody forward by collector from issued receipts through cancellations, hand-ins, counted differences and bank deposits. Show late hand-ins and unbanked bags with signed acknowledgements. Ask for a reason on third-party money discrepancies |
| Settlement | Import payer advice, bank certificates and remittances. Allocate by source line to one or many bills, trips, stays, orders, claims, shipping bills or bills of entry. Keep unmatched bank cash and unexplained deductions separate. Show fees, GST, withholding, commission and reserves, original currency and exchange difference. Match both statement and bank evidence to a single settlement |
| Funding | Compare opening available cash and expected collections with dated payroll, GST, loan, supplier and platform payments. Project daily close and earliest deficit, with scenarios for late collection. Show customer financing cost by outstanding days and rate. Offer an evidence pack for eligible invoice discounting with buyer acceptance and already-financed status. Financing is separate from collection |

[review S2-54] Test a settlement of 1,000 with cash 850, evidenced tax 100 and fee 30. Apply 980 and leave 20 disputed. Reimport must change nothing. Reconcile withholding credits to certificates and statements separately. Rank exceptions by age, value and owner across missing foreign-card reverse charge, export mismatches, unreleased retention, uncredited deductions and missing site evidence.

## Ageing

**Purpose.** Outstanding split by how old it is. **Who.** Management; Schedule III for companies. **Basis.** Bill date or due date, chosen by the user (`R-BK-063`). **Buckets.** Configurable upper limits; the default is 30, 60, 90, 180. An amount falls in the first bucket whose upper limit is not below its age in days (E-ACC-RPT-CORE-1-085). By due date, anything not yet past due is in "Not due". The source ERP differs on the boundary: an amount due on the as-on date is aged at 0 days into the first bucket, and only a later basis date counts as not yet aged (E-ACC-RPT-CORE-1-085, E-ACC-RPT-CORE-1-086). Advances and on-account amounts are not aged; they have their own column.

### By due date

| Party | Not due | 1 to 30 | 31 to 60 | 61 to 90 | Over 90 | On account | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| Asha Stores | 1,06,200 | - | - | - | - | (50,000) | 56,200 |
| Bharat Retail | 63,000 | - | 1,36,000 | - | - | - | 1,99,000 |
| **Total** | **1,69,200** | **-** | **1,36,000** | **-** | **-** | **(50,000)** | **2,55,200** |

### By bill date

| Party | 0 to 30 | 31 to 60 | 61 to 90 | Over 90 | On account | Net |
|---|---:|---:|---:|---:|---:|---:|
| Asha Stores | 1,06,200 | - | - | - | (50,000) | 56,200 |
| Bharat Retail | 63,000 | - | 1,36,000 | - | - | 1,99,000 |
| **Total** | **1,69,200** | **-** | **1,36,000** | **-** | **(50,000)** | **2,55,200** |

Both tables merge the empty 91 to 180 and over 180 columns into "Over 90". The default limits are a design decision; the source ERP defaults to 30, 60, 90 and 120 (E-ACC-RPT-CORE-1-047). Comparative: the same buckets as on an earlier date, side by side.

~~~yaml
report: outstanding
parameters: { side: receivable | payable, view: bill | party | due_date | ageing }
rows: open_item_instalments(as_on: param)
columns: [bill_date, reference, party, original, pending, due_date, overdue_days, buckets]
measures: [pending, unallocated, overdue]
filters: { entity: param, as_on: param, party: optional, group: optional, branch: optional, currency: optional }
options: { age_by: due_date | bill_date, buckets: [30, 60, 90, 180], overdue_only: false, post_dated: false }
drill: settlements
~~~

## Overdue interest

**Purpose.** Simple interest on amounts paid late, to claim or to negotiate. **Who.** Optional commercial practice; the statutory MSME interest is different and is below. **Source.** Overdue instalments and their settlements.

| Parameter | Choices |
|---|---|
| Rate | Per annum, at bill, party or group level; the most specific wins |
| Applicability | Always from bill date, or past due date with grace days (`R-BK-068`) |
| Day count | 365-day year, calendar year, 30-day month, calendar month (`R-BK-068`) |
| Balances | All, debit only, credit only (`R-BK-066`) |
| Method | Bill by bill (default), or on the running ledger balance |

[review S2-55] For actual/365 use principal × annual rate as a fraction × days ÷ 365. Split on dated rate changes, settlements and grace expiry. For actual/actual split calendar years and use 365 or 366. For monthly calculation use the annual fraction divided by 12 and prorate partial months by the selected actual or 30-day convention. Record basis and rounding. The example totals rounded slices. Count the days after the due date. A receipt date counts on the old principal; the reduced principal starts the next day. Design decision: actual/365 is the default, and the convention used is recorded on each run so that results repeat.

~~~text
Interest on Bharat Retail, ST/25-26/0874, 18% p.a., 365-day year, up to 30-Apr-2026
From       To          Principal     Days     Interest (₹)
08-Mar     20-Apr       2,36,000       44         5,120.88
21-Apr     30-Apr       1,36,000       10           670.68
                                       54         5,791.56
~~~

The report reads like the bill-wise statement with interest as the last column (`R-BK-067`). It is a statement until someone raises a debit note. The books then record the interest, as [Sales and receivables](/workflows/sales-and-receivables/) requires. For GST, interest for delayed payment is part of the value of supply (`R-BK-027`) and its time of supply is when the supplier receives it (`R-BK-028`). The debit-note treatment must therefore be checked with the tax rules in [GST](/compliance/gst/) before tax is charged on unreceived interest.

~~~yaml
report: overdue_interest
rows: open_item_slices(overdue)
columns: [reference, from, to, principal, days, rate, interest]
measures: [interest_sum]
filters: { entity: param, party: optional, up_to: param }
options: { day_count: actual_365, grace_days: 0, basis: bill_wise }
drill: settlements
~~~

## Payables to micro and small enterprises

**Purpose.** Watch the 45-day limit, prepare disclosures and find the tax effect. **Who.** Every buyer must pay in time; audited buyers disclose; specified companies file Form MSME I (`02-221`). **Source.** All eligible supplier bills and settlements, including paid items and balances outside L122 and L123, by evidenced status at supply. [review S2-56]

The appointed day follows 15 days from acceptance (`R-BK-029`). A written agreed date cannot exceed 45 days from acceptance or deemed acceptance (`R-BK-030`). The Micro, Small and Medium Enterprises Development (Amendment) Act, 2026, partly in force from 15 October 2026, did not amend sections 15, 16, 22 or 23 (`R-BK-034`). [review S2-66] The pack records the commencement date of each provision and warns where that record is missing. It replaced the penalty section: a buyer who does not make the section 22 disclosure is warned the first time, then pays a penalty of ₹10,000 to ₹50,000, and from the third time a fine of ₹50,000 to ₹1,00,000 (`R-BK-079`).

[review S2-56] Start with delivery or service evidence. A written objection within fifteen days moves acceptance to its removal by the supplier. Record both dates and age unresolved objections separately. Without such objection use deemed acceptance. Without written terms show the last day before the appointed day. With written terms take the earlier of the agreed date and day 45. Separate principal by part-payment, dated bank rate and monthly rest. Warn on missing evidence. `R-SW-031`

### 45-day watch list, as on 30 April 2026

| Supplier | Status | Bill | Accepted | Agreed date | 45th day | Last lawful date | Pending | Days late |
|---|---|---|---|---|---|---|---:|---:|
| Kiran Packaging | Micro | KP/88 | 10-Feb | 12-Mar | 27-Mar | 12-Mar | 59,000 | 49 |

The list also shows paid bills, split into paid within and paid after the limit, as TallyPrime's annexure does for bills within or after 45 days (`06-320`). Interest under the Act is compound, with monthly rests, at three times the bank rate (`R-BK-031`). The rate table is dated data. Interest is shown apart from commercial overdue interest and is not deductible (`R-BK-033`).

**Tax effect.** An amount owed to a micro or small enterprise beyond the section 15 limit is deductible only when paid (`02-219`); for earlier years the corresponding rule is section 43B(h) (`02-218`). For section 37(2)(g) the filing due date concession does not apply. Reconcile disallowed principal, later actual payment and release once. Review bills still within time at year end against subsequent payments. Keep non-deductible interest separate. `R-SW-007` [review S2-56]

### Schedule III payables ageing

The statute ages from the due date, or from the transaction date where there is none, and shows unbilled dues apart (`R-BK-035`). ICAI guidance adds Unbilled and Not due columns, and does not age amounts not due (`R-BK-037`).

| Particulars | Unbilled | Not due | Less than 1 year | 1-2 years | 2-3 years | More than 3 years | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| (i) MSME | - | - | 59,000 | - | - | - | 59,000 |
| (ii) Others | - | 2,12,400 | - | - | - | - | 2,12,400 |
| (iii) Disputed dues, MSME | - | - | - | - | - | - | - |
| (iv) Disputed dues, others | - | - | - | - | - | - | - |
| **Total** | **-** | **2,12,400** | **59,000** | **-** | **-** | **-** | **2,71,400** |

[review S2-55] Management buckets are independent of statutory ageing. Use calendar anniversaries from the applicable base, clamping to month end. Put exactly six months for receivables, one year and two years at the start of their respective bands. Exactly three years stays in 2 to 3. Test a leap day and split instalments. Assign unbilled first, then not due, then overdue. Rebuild disputes, allowances and settlements using effective and recorded dates. Show gross, allowance, advances, foreign exchange and other reconciling items through to face and ledger.

The illustration is as on 30 April; the statutory schedule is as at the balance sheet date, with the previous year.

### Schedule III receivables ageing

| Particulars | Unbilled | Not due | Less than 6 months | 6 months-1 year | 1-2 years | 2-3 years | More than 3 years | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| (i) Undisputed, considered good | - | 1,69,200 | 1,36,000 | - | - | - | - | 3,05,200 |
| (ii) Undisputed, considered doubtful | - | - | - | - | - | - | - | - |
| (iii) Disputed, considered good | - | - | - | - | - | - | - | - |
| (iv) Disputed, considered doubtful | - | - | - | - | - | - | - | - |
| **Total** | **-** | **1,69,200** | **1,36,000** | **-** | **-** | **-** | **-** | **3,05,200** |

These are the Division I rows (`R-BK-036`). For Division II expand the credit risk categories in [financial statements](/reports/financial-statements/#division-ii-rows). [review S2-55] The gross 3,05,200 is not reduced by the 50,000 on account, which is shown as an advance from a customer. Design decision, open below. Net 2,55,200 is the ledger balance.

The five MSMED disclosures (`R-BK-032`) print as a note under the statements:

| Disclosure | Amount (₹) |
|---|---:|
| Principal unpaid to suppliers at year end; interest on it (shown separately) | Computed |
| Interest paid under section 16, with payments made beyond the appointed day | Computed |
| Delay interest due on payments already made late, excluding Act interest | Computed |
| Interest accrued and unpaid at year end | Computed |
| Further interest still due in later years until paid | Computed |

~~~yaml
report: msme_payables
parameters: { view: watch_list | schedule_iii | disclosures }
rows: supplier_transactions_by_view  # [review S2-56] [decision OPUS-8]
scope: { watch_list: eligible_paid_and_open, disclosures: eligible_paid_and_open, schedule_iii: all_trade_balances }
columns: [supplier, registration, bill, accepted_on, agreed_date, lawful_date, pending, days_late, act_interest]
measures: [pending, act_interest]
filters: { entity: param, as_on: param }
drill: settlements
~~~

The row source and the scope values are defined in the [definition grammar](/workflows/reporting/#definition-grammar). The watch list and the disclosures keep paid bills in scope, because interest on a late payment stays reportable. The Schedule III view takes every open trade payable. [decision OPUS-8]

## Sales and purchase summaries for GST

**Purpose.** Show that books and returns agree before filing and at year end. **Who.** Registered persons; the return layouts and rules are in [GST returns](/domain-specs/gst-returns/) and are not repeated here. **Source.** Stored tax lines, never recomputed. **Periods.** Return period, per registration. **Rounding.** Paise; return rounding follows the return page.

### From book lines to filing tables

[review S2-57] Keep one taxable base per document line and tax treatment, with separate IGST, central, State or UT and cess amounts. Two tax components on 1,000 still give taxable value 1,000. Sum quantities only within compatible units. Preserve original, amendment, cancellation and credit-note links. Keep supply, invoice, payment, book and return dates separate. Report the change from the last accepted version once, with original and amended figures where the filing layout needs both.

[review S2-57] Test the general 22 September 2025 change separately from deferred categories. Include a dated heading 2202 case under notification 01/2026 Central Tax (Rate), amending 09/2025. Pass dates, classification, conditions and evidence to the engine. Neither reprice history nor infer the applicable rate from a broad sample HSN. `R-SW-032` `R-SW-033`

| Working | Required breakdown by GSTIN and return period |
|---|---|
| GSTR-1 and amendment comparison `R-SW-034` | 4 and 6B/6C registered supplies including SEZ and deemed export distinctions, 5 interstate large consumer invoices, 6A exports, 7 other consumer totals by place and rate, 8 nil/exempt/non-GST, 9A corrected invoices, 9B notes, 9C corrected notes, 10 corrected consumer aggregates, 11 advances and adjustments with amendments, 12 HSN by buyer class, 13 issued documents, 14 and 15 supplier and operator details with amendments. Keep e-commerce cross-references out of additive turnover |
| GSTR-3B liability `R-SW-035` | 3.1(a) ordinary taxable outward, (b) zero-rated, (c) nil and exempt, (d) inward reverse charge, (e) non-GST outward. Separate 3.1.1 operator and supplier rows for section 9(5). Reconcile 3.2 interstate place-of-supply subsets for unregistered, composition and UIN recipients without adding liability again |
| GSTR-3B credit `R-SW-036` | 4A imports of goods, imported services, other reverse charge, ISD and other credit. Split 4B permanent and reclaimable reversals. 4C equals A less B. Link reclaims to prior reversals, claim once in 4A(5) and disclose in 4D(1). Show unavailable credit in 4D(2) separately |
| Inward and payment `R-SW-035` `R-SW-037` | 5 exempt, nil and non-GST inward split by interstate and intrastate, 5.1 interest and late fee, 6.1 payment by head, credit and cash. For delayed returns from January 2026 compare interest with the portal working including minimum electronic cash balance from due date to debit |
| GSTR-9 working `R-SW-043` | 4 taxable and 5 non-taxable supplies, 6 credit taken, 7 reversed and ineligible, 8 credit reconciliation including document-level 8A, 9 tax paid, 10 to 13 subsequent-year declarations, 14 differential payment, 15 demands and refunds, 16 composition purchases, job work and approval items, 17 and 18 outward and inward HSN. Use the selected year's applicable fields |

[review S2-57] Show booked, portal draft, proposed adjustment, filed, difference, reason and owner by field. Reconcile GSTR-1, IFF and 1A versions to 3B. Compare inward books to 2B, IMS actions and import records by supplier, document, amendment and tax head. Distinguish timing, blocked credit, missing documents, reverse charge, reversals and later reclaims. Show payment evidence and the closing credit roll-forward. For 9C bridge audited turnover and tax to each registration, annual return and credit by expense head. Keep unallocated amounts explicit. Warn before sending and display only observed acknowledgements.

### Tax-rate-wise, outward, April 2026

| Rate | Taxable value | IGST | CGST | SGST | Cess | Invoice value |
|---|---:|---:|---:|---:|---:|---:|
| 5% | 60,000 | - | 1,500 | 1,500 | - | 63,000 |
| 18% | 1,10,000 | - | 9,900 | 9,900 | - | 1,29,800 |
| **Total (net of credit notes)** | **1,70,000** | **-** | **11,400** | **11,400** | **-** | **1,92,800** |

### B2B and B2C

| Kind | Invoices | Credit notes | Taxable value | CGST | SGST | Value |
|---|---:|---:|---:|---:|---:|---:|
| B2B (registered buyers) | 2 | 1 | 1,50,000 | 9,600 | 9,600 | 1,69,200 |
| B2C (unregistered) | 1 | 0 | 20,000 | 1,800 | 1,800 | 23,600 |
| **Total** | **3** | **1** | **1,70,000** | **11,400** | **11,400** | **1,92,800** |

Unregistered inter-state invoices above ₹1 lakh are listed one by one in the return (`01-151`).

### HSN-wise

| Kind | HSN | Description | UQC | Quantity | Rate | Taxable value | CGST | SGST | Total |
|---|---|---|---|---:|---|---:|---:|---:|---:|
| B2B | 8414 | Fans | NOS | 45 | 18% | 90,000 | 8,100 | 8,100 | 1,06,200 |
| B2B | 6302 | Bed linen | NOS | 120 | 5% | 60,000 | 1,500 | 1,500 | 63,000 |
| B2C | 8414 | Fans | NOS | 10 | 18% | 20,000 | 1,800 | 1,800 | 23,600 |
| **Total** | | | | **175** | | **1,70,000** | **11,400** | **11,400** | **1,92,800** |

The B2B and B2C tabs are separate in the return (`13-292`). The number of HSN digits depends on the preceding year's turnover: four up to ₹5 crore, six above (`01-029`, `13-408`). TallyPrime shows taxable value and each tax in its HSN summary (`R-BK-070`).

### Input side and what must agree

| Kind | Taxable value | CGST | SGST | Total |
|---|---:|---:|---:|---:|
| Purchases (VS/512) | 2,00,000 | 18,000 | 18,000 | 2,36,000 |
| Less debit note DN/0001 | 20,000 | 1,800 | 1,800 | 23,600 |
| Expense with input tax (bank charges) | 500 | 45 | 45 | 590 |
| **Net inward** | **1,80,500** | **16,245** | **16,245** | **2,12,990** |

| Must agree | With | On difference |
|---|---|---|
| Net taxable and tax in the rate-wise summary | Output tax ledgers (L146 to L150) and sales ledgers | Ask for a reason before filing; list the journals without tax lines and manual entries [decision SWEEP-WF-11] |
| Rate-wise summary | Sum of HSN-wise summary | Ask for a reason before filing [decision SWEEP-WF-11] |
| B2B HSN values | B2B outward tables; B2C likewise. GSTN warned on mismatch when introduced (`R-BK-040`) | Warn and list |
| Voucher series counts | Documents-issued table (`13-248`) | Warn |
| Inward net tax | Input tax ledgers (A043 to A047) | Ask for a reason before filing [decision SWEEP-WF-11] |
| Inward register | Supplier statements | Handled by [GST returns](/domain-specs/gst-returns/), not here |

The levels in this table are the defaults; the entity may raise them. An override is recorded (who, when, what the check said, the reason) and shown on the exception list.

The books also keep the advance register that rule 56 asks for (`R-BK-020`): date, party, voucher, amount received or paid, tax on advance, amount adjusted, against which bill, balance.

~~~yaml
report: tax_summary
parameters: { side: outward | inward, view: rate | b2b_b2c | hsn | advances | documents }
rows: document_tax_bases_with_component_totals  # [review S2-57] [decision OPUS-8]
columns: [rate, kind, hsn, uqc, quantity, taxable, igst, cgst, sgst, utgst, cess, total]
measures: [taxable_sum, tax_sum, count]
filters: { entity: param, registration: param, period: param }
checks: [agrees_with_tax_ledgers, hsn_equals_rate_total]
drill: voucher
~~~

The row source is defined in the [definition grammar](/workflows/reporting/#definition-grammar): one row per document line and tax treatment, so the taxable base is counted once. No `scope` is stated, because the registration, period and side already fix the population. [decision OPUS-8]

## Tax deduction and collection register

**Purpose.** Every deduction or collection, its deposit and its statement. **Who.** Deductors and collectors. Sections, rates, forms and due dates are in [Withholding tax](/compliance/withholding-tax/). **Source.** Withholding ledgers (L155 to L158), challan allocations and stored tax lines. **Sign.** Deducted is a credit to the liability; deposit is a debit. **Periods.** Month, quarter, tax year. **Rounding.** As the withholding rules say. **Drill-down.** Row to voucher and challan.

| Date | Party | PAN | Category | Paid or credited | Rate | Tax | Challan | Statement |
|---|---|---|---|---:|---:|---:|---|---|
| 28-Apr | Consultant A | XXXXX1234X | Professional fees | 1,00,000 | 10% | 10,000 | Pending | Q1, not filed |
| 28-Apr | Contractor B | XXXXX5678X | Contract work | 2,00,000 | 2% | 4,000 | Pending | Q1, not filed |
| | **Total** | | | **3,00,000** | | **14,000** | | |

This table is a separate illustration, not part of the specimen books, and its rates are illustrative. An outstanding view shows total pending, due date and overdue days, by category or party, as TallyPrime does (`R-BK-071`).

[review S2-58] Route by the liability's tax event and applicable law. Keep legacy statements and their corrections under the original version. For the 2026 framework use salary 138 (formerly 24Q), resident non-salary 140 (26Q), non-resident non-salary 144 (27Q) and collections 143 (27EQ). Reconcile salary certificate 130 with the deduction detail. Keep special categories in their own dated templates. `R-SW-008` `R-SW-009` `R-SW-038` `R-SW-039`

[review S2-58] Show deductor registration, recipient and masked identifier, residency, statutory reference and table row, credit and payment dates, trigger, base, accumulated threshold, certificate relief, expected and actual amount, deposit due and paid, challan id and balance, quarter, original and correction references, acceptance, certificate and shortfall. Lock allocations against remaining challan and liability shares. Reconcile opening plus deductions or collections less payments and adjustments to closing. Show unmatched customer deductions separately as credit claims with statement year, follow-up and ageing.

~~~yaml
report: withholding_register
rows: tax_lines(kind: withholding | collection)
columns: [date, party, pan, category, base, rate, tax, challan, statement, due_date]
measures: [deducted, deposited, pending]
filters: { entity: param, deductor_registration: param, from: param, to: param }
drill: voucher
~~~

## Stock summary, as far as the statements need it

Stock registers, valuation and ageing are in [Inventory](/domain-specs/inventory-core/). The accounts need only the value that becomes closing stock (`bs.inventories`) and the change in inventories (`pl.inventory_change`).

| Stock group | Opening value | Inwards | Outwards at cost | Closing value |
|---|---:|---:|---:|---:|
| Electrical goods | 2,00,000 | 1,80,000 | 96,000 | 2,84,000 |
| Linen | 1,00,000 | - | 44,000 | 56,000 |
| **Total** | **3,00,000** | **1,80,000** | **1,40,000** | **3,40,000** |

This table is illustrative. [review S2-59] Add a separate signed value-only movement column for revaluation and late costs. Exclude custody-only goods and internal transfers from entity turnover. Bridge gross stock to net allowance and show pending replay. In perpetual mode reconcile daily against controls with manual entries shown separately. In periodic mode show the expected J227 delta until posted. Ask for a reason on unexplained differences. The user can drill from group to item to monthly summary to stock vouchers; TallyPrime shows quantity, rate and value (`R-BK-072`).

~~~yaml
report: stock_value_summary
rows: stock_group
columns: [opening_value, inward_value, outward_value, value_adjustments, closing_value]  # [review S2-59]
measures: [opening, movement, closing]
checks: [equals_inventory_accounts]
filters: { entity: param, from: param, to: param, warehouse: optional }
drill: stock_ledger
~~~

## Requirements

### Common

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-200 | Every report must be a report definition run by the one engine, never separate code per report | Design decision: same question, same number ([Reporting](/workflows/reporting/)) |
| RPT-R-201 | Every figure must drill to the ledger lines, the voucher and the source document | Design decision: accountants verify figures at source |
| RPT-R-202 | Books must use posted journals of the statutory layer; posted provisional values included and labelled, unposted simulations separate [review S2-51] | Design decision: [ledger kernel](/core/ledger-kernel/) |
| RPT-R-203 | Compute opening once under the common convention [review S2-51], with income and expense restarting each financial year | (E-ACC-RPT-CORE-2-135); Design decision for the yearly restart |
| RPT-R-204 | Balances must show Dr or Cr; debit and credit columns must hold no negative figures | Design decision: [ledger kernel](/core/ledger-kernel/) records sides, not signs |
| RPT-R-205 | Amounts must use Indian digit grouping and keep paise | Design decision: familiar books; rounding is for statements only |
| RPT-R-206 | Print and export must carry entity name, address, GSTIN, report name, period, basis, print time and page numbers, with carried-forward totals | Design decision: a loose page must identify itself |
| RPT-R-207 | Reversed vouchers must stay visible, marked and linked; hiding a pair must be an option only when both fall in the period, and the print must say so | `R-BK-023`, `02-156` |
| RPT-R-208 | Reports must apply the reader's entity and branch access to every row and total | Design decision: [Reporting](/workflows/reporting/) guardrails |
| RPT-R-209 | Any report must run "as known on" a past recorded time | Design decision: [two clocks](/core/ledger-kernel/#two-clocks) |

### Retention and legal form

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-220 | The platform must keep books, vouchers and registers for the longest period that applies to the entity, and hold them longer under a dispute or investigation hold | `R-BK-003`, `R-BK-007`, `R-BK-014`, `R-BK-017` |
| RPT-R-221 | Books must be readable and printable for any retained year, from India, with daily back-up in India | `02-153`, `02-154`, `R-BK-013`, `R-BK-026` |
| RPT-R-222 | GST registers must show the edit and deletion log and support signed export | `R-BK-023`, `R-BK-025` |
| RPT-R-223 | The platform must produce each rule 56 record listed on this page from stored data | `R-BK-018` to `R-BK-022` |
| RPT-R-224 | Where the business is an agent, manufacturer, service supplier or works contractor, the platform must hold the extra rule 56 accounts for it | `R-BK-078` |

### Day book, registers, ledger

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-230 | The day book must list one row per voucher with a detailed view of all lines | `R-BK-050`, `R-BK-052` |
| RPT-R-231 | The day book must name the party line with the largest amount, else the largest debit | (E-ACC-RPT-OTHER-082); Design decision: show the voucher total, not the line's amount as the source ERP does (E-ACC-RPT-OTHER-083) |
| RPT-R-232 | Registers must offer month-wise, voucher-wise and columnar views with ledger columns | `R-BK-058`, `R-BK-059`, `R-BK-060` |
| RPT-R-233 | The voucher list must show counts by type and the number range, cancelled and net count per series | `R-BK-021`; Design decision for the series check |
| RPT-R-240 | The ledger account must show opening balance, each line with the opposite account, running balance with Dr or Cr, totals and closing balance | `R-BK-054`, (E-ACC-RPT-CORE-2-139) |
| RPT-R-241 | Monthly and group summaries must reconcile to the ledger and drill down to it | `R-BK-053`, `R-BK-073` |
| RPT-R-242 | A foreign-currency ledger must carry both currencies with separate running balances from stored amounts | Design decision: [ledger kernel](/core/ledger-kernel/) never derives one line's amount from another |
| RPT-R-243 | Filters that drop lines must suppress running and closing balances | Design decision: a partial balance misleads |

### Cash, bank, statements

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-250 | Cash and bank books must show receipts as debit and payments as credit, with contra entries marked | `R-BK-055`; Design decision for the marker |
| RPT-R-251 | Single and columnar forms must both be available | `R-BK-074`; Design decision for the columnar form |
| RPT-R-252 | The cash book must give the closing balance for every day | `R-BK-011`, `R-BK-057` |
| RPT-R-253 | A negative cash balance must be flagged with its dates | `R-BK-056` |
| RPT-R-260 | A party statement must show opening, each transaction, running balance, pending bills and unallocated amounts, one currency per statement | `R-BK-075`; Design decision for currency |
| RPT-R-261 | Balance confirmation must support positive and negative forms, bulk issue and reply tracking | `R-BK-038`, `R-BK-039`, `R-BK-069` |
| RPT-R-262 | Sending a statement or confirmation must need the user's approval or a dated standing rule, and must be logged | Design decision: it leaves the business |

### Outstanding, ageing, interest, small suppliers

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-270 | Outstanding must show bill date, reference, party, original, pending, due date and overdue days, by party, bill and due date | `R-BK-061`, `R-BK-062` |
| RPT-R-271 | Advances, on-account money and unadjusted notes must show separately and never be silently netted or aged | `R-BK-077`; Design decision |
| RPT-R-272 | A past as-on date must be rebuilt from settlements effective by that date | (E-ACC-RPT-CORE-1-087, E-ACC-RPT-CORE-1-075) |
| RPT-R-273 | Ageing must run by bill date or due date with user-set buckets | `R-BK-063` |
| RPT-R-274 | An item must fall in the first bucket whose upper limit is not below its age; by due date, items not past due must show as Not due | (E-ACC-RPT-CORE-1-085, E-ACC-RPT-CORE-1-086); [open items](/core/open-items/#instalments-and-overdue); Design decision: an item due on the as-on date is Not due, where the source ERP ages it in the first bucket |
| RPT-R-275 | The outstanding total must equal the control accounts; a difference must be shown | Design decision: [open items proof](/core/ledger-kernel/#projections-and-integrity-checks) |
| RPT-R-276 | [core] The collections view must group open instalments by collector and by any dimension, with promise, contact, proof, dispute, retention and genuine collectible remainder. A promise settles nothing [decision OPUS-9] | Design decision: one list to collect from |
| RPT-R-277 | [core] The field cash view must roll custody forward by holder, from receipts issued through hand-ins and counted differences to bank deposits, and show late hand-ins and drops not banked [decision OPUS-9] | Design decision: [cash and field custody](/core/open-items/#cash-and-field-custody) |
| RPT-R-278 | [core] The settlement view must allocate each payer's advice by source line, show deductions by kind and link the statement and the bank line to one settlement, so a re-import changes nothing [decision OPUS-9] | Design decision: an event is counted once |
| RPT-R-279 | [core] The funding view must project daily cash from expected collections and dated payments, show the earliest shortfall and keep financing apart from collection [decision OPUS-9] | Design decision: [forecasts](/workflows/budgets-and-forecasts/) |
| RPT-R-280 | Overdue interest must be simple interest by days on the overdue principal, sliced at each settlement, with rate, grace and day count stored | `R-BK-066`, `R-BK-067`, `R-BK-068` |
| RPT-R-281 | The interest report must post nothing; a charge must be a debit note with tax decided by the tax engine | `R-BK-027`, `R-BK-028` |
| RPT-R-290 | Small-supplier reports must compute the lawful date from acceptance, the agreed date and the 45-day cap, using the supplier's status on the transaction date | `R-BK-029`, `R-BK-030` |
| RPT-R-291 | Act interest must be compound with monthly rests at three times the dated bank rate, kept apart from commercial interest and marked non-deductible | `R-BK-031`, `R-BK-033` |
| RPT-R-292 | The year-end pack must give the five disclosures and the amounts unpaid beyond the limit | `R-BK-032`, `02-219` |
| RPT-R-293 | Schedule III ageing must use the statutory rows and buckets, with Unbilled and Not due columns, and comparatives | `R-BK-035`, `R-BK-036`, `R-BK-037` |

### Tax summaries, withholding, stock

| Id | Requirement | Basis |
|---|---|---|
| RPT-R-300 | Rate-wise, B2B and B2C, and HSN-wise summaries must come from stored tax lines and tie to one another | Design decision: one source for books and returns |
| RPT-R-301 | B2B and B2C HSN values must be checked against the matching outward tables before filing | `13-292`, `R-BK-040` |
| RPT-R-302 | Summaries must tie to output and input tax ledgers and show each difference by voucher | `R-BK-021` |
| RPT-R-303 | An advance register must show receipt or payment, tax, adjustment and balance | `R-BK-020` |
| RPT-R-310 | The withholding register must show deduction, challan and statement status for each line | Design decision: [withholding lifecycle](/compliance/withholding-tax/) |
| RPT-R-320 | Tie the stock summary to controls under the selected accounting mode [review S2-59] | Design decision: the statements take closing stock from it |

## Sources

| Source | Used for |
|---|---|
| [Companies Act, 2013, India Code](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) | Books, retention, Schedule III ageing and MSME disclosures |
| [LLP Act, 2008](https://bombayhighcourt.gov.in/bhc/libweb/legislation/actc/2009.06.pdf) and [LLP Rules, 2009](https://indiacode.gov.in/server/api/core/bitstreams/2d22d59c-4f09-4529-9566-e261c9341d6a/content) | LLP books |
| [Income-tax Act, 2025 as enacted](https://resource.cdn.icai.org/87647dtc-aps2139-inceome-tax-act-2025.pdf) and [Income-tax Rules, 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf) | Sections 2(19), 37, 62; rules 46 and 187 |
| [CGST Act](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf) and [CGST Rules](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf) | Accounts, retention, interest |
| [MSMED Act, 2006](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content) | 45 days, interest, disclosure |
| [ICAI Guidance Note on Schedule III](https://resource.cdn.icai.org/68981clcgc55147-gnd1.pdf) | Unbilled and Not due columns |
| [ICAI material on SA 505](https://live.icai.org/bos/vcc-2nd-batch-recorded-lectures/pdf/SA%20505%20-%20External%20Confirmations.pdf) | Confirmation requests |
| [Notification 05/2026-Central Tax, report](https://www.staffnews.in/2026/11/central-goods-and-services-tax-amendment-rules-2026.html) | Rule 14B |
| [GSTN HSN advisory](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf) | Table 12 |
| [TallyHelp](https://help.tallysolutions.com/), [BUSY](https://busy.in/faqs/accounting-reports/account-books/86/), [Zoho Books](https://www.zoho.com/us/books/help/reports/receivables.html) | Familiar layouts |

Each claim id on this page is recorded with its source and locator in the research claims files.

## Open questions from review

[review S2-60] The ₹1,20,000 figure is confirmed. [review L2-048] Does the word "and" in section 62(2)(d) mean an individual or HUF must cross both limits (`S-LIT-017`)? No ruling was found. The page keeps the either-limit test as the safer reading, with a warning. [review L2-049] `R-SW-040` `R-SW-041` `R-SW-042`

[review S2-60] Confirm the current GST portal validation severity, complete 2026 rate and corrigendum chain, and annual form utility fields. The register examples are test data. The Gazette settles the MSMED Amendment Act: sections 2 to 7, 11 and 13 to 17 from 15 October 2026 and section 12 from 15 December 2026. Sections 8 to 10 have no date (`S-LIT-038`). [review L2-045]

### Not verified and open questions

- The CGST Act copy read is as amended to 1 January 2022 and the Rules copy is the 2021 consolidation. The current consolidated text was then compared. The voucher clauses of sections 12 and 13 ended on 1 October 2025 (`S-LGS-064`), section 15(3)(b) changed on 1 November 2026 (`S-LGS-001`), and section 36 still asks for seventy-two months (`S-LGS-107`). Rules 56 and 57 read as before [review L1-123]. The rule 14B records provisions were checked against the Gazette. [review S2-53]
- Rule 46(2) does not name information technology or company secretaries, which section 62(4) treats as specified professions. The general duty in section 62 applies to them. Hold their books for the same seven years by default (`S-LIT-024`). [review L2-050]
- The daily backup rule for company books was read in the Gazette (`S-RSF-023`, `R-CMP-049`). No later amendment was found. [review L2-109]
- For supplier bills that straddle 1 April 2026, carry each amount disallowed at 31 March 2026 as an opening item and release it once on payment. Section 37(2)(g) and its exclusion from the return-date relief are confirmed (`S-LIT-015`). The tax auditor should confirm the first year. [review L2-040]
- Section 62(2)(d) raises the limits for individuals and HUFs. This page reads it as keeping the "either limit" test; some commentary reads that both must be crossed. The interaction between its wording and the alternatives in (a) and (b) needs confirmation. [review S2-52]
- Day book columns rest on a training explainer. Tally prints its footer balances under the debit and credit columns as far as the help text goes; column positions were not confirmed. The exact screen layouts of Tally, BUSY and Zoho Books were not seen; their help text rarely lists columns. Marg documentation was not reached.
- "To" and "By", "(as per details)" and "(C)" are familiar usage adopted as design, not sourced.
- Whether on-account money should be netted against the same party's receivable in the Schedule III ageing, or shown as an advance, needs an accountant's decision.
- Whether Schedule III ageing applies unchanged to LLP and non-corporate formats was not examined.
- GST on overdue interest falls due when the supplier receives it, not when the debit note is raised (`S-LGS-063`) [review L1-031]. The accounting entry still needs a tax review.
- Monthly rests for Act interest run from the appointed day, with simple daily interest in the last part month. The part-month method is our convention. [review L2-046]
- Whether GSTN's Table 12 value checks still only warn can be seen only in a live account. Test before release [review L1-122].
