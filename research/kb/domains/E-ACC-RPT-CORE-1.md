# E-ACC-RPT-CORE-1: Financial statements, ledgers and receivable or payable reports (part 1)

Rule ids are written as E-ACC-RPT-CORE-1-nnn. A range means every rule between the two.

## Purpose and scope

The package is read-only reporting over the ledgers. It writes no accounting entries.

| Report | Question it answers | Main source |
|---|---|---|
| Account Balance | What is the balance of each account on a date | General ledger |
| Accounts Receivable, Accounts Payable | Which documents are still open and how old are they | Payment Ledger Entry |
| Accounts Receivable Summary, Accounts Payable Summary | The same, one row per party | Detail report rows |
| Consolidated receivable and payable (four reports) | The same across companies | Detail or summary per company |
| Bank Clearance Summary | What moved through a bank account and when it cleared | Payment documents |
| Bank Reconciliation Statement | What should the bank statement balance be | Ledger and uncleared documents |
| Budget Variance Report | Budget against actual | Budget and general ledger |
| Balance Sheet, Cash Flow | Financial statements of one company | General ledger, closing balances |
| Consolidated Financial Statement | Statements for a company and its subsidiaries | General ledger |
| Consolidated Trial Balance | Trial balance for several companies | General ledger |
| Shared helpers | Periods, account trees, currency conversion, registers | various |

## Entities

The package defines no document type of its own. It reads these records.

| Entity | Use | Rules |
|---|---|---|
| Account | Trees, types, party and bank accounts | E-ACC-RPT-CORE-1-043, E-ACC-RPT-CORE-1-271, E-ACC-RPT-CORE-1-272 |
| GL Entry | Balances and statements | E-ACC-RPT-CORE-1-045, E-ACC-RPT-CORE-1-265 |
| Payment Ledger Entry | Open items | E-ACC-RPT-CORE-1-088 |
| Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry | Invoice details, payments, clearance | E-ACC-RPT-CORE-1-067 to E-ACC-RPT-CORE-1-082, E-ACC-RPT-CORE-1-137 to E-ACC-RPT-CORE-1-147 |
| Payment Schedule | Payment terms rows | E-ACC-RPT-CORE-1-072 to E-ACC-RPT-CORE-1-078 |
| Customer, Supplier, Sales Person, Sales Team | Party details and restrictions | E-ACC-RPT-CORE-1-071, E-ACC-RPT-CORE-1-090 to E-ACC-RPT-CORE-1-098 |
| Budget, Budget Distribution | Budget figures | E-ACC-RPT-CORE-1-156, E-ACC-RPT-CORE-1-157 |
| Period Closing Voucher, Account Closing Balance | Starting point for history | E-ACC-RPT-CORE-1-131, E-ACC-RPT-CORE-1-220, E-ACC-RPT-CORE-1-273 |
| Currency Exchange | Conversion rates | E-ACC-RPT-CORE-1-287 to E-ACC-RPT-CORE-1-289 |
| Fiscal Year, Cost Center, Accounting Dimension, Company | Filtering and periods | E-ACC-RPT-CORE-1-100, E-ACC-RPT-CORE-1-180, E-ACC-RPT-CORE-1-257 |

## Lifecycle and states

No document of this package has a lifecycle. Report inputs depend on source states: submitted documents and uncancelled ledger rows in most places. Exceptions to note: draft and future payments are shown separately (E-ACC-RPT-CORE-1-079 to E-ACC-RPT-CORE-1-081), and some lookups have no status filter at all (delivery notes E-ACC-RPT-CORE-1-068, payment terms template matching E-ACC-RPT-CORE-1-097, revaluation journals E-ACC-RPT-CORE-1-108).

## Main flows

### Receivable and payable detail (E-ACC-RPT-CORE-1-047)
1. Apply defaults: dates, ageing ranges, fetch method, company, precision, party types (E-ACC-RPT-CORE-1-048 to E-ACC-RPT-CORE-1-050).
2. Prepare restrictions and lookups: sales person, sales partner, invoice details, future payments, return links, revaluation journals (E-ACC-RPT-CORE-1-052).
3. Build ledger filters and read the Payment Ledger Entry rows (E-ACC-RPT-CORE-1-088, E-ACC-RPT-CORE-1-093 to E-ACC-RPT-CORE-1-101).
4. First pass creates one bucket per voucher, second pass adds amounts (E-ACC-RPT-CORE-1-053, E-ACC-RPT-CORE-1-054, E-ACC-RPT-CORE-1-059 to E-ACC-RPT-CORE-1-061).
5. Round outstanding, drop settled vouchers, split by payment terms (E-ACC-RPT-CORE-1-062 to E-ACC-RPT-CORE-1-064).
6. Complete each row: future payments, invoice details, party details, ageing (E-ACC-RPT-CORE-1-066).
7. Add subtotals and totals, columns and chart (E-ACC-RPT-CORE-1-065, E-ACC-RPT-CORE-1-103 to E-ACC-RPT-CORE-1-107).

### Summaries and consolidated versions
Summaries run the detail report and add rows up per party (E-ACC-RPT-CORE-1-109 to E-ACC-RPT-CORE-1-114). Consolidated reports expand the chosen companies and run the engine once per company, then regroup (E-ACC-RPT-CORE-1-180 to E-ACC-RPT-CORE-1-188).

### Balance Sheet (E-ACC-RPT-CORE-1-118 to E-ACC-RPT-CORE-1-127)
A report template, if chosen, takes over. Otherwise: periods, three account trees over all history, unclosed earlier years, provisional profit or loss, total credit, chart, cards and optional growth view. A snapshot path based on a DuckDB copy of the ledger exists and is skipped for template reports and restricted users (E-ACC-RPT-CORE-1-128 to E-ACC-RPT-CORE-1-134).

### Cash Flow (E-ACC-RPT-CORE-1-164 to E-ACC-RPT-CORE-1-179)
Income and expense give net profit; account types are grouped into operations, investing and financing; net change and optional opening and closing balances are added.

### Bank reconciliation (E-ACC-RPT-CORE-1-141 to E-ACC-RPT-CORE-1-151)
List uncleared entries, take the ledger balance, then adjust by their totals and by amounts posted later but already cleared.

### Consolidated statements (E-ACC-RPT-CORE-1-189 to E-ACC-RPT-CORE-1-235) and trial balance (E-ACC-RPT-CORE-1-236 to E-ACC-RPT-CORE-1-249)
Each company becomes a column (statements) or is merged by account name (trial balance), with currency translation and a translation reserve.

## Calculations

### Receivables and payables

| Figure | Formula or method | Rules |
|---|---|---|
| Outstanding | invoiced - paid - credit note, rounded to currency precision; listed only if at least one precision unit | E-ACC-RPT-CORE-1-061 to E-ACC-RPT-CORE-1-063 |
| Returns | Folded onto the original unless the return keeps its own outstanding | E-ACC-RPT-CORE-1-059, E-ACC-RPT-CORE-1-084 |
| Payment terms | Invoicing advance removed, remaining payments and credits filled term by term; extra negative row for excess | E-ACC-RPT-CORE-1-072 to E-ACC-RPT-CORE-1-078 |
| Past report date | Stored schedule paid amounts ignored | E-ACC-RPT-CORE-1-076 |
| Future and draft payments | Consumed in order up to the open balance | E-ACC-RPT-CORE-1-079 to E-ACC-RPT-CORE-1-083 |
| Ageing | Days from posting, due or supplier bill date; first bucket whose boundary is not below the age; not yet due goes to range0 | E-ACC-RPT-CORE-1-085 to E-ACC-RPT-CORE-1-087 |
| Summary advance | Sum over non-invoice rows of paid above invoiced | E-ACC-RPT-CORE-1-111, E-ACC-RPT-CORE-1-113 |
| GL balance difference | outstanding - ledger balance of the party | E-ACC-RPT-CORE-1-114, E-ACC-RPT-CORE-1-116, E-ACC-RPT-CORE-1-117 |

### Financial statements

| Topic | Summary | Rules |
|---|---|---|
| Periods | Fiscal year span or date range cut into 12, 6, 3 or 1 month periods; keys and labels | E-ACC-RPT-CORE-1-253 to E-ACC-RPT-CORE-1-262 |
| Period values | debit - credit; accumulated or not; reset by fiscal year | E-ACC-RPT-CORE-1-263, E-ACC-RPT-CORE-1-265 to E-ACC-RPT-CORE-1-267 |
| Signs, rounding | Credit side negated; 3 decimals; zero cutoff of the currency | E-ACC-RPT-CORE-1-268 to E-ACC-RPT-CORE-1-270 |
| Closing balance shortcut | Last period closing voucher plus later rows | E-ACC-RPT-CORE-1-273 |
| Provisional profit or loss | assets - (liabilities + equity) | E-ACC-RPT-CORE-1-121, E-ACC-RPT-CORE-1-122, E-ACC-RPT-CORE-1-125 |
| Unclosed earlier years | Difference of opening balances | E-ACC-RPT-CORE-1-123 to E-ACC-RPT-CORE-1-125 |
| Growth and margin | Percent change from previous period; percent of income total | E-ACC-RPT-CORE-1-282, E-ACC-RPT-CORE-1-283 |
| Dimension columns | Dimension values crossed with periods | E-ACC-RPT-CORE-1-251 to E-ACC-RPT-CORE-1-255 |

### Cash flow

| Topic | Rules |
|---|---|
| Sections and accounts, including the other balance sheet marker | E-ACC-RPT-CORE-1-041, E-ACC-RPT-CORE-1-165, E-ACC-RPT-CORE-1-166 |
| Movement = credit - debit; depreciation negated; period start dates; totals | E-ACC-RPT-CORE-1-167 to E-ACC-RPT-CORE-1-173 |
| Opening = cash and bank balance before the report; closing = opening + net change | E-ACC-RPT-CORE-1-175, E-ACC-RPT-CORE-1-176 |

### Currency

| Topic | Rules |
|---|---|
| Conversion divides by the rate; equal currencies are 1; missing rate refuses | E-ACC-RPT-CORE-1-287 to E-ACC-RPT-CORE-1-289 |
| Process-wide rate cache | E-ACC-RPT-CORE-1-294, E-ACC-RPT-CORE-1-288 |
| Presentation currency for ledger rows; account currency shortcut | E-ACC-RPT-CORE-1-286, E-ACC-RPT-CORE-1-290, E-ACC-RPT-CORE-1-291 |
| Consolidated translation: transaction rate for profit and loss and equity, closing rate otherwise, reserve for the difference | E-ACC-RPT-CORE-1-212 to E-ACC-RPT-CORE-1-223, E-ACC-RPT-CORE-1-231 |

### Other

| Topic | Rules |
|---|---|
| Account Balance: period start depends on report type; only rows without a finance book | E-ACC-RPT-CORE-1-044 to E-ACC-RPT-CORE-1-046 |
| Budget: distribution amount split evenly by month; actuals added per covering row; variance = budget - actual | E-ACC-RPT-CORE-1-156 to E-ACC-RPT-CORE-1-163 |
| Consolidated cash flow amounts and conversion | E-ACC-RPT-CORE-1-198 to E-ACC-RPT-CORE-1-205 |
| Trial balance merging, net values, reserve, presentation currency | E-ACC-RPT-CORE-1-243 to E-ACC-RPT-CORE-1-249 |
| Register helpers: tax columns, advance taxes, payments with deductions, party opening balance | E-ACC-RPT-CORE-1-293 to E-ACC-RPT-CORE-1-305 |
| Item gross margin | E-ACC-RPT-CORE-1-292 |

## Ledger postings

None. No rule in this package records a ledger effect.

## Validations by document

| Report or helper | Check | Rules |
|---|---|---|
| Date ranges | Both dates present and in order | E-ACC-RPT-CORE-1-135, E-ACC-RPT-CORE-1-256, E-ACC-RPT-CORE-1-259, E-ACC-RPT-CORE-1-284, E-ACC-RPT-CORE-1-285 |
| Fiscal year span | Span exists and is not reversed | E-ACC-RPT-CORE-1-258 |
| Financial statements | A ledger entry for an unknown account stops the report | E-ACC-RPT-CORE-1-266 |
| Budget Variance | Dimension type must be valid | E-ACC-RPT-CORE-1-152 |
| Tree filters | Named nodes must exist | E-ACC-RPT-CORE-1-102 |
| Currency | Rate must exist | E-ACC-RPT-CORE-1-205, E-ACC-RPT-CORE-1-242, E-ACC-RPT-CORE-1-289 |
| Consolidated Trial Balance | Fiscal year required; dates inside it; companies readable and in one tree | E-ACC-RPT-CORE-1-236, E-ACC-RPT-CORE-1-238 |
| Account Balance | Read permission; fiscal year of today for future dates | E-ACC-RPT-CORE-1-046 |
| Party register | Read permission on party; accounts selectable or readable | E-ACC-RPT-CORE-1-305, E-ACC-RPT-CORE-1-306 |

User permissions applied: ledger conditions (E-ACC-RPT-CORE-1-088, E-ACC-RPT-CORE-1-169, E-ACC-RPT-CORE-1-275), sales person (E-ACC-RPT-CORE-1-090, E-ACC-RPT-CORE-1-091), party (E-ACC-RPT-CORE-1-098), budget dimension values (E-ACC-RPT-CORE-1-153). Not applied: party master lookups (E-ACC-RPT-CORE-1-071), the summary GL balance (E-ACC-RPT-CORE-1-116), consolidated statement ledger reads (E-ACC-RPT-CORE-1-230).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Selling Settings `cust_master_name`, Buying Settings `supp_master_name` | Party name columns | E-ACC-RPT-CORE-1-047, E-ACC-RPT-CORE-1-103, E-ACC-RPT-CORE-1-113 |
| Accounts Settings `receivable_payable_fetch_method` | Buffered or streamed ledger read | E-ACC-RPT-CORE-1-049, E-ACC-RPT-CORE-1-052 |
| Accounts Settings `receivable_payable_remarks_length` | Remarks truncation | E-ACC-RPT-CORE-1-089 |
| Accounts Settings `ignore_account_closing_balance` | Read full history | E-ACC-RPT-CORE-1-131, E-ACC-RPT-CORE-1-273 |
| Accounts Settings `ignore_is_opening_check_for_reporting` | Whether opening entries are excluded | E-ACC-RPT-CORE-1-132, E-ACC-RPT-CORE-1-168, E-ACC-RPT-CORE-1-176 |
| System default `default_ageing_range` | Default ageing ranges in the browser | E-ACC-RPT-CORE-1-008, E-ACC-RPT-CORE-1-013, E-ACC-RPT-CORE-1-035 |
| System currency and float precision | Rounding | E-ACC-RPT-CORE-1-050, E-ACC-RPT-CORE-1-107, E-ACC-RPT-CORE-1-123 |
| Global Defaults `default_company` | Fallback company | E-ACC-RPT-CORE-1-050 |

## Scheduled and background work

No rule describes a scheduled job. The Balance Sheet snapshot depends on a ledger copy that must already have been synced; the sync itself is outside this package (E-ACC-RPT-CORE-1-129).

## Callable methods

No server method in this package's Python files is exposed for direct calls. Reports are run by the framework. Extension hooks collect bank entries and amounts (E-ACC-RPT-CORE-1-136, E-ACC-RPT-CORE-1-143, E-ACC-RPT-CORE-1-150). Item gross margin reads missing arguments from a request but has no caller (E-ACC-RPT-CORE-1-292).

| Extension hook | Purpose | Rules |
|---|---|---|
| `get_entries_for_bank_clearance_summary` | Rows of the clearance summary | E-ACC-RPT-CORE-1-136 |
| `get_entries_for_bank_reconciliation_statement` | Uncleared rows | E-ACC-RPT-CORE-1-143 |
| Amounts not reflected hook | Extra reconciliation amounts | E-ACC-RPT-CORE-1-150 |

## India-specific behaviour

None.

## Reports: filters, columns and screen behaviour

| Report | Filters | Columns and presentation | Rules |
|---|---|---|---|
| Account Balance | company, date, root type, account type | account, balance | E-ACC-RPT-CORE-1-001, E-ACC-RPT-CORE-1-043 |
| Accounts Receivable and Payable | company, date, party, account, groups, ageing options | see detail | E-ACC-RPT-CORE-1-002 to E-ACC-RPT-CORE-1-009, E-ACC-RPT-CORE-1-103 to E-ACC-RPT-CORE-1-107 |
| Summaries | as above with options | party level amounts and ageing | E-ACC-RPT-CORE-1-010 to E-ACC-RPT-CORE-1-014, E-ACC-RPT-CORE-1-115 |
| Consolidated receivable and payable | companies and party filters | company columns added | E-ACC-RPT-CORE-1-030 to E-ACC-RPT-CORE-1-035, E-ACC-RPT-CORE-1-182 to E-ACC-RPT-CORE-1-188 |
| Bank Clearance Summary | account, dates | document, date, cheque, clearance date, against account, amount | E-ACC-RPT-CORE-1-015, E-ACC-RPT-CORE-1-135 to E-ACC-RPT-CORE-1-140 |
| Bank Reconciliation Statement | company, account, date, POS switch | entries then summary rows; link to wrongly cleared entries | E-ACC-RPT-CORE-1-016, E-ACC-RPT-CORE-1-017, E-ACC-RPT-CORE-1-142 |
| Budget Variance | company, years, period, dimension | budget, actual, variance per period; bar chart | E-ACC-RPT-CORE-1-018 to E-ACC-RPT-CORE-1-020, E-ACC-RPT-CORE-1-153 to E-ACC-RPT-CORE-1-163 |
| Balance Sheet | shared statement filters, template, growth | periods, cards, chart | E-ACC-RPT-CORE-1-021, E-ACC-RPT-CORE-1-022, E-ACC-RPT-CORE-1-025 to E-ACC-RPT-CORE-1-029, E-ACC-RPT-CORE-1-126, E-ACC-RPT-CORE-1-127, E-ACC-RPT-CORE-1-280 |
| Cash Flow | shared filters, template, balances | sections, cards, chart | E-ACC-RPT-CORE-1-023, E-ACC-RPT-CORE-1-024, E-ACC-RPT-CORE-1-172, E-ACC-RPT-CORE-1-177 to E-ACC-RPT-CORE-1-179 |
| Consolidated Financial Statement | company, years or dates, report type | one column per company | E-ACC-RPT-CORE-1-036 to E-ACC-RPT-CORE-1-038, E-ACC-RPT-CORE-1-206 to E-ACC-RPT-CORE-1-211, E-ACC-RPT-CORE-1-224 to E-ACC-RPT-CORE-1-235 |
| Consolidated Trial Balance | companies, fiscal year, options | opening, movement, closing debit and credit | E-ACC-RPT-CORE-1-039, E-ACC-RPT-CORE-1-040, E-ACC-RPT-CORE-1-250 |

## Porting notes

- Both receivable ledger passes keep all rows in memory; a large ledger is a memory hot spot (E-ACC-RPT-CORE-1-053).
- Ties in the ledger ordering come back in database order, and grouping relies on party-first order (E-ACC-RPT-CORE-1-065, E-ACC-RPT-CORE-1-088). The delivery note list order is not stable (E-ACC-RPT-CORE-1-068).
- Removing a due date edits the cached detail record (E-ACC-RPT-CORE-1-067).
- The exchange rate cache is process wide and its key holds no site or company; scope it to a request or tenant (E-ACC-RPT-CORE-1-294, E-ACC-RPT-CORE-1-288).
- Statements run one query per period and section, consolidated statements one per company and root account, and consolidated receivables scale with the company count (E-ACC-RPT-CORE-1-134, E-ACC-RPT-CORE-1-181, E-ACC-RPT-CORE-1-230).
- Month names come from a database function and are matched with names formatted in the application (E-ACC-RPT-CORE-1-159).
- Behaviour that looks faulty and needs a decision: Cash Flow repeats the net change row with balances and its chart drops the last two series whatever they are (E-ACC-RPT-CORE-1-175, E-ACC-RPT-CORE-1-179); budget actuals are counted once per covering distribution row (E-ACC-RPT-CORE-1-158); the consolidated balance sheet does not recompute the provisional total (E-ACC-RPT-CORE-1-191); the growth view differs for a zero or negative previous value (E-ACC-RPT-CORE-1-282).
- The bank statement and clearance reports choose invoice currency differently (E-ACC-RPT-CORE-1-148).

## Open questions

- Item gross margin has no caller in the repository (E-ACC-RPT-CORE-1-292).
- Balance Sheet and Cash Flow extend the shared filter list with a shallow copy, so their additions may reach the shared list depending on script load order.
- The variance colouring matches a column field name against a translated word; behaviour in other languages was not established (E-ACC-RPT-CORE-1-020).
- The ledger loaders used by the Balance Sheet outside this package, and the consolidated trial balance helpers for openings and values, belong to other areas.
- The locale behind month names in Budget Variance was not established (E-ACC-RPT-CORE-1-159).
