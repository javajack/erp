---
title: "Chart of accounts library"
description: "A role-based chart: 338 account roles with statutory mappings, equity sections for every entity type, and 22 industry overlays."
sidebar:
  order: 11
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

The chart of accounts is where configurability and comparability pull against each other. The platform resolves it with **roles**: every account carries a stable role code that engines and reports use, while names, numbers and groupings stay free for the business to change.

## Structure

~~~mermaid
flowchart TB
  T[Template library] --> B[Base chart<br/>338 account roles]
  B --> E[Entity-type equity section<br/>proprietor, partnership, LLP,<br/>company, trust, society]
  B --> I[Industry overlay<br/>22 presets]
  E & I --> C[Entity's chart]
  C --> R[Role codes drive<br/>posting rules, tax, statements]
  C --> N[Names, numbers, groups<br/>free to rename and regroup]
  G[Group chart] -.mapping.-> C
~~~

| Element | Rule |
|---|---|
| Account types | Asset, liability, equity or fund, income, expense. Fixed |
| Role code | Stable identifier of what the account is *for*. Posting rules and account determination refer to roles, never to account numbers or names |
| Group accounts | Non-posting; any depth; drive presentation |
| Normal balance | Debit or credit; contra accounts are marked. A balance on the "wrong" side is reported, not hidden. An account may also set a required side, checked at level warn (see [Required balance side](#required-balance-side)) [decision SWEEP-R3-4] |
| Control accounts | Receivable, payable and tax controls accept postings from their sub-ledgers and from manual journals [gap GD-B-018]. A manual journal may post to any control account. Receivable, payable and tax control accounts keep their existing conditions: the special permission, the party or tax registration, and on receivable and payable accounts a bill reference. Every other control account (bank, employee, fixed asset, accrual, clearing, till, voucher, loyalty, work in progress per order) accepts a manual journal line with a warning and a reason, at level ask for a reason by default. The override is recorded and shown on the exception list. An amount not tagged with its party, asset or other reference is an unallocated item (an amount not yet assigned) on that account's reconciliation until someone assigns it. Inventory accounts follow their own manual journal rule [decision CORE-10]. A [manual journal](/workflows/journals-and-adjustments/#manual-journal) line on a bank ledger, and payroll and other events that post to it, appear as book entries to be matched in reconciliation [decision CORE-10] |
| Unassigned postings account | Every chart has one. When a posting rule cannot resolve an account, the line posts there and an exception (an item on a list that someone must look at and clear) is raised. The event is not refused. Its role code is `unassigned_postings`. It is a balance sheet account. Its account type is liability, the type the chart uses for other current liabilities. It is presented under other current liabilities, and under other current assets when its balance is a debit. A journal difference above the round-off bound may also be placed on it, when the user chooses that and gives a reason [decision SWEEP-R3-9]. It is a system account created with every chart in addition to the library rows, so the library count does not change. Rule 1 below holds for it [decision CORE-15] |
| Statement mapping | Each role has a default line in each statutory format; current or non-current is decided at reporting date using the reporting pack, operating cycle, maturity, restrictions and settlement rights [review S1-83] |
| Dimensions | Party, branch, registration, tax component, cost centre and project are **dimensions on lines**, not separate accounts. One "Output CGST" account serves every registration |
| Numbering | Optional. Trim numbers and warn on duplicates. Offer a distinct code or retain an import alias with explicit ID selection [gap GL-A-041] [review S1-84] |
| Languages | Display names per language; the role code is language-neutral |
| Sharing | A group may share one chart across entities or map each entity's chart to a group chart for consolidation |
| Enablement | A new business starts with the 40 to 70 accounts its entity type and industry need; the rest of the library is available on demand, and agents propose additions when a transaction needs one |

### Rules the chart enforces

1. Every posting account has exactly one type and one role (a custom account takes the role of the library account it specialises, or a declared "custom" role in an allowed group).
2. An account with history may change type. The effect on the reports is shown first and a reason is asked for. Posted journals are not changed; reports show the account under its new class and note the change date [decision CORE-6]. It can also be renamed, regrouped, or closed to new postings. A control, tax, bank, fixed-asset or inventory account that has posted lines, or stock movements mapped to it, also keeps its sub-type: preserve historical classifications and signed views. Create a successor for incompatible future use. [gap GL-A-046] [review S1-84]
3. Deleting is allowed only with no postings (reversed ones count) and no child accounts; otherwise deactivate. [gap GL-A-042]
4. For inventory values, choose **one** of periodic (purchases and change in stock) or perpetual (cost of goods sold from the [inventory module](/modules/inventory/) or the valuation feed) presentation. The two routes are never summed. Perpetual is the default. An entity may choose periodic, also when it runs the [inventory module](/modules/inventory/); quantities are tracked either way [decision INV-7]. See [Inventory accounts](#inventory-accounts).
5. [review S1-84] Compare both allowance methods in preview. Apply one measured loss per exposure and post only the change.
6. A suspense balance does not stop the close. A balance on the unassigned postings account or on the opening-balance difference account is a check at [period close](/workflows/period-close/), at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list [decision CORE-15]
7. Translation and other comprehensive income reserves, inventory changes and reconciliation differences may carry either sign.
8. The exchange gain or loss accounts, realised and unrealised, must be in the entity's functional currency. If a posting needs one that is not set, or one whose currency differs, the line posts to the unassigned postings account and an exception is raised, naming the account and the required currency; the posting is not refused [decision CORE-15] [decision SWEEP-R3-10]. [gap GL-C-052]
9. [review S1-84] Warn before deactivating a referenced account or converting it to a group. List dependencies and offer atomic remapping or unassigned fallback. Keep historical leaves. [gap GL-A-043]

## Entity-type equity sections

| Entity | Equity or fund accounts enabled | Year-end transfer |
|---|---|---|
| Sole proprietor | Proprietor capital; drawings | Profit to capital; drawings closed to capital |
| Hindu undivided family | Family capital; withdrawals | As above |
| Partnership | Fixed capital and current account per partner (or fluctuating capital); drawings; partner remuneration and interest as expense roles | Appropriation by deed to current accounts |
| LLP | Contribution and current account per partner | Appropriation by agreement |
| Company | Share capital by class; calls unpaid; application money pending allotment; securities premium; capital, general and redemption reserves; option reserve; revaluation surplus; retained earnings | Profit to retained earnings; dividends on declaration |
| Section 8 company, trust, society | Corpus; general, designated and restricted funds | Surplus to general fund; restricted balances carried by fund |
| Co-operative | Member capital; statutory reserve; unforeseen-loss reserve | Statutory appropriations by rule |
| Foreign branch or liaison office | Head-office funding account | Balance carried |

The account that receives the year-end transfer must be a posting account of the entity, of type liability or equity, and in the functional currency. Default to equity and warn on a liability destination. Use unassigned with an exception if unresolved. If it is frozen, a holder of the override role or of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may run the closing. If it is deactivated, running the closing is a check at level ask for a reason. A reversal of the closing always posts. [decision SWEEP-R3-5] [gap GL-A-031] [review S1-84]

Per-owner balances are kept through the party dimension on owner accounts, so ten partners do not need ten sets of accounts.

## Master library

The library below is a **proposed starter set** produced in the research: one row per selectable posting role with its suggested statutory mapping. Names are suggestions; mappings for leases, shares, deferred tax, funds and related parties need review against the entity's instruments and policies before use.

[review S1-82] Keep the full alphanumeric code as a string. Separate posting role, account ID and library classification. Version each binding by entity, book, currency, registration and declared selectors. Several leaves may specialise one classification. In preview list unmapped, ambiguous and incompatible legs. Unresolved postings use unassigned. Create these bindings as needed. Specialised and system leaves are outside the starter count.

| Posting role | Suggested binding | Reconcile by |
|---|---|---|
| receivable, payable | A017 or A018, L122 to L125 | Party, currency and bill with dated enterprise class |
| output_tax.cgst, input_tax.cgst | L146, A043 | Registration and component. Add RCM leaves including UTGST and cess as needed |
| tds_payable | L155 to L157 | Deductor, category, year and obligation |
| round_off, conversion_rounding | X310 debit or R245 credit | Document and reason |
| opening_difference, closing_result | Temporary balance sheet bridge and equity clearing respectively | Import or close ID |
| supplier_claim, supplier_return_clearing | Separate other receivables | Principal, claim and bill share |
| loyalty_liability, loyalty_deferral | Contract liability and contra revenue or expense | Award lot |
| commission_payable, expense_accrual | Separate liabilities | Party and accrual period |
| charge_clearing, production_variance | Cost clearing and X320 specialisation | Receipt lot or order |
| collector_cash, cash_short_over | A003 by custodian and separate variance leaves | Shift and handover |
| FX gain and loss | Separate realised and unrealised leaves under R241 and X303 | Exposure and settlement or run |
| client_money, client_payable | Restricted bank and liability controls | Client and matter. Ask for a reason on a shortfall |

[review S1-87] The five library tables are searchable under their account class headings.

### Asset (127)




| Role code | Sub-group | Account | Normal | Schedule III, Division I | Schedule III, Division II |
|---|---|---|---|---|---|
| `A001` | Liquidity | Main till | Dr | Cash & equivalents | Cash & equivalents |
| `A002` | Liquidity | Petty cash | Dr | Cash & equivalents | Cash & equivalents |
| `A003` | Liquidity | Undeposited cash | Dr | Cash & equivalents | Cash & equivalents |
| `A004` | Liquidity | Current bank | Dr | Cash & equivalents | Cash & equivalents |
| `A005` | Liquidity | Foreign currency demand bank | Dr | Cash & equivalents | Cash & equivalents |
| `A006` | Liquidity | Qualifying cash equivalent | Dr | Cash & equivalents | Cash & equivalents |
| `A007` | Restricted deposits | Dividend bank | Dr | Cash & equivalents / other assets | Other bank balances / financial assets |
| `A008` | Restricted deposits | Margin deposit | Dr | Cash & equivalents / other assets | Other bank balances / financial assets |
| `A009` | Restricted deposits | Restricted term deposit | Dr | Cash & equivalents / other assets | Other bank balances / financial assets |
| `A010` | Clearing | Card settlement | Dr | Other current assets | Other financial assets |
| `A011` | Clearing | UPI settlement | Dr | Other current assets | Other financial assets |
| `A012` | Clearing | Marketplace settlement | Dr | Other current assets | Other financial assets |
| `A013` | Clearing | Aggregator settlement | Dr | Other current assets | Other financial assets |
| `A014` | Clearing | Payment gateway reserve | Dr | Other current assets | Other financial assets |
| `A015` | Clearing | Cheque in collection | Dr | Other current assets | Other financial assets |
| `A016` | Clearing | Cash in transit | Dr | Other current assets | Other financial assets |
| `A017` | Trade | Domestic customers | Dr | Trade receivables | Financial assets → trade receivables |
| `A018` | Trade | Export customers | Dr | Trade receivables | Financial assets → trade receivables |
| `A019` | Trade | Group trade receivables | Dr | Trade receivables | Financial assets → trade receivables |
| `A020` | Trade | Government customers | Dr | Trade receivables | Financial assets → trade receivables |
| `A021` | Trade | Insurer claims billed | Dr | Trade receivables | Financial assets → trade receivables |
| `A022` | Trade | Unconditional retention | Dr | Trade receivables | Financial assets → trade receivables |
| `A023` | Trade | Doubtful debt allowance | Cr | Trade receivables | Financial assets → trade receivables |
| `A024` | Trade | Expected credit loss allowance | Cr | Trade receivables | Financial assets → trade receivables |
| `A025` | Contract | Unbilled conditional rights | Dr | Other current assets | Other current assets / separate contract line |
| `A026` | Contract | Conditional retention | Dr | Other current assets | Other current assets / separate contract line |
| `A027` | Contract | Accrued service revenue | Dr | Other current assets | Other current assets / separate contract line |
| `A028` | Advances | Stock advances | Dr | Short-term loans & advances | Other current assets |
| `A029` | Advances | Service advances | Dr | Short-term loans & advances | Other current assets |
| `A030` | Advances | Travel float | Dr | Short-term loans & advances | Other current assets |
| `A031` | Advances | Expense advances | Dr | Short-term loans & advances | Other current assets |
| `A032` | Prepayments | Prepaid insurance | Dr | Other current assets | Other current assets |
| `A033` | Prepayments | Prepaid rent | Dr | Other current assets | Other current assets |
| `A034` | Prepayments | Prepaid software | Dr | Other current assets | Other current assets |
| `A035` | Prepayments | Deferred service costs | Dr | Other current assets | Other current assets |
| `A036` | Lending | Staff loans | Dr | Short-term loans & advances | Financial assets → loans |
| `A037` | Lending | Group loans current | Dr | Short-term loans & advances | Financial assets → loans |
| `A038` | Deposits | Rental security | Dr | Other non-current assets | Other financial assets NC |
| `A039` | Deposits | Utility security | Dr | Other non-current assets | Other financial assets NC |
| `A040` | Deposits | Tender deposit | Dr | Other non-current assets | Other financial assets NC |
| `A041` | Group | Due from affiliates | Dr | Other current assets | Other financial assets |
| `A042` | Group | Recharge receivable | Dr | Other current assets | Other financial assets |
| `A043` | Tax credits | Input CGST | Dr | Other current assets | Other current assets |
| `A044` | Tax credits | Input SGST | Dr | Other current assets | Other current assets |
| `A045` | Tax credits | Input UTGST | Dr | Other current assets | Other current assets |
| `A046` | Tax credits | Input IGST | Dr | Other current assets | Other current assets |
| `A047` | Tax credits | Input cess | Dr | Other current assets | Other current assets |
| `A048` | Tax credits | Invoice credit pending | Dr | Other current assets | Other current assets |
| `A049` | Tax credits | RCM tax pending | Dr | Other current assets | Other current assets |
| `A050` | Tax credits | Reclaimable ITC reversal | Dr | Other current assets | Other current assets |
| `A051` | Tax credits | GST cash balance | Dr | Other current assets | Other current assets |
| `A052` | Tax credits | GST refund claim | Dr | Other current assets | Other current assets |
| `A053` | Tax credits | GST operator TCS receivable | Dr | Other current assets | Other current assets |
| `A054` | Income tax | TDS suffered | Dr | Short-term loans & advances / net tax | Current tax assets net |
| `A055` | Income tax | Income tax TCS suffered | Dr | Short-term loans & advances / net tax | Current tax assets net |
| `A056` | Income tax | Advance tax | Dr | Short-term loans & advances / net tax | Current tax assets net |
| `A057` | Income tax | Current tax refund | Dr | Short-term loans & advances / net tax | Current tax assets net |
| `A058` | Deferred tax | Deductible differences | Dr | Deferred tax assets net | Deferred tax assets net |
| `A059` | Deferred tax | Recognised loss DTA | Dr | Deferred tax assets net | Deferred tax assets net |
| `A060` | Goods | Trading stock | Dr | Inventories | Inventories |
| `A061` | Goods | Goods in transit owned | Dr | Inventories | Inventories |
| `A062` | Goods | Consignment stock owned | Dr | Inventories | Inventories |
| `A063` | Goods | Stock at job worker | Dr | Inventories | Inventories |
| `A064` | Goods | Raw materials | Dr | Inventories | Inventories |
| `A065` | Goods | Packaging | Dr | Inventories | Inventories |
| `A066` | Goods | Stores and spares | Dr | Inventories | Inventories |
| `A067` | Goods | Fuel stock | Dr | Inventories | Inventories |
| `A068` | Goods | Components | Dr | Inventories | Inventories |
| `A069` | Goods | Production WIP | Dr | Inventories | Inventories |
| `A070` | Goods | Finished goods | Dr | Inventories | Inventories |
| `A071` | Goods | By-products | Dr | Inventories | Inventories |
| `A072` | Goods | Scrap held for sale | Dr | Inventories | Inventories |
| `A073` | Goods | Project stock | Dr | Inventories | Inventories |
| `A074` | Goods | Kitchen supplies | Dr | Inventories | Inventories |
| `A075` | Goods | Pharmacy stock | Dr | Inventories | Inventories |
| `A076` | Goods | Bullion | Dr | Inventories | Inventories |
| `A077` | Goods | Finished jewellery | Dr | Inventories | Inventories |
| `A078` | Goods | NRV allowance | Cr | Inventories | Inventories |
| `A079` | Goods | Obsolescence allowance | Cr | Inventories | Inventories |
| `A080` | PPE | Freehold land | Dr | PPE | PPE |
| `A081` | PPE | Buildings | Dr | PPE | PPE |
| `A082` | PPE | Plant | Dr | PPE | PPE |
| `A083` | PPE | Equipment | Dr | PPE | PPE |
| `A084` | PPE | Tools | Dr | PPE | PPE |
| `A085` | PPE | Furniture | Dr | PPE | PPE |
| `A086` | PPE | Computers | Dr | PPE | PPE |
| `A087` | PPE | Electrical installations | Dr | PPE | PPE |
| `A088` | PPE | Vehicles | Dr | PPE | PPE |
| `A089` | PPE | Medical equipment | Dr | PPE | PPE |
| `A090` | PPE | Leasehold improvements | Dr | PPE | PPE |
| `A091` | PPE | Component replacements | Dr | PPE | PPE |
| `A092` | PPE | Accumulated depreciation buildings | Cr | PPE | PPE |
| `A093` | PPE | Accumulated depreciation plant | Cr | PPE | PPE |
| `A094` | PPE | Accumulated depreciation equipment | Cr | PPE | PPE |
| `A095` | PPE | Accumulated depreciation vehicles | Cr | PPE | PPE |
| `A096` | PPE | Accumulated impairment PPE | Cr | PPE | PPE |
| `A097` | Build | Factory construction | Dr | Capital work-in-progress | Capital work-in-progress |
| `A098` | Build | Plant installation | Dr | Capital work-in-progress | Capital work-in-progress |
| `A099` | Build | Eligible borrowing costs capitalised during construction | Dr | Capital work-in-progress | Capital work-in-progress |
| `A100` | Build | Fit-out pending use | Dr | Capital work-in-progress | Capital work-in-progress |
| `A101` | Build | Capital advances | Dr | Long-term loans & advances | Other NC assets |
| `A102` | Right of use | Building ROU | Dr | Finance lease class if applicable | Relevant PPE / ROU note |
| `A103` | Right of use | Equipment ROU | Dr | Finance lease class if applicable | Relevant PPE / ROU note |
| `A104` | Right of use | Accumulated ROU depreciation | Cr | Finance lease class if applicable | Relevant PPE / ROU note |
| `A105` | Intangible | Purchased software | Dr | Intangible assets | Other intangible assets |
| `A106` | Intangible | Patents | Dr | Intangible assets | Other intangible assets |
| `A107` | Intangible | Franchise rights | Dr | Intangible assets | Other intangible assets |
| `A108` | Intangible | Capitalised development | Dr | Intangible assets | Other intangible assets |
| `A109` | Intangible | Licences | Dr | Intangible assets | Other intangible assets |
| `A110` | Intangible | Accumulated amortisation | Cr | Intangible assets | Other intangible assets |
| `A111` | Intangible | Intangible impairment | Cr | Intangible assets | Other intangible assets |
| `A112` | Intangible | Acquired goodwill | Dr | Intangible assets | Goodwill |
| `A113` | Build | Eligible software development in progress | Dr | Intangibles under development | Intangibles under development |
| `A114` | Investing | Investment building | Dr | Non-current investments | Investment property |
| `A115` | Investing | Subsidiary shares | Dr | Non-current investments | Financial assets → investments NC |
| `A116` | Investing | Associate shares | Dr | Non-current investments | Financial assets → investments NC |
| `A117` | Investing | Long bonds | Dr | Non-current investments | Financial assets → investments NC |
| `A118` | Investing | Liquid investments | Dr | Current investments | Financial assets → investments current |
| `A119` | Investing | Treasury investments | Dr | Current investments | Financial assets → investments current |
| `A120` | Lending | Loans to subsidiaries | Dr | Long-term loans & advances | Financial assets → loans NC |
| `A121` | Lending | Other long-term loans | Dr | Long-term loans & advances | Financial assets → loans NC |
| `A316` | Internal | Due from branch | Dr | Eliminate | Eliminate |
| `A317` | Internal | Stock transfer bridge | Dr | Eliminate | Eliminate |
| `A318` | Goods | Stock on approval | Dr | Inventories | Inventories |
| `A319` | Tax credits | GST TDS receivable | Dr | Other current assets | Other current assets |
| `A320` | Trade | Customer outlays recoverable | Dr | Other current assets | Other financial assets |
| `A321` | Tax credits | Distributable input tax | Dr | Other current assets | Other current assets |



### Liability (71)




| Role code | Sub-group | Account | Normal | Schedule III, Division I | Schedule III, Division II |
|---|---|---|---|---|---|
| `L122` | Trade | Micro suppliers | Cr | Trade payables | Financial liabilities → trade payables |
| `L123` | Trade | Small suppliers | Cr | Trade payables | Financial liabilities → trade payables |
| `L124` | Trade | Other suppliers | Cr | Trade payables | Financial liabilities → trade payables |
| `L125` | Trade | Import creditors | Cr | Trade payables | Financial liabilities → trade payables |
| `L126` | Trade | Group trade payables | Cr | Trade payables | Financial liabilities → trade payables |
| `L127` | Trade | Subcontract retention payable | Cr | Trade payables | Financial liabilities → trade payables |
| `L128` | Trade | Unbilled trade goods received | Cr | Trade payables | Financial liabilities → trade payables |
| `L129` | Settlement | Staff claims payable | Cr | Other current liabilities | Other financial liabilities |
| `L130` | Settlement | Salary payable | Cr | Other current liabilities | Other financial liabilities |
| `L131` | Settlement | Bonus payable | Cr | Other current liabilities | Other financial liabilities |
| `L132` | Settlement | Interest payable | Cr | Other current liabilities | Other financial liabilities |
| `L133` | Settlement | Capital creditors | Cr | Other current liabilities | Other financial liabilities |
| `L134` | Settlement | Card payable | Cr | Other current liabilities | Other financial liabilities |
| `L135` | Settlement | Dividend payable | Cr | Other current liabilities | Other financial liabilities |
| `L136` | Settlement | Agent principal payable | Cr | Other current liabilities | Other financial liabilities |
| `L137` | Settlement | Group recharge payable | Cr | Other current liabilities | Other financial liabilities |
| `L138` | Settlement | Refundable cash deposits | Cr | Other current liabilities | Other financial liabilities |
| `L139` | Contract | Customer advances | Cr | Other current liabilities | Other current liabilities / contract line |
| `L140` | Contract | Deferred subscriptions | Cr | Other current liabilities | Other current liabilities / contract line |
| `L141` | Contract | Deferred support | Cr | Other current liabilities | Other current liabilities / contract line |
| `L142` | Contract | Room deposits against stay | Cr | Other current liabilities | Other current liabilities / contract line |
| `L143` | Contract | Unperformed training | Cr | Other current liabilities | Other current liabilities / contract line |
| `L144` | Contract | Advance franchise services | Cr | Other current liabilities | Other current liabilities / contract line |
| `L145` | Contract | Refund liability | Cr | Other current liabilities | Other current liabilities / contract line |
| `L146` | Tax output | Output CGST | Cr | Other current liabilities | Other current liabilities |
| `L147` | Tax output | Output SGST | Cr | Other current liabilities | Other current liabilities |
| `L148` | Tax output | Output UTGST | Cr | Other current liabilities | Other current liabilities |
| `L149` | Tax output | Output IGST | Cr | Other current liabilities | Other current liabilities |
| `L150` | Tax output | Output cess | Cr | Other current liabilities | Other current liabilities |
| `L151` | Tax output | RCM CGST due | Cr | Other current liabilities | Other current liabilities |
| `L152` | Tax output | RCM SGST due | Cr | Other current liabilities | Other current liabilities |
| `L153` | Tax output | RCM IGST due | Cr | Other current liabilities | Other current liabilities |
| `L154` | Tax output | GST net payable | Cr | Other current liabilities | Other current liabilities |
| `L155` | Statutory | Vendor TDS payable | Cr | Other current liabilities | Other current liabilities |
| `L156` | Statutory | Partner TDS payable | Cr | Other current liabilities | Other current liabilities |
| `L157` | Statutory | Salary TDS payable | Cr | Other current liabilities | Other current liabilities |
| `L158` | Statutory | Income tax TCS payable | Cr | Other current liabilities | Other current liabilities |
| `L159` | Statutory | Operator GST TCS payable | Cr | Other current liabilities | Other current liabilities |
| `L160` | Statutory | PF payable | Cr | Other current liabilities | Other current liabilities |
| `L161` | Statutory | ESI payable | Cr | Other current liabilities | Other current liabilities |
| `L162` | Statutory | Professional tax payable | Cr | Other current liabilities | Other current liabilities |
| `L163` | Statutory | Other deductions payable | Cr | Other current liabilities | Other current liabilities |
| `L164` | Tax | Current income tax payable | Cr | Short-term provisions | Current tax liabilities net |
| `L165` | Tax | Taxable differences | Cr | Deferred tax liabilities net | Deferred tax liabilities net |
| `L166` | Finance | Bank OD | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| `L167` | Finance | Cash credit | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| `L168` | Finance | Working capital loan | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| `L169` | Finance | Term debt current maturity | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| `L170` | Finance | Short-term related party debt | Cr | Short-term borrowings | Financial liabilities → borrowings current |
| `L171` | Finance | Bank term debt | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| `L172` | Finance | Vehicle finance | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| `L173` | Finance | Director loan long-term | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| `L174` | Finance | Debentures | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| `L175` | Finance | Partner loan if debt | Cr | Long-term borrowings | Financial liabilities → borrowings NC |
| `L176` | Finance | Lease current maturity | Cr | Other current liabilities | Lease liabilities current |
| `L177` | Finance | Lease obligation long-term | Cr | Long-term borrowings | Lease liabilities NC |
| `L178` | Provisions | Warranty provision | Cr | Short-term provisions | Provisions current |
| `L179` | Provisions | Short leave provision | Cr | Short-term provisions | Provisions current |
| `L180` | Provisions | Loss contract provision | Cr | Short-term provisions | Provisions current |
| `L181` | Provisions | Claims provision | Cr | Short-term provisions | Provisions current |
| `L182` | Provisions | Gratuity provision | Cr | Long-term provisions | Provisions NC |
| `L183` | Provisions | Restoration provision | Cr | Long-term provisions | Provisions NC |
| `L184` | Provisions | Long leave provision | Cr | Long-term provisions | Provisions NC |
| `L185` | Deferred | Deferred asset grant | Cr | Other long-term liabilities | Other NC liabilities |
| `L186` | Deferred | Long-term deferred income | Cr | Other long-term liabilities | Other NC liabilities |
| `L318` | Internal | Due to branch | Cr | Eliminate | Eliminate |
| `L319` | Contract | Voucher liability | Cr | Other current liabilities | Other current liabilities / contract line |
| `L320` | Tax output | Composition levy payable | Cr | Other current liabilities | Other current liabilities |
| `L321` | Settlement | Unidentified receipts | Cr | Other current liabilities | Other financial liabilities |
| `L322` | Settlement | Customs clearing | Cr | Other current liabilities | Other current liabilities |
| `L323` | Statutory | Filing fees payable | Cr | Other current liabilities | Other current liabilities |



### Equity / fund (29)




| Role code | Sub-group | Account | Normal | Schedule III, Division I | Schedule III, Division II |
|---|---|---|---|---|---|
| `E187` | Issued | Called-up equity capital before calls unpaid | Cr | Share capital | Equity share capital |
| `E188` | Issued | Calls unpaid against called-up capital | Dr | Share capital | Equity share capital |
| `E189` | Pending | Non-refundable qualifying applications | Cr | Share application pending allotment | Other equity if qualified |
| `E190` | Reserves | Securities premium | Cr | Reserves & surplus | Other equity |
| `E191` | Reserves | Capital reserve | Cr | Reserves & surplus | Other equity |
| `E192` | Reserves | General reserve | Cr | Reserves & surplus | Other equity |
| `E193` | Reserves | Capital redemption reserve | Cr | Reserves & surplus | Other equity |
| `E194` | Reserves | Option reserve | Cr | Reserves & surplus | Other equity |
| `E195` | Reserves | Revaluation surplus | Cr | Reserves & surplus | Other equity |
| `E196` | Reserves | Retained earnings | Cr | Reserves & surplus | Other equity |
| `E197` | Reserves | Foreign translation reserve | Cr | Reserves & surplus | Other equity |
| `E198` | OCI | Defined benefit remeasurement reserve | Cr | Review under AS | Other equity |
| `E199` | OCI | FVOCI reserve | Cr | Review under AS | Other equity |
| `E200` | Owners | Proprietor capital | Cr | Local only | Local only |
| `E201` | Owners | HUF capital | Cr | Local only | Local only |
| `E202` | Owners | Partner fixed capital | Cr | Local only | Local only |
| `E203` | Owners | Partner current credit | Cr | Local only | Local only |
| `E204` | Owners | LLP contribution | Cr | Local only | Local only |
| `E205` | Owners | Member capital | Cr | Local only | Local only |
| `E206` | Owners | Head office funding | Cr | Local only | Local only |
| `E207` | Owners | Proprietor drawings | Dr | Local only | Local only |
| `E208` | Owners | HUF withdrawals | Dr | Local only | Local only |
| `E209` | Owners | Partner drawings | Dr | Local only | Local only |
| `E210` | Funds | Corpus | Cr | Local / restricted use note | Local / restricted use note |
| `E211` | Funds | General fund | Cr | Local / restricted use note | Local / restricted use note |
| `E212` | Funds | Designated fund | Cr | Local / restricted use note | Local / restricted use note |
| `E213` | Funds | Restricted programme fund | Cr | Local / restricted use note | Local / restricted use note |
| `E214` | Funds | Cooperative reserve | Cr | Local / restricted use note | Local / restricted use note |
| `E215` | Funds | Unforeseen loss reserve | Cr | Local / restricted use note | Local / restricted use note |



### Income (35)




| Role code | Sub-group | Account | Normal | Schedule III, Division I | Schedule III, Division II |
|---|---|---|---|---|---|
| `R216` | Goods | Wholesale sales | Cr | Revenue from operations | Revenue from operations |
| `R217` | Goods | Retail sales | Cr | Revenue from operations | Revenue from operations |
| `R218` | Goods | Exports | Cr | Revenue from operations | Revenue from operations |
| `R219` | Goods | Manufactured sales | Cr | Revenue from operations | Revenue from operations |
| `R220` | Goods | Medicine sales | Cr | Revenue from operations | Revenue from operations |
| `R221` | Goods | Jewellery sales | Cr | Revenue from operations | Revenue from operations |
| `R222` | Services | Consulting fees | Cr | Revenue from operations | Revenue from operations |
| `R223` | Services | Subscription revenue | Cr | Revenue from operations | Revenue from operations |
| `R224` | Services | Implementation fees | Cr | Revenue from operations | Revenue from operations |
| `R225` | Services | Royalty income | Cr | Revenue from operations | Revenue from operations |
| `R226` | Services | Room income | Cr | Revenue from operations | Revenue from operations |
| `R227` | Services | Food and beverage income | Cr | Revenue from operations | Revenue from operations |
| `R228` | Services | Other hotel operations | Cr | Revenue from operations | Revenue from operations |
| `R229` | Services | Contract revenue | Cr | Revenue from operations | Revenue from operations |
| `R230` | Services | Job work fees | Cr | Revenue from operations | Revenue from operations |
| `R231` | Services | Freight revenue | Cr | Revenue from operations | Revenue from operations |
| `R232` | Services | Clinical income | Cr | Revenue from operations | Revenue from operations |
| `R233` | Services | Tuition income | Cr | Revenue from operations | Revenue from operations |
| `R234` | Services | Agency commission | Cr | Revenue from operations | Revenue from operations |
| `R235` | Deductions | Sales returns | Dr | Revenue from operations | Revenue from operations |
| `R236` | Deductions | Trade discounts | Dr | Revenue from operations | Revenue from operations |
| `R237` | Deductions | Rebates | Dr | Revenue from operations | Revenue from operations |
| `R327` | Deductions | Sales allowances | Dr | Revenue from operations | Revenue from operations |
| `R238` | Incidental | Interest income | Cr | Other income | Other income |
| `R239` | Incidental | Dividend income | Cr | Other income | Other income |
| `R240` | Incidental | Disposal gain | Cr | Other income | Other income |
| `R241` | Incidental | FX gain | Cr | Other income | Other income |
| `R242` | Incidental | Grant release | Cr | Other income | Other income |
| `R243` | Incidental | Miscellaneous income | Cr | Other income | Other income |
| `R244` | Incidental | Bad debt recovery | Cr | Other income | Other income |
| `R245` | Incidental | Round-off gain | Cr | Other income | Other income |
| `R246` | Support | Unrestricted donations | Cr | Local income & expenditure | Local income & expenditure |
| `R247` | Support | Programme grant release | Cr | Local income & expenditure | Local income & expenditure |
| `R248` | Incidental | Voucher breakage income | Cr | Other income | Other income |
| `R249` | Incidental | Late-fee income | Cr | Other income | Other income |



`R327` sales allowances is a contra-revenue role (it reduces revenue). The part of a refund above what was paid and not yet refunded posts to it under [`J228`](/core/posting-rule-catalogue/). [decision SWEEP-R1-13]

### Expense (76)




| Role code | Sub-group | Account | Normal | Schedule III, Division I | Schedule III, Division II |
|---|---|---|---|---|---|
| `X248` | Production | Raw materials used | Dr | Materials consumed | Materials consumed |
| `X249` | Production | Components consumed | Dr | Materials consumed | Materials consumed |
| `X250` | Production | Packing consumed | Dr | Materials consumed | Materials consumed |
| `X251` | Trading | Goods purchases | Dr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| `X252` | Trading | Inward trading freight | Dr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| `X253` | Trading | Purchase returns | Cr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| `X254` | Trading | Vendor rebates | Cr | Purchases of stock-in-trade | Purchases of stock-in-trade |
| `X255` | Inventory | WIP change | Dr | Changes in inventories | Changes in inventories |
| `X256` | Inventory | Finished goods change | Dr | Changes in inventories | Changes in inventories |
| `X257` | Inventory | Trading inventory change | Dr | Changes in inventories | Changes in inventories |
| `X258` | Workforce | Basic pay | Dr | Employee benefits | Employee benefits |
| `X259` | Workforce | Allowances | Dr | Employee benefits | Employee benefits |
| `X260` | Workforce | Employer PF | Dr | Employee benefits | Employee benefits |
| `X261` | Workforce | Employer ESI | Dr | Employee benefits | Employee benefits |
| `X262` | Workforce | Bonus | Dr | Employee benefits | Employee benefits |
| `X263` | Workforce | Leave cost | Dr | Employee benefits | Employee benefits |
| `X264` | Workforce | Gratuity cost | Dr | Employee benefits | Employee benefits |
| `X265` | Workforce | Equity-settled compensation | Dr | Employee benefits | Employee benefits |
| `X266` | Workforce | Staff welfare | Dr | Employee benefits | Employee benefits |
| `X267` | Borrowing | Term loan interest | Dr | Finance costs | Finance costs |
| `X268` | Borrowing | OD interest | Dr | Finance costs | Finance costs |
| `X269` | Borrowing | Lease interest | Dr | Finance costs | Finance costs |
| `X270` | Borrowing | Other borrowing costs | Dr | Finance costs | Finance costs |
| `X271` | Consumption | Plant depreciation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X272` | Consumption | Computer depreciation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X273` | Consumption | Vehicle depreciation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X274` | Consumption | Building depreciation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X275` | Consumption | ROU depreciation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X276` | Consumption | Software amortisation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X277` | Consumption | Rights amortisation | Dr | Depreciation & amortisation | Depreciation & amortisation |
| `X278` | Operations | Subcontract costs | Dr | Other expenses | Other expenses |
| `X279` | Operations | Job work charges | Dr | Other expenses | Other expenses |
| `X280` | Operations | Factory power | Dr | Other expenses | Other expenses |
| `X281` | Operations | Repairs | Dr | Other expenses | Other expenses |
| `X282` | Operations | Unabsorbed overhead | Dr | Other expenses | Other expenses |
| `X283` | Operations | Abnormal waste | Dr | Other expenses | Other expenses |
| `X284` | Operations | Stock write-down | Dr | Other expenses | Other expenses |
| `X285` | Operations | Expiry loss | Dr | Other expenses | Other expenses |
| `X286` | Operations | Freight outward | Dr | Other expenses | Other expenses |
| `X287` | Operations | Delivery expense | Dr | Other expenses | Other expenses |
| `X288` | Operations | Aggregator commission | Dr | Other expenses | Other expenses |
| `X289` | Operations | Gateway fees | Dr | Other expenses | Other expenses |
| `X290` | Operations | Marketplace commission | Dr | Other expenses | Other expenses |
| `X291` | Operations | Franchise royalty | Dr | Other expenses | Other expenses |
| `X292` | Operations | Rent | Dr | Other expenses | Other expenses |
| `X293` | Operations | Lease exemptions expense | Dr | Other expenses | Other expenses |
| `X294` | Operations | Insurance | Dr | Other expenses | Other expenses |
| `X295` | Operations | Advertising | Dr | Other expenses | Other expenses |
| `X296` | Operations | Audit fees | Dr | Other expenses | Other expenses |
| `X297` | Operations | Professional fees | Dr | Other expenses | Other expenses |
| `X298` | Operations | Research expense | Dr | Other expenses | Other expenses |
| `X299` | Operations | Cloud hosting | Dr | Other expenses | Other expenses |
| `X300` | Operations | Travel | Dr | Other expenses | Other expenses |
| `X301` | Operations | Office supplies | Dr | Other expenses | Other expenses |
| `X302` | Operations | Bank fees | Dr | Other expenses | Other expenses |
| `X303` | Operations | FX loss | Dr | Other expenses | Other expenses |
| `X304` | Operations | Asset disposal loss | Dr | Other expenses | Other expenses |
| `X305` | Operations | Impairment | Dr | Other expenses | Other expenses |
| `X306` | Operations | Debt write-off | Dr | Other expenses | Other expenses |
| `X307` | Operations | Credit loss expense | Dr | Other expenses | Other expenses |
| `X308` | Operations | Provision expense | Dr | Other expenses | Other expenses |
| `X309` | Operations | Irrecoverable GST | Dr | Other expenses | Other expenses |
| `X310` | Operations | Round-off loss | Dr | Other expenses | Other expenses |
| `X311` | Operations | Programme costs | Dr | Other expenses | Other expenses |
| `X312` | Tax | Current tax charge | Dr | Tax expense current | Tax expense current |
| `X313` | Tax | Deferred tax charge | Dr | Tax expense deferred | Tax expense deferred |
| `X314` | Owners | Partner capital interest | Dr | Local finance costs | Local finance costs |
| `X315` | Owners | Partner remuneration | Dr | Local pre-tax line | Local pre-tax line |
| `X319` | Management | COGS control | Dr | Recast by nature | Recast by nature |
| `X320` | Management | Inventory reconciliation | Dr | Recast by nature | Recast by nature |
| `X321` | Management | Labour recovery | Cr | Recast by nature | Recast by nature |
| `X322` | Management | Factory overhead recovery | Cr | Recast by nature | Recast by nature |
| `X323` | Tax | Composition levy expense | Dr | Other expenses | Other expenses |
| `X324` | Operations | Supplier delay interest | Dr | Finance costs | Finance costs |
| `X325` | Operations | Withholding delay interest | Dr | Other expenses | Other expenses |
| `X326` | Operations | Filing fees | Dr | Other expenses | Other expenses |




## Industry overlays

[pack] Presets select accounts, dimension labels and file maps. The last columns below give examples for [core] [reconciliation](/core/external-subledgers/) and [module controls](/modules/module-contract/#control-accounts-and-reconciliation). Operations sit in [first-party modules](/modules/module-contract/) or in external systems.

| Industry | Accounts enabled or added | Interface and dimensions | Rule or reconciliation | Evidence |
|---|---|---|---|---|
| **Trading and wholesale** | Trading stock, inbound freight, rebates, goods in transit | Supplier bill, freight allocation and title evidence by lot. Match receipt accrual before posting AP. | Reconcile owned stock to the valued stock ledger or feed. Split rebates between sold and held units. | 04-052, 04-054, 04-231 |
| **Retail chain** | Till by outlet, cash in transit, card and UPI clearing, returns | POS close by branch, GSTIN, terminal, shift and tender. One event per source batch. | Match clearing to payouts and shortages. Never book sales again at deposit. | 04-142, 04-173, 04-176 |
| **Pharmacy** | Medicine inventory, expiry allowance, vendor returns, patient AR | Lot valuation (module or external), recall ID, rebate note and expiry certificate | Review destruction for ITC separately. Keep claim against vendor separate from write-down. | 04-052, 04-088, 04-144 |
| **Manufacturing** | Materials, WIP, finished goods, by-products, absorbed and idle overhead | Valuation by cost centre, production batch and equivalent completion; overhead at workstation rates (default) or on normal capacity [decision MFG-4] | Reconcile opening WIP + inputs + conversion − output − approved losses to closing. Expense abnormal waste. | 04-053, 04-219, 04-231, 04-232 |
| **Job work** | Principal stock at processor, conversion charges, service fee income | Dispatch, returns, sub-processor chain and extension record by owner and challan | Exclude third-party custody from worker assets. Track exceptions and principal responsibility. | 04-228, 04-229, 04-280 |
| **Consulting and services** | Service AR, retainers, unbilled rights, staff costs | Engagement, timesheet acceptance, deliverable and billing right | Decide milestone versus progress before releasing fees. Keep refundable deposits separate. | 04-060, 04-085, 04-108, 04-114 |
| **IT and SaaS** | Annual plans deferred, support, implementation, development WIP, option reserve | Subscription term, obligations, standalone prices, vest dates and development approval | Allocate bundle once. Track churn credits, unvested awards and research separately. | 04-078, 04-102, 04-104, 04-105, 04-109 |
| **Hotels** | USALI Rooms S1, Food and Beverage S2, Other Operated Departments S3. Add deposits and OTA clearing. | Night audit by property, outlet, stay, folio and channel. Map departmental revenue and payroll in parallel. | Reconcile folio to deposit, billed and tender balances. Keep shared costs in a separate allocation pool. | 04-237, 04-238, 04-239, 04-197 |
| **Restaurants and cloud kitchens** | Food revenue, packaging, delivery, aggregator fees, loyalty clearing | Order ID, cancellation feed, payout, outlet and platform | Test principal and responsible tax party. Gross sales and commissions reconcile to net cash. | 04-108, 04-115, 04-145 |
| **Franchisor** | Joining fee liability, royalties, advertising fund, franchise AR | Agreement version, promised training, brand and continuing service, royalty statement | Assess distinct performance and restrictions before releasing joining fees. | 04-108, 04-109, 04-113 |
| **Franchisee** | Franchise rights, service prepayments, royalty expense, store clearing | Contract term, royalty base, store close and fit-out commissioning | Require intangible review. Eliminate reciprocal charges only in applicable group view. | 04-061, 04-103, 04-253 |
| **Construction** | WIP, contract asset, progress bills, retention, expected losses | Certificate, variation, approved cost forecast, stage and right to payment | Choose AS 7 scope or Ind AS 115 test. Report cumulative approved revenue less prior releases. | 04-055, 04-056, 04-057, 04-112 |
| **Real estate** | Project stock, land cost, capitalised interest, buyer advances | Unit, project, legal transfer evidence, progress and cancellations | No default percentage of completion. Require framework and contract review before moving advances to revenue. | 04-070, 04-097, 04-110, 04-111, 04-112 |
| **Transport and logistics** | Freight income, trip float, fuel, toll clearing, vehicle finance | Trip ID, delivery confirmation, subcontractor bill and driver settlement | Reconcile expense advances, terminal cash and billed weight. Flag RCM determination. | 04-061, 04-108, 04-138 |
| **Healthcare and hospitals** | Patient deposits, insurer AR, pharmacy stock, consultant payable | Encounter ID, settlement approval, insurer adjustment and department | Separate own-service income and pass-through doctor collections. Avoid clinical detail in GL. | 04-059, 04-114, 04-115 |
| **Education** | Fees in advance, tuition receivable, scholarships, refundable deposits, designated funds | Learner reference, term dates, refund and grant conditions | Separate fee concessions from funded aid. Select appropriate regulatory statement first. | 04-113, 04-157, 04-201 |
| **NGO** | Corpus, donor-restricted fund, project cost, unrestricted fund, grant liability | Donor, restriction, geography, programme, approved budget, utilisation certificate | Reconcile opening + receipts + authorised transfers − eligible utilisation = closing per fund. Hold conditional receipts for review. | 04-155, 04-156, 04-157, 04-201 |
| **Agri-trading and agents** | Owned crop inventory, grower payable, auction clearing, commission | Lot, ownership, auction slip, gross proceeds and deductions | Separate own trade from agency. Reconcile grower proceeds net of authorised deductions. | 04-052, 04-059, 04-115 |
| **Jewellery** | Bullion, stones, conversion WIP, customer metal custody memorandum, making fees | Metal weight and purity reference, owner, job-work challan, valued output | Keep custody outside owned stock. Reconcile cost independently from weight movements. | 04-052, 04-228, 04-231 |
| **E-commerce sellers** | Marketplace AR, reserves, returns, shipping fees, TDS and GST TCS assets | Order line, refund ID, payout, fee tax invoice and withholding evidence | Match gross orders minus refunds, deductions and reserves to actual cash by tax regime. | 04-145, 04-176, 04-309, 04-363 |
| **Professionals** | CA fees, legal retainers, client funds payable, doctor fees, reimbursements | Matter or visit ID, billing right, client authority and cash-method election | Ring-fence client money and segregate fee income. Professional client-money rules require separate review. | 04-059, 04-123, 04-201 |
| **Multi-company groups** | Due to and from branches, intercompany AR/AP, recharge income, eliminations | Entity, establishment, GSTIN pair, transfer key, matched counter-entry and period | Eliminate paired internal balances once. Keep registration tax and entity books intact. | 04-002, 04-142, 04-143, 04-253 |

### Shared role bindings

[core] COA-01 and [POS-03](/core/posting-engine/#account-determination) apply to the [catalogue variants](/core/posting-rule-catalogue/#settlement-and-custody-variants). Use distinct posting leaves or reconciled subaccounts by effect. Preserve currency, counterparty and original share on each allocation.

| [core] Control | Reconcile against |
|---|---|
| Collector cash, carrier due, prepaid wallet, payout transit and outgoing payments clearing | Holder, merchant or provider, session, payment instruction and confirmed bank movements |
| Claims and dispute assets, unapplied principal credits | Recognised rights by debtor, unused note balances separately on the credit side |
| Refundable deposits, margin, levy prepayments and seller-funded tax | Instrument, issuer or assessment, dated releases and remaining supported shares |
| Return clearing, estimated charges, contract and conversion WIP | Billed return awaiting note, cost coverage, contract or unfinished order respectively |
| Staff tips, operator payable and restricted balances | Beneficiary, obligation and actual discharge |

[core] Warn on missing roles and use unassigned postings with the intended control and a review task. A [pack] name is an alias for the binding.

## Detailed rules

### Account states

An account is active, frozen or deactivated. The state is set per entity by a user with chart rights; each change is dated and audited. [gap GL-A-006]

| State | New postings | Reversals, corrections and the engine's own balancing lines |
|---|---|---|
| Active | Allowed | Always post |
| Frozen | Ask for approval by default, given by a holder of the override role or permission named here. At entity stop allow a holder of the entity's override role or of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), so the account is never locked for everyone [decision SWEEP-R3-5] [review S1-85] | Always post [decision SWEEP-R3-5] |
| Deactivated | Check at level ask for a reason by default [decision SWEEP-R3-5] | Always post [decision SWEEP-R3-5] |

A posting to a frozen account by such a holder, and a new posting to a deactivated account, are recorded as overrides (who, when, what the check said, the reason) and shown on the exception list. The message for a deactivated account lists each such account once. [decision SWEEP-R3-5]

### Required balance side

An account may require a debit or a credit balance; by default it requires neither. [gap GL-A-005]

- A posting that would leave the account's balance on the other side is a check at level warn. Zero raises no warning. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R3-4]
- The balance is that of the entity's statutory layer in functional currency, over all posting dates, not the balance on the date of the new posting. The test runs inside the posting transaction and applies to reversals, not to the year-end closing journal.

[review S1-85] Serialize required-side checks against authoritative account totals including pending lines in this transaction. Use a versioned guard row for affected accounts only. An asynchronous balance cache cannot decide this check.
- The side is tested only when a journal posts. Saving or editing an account is never refused because its balance already stands on the other side; that is reported. [gap GL-C-020]

### Tree, conversion and merge

The account tree must stay valid: [gap GL-A-040]

- A parent must exist, be a group in the same chart, and be neither the account itself nor one of its descendants.
- An account without a parent must be a group. These top-level groups follow the same tree rules as other accounts and may be renamed and restructured. [decision CORE-6]
- A change that moves accounts between statement classes (the part of the financial statements an account reports in) shows its effect on the reports first and asks for a reason. [decision CORE-6]

| Change | Default conversion checks [gap GL-A-042] [review S1-86] |
|---|---|
| Posting account to group | It has no posted lines (reversed ones count), has no sub-type, and is not referred to by account determination or an entity default |
| Group to posting account | It has no posted lines and no child accounts |

[review S1-86] Lock the tree revision for moves and recheck ancestry. Where conversion would orphan children, historical postings or references, offer a new node and retain the old version. Stage unresolved parents under an unmapped root.

**Merge** combines a duplicate into a surviving account. [gap GL-B-008]

- The checks and alternatives are those of [account merge](/core/master-data/#account-currency-and-account-merge). [review S1-86]
- Posted lines are not changed. The merged account becomes a redirect: historical reversals still use the original ID, reports and balances show its lines under the survivor, and account determination and defaults are repointed. The merge is audited. [review S1-86]

### Balance of an account

Every balance query must answer the same way: [gap GL-A-036]

- Balance is the sum of debits less the sum of credits of posted lines dated on or before the requested date, inclusive. With no date, every posted line counts, including future-dated ones. Amounts are in the account's currency; a group whose accounts are in the functional currency reports in it.
- A group includes all its descendants. Each line is taken at currency precision before summing.
- [review S1-85] Missing fiscal coverage warns and shows actual cumulative balances through the requested date. Default to statutory at the committed cut. For mixed currencies show separate currency totals and aggregate stored functional values. Never add unlike units.

### Inventory accounts

With perpetual presentation, inventory accounts accept lines from stock events (those of the [inventory module](/modules/inventory/) or the [external sub-ledger](/core/external-subledgers/)), from documents that receive or return stock, such as bills and supplier notes, from the opening import and from reversals of these [decision CORE-8]. A manual journal to an inventory account is also allowed, with a warning, at level ask for a reason by default. The override is recorded and shown on the exception list. The journal's amount is shown as a "manual inventory adjustment" line on the stock-to-ledger reconciliation (the comparison of stock value with the inventory account balances), so that the reconciliation still ties [decision CORE-8]. This line applies to perpetual stock accounting only [decision CORE-8]. [gap GL-A-103]

With periodic presentation, purchases post to a purchases account, and stock events and stock documents post nothing to inventory accounts. The closing adjustment (the period-end stock entry, [`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting)) is prepared per inventory account [decision INV-7] as stock value less ledger balance on the posting date, rounded to currency precision. A positive difference debits inventory and credits the inventory change account; a negative one is the reverse; zero is skipped with a notice. On perpetual books show a comparison and offer only a linked variance adjustment. Without a difference account, that line posts to the unassigned postings account and an exception is raised [decision CORE-15]. A manual journal to an inventory account is allowed here too, at the same level. The "manual inventory adjustment" line applies to an entity on perpetual stock accounting. For an entity on periodic accounting, the period-end stock entry is worked out against the ledger balance and so absorbs a manual journal; no separate line is shown [decision CORE-8]. [review S1-86]

### Charts shared across a group

Where a group shares one chart, share a definition. Entity account IDs, currencies, controls and balances stay local. A global rename requires shared-chart rights. Where entity charts are mapped to a group chart, the group chart's owner controls the structure: [gap GL-A-047] [review S1-86]

- A new or renamed group account is propagated to the member charts. Each needs a matching parent that is a group; if one is missing or is a posting account, show the affected mapping and stage its proposed change. [review S1-86]
- A member entity sees a warning on an unmatched addition or local rename unless the entity setting "independent accounts" is on. A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) changes that setting; it is dated and audited [decision CORE-7]. [review S1-86]

### Replacing a chart by import

A file import previews these replacement checks: [gap GL-A-049] [review S1-86]

- The user has chart administration rights and write access to the entity, and can access every existing account.
- No account to be removed has a posted line, reversed ones included, in any entity that shares the chart.
- An entity whose chart is controlled by a group chart has "independent accounts" on.
- The whole file has passed validation: columns and tree.

[review S1-86] Apply a versioned diff with the [command contract](/core/posting-engine/#command-contract). Preserve referenced IDs, system accounts and mappings. Remap dependencies atomically with a before-and-after report. Stage unresolved rows with exceptions. A local import cannot remove another entity's accounts or change shared definitions without rights. Two of the checks above are not open to override. The rights check is an access right. An account with a posted line is never removed, because posted history is not edited: where the file leaves it out, the import keeps it and offers to deactivate it.

## How competitors structure charts

Tally's fixed primary groups with user-defined sub-groups and ledgers are the mental model of most Indian accountants; cloud products ship account types with a default chart. The platform imports either shape: Tally groups become group accounts, ledgers become posting accounts, and the Onboarding agent proposes a role for each from its group, name and usage, leaving suspense and miscellaneous accounts for a person to decide. Original names and identifiers are preserved. See [migration](/platform/migration-and-onboarding/).

## Evidence

Statutory formats and their line items: claims 04-025 to 04-043, 04-212 to 04-227. Entity capital models: 04-008 to 04-024, 04-149 to 04-157, 04-204 to 04-208. Inventory presentation routes: 04-034, 04-035, 04-219, 04-231. Hotel departmental schedules: 04-237 to 04-239. Competitor default structures: 04-158 to 04-198. Account names, role codes and mappings are design proposals, not statutory prescriptions.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| COA-01 | Role codes on every posting account, used by posting rules, tax and statements | P0 |
| COA-02 | Template library with entity-type equity sections and industry overlays | P0 |
| COA-03 | Control accounts restricted to their sub-ledgers, with these manual journal rules: A manual journal may post to any control account. Receivable, payable and tax control accounts keep their existing conditions: the special permission, the party or tax registration, and on receivable and payable accounts a bill reference. Every other control account (bank, employee, fixed asset, accrual, clearing, till, voucher, loyalty, work in progress per order) accepts a manual journal line with a warning and a reason, at level ask for a reason by default. The override is recorded and shown on the exception list. An amount not tagged with its party, asset or other reference is an unallocated item (an amount not yet assigned) on that account's reconciliation until someone assigns it. Inventory accounts follow their own manual journal rule [decision CORE-10]. Payroll and other events may also post to a bank ledger; those lines appear as book entries to be matched in reconciliation [decision CORE-10] | P0 |
| COA-04 | Default statutory mapping per role with current or non-current decided at reporting date | P0 |
| COA-05 | Free renaming, numbering, regrouping and languages without affecting behaviour | P0 |
| COA-06 | Guard rules on deletion and dual inventory routes; a type change on an account with history shows the effect on the reports first and asks for a reason, and is not refused [decision CORE-6]; a balance on the unassigned postings or opening-balance difference account is a check at level ask for a reason by default at period close, not a refusal [decision CORE-15] | P0 |
| COA-07 | Group chart mapping for consolidation | P1 |
| COA-08 | Agent-proposed account creation and role mapping on import | P1 |
