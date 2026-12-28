---
title: "Migration and onboarding"
description: "Moving from source books to live accounts with opening balances, exceptions and a signed reconciliation."
sidebar:
  order: 5
---

[core] Shared infrastructure. Connected operations keep their [registered owner](/product/layer-map/#operation-contract).

[review S5-98] A clean opening can target same-day setup. Show rehearsal time, unresolved sources and rejected rows separately. An accepted difference remains a difference. Onboarding is therefore a product, run by the Onboarding agent and verified by tie-outs a CA can sign.

## Paths in

| Starting point | Path |
|---|---|
| New business, no books | Guided setup from a template; first invoice in minutes |
| Paper, spreadsheets or a billing app | Opening balances from the last balance sheet or a guided questionnaire; parties and items from a spreadsheet; open bills listed |
| Tally | Export of masters and vouchers; mapping of groups and ledgers to the chart; voucher types to document types; cost centres to dimensions |
| Zoho Books, BUSY, Marg, Vyapar and others | API or file import with the same mapping screens |
| Mid-year switch | Opening trial balance at the cut-over date plus open items, or full history for the current year |
| A CA moving many clients | Bulk onboarding with a firm-level template and a progress board |

## What is migrated, and how deep

The **cut-over date** is the first day on which the platform is the book of record. Balances are taken as at the end of the day before. [review S5-46] For the [inventory module](/modules/inventory/) default to a period start. A different date is a check at level ask for a reason. Throughout, balances and stock at cut-over mean immediately before the first live business day. Include source vouchers strictly before that day and live activity from that day. Use one entity calendar and show the boundary in the signed report.

The customer chooses one of three depths. The choice is recorded on the migration.

| What moves | Opening balances only | Open items and current year | Full history |
|---|---|---|---|
| Masters: accounts, parties, items, units, locations, dimensions, registrations | Yes | Yes | Yes |
| Opening balances | As at the cut-over date | As at the start of the current financial year | As at the start of the earliest year imported |
| Open bills | One unsettled item per party and side, with no bill detail | Bill by bill at the opening date, then every later allocation | Same, from the earliest year |
| Stock with batches | Quantity and value at the cut-over date | Same, and earlier stock movements as read-only history | Same |
| Vouchers | None | Current financial year before cut-over | Every imported year before cut-over [review S5-46] |
| Year-to-date figures for thresholds | Entered and confirmed | Derived from the imported vouchers | Derived |
| Receivables and payables tie by | Party | Party and bill | Party and bill |

- Design decision: the second depth is the default. It keeps ageing, statements and threshold tests working without bringing in old years.
- Every depth keeps the source export files and their hashes with the migration. A registered person who must keep accounts under GST keeps them for 72 months from the annual return due date, longer while proceedings are open (`M-MIG-056`). The platform does not treat a partial import as a replacement for the source books.
- [core] Apply [K5 to K7](/core/ledger-kernel/#invariants) to every imported opening, voucher and correction. Test a locked bill with and without backdating rights. Check the sub-ledger source, party and bill reference for AR and AP, tax identity for tax controls and special rights for manual control lines. Warn on missing detail and offer unassigned postings with a linked correction task. Archive read-only copies outside posting coverage. Never replay a balance covered by an opening.
- Full history is loaded oldest year first: the opening entry, then that year's vouchers, then its [year-end close](/workflows/period-close/#year-end), then the next year. An opening entry entered after a year-end close is not refused. An actor with the right to post there posts it on its date; for anyone else it posts in the first open period, linked to the intended date, with a note ([opening entries](/core/posting-rule-catalogue/#opening-entries)). [decision SWEEP-R3-11]
- Design decision: imported vouchers carry the accounts, amounts and tax lines recorded in the source. Posting rules and the tax engine do not recompute them. Each imported journal must still balance and satisfy the [ledger invariants](/core/ledger-kernel/#invariants).

## Steps

~~~mermaid
flowchart LR
  A[Connect or upload] --> B[Detect structure]
  B --> C[Propose mapping<br/>accounts, parties, taxes, dimensions]
  C --> D[Human review of<br/>unmapped and ambiguous items]
  D --> E[Dry-run import]
  E --> F{Tie-outs pass?}
  F -->|no: fix| D
  F -->|no: commit with a reason| G
  F -->|yes| G[Commit]
  G --> H[Parallel-run checks<br/>for the first period]
~~~

| Step | Detail |
|---|---|
| Detect | Entity type, registrations, financial year, chart structure, voucher types, tax ledgers, bill-wise details, cost centres |
| Map | The agent proposes account mappings to the template chart using names, groups and usage; suspense, miscellaneous and unmatched parents are never auto-mapped |
| Preserve | Original ids, names, voucher numbers and dates are kept as external references, searchable under retention and access policies [review S5-52] |
| Order | Masters first, then opening balances, then open items, then vouchers |
| Dry run | Everything is validated and posted in a scratch ledger; nothing touches the books |
| Commit | One job, resumable, idempotent |

## Source by source

A file from any source is untrusted data. Text in a narration or a name is never an instruction. Each table shows what the source holds, how it comes out, what it becomes here, and what does not map.

### Tally.ERP 9 and TallyPrime

TallyPrime exports masters, vouchers and reports to Excel, XML, JSON and other formats. Masters can carry ledger balances and vouchers can carry their dependent masters (`M-MIG-005`). Native JSON starts with TallyPrime 7.0 (`M-MIG-013`), so XML is the format to build first. TallyPrime also answers requests over HTTP, by default on port 9000 (`M-MIG-009`), and exposes collections such as ledgers, vouchers, stock items and cost centres to other programs over HTTP and ODBC (`06-092`, `M-MIG-011`).

Rules for reading Tally:

- Export masters first, then vouchers (`M-MIG-008`).
- Where closing balances of one period are to load as opening balances of the next, use XML; the export option for this exists for XML only (`M-MIG-006`).
- In Tally.ERP 9, switch on bill-wise, cost centre and inventory details before exporting vouchers (`M-MIG-007`). A voucher file in which a ledger that is kept bill-wise has no bill lines is not rejected. Those amounts are loaded as on-account balances (not set against any bill), with an exception (an item on a list that someone must look at and clear) [decision SWEEP-R4-15].
- [review S5-98] Warn on source exceptions and list excluded counts and totals where known. Offer correction at source or a reconciled opening bridge. Records with exceptions do not take part in its reports and cannot be exported to another machine (`M-MIG-027`).
- A live connector sends export requests only and always names the company. The same interface accepts imports that change the books (`M-MIG-010`), and a request with no company acts on whichever is active (`M-MIG-012`). The port is never opened to an untrusted network.
- Changes after the first load are found by exporting the whole period again and comparing by voucher identifier (`M-MIG-014`). The marked-voucher export leaves out deletions (`M-MIG-028`), so it is not used alone.

| Source object | How it is exported | Our target | What does not map |
|---|---|---|---|
| Groups and ledgers, with opening balances | XML or JSON master export; Excel for review (`M-MIG-005`) | Group accounts, posting accounts, parties, opening entry | Group behaviour flags and interest settings are listed for review, not applied |
| Voucher types | Master export | Document type and number series | Classes, print formats and local customisation |
| Vouchers | XML or JSON voucher export over a period | Imported documents and journals | Fields added by local customisation (TDL) unless mapped by hand |
| Bill-wise lines | On party lines in vouchers, typed New Ref, Agst Ref, Advance or On Account (`M-MIG-020`) | Open items and settlements | Foreign-currency party ledgers may have no bill detail (`M-MIG-022`) |
| Cost categories and cost centres | Master export; allocations in vouchers when switched on (`M-MIG-007`, `M-MIG-025`) | Dimensions and dimension values | Opening balances have no cost centre break-up (`M-MIG-024`) |
| Stock groups, items, units | Inventory master export | Items, unit conversions | Price levels and standard rates are loaded as price lists only where asked |
| Godowns and batches | Masters and batch allocations (`M-MIG-023`) | Locations and batches | Which branch a godown belongs to is not implied |
| GST details of company, ledgers and items | Master and voucher export | Registrations, party GSTINs, HSN or SAC, stored tax lines | Return filing status is not taken on trust; it is checked with the portal record |
| Payroll masters and vouchers | Export | Payroll accounting journals | Employee history and salary structures go to the [payroll module](/modules/payroll-and-hr/) separately |
| Budgets, scenarios, bills of material | Not loaded in the first release | Re-entered or a later adapter | All of them |

### BUSY

BUSY exports masters and transactions as XML, choosing opening or closing balances and a voucher period (`M-MIG-030`). Export is not available in the Basic edition (`M-MIG-029`). BUSY's own help says the XML is useful for moving data from BUSY to BUSY, and otherwise data goes out to Excel report by report (`M-MIG-031`). We therefore treat the XML as a format to be proved on each customer's release, with the Excel reports as the control figures.

| Source object | How it is exported | Our target | What does not map |
|---|---|---|---|
| Accounts and account groups | XML masters; account list in Excel | Accounts and parties | Group meanings are confirmed by a person; no default list is assumed |
| Items, cost centres | XML masters (`M-MIG-030`) | Items, dimension values | Price and discount structures |
| Vouchers | XML for a chosen period; reports in Excel or CSV (`M-MIG-032`) | Imported documents and journals | Voucher series and types with no matching type |
| Outstanding bills | Outstanding reports exported to Excel or CSV; the bill-by-bill layout is proved on a sample | Open items | Allocation history where only the balance is reported |
| Opening stock and stock position | Reports and XML; BUSY accepts opening stock only in its first year (`M-MIG-033`) | Opening stock | Batch and location detail until proved on a sample |
| GST data | GST reports and vouchers | Registrations, party GSTINs, stored tax lines | Portal reconciliation state |

A BUSY user who has already moved into Tally, or can, may use the Tally adapter. BUSY itself reads Tally XML (`M-MIG-034`), which does not show that it writes it.

### Marg ERP

Marg writes masters and vouchers to Tally as a master file and a day book file (`M-MIG-035`); Tally's help describes Marg's files as XML (`M-MIG-037`, `06-025`). Export rights must be switched on for the installation and the user (`M-MIG-036`). The first route is therefore Marg's Tally export read by the Tally adapter, checked against Marg's own Excel reports.

| Source object | How it is exported | Our target | What does not map |
|---|---|---|---|
| Ledgers | Tally export; ledger list to Excel (`M-MIG-038`) | Accounts and parties | Fields with no Tally equivalent, such as route or salesman settings, unless added from the Excel list |
| Vouchers | Tally export over a date range (`M-MIG-035`) | Imported documents and journals | Sales and purchase return ledgers must be chosen at export; schemes and discounts may survive only as amounts |
| Outstanding bills | Outstanding report to Excel or PDF (`M-MIG-039`) | Open items | On-account ledgers have no bill detail (`M-MIG-041`) |
| Items | Item list to Excel (`M-MIG-038`) | Items and units | Item-level trade schemes |
| Batch stock and expiry | Batch stock report to Excel at a date (`M-MIG-040`) | Batches and opening stock | Past batch movements |

### Zoho Books

The adapter uses the Books API with a read-only grant, and a full backup as the fallback. A module export from the screen stops at 25,000 rows (`M-MIG-042`), so it is not used for a whole book. An admin can create a backup of records and transactions in CSV or XLS (`M-MIG-043`). The API allows 100 requests a minute for an organisation, with daily limits by plan (`M-MIG-044`), so a large history load may run over several days and resumes where it stopped.

| Source object | How it is exported | Our target | What does not map |
|---|---|---|---|
| Chart of accounts | API or export; type, code and parent (`M-MIG-045`) | Accounts with roles | System accounts are mapped to roles, not copied by name |
| Customers and vendors | API or export | Parties | Portal users and messaging settings |
| Opening balances | API resource with debit or credit and exchange rate (`M-MIG-046`) | Opening entry | Nothing expected; tie to the trial balance |
| Invoices, bills, credit notes, payments | API or backup | Documents, open items, settlements | Templates, payment links, automation rules |
| Manual journals | API, draft or published (`M-MIG-047`) | Published ones become imported journals | Drafts are listed for review and not posted |
| Reporting tags | Line-item tags, at most 10 (`M-MIG-048`) | Dimensions | Tags on records other than transaction lines |
| Business and warehouse locations | API (`M-MIG-049`) | Branches and stock locations | A person confirms which location is a branch |
| Items and stock | API, export or backup | Items and opening stock | Batch and serial detail until proved on a sample |

### Vyapar

Vyapar writes Tally master and voucher XML files for a date range (`06-253`). The listed voucher types are sales, sales returns, purchases, purchase returns and cancelled sales invoices (`M-MIG-050`), and the export needs a Gold licence on the desktop app (`M-MIG-051`). Receipts, payments and expenses are not on that list, so the XML alone does not give balances. Its `.vyb` backup is for restoring into Vyapar (`M-MIG-054`) and is not parsed.

| Source object | How it is exported | Our target | What does not map |
|---|---|---|---|
| Sales, purchases, returns | Tally XML (`M-MIG-050`) | Imported documents | Fields on the invoice with no Tally equivalent |
| Parties | Tally XML for parties on exported vouchers; reports or a sheet for the rest | Parties | Parties with no transaction may be absent |
| Receipts, payments, expenses | Day book and all-transaction reports to Excel (`M-MIG-052`) | Receipts, payments, expense bills, matched to open items | Which bill a receipt settled, unless the report states it; unmatched ones stay on account |
| Items and stock | Item export in Excel or PDF (`M-MIG-053`) | Items and opening stock counted and confirmed | Batch history |
| Balances | Trial balance and party reports on screen, keyed or uploaded | Opening entry and open items | A balanced chart may not exist; see below |

Where a billing app holds no complete double-entry books, the starting point is the last balance sheet, bank statements, a stock count and the open bills. A person signs the opening trial balance.

## Tally groups to our chart

Tally has 28 predefined groups, 15 primary and 13 sub-groups (`M-MIG-001`), with the sub-group parents as listed here (`M-MIG-002`). It also has two predefined ledgers, Cash and Profit & Loss A/c (`M-MIG-003`). Target codes are account roles in the [chart of accounts](/core/chart-of-accounts/); the choice within a range is made per ledger.

| Tally group | Parent | Our type and role | Note |
|---|---|---|---|
| Capital Account | Primary | Equity: owner, partner or share capital by entity type, E187, E200 to E206 | Drawings ledgers go to E207 to E209 |
| Reserves & Surplus | Capital Account | Equity reserves E190 to E197 | Split by ledger |
| Loans (Liability) | Primary | Liability, finance L168 to L177 | By ledger and term |
| Bank OD A/c | Loans (Liability) | L166 bank overdraft or L167 cash credit | Bank account record is created |
| Secured Loans | Loans (Liability) | L171, L172 or L174 | Current portion is derived from due dates |
| Unsecured Loans | Loans (Liability) | L170, L173 or L175 | Related-party flag is asked |
| Current Liabilities | Primary | Liability by ledger: L129 to L145 | Never mapped as a whole |
| Duties & Taxes | Current Liabilities | Tax accounts by component: A043 to A057, L146 to L164. Separate tax suffered, deposits, refunds, collected tax and deductions payable by nature [review S5-48] | One source ledger may split by registration and component; debit balances may be credits receivable |
| Provisions | Current Liabilities | L164, L178 to L184 | By ledger |
| Sundry Creditors | Current Liabilities | Payable control L122 to L127 | Each ledger becomes a party, not an account |
| Fixed Assets | Primary | Property and intangibles A080 to A113, with accumulated depreciation | An asset register is loaded as well |
| Investments | Primary | A114 to A119 | By ledger |
| Current Assets | Primary | Asset by ledger | Never mapped as a whole |
| Stock-in-hand | Current Assets | Inventory A060 to A079 | Value is checked against stock records |
| Deposits (Asset) | Current Assets | A038 to A040, or A007 to A009 for bank deposits | By ledger |
| Loans & Advances (Asset) | Current Assets | A028 to A031, A036, A037, A101 | Advances to suppliers become open items on the party |
| Sundry Debtors | Current Assets | Receivable control A017 to A022 | Each ledger becomes a party |
| Cash-in-hand | Current Assets | A001 or A002 | One cash account record per ledger |
| Bank Accounts | Current Assets | A004 or A005 | Account number and IFSC are asked if absent |
| Misc. Expenses (ASSET) | Primary | No library role | Propose for CA review, unassigned meanwhile [review S5-47] |
| Suspense A/c | Primary | Never auto-mapped | Cleared in the source, or mapped by a person with a reason |
| Branch / Divisions | Primary | A316 or L318 | A branch with its own company file is merged by entity and branch |
| Sales Accounts | Primary | Income R216 to R221; returns R235 | By ledger and kind of goods |
| Direct Incomes | Primary | Income R222 to R234 | By ledger |
| Indirect Incomes | Primary | Income R238 to R249 | By ledger |
| Purchase Accounts | Primary | X251; returns X253 | Periodic purchases; see opening position below |
| Direct Expenses | Primary | X248 to X250, X252, X278 to X282 | By ledger |
| Indirect Expenses | Primary | Expense X258 to X311 | By ledger; miscellaneous is reviewed |

- A user-created group becomes a group account under the node its predefined ancestor maps to. Offer human classification of a new primary group. Carry unmapped amounts in unassigned postings with a warning and task [review S5-47].
- A renamed predefined group is recognised by its reserved identity in the export where present, otherwise a person confirms it.
- A ledger becomes a posting account, except party ledgers, which become [parties](/core/master-data/#party) on a control account.
- Only brought-forward profit not already closed into capital or reserves goes to retained earnings (E196) for a company, or to the owners' capital or fund for other entities. Reconcile current profit to imported income and expense. Exclude a computed current profit subtotal from opening equity when those lines are loaded [review S5-48].

## Voucher types to documents

TallyPrime help gives 24 predefined voucher types and other pages give other counts (`M-MIG-015`). The adapter reads the types from the export and maps each custom type through its base type.

| Tally voucher type | Our record | Note |
|---|---|---|
| Sales | Sales invoice | Cash sales record the tender |
| Purchase | Purchase bill | Supplier number kept |
| Credit Note | Sales credit note, or purchase-side note | The party's side decides |
| Debit Note | Supplier debit note, or customer debit note | The party's side decides |
| Receipt | Receipt | Allocations become settlements |
| Payment | Payment | Same |
| Contra | Own-account transfer | Between bank and cash accounts |
| Journal | Manual journal | Allocation alone links existing open items. Bring in only actual source ledger movements once [review S5-48] |
| Sales Order, Purchase Order | Sales order, purchase order | Only open quantities are active; neither posts |
| Delivery Note, Receipt Note | Delivery, goods receipt | Unbilled ones are carried as open at cut-over |
| Rejections In, Rejections Out | Customer return, supplier return | |
| Stock Journal | Stock transfer or repack | Decided by locations and items |
| Physical Stock | Stock count | |
| Manufacturing Journal | Production entry in [manufacturing](/modules/manufacturing/) | History only in the first release |
| Material In, Material Out, job work orders | Job work movements | Open third-party stock is carried by owner and holder |
| Payroll, Attendance | Payroll journal; attendance is not loaded | |
| Memorandum, Optional | Not posted; listed as proposals | They are provisional in the source (`M-MIG-018`) |
| Reversing Journal | Not posted unless a person makes it an auto-reversing journal | |
| Post-dated voucher of any type | Pending instrument or proposal | Outside the books until its date (`M-MIG-019`) |
| Cancelled voucher | Number kept as cancelled, no journal | Keeps the series complete |

The inventory and order types and the accounting types are listed in Tally.ERP 9 help (`M-MIG-016`, `M-MIG-017`). Other sources use the same target records; a source type with no row here is mapped by a person.

## Bill-wise and on-account amounts to open items

The target is described in [open items](/core/open-items/).

| Source line | Open item result |
|---|---|
| New Ref | A new item with the source bill reference, bill date and due date or credit days |
| Agst Ref | A settlement of the named item, dated by the voucher |
| Advance | An advance credit or debit on the party, unallocated until matched |
| On Account | An unallocated credit or debit on the party |
| Opening bill breakup | An opening item of the kind it was, with original number and date |
| Party balance not covered by bills | One on-account item for the difference, listed for review |
| Agst Ref with no matching bill | Held in review; never dropped and never matched by guess |
| Voucher file with no bill lines for a bill-wise ledger | On-account balances on the party, with an exception [decision SWEEP-R4-15] |

- [review S5-89] Replace the opening receivable or payable control total with its bill and on-account detail once, or clear an explicit opening bridge once. Test a ₹100 debit control with two open bills ₹60 and ₹30. Keep ₹10 on account and flag it. The ledger remains ₹100. Keep advances and opposite-side credits distinct. Do not layer detail on a second ₹100 opening.
- An opening bill in Tally.ERP 9 takes the last date of the previous period as its bill date unless someone typed one (`M-MIG-021`). Bills on that date are flagged, because ageing may be wrong.
- Migration never matches oldest-first on the source's behalf. An unallocated amount stays unallocated.
- Opening items follow the [opening item rules](/core/open-items/#opening-items): a new party is created only after review, refused rows go to the rejection log, and the batch is compared with the control accounts; a difference follows the [gates on the final load](#gates-on-the-final-load) [decision SWEEP-R4-15].
- A foreign-currency bill carries its original amount, currency and rate. Where the source gives only the rupee figure, keep that as the known book amount with a warning. Ask for the original currency amount and positive rate before conversion [review S5-47].

## Cost centres, godowns and batches

| Source | Target | Rule |
|---|---|---|
| Cost category | A [dimension](/core/dimensions-and-books/#dimensions) | Tally groups cost centres by category (`M-MIG-025`) |
| Cost centre and its parents | Dimension value tree | Lines take leaf values |
| Allocation of one line to several centres | The line is split | Cumulative rounding, so parts add to the line |
| Allocation under several categories | One value in each dimension on the line | Where the splits cannot be combined exactly, a person decides |
| Opening balance by cost centre | None from Tally | Opening lines carry no dimension unless a person supplies a split |
| Godown and its parents | [Location](/modules/inventory/#records) tree | Main Location becomes a named default location |
| Batch | Batch on the item, with manufacture and expiry dates | The same batch name on two items stays two batches |
| Stock by item, godown and batch | Opening stock line with quantity and value | The sum of values equals the stock accounts |

- A godown is not assumed to be a branch. A person links locations to branches and registrations.
- Stock held for others, or by others, is carried with its owner and holder and kept out of owned value where it is not owned.
- Negative stock or a negative batch is shown in the dry run. It may be corrected before commit or carried over. The cut-over check is at level warn, and the items show on the exception list. [decision INV-1]
- Design decision: stock quantities enter the stock ledger once, at the cut-over date. Earlier movements stay as readable history and do not feed valuation. Costs after cut-over therefore start from the opening layer.

## GST registrations and party GSTINs

From TallyPrime 3.0 one company can hold several registrations (`M-MIG-026`). Some businesses keep one company per registration.

| Source | Target | Rule |
|---|---|---|
| Company with one registration | One legal entity, one registration | |
| Company with several registrations | One legal entity, several registrations | Vouchers and series keep their registration |
| Several companies with one PAN | Propose grouping only after checking legal identity and overlapping exports [review S5-89] | Confirm whether each file is a branch, registration, backup or separate book. Reconcile reciprocal balances and eliminate only evidenced internal pairs by linked entry |
| Companies with different PANs | Default to separate legal entities [review S5-98] | A suspected identifier error asks for a reason and identity evidence. Preserve original identifiers. Only combine records established as the same entity within authorised scope |
| Party ledger GSTIN and registration type | Party registration with state and validity | Format and checksum are tested; failures are reviewed |
| Several party ledgers with one PAN | One party with several GSTINs, if a person accepts | Balances stay traceable to each source ledger |
| GSTIN on a voucher | Kept on the imported document | It records what was billed, not today's master |
| Blank GSTIN | Unregistered flag only when the source says so | Otherwise unknown, and reviewed |

PAN, TAN, withholding categories, lower-deduction certificates and amounts already deducted are loaded, so that thresholds in [withholding tax](/compliance/withholding-tax/) continue from the right figure.

## Opening position and stock

The opening entry uses the opening import event (`J162` in the [posting rule catalogue](/core/posting-rule-catalogue/)). At year start income or expense lines are a check at warn. Show each line and retain the override [review S5-48]. A mid-year cut-over carries year-to-date income and expense. Only the net opening residual goes to opening difference [review S5-89]. A balance left on that account at period close is a check at level ask for a reason by default: the close may go on, and the override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision CORE-15]

Where Tally integrates accounts and inventory, the stock balance comes from inventory records (`M-MIG-004`). A mid-year source trial balance can therefore show opening stock while the closing value sits outside the ledgers. An entity with perpetual accounting (the default) keeps perpetual stock from cut-over, so the opening entry converts it, as below. An entity may choose periodic accounting instead: quantities are still tracked, purchases are expensed and closing stock is posted by the [period-end stock entry](/core/posting-rule-catalogue/#periodic-stock-accounting). [decision INV-7]

| Synthetic example, mid-year cut-over | Debit | Credit |
|---|---|---|
| Inventory at the cut-over value | 1,40,000 | |
| Change in trading inventory (opening 1,00,000 less closing 1,40,000) | | 40,000 |
| Illustrative opening capital, the only other source balance [review S5-49] | | 1,00,000 |
| Total | 1,40,000 | 1,40,000 |

[review S5-49] This simplified business has no other net movement. Replace the opening stock line once. In a full trial balance retain the actual counterpart balances instead of creating capital. If the source already recognises closing stock, omit the conversion. A decrease debits the inventory change account.

- Stock value comes from the source's stock report at the cut-over date, by item, location and batch. The source valuation method is recorded.
- Where history was imported and the stock accounts already hold the value, the stock ledger opening posts no second journal (the `J163` pattern). A difference at commit follows the [gates on the final load](#gates-on-the-final-load) [decision SWEEP-R4-15].
- Without the inventory module, the closing value is loaded as a balance and stock follows the [periodic or feed route](/core/external-subledgers/#stock-valuation-movement).

## Cut-over sequence

[review S5-46] Treat sequence and readiness targets as checks at warn unless a level is specified below. Allow a shorter parallel run at warn with a record for any entity. Keep all overrides on the exception list. Preserve actual approval rights and unique identities.

| Step | Action | Readiness check [review S5-46] |
|---|---|---|
| 1. Prepare | Agree depth and cut-over date; clear suspense and source exceptions; review negative stock, which may be carried over [decision INV-1]; back up the source | Source trial balance balances |
| 2. Trial load | Connect or upload; map; dry run in a scratch ledger | Rejection log reviewed; every ledger mapped or listed |
| 3. Parallel run | Source stays the book of record; changes are reloaded | Exit test in [parallel run](#parallel-run) |
| 4. Freeze | Stop entry in the source up to the cut-over date; count stock and cash | Freeze time and final file hashes recorded |
| 5. Final load | Masters, opening balances, open items, stock, vouchers | Counts by type equal the source |
| 6. Verify | Run every check below on a dry run of the final files | All are run. A failed trial balance, control account, open bill or stock agreement check leaves the commit at level ask for a reason [decision SWEEP-R4-15]. The negative stock check, at level warn, may be overridden with a record [decision INV-1]. The other checks pass, or a difference against outside evidence is accepted with its reason |
| 7. Commit | One resumable, idempotent job; re-run the checks on committed figures | A person with approval rights signs the report |
| 8. Switch | Set number series, filed-through markers and period locks; enable returns and feeds | No series repeats a number already used |
| 9. After | Keep the source read-only | First period closed and first returns filed |

[review S5-50] Use a stable origin per source instance, company, object type and native id across batches and connectors. For exports without reliable ids, retain reviewed identity mappings across files. A new hash alone never creates a new event. Snapshot or freeze through a manifest checkpoint, compare changes including deletions and bind approval to file, mapping and control hashes. Only scratch copies can be replaced. Import under the same accounting constraints as live work.

Stage resumable chunks with per-origin receipts. Publish one complete checked generation by atomic switch, including numbering, evidence and obligations. Serialize with live writes and feed ownership changes. On interruption retry from durable progress or discard unpublished staging. Test duplicate files in a different order, an edited voucher and failure either side of activation. Before live posting, undo a published load by one idempotent batch of linked reversals. Retain consumed identities and evidence for any replacement. After live posting starts, errors are corrected by adjustment journals with a reason.

## Tie-outs

These are compared between the source and the platform. A difference in the trial balance, control accounts, open bills or stock does not stop the commit: the commit is at level ask for a reason by default [decision SWEEP-R4-15].

| Check | Rule |
|---|---|
| Trial balance | Every account's closing balance at the cut-over date |
| Party balances | Receivable and payable per party |
| Open items | Each unpaid bill with its amount and due date; total equals the control account |
| Tax ledgers | Balances per registration and tax component; reconciled to the portal's ledgers where available |
| Bank | Book balance per account and the list of unreconciled items |
| Fixed assets | Cost, accumulated depreciation and net value per asset or block |
| Counts | Masters and vouchers by type, with a rejection log for anything not imported |
| Year-to-date figures needed for thresholds | Reconcile turnover by registration to entity and PAN totals for all applicable lookback years. Include prior credits, advances, payments, deductions, certificate usage and open adjustments by party and regime. Missing history is unknown with a warning and task [review S5-52] |

A signed migration report lists each check, its result and any accepted difference with its reason.

### Gates on the final load

| Check | Passes when | Depth |
|---|---|---|
| Trial balance | Every account agrees to the paisa at the cut-over date, and at each imported year end | All |
| Receivables and payables by party | Every party agrees to the paisa, both sides | All |
| Receivables and payables by bill | Every open bill agrees in reference, date and amount; items sum to the control accounts | Current year and full history |
| Stock | Quantity by item, location and batch agrees; value agrees to the source report and to the stock accounts to the paisa | All, where stock moves |
| Negative stock | No item or batch is below zero. A check at level warn: negative stock may be carried over, the override is recorded (who, when, what the check said, the reason) and the items show on the exception list [decision INV-1] | All, where stock moves |
| GST | Output, input, reverse charge and cash balances by registration and component agree to the returns filed up to the filed-through period and to the portal ledgers, with each difference explained line by line | All |
| TDS and TCS | Payable, receivable and deposited amounts agree to challans and statements filed, by section and party | All |
| Numbers and counts | Every source voucher is imported, excluded with a reason, or rejected | Current year and full history |

Internal figures (trial balance, control accounts, open bills, stock) have no tolerance: any difference fails the check. A failed check does not stop the commit. The commit is at level ask for a reason by default, and an entity may raise or lower it. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [review S5-49] Only a net imbalance of the proposed opening entry gets a balancing line on opening difference with an exception. Never plug every comparison. A balanced source with a sub-ledger mismatch needs investigation and, where justified, a linked balanced adjustment. Show the bridge from source to converted balances and retain quantity discrepancies separately [decision SWEEP-R4-15]. A difference against outside evidence is a check at level ask for a reason by default [review S5-49], and it stays on the signed report. A difference is never absorbed into round-off or suspense.

## Reporting imported history by covered effect

[review S5-51] This applies to effects already reported. Reconcile each filing, deposit, registration and amendment separately. Track original regime, period, system of record, acknowledgement and line coverage, including omissions and partial rejections. Unknown coverage stays visible in preparation with a warning. Reconcile an uncertain submission before retrying the same effect.

| Mark or rule | Content |
|---|---|
| Origin | Imported history, on every imported document, journal and open item; it cannot be edited or removed |
| Lineage | Source product and release, company identifier, batch, file hash, source identifier, voucher type, number and date |
| Filed-through marker | Per registration and return, and per deductor and statement: the last period filed outside the platform |
| Reporting state | A document in a period up to the filed-through marker is marked reported, filed outside, with its period, and shows the marker as the basis. Matched evidence of inclusion upgrades it to verified. A person may mark a missed item as not reported, and it then enters a return or correction once [review S5-51]; see [statutory sub-states](/core/documents/#statutory-sub-states) |
| Portal identifiers | Keep source references as reported, verify against issuer evidence and reuse confirmed references [review S5-51] |
| Exclusion | Return preparation, e-invoice, e-way bill and withholding statements skip imported documents marked reported outside, by origin and not by date alone, so nothing filed from the old system is filed again. A missed or unfiled item that a person marks enters the chosen return or correction route once, including an omission before the marker [review S5-51] |
| Unfiled period | [review S5-98] Include outstanding documents in preview. Default to the source before cut-over and this platform afterwards. A missing choice warns. Record the authorised filing route per obligation and retain one intent across route changes |
| Corrections | A credit note, debit note or amendment made here is a new document, reported normally, quoting the original number and date |
| Side effects | Import sends no invoice, reminder or payment, and raises no recurring bill |
| Locks | Imported periods are locked after commit |

The e-invoice portal treats supplier GSTIN, document type, number and financial year as one key and refuses a repeat (`M-MIG-055`). New number series therefore continue after the source's last number or use a prefix not used that year. This portal check is not relied on to stop re-reporting.

## Parallel run

Design decision: the parallel run comes before cut-over. The source remains the book of record, and the platform issues no legal document and files nothing.

| Item | Rule |
|---|---|
| Length | At least one month end; one full return cycle where GST or TDS is filed |
| Reload | Weekly; by source identifier, adding, changing and removing to match the source |
| Compare | Trial balance, party balances, open bills, stock, tax summaries |
| Exit | Two comparisons in a row with no unexplained difference, one of them at a month end |
| Short path | Any business may skip it at warn [review S5-46]; the skip and the person who decided are recorded |

The first period after cut-over is compared once more with the old system's last reports.

## What an agent may do

The [Onboarding agent](/ai/built-in-agents/) works at autonomy level 2 ([autonomy levels](/ai/agent-model/#autonomy-levels)).

| Without approval | Needs a person's approval | Never |
|---|---|---|
| Read files and use a read-only connection | Choose depth, cut-over date and filing system | Write to, alter or delete the source books |
| Detect structure and propose mappings | Accept mappings of suspense, miscellaneous, unmatched and new primary groups | Hold or type portal passwords or the source admin password |
| Run dry runs and reloads in the scratch ledger | Create or merge parties; set GSTINs and bank details | File a return or request an IRN for imported records |
| Compute tie-outs and explain differences | Post adjustments; accept a difference with outside evidence | Change an amount to make a check pass |
| Draft the migration report and the follow-up list | Commit, reverse a batch, set markers, locks and number series | Send messages to the customer's parties |

## First-week experience

| Day | What happens |
|---|---|
| 0 | Books live with opening position; bank feed or statement import connected; invoice template with the business's branding; e-invoice and e-way bill credentials linked if applicable |
| 1 to 3 | Intake agent begins reading bills in shadow mode; Bank agent proposes matches; the review queue teaches rules |
| 4 to 7 | First supplier-filing reconciliation; compliance calendar populated; CA invited with practice access |
| End of first period | Parallel-run comparison against the old system's reports; autonomy raised where accuracy is proven |

## Progressive disclosure

A sole trader sees invoices, bills, bank, and "what do I owe the government". Branches, dimensions, approvals, consolidation and budgets stay out of sight until the business turns on the capability or the platform notices it is needed (a second registration, a second user, a turnover threshold approaching). The default single-book experience and simplicity are on the "do not break" list from user research.

## Leaving

Export is the mirror of import: the full authorised dataset in an open format plus Tally-compatible files with a separate report of unsupported fields and totals [review S5-52], at any time, without a support ticket.

## Requirements

### Release scope

| ID | Requirement | Priority |
|---|---|---|
| MIG-01 | Tally masters and vouchers import with mapping, dry run and tie-out report | P0 |
| MIG-02 | Spreadsheet import workbook with validation and rejection log | P0 |
| MIG-03 | Opening balance and open-item onboarding for mid-year switches | P0 |
| MIG-04 | Preservation of source ids and numbers as external references | P0 |
| MIG-05 | Import from Zoho Books by API and from BUSY, Marg and Vyapar by file | P1 |
| MIG-06 | Bulk onboarding for practices | P1 |
| MIG-07 | Progressive disclosure driven by capabilities and detected need | P0 |

### Detailed requirements

| Id | Requirement | Basis |
|---|---|---|
| MIG-R-001 | The migration records depth, cut-over date, source product and release, and file hashes | Audit of what was moved |
| MIG-R-002 | Every load can be previewed in a scratch ledger that touches no book | MIG-01 |
| MIG-R-003 | Commit is one resumable, idempotent job with durable source identities independent of batch [review S5-50]; a rerun creates nothing twice | Ledger invariant K9 |
| MIG-R-004 | Every refused or excluded record appears in a downloadable rejection log with a reason | Tie-out of counts |
| MIG-R-005 | Source identifiers, names, numbers and dates are preserved and searchable | MIG-04 |
| MIG-R-006 | The Tally adapter reads XML masters and vouchers, and JSON where the release provides it | `M-MIG-005`, `M-MIG-013` |
| MIG-R-007 | A live source connection is read-only, names the company and is not exposed to an untrusted network | `M-MIG-010`, `M-MIG-012` |
| MIG-R-008 | [review S5-47] Missing cost centre or stock detail is a warning. Keep known financial amounts, flag unknown splits and quantities and seek detail. Use unassigned postings for unmapped accounts or missing required control references, with later linked reclassification. No invented quantity. Load a voucher lacking bill lines as on-account balances [review S5-89], with an exception [decision SWEEP-R4-15] | `M-MIG-007` |
| MIG-R-009 | Scratch reloads add, change and remove by source identifier, including deletions. Published history changes by linked entries [review S5-50] | `M-MIG-014`, `M-MIG-028` |
| MIG-R-010 | All 28 predefined Tally groups have a mapping; suspense, miscellaneous and new primary groups need a person | `M-MIG-001` |
| MIG-R-011 | Party ledgers become parties on control accounts, not separate accounts | Ledger invariant K6 |
| MIG-R-012 | Every source voucher type maps to a document type, is excluded with a reason or is rejected | Completeness |
| MIG-R-013 | Provisional, post-dated and cancelled vouchers never affect balances | `M-MIG-018`, `M-MIG-019` |
| MIG-R-014 | Bill references, on-account and advance amounts become open items and settlements without guessed matching | Open items |
| MIG-R-015 | Cost categories and centres become dimensions, and split amounts add to the source line | `M-MIG-025` |
| MIG-R-016 | Opening stock carries quantity and value by item, location and batch and ties to the stock accounts | MOD-INV-R-018 |
| MIG-R-017 | Registrations and party GSTINs are validated, and merges of companies or parties need approval | Master data |
| MIG-R-018 | A BUSY, Marg or Vyapar load is checked against that product's own trial balance, outstanding and stock figures | `M-MIG-031`, `M-MIG-035`, `M-MIG-050` |
| MIG-R-019 | The Zoho Books connector respects rate limits and resumes without duplication | `M-MIG-044` |
| MIG-R-020 | Voucher classes missing from a source export, such as receipts from a billing app, are stated before the load starts | `M-MIG-050` |
| MIG-R-021 | Trial balance, control accounts, open bills and stock accounts are compared to the paisa before commit. A difference puts the commit at level ask for a reason by default with an exception. Balance only the net opening residual as above [review S5-49] [decision SWEEP-R4-15] | Tie-outs |
| MIG-R-022 | GST and TDS balances are compared with returns, statements and challans by registration and section | Tie-outs |
| MIG-R-023 | Imported records carry a permanent origin mark and are excluded from portal submission of history. A person may mark a missed item as not reported, and it is then submitted once [review S5-51] | No double reporting |
| MIG-R-024 | Allow preparation with provisional coverage and a warning. Record approved markers and unresolved items separately [review S5-51] | No double reporting |
| MIG-R-025 | New number series cannot repeat a number used in the source in the same financial year | `M-MIG-055` |
| MIG-R-026 | Import triggers no message, payment, reminder or recurring bill | Side effects |
| MIG-R-027 | Imported periods are locked after commit, and later corrections are new entries | Ledger invariant K5 |
| MIG-R-028 | Source export files are retained with the migration and can be downloaded | `M-MIG-056` |
| MIG-R-029 | An agent prepares; a person approves commit, adjustments, accepted differences and party creation | Autonomy level 2 |
| MIG-R-030 | A migration batch can be reversed as a whole until live posting starts | Recovery |

## Not verified and open questions

| Not verified | What to do before build |
|---|---|
| Sub-group parents were read from Tally.ERP 9 help, not a TallyPrime page | Confirm on a sample company |
| The full TallyPrime voucher type list, including job work and payroll types | Read from a sample export |
| XML or JSON field names for opening bill breakups, cost allocations, and cancelled, optional and deleted states; ODBC field lists | Build fixtures from each supported release |
| BUSY XML layout, voucher types, default groups, material centre and batch export | Obtain sample exports with permission |
| Whether Marg's Tally export carries bill references, batches and opening balances; Marg Books differences | Test a sample |
| BUSY bill-by-bill outstanding export layout | Test a sample |
| Zoho Books batch and serial export, and payment-to-bill application in the backup | Test a trial organisation |
| Zoho export limits: the help page says 25,000 rows, and competitor claim `06-234` records 20,000 for sheet formats | Recheck; the adapter depends on neither |
| Vyapar export of receipts, payments, expenses, journals, opening balances and a party list | Test a sample |
| Portal ledger and statement downloads usable as tie-out evidence | Specify with the GST and withholding packs |

| Open question | Recommendation |
|---|---|
| How does imported history qualify for control accounts [decision CORE-8] [decision CORE-10] | Resolved under [K6 and K7](/core/ledger-kernel/#invariants). Classify by original effect, preserve required control detail and offer unassigned postings for missing references |
| Should FIFO layers be rebuilt from history | No in the first release; show the customer the difference in method |
| Is the second depth the right default | Yes; confirm with pilot users |
| May the platform write back to Tally during a parallel run | No; export for the customer to load, never write directly |

## Sources

Claim records are in the migration claims file and the competitor research claims file.

| Publisher | Pages used | Claims |
|---|---|---|
| Tally Solutions help | Groups, export and import, XML and JSON integration, vouchers, bills, cost centres, GST releases, data exceptions | `M-MIG-001` to `M-MIG-028`, `M-MIG-037`, `06-092` |
| BUSY help | Export and import questions | `M-MIG-029` to `M-MIG-034` |
| Marg help and price list | Tally export, Excel reports, opening balances | `M-MIG-035`, `M-MIG-036`, `M-MIG-038` to `M-MIG-041`, `06-025` |
| Zoho Books help and API | Export, backup, API, tags, locations | `M-MIG-042` to `M-MIG-049`, `06-234` |
| Vyapar | Tally export, reports, backup | `M-MIG-050` to `M-MIG-054`, `06-253` |
| NIC e-invoice portal and CGST Act as amended to 1 January 2022 | Duplicate IRN, retention | `M-MIG-055`, `M-MIG-056` |

## Open questions from review

[review S5-52] Which releases preserve stable source identities after a company split, restore or renumbering? Confirm using controlled exports with known duplicate-looking vouchers and cancellations.
