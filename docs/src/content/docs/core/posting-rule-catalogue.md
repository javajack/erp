---
title: "Posting-rule catalogue"
description: "The 228 business events the posting engine handles, from a cash sale to a year-end close, with the journal each produces and how tax is treated."
sidebar:
  order: 12
---

This catalogue lists the business events the [posting engine](/core/posting-engine/) understands in the base and India packs, with the journal each produces. It is the practical answer to "every kind of accounting rule": a finite, testable list instead of free-form vouchers.

## Reading the tables

| Symbol | Meaning |
|---|---|
| AR, AP | Receivable or payable control with party, currency and bill allocation; gross includes invoice taxes |
| O | Output tax lines from the tax engine (central plus state, or integrated, plus cess where it applies); zero if none is due |
| I | Eligible input tax lines; "pending" for unresolved evidence; cost or expense for denied amounts |
| F | Forward charge |
| P | Purchase-side tax check |
| R | Reverse charge: liability and credit eligibility are separate clocks |
| W | Withholding check on the right base, party, timing and cumulative amount |
| – | No tax leg in this event; jurisdiction checks still run |

Conventions:

- Debit and credit columns show grouped lines; "+" separates distinct legs. Amounts balance in the entity's currency.
- Accounts are referred to by **role**; account determination resolves the actual account ([chart of accounts](/core/chart-of-accounts/)).
- One source document can raise several events (an invoice with an advance applied raises two).
- Each event is keyed by entity, source system, document, version, event, line and book, so a replay is recognised and ignored.
- Where an entity requires a cost centre and a line has none, the posting is not stopped. The line takes the entity's default cost centre and an exception is raised. [decision CORE-15] If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15].
- Rules that debit or credit inventory show perpetual accounting, the default. See [periodic stock accounting](#periodic-stock-accounting) for an entity that chooses periodic. [decision INV-7]
- A reclassification, scenario, post-dated-cheque memo or snapshot never creates a second supply for tax.
- Every chart has an **unassigned postings** account. When a posting rule cannot resolve an account, the line posts there, the journal is marked and an exception is raised. An exception is an item on a list that someone must look at and clear. The event is not refused. The account's role code is `unassigned_postings`. [decision CORE-15] A tax role account, or an exchange gain or loss account, that is missing or in the wrong currency is treated the same way [decision SWEEP-R3-10]. A journal difference above the round-off bound is placed on this account only when the user chooses that, or an API caller asks for it, with a reason; otherwise the journal is returned for correction [decision SWEEP-R3-9].
- A balance on the unassigned postings account or on the opening-balance difference account is a check at period close, at level ask for a reason by default. At that level it does not stop the close. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision CORE-15]

:::note[Status]
These 228 patterns are design proposals reviewed here for double-entry consistency. Each becomes a golden test case with worked numbers before release. The entity chooses its accounting policies, including when to recognise revenue for each contract type. [decision CAT]
:::

## Catalogue

### Sales and revenue

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J001` | Goods invoice | Delivery meets recognition test. An invoice raised before delivery also recognises at invoice (default); where the entity defers until delivery, it is `J193` instead [decision TRD-7] | AR gross | Sales net + O | F |
| `J002` | Service invoice | Performance and billing coincide | AR gross | Service fees + O | F |
| `J003` | Cash retail ticket | Completed taxable sale. With the per-shift summary, the shift summary is the posting document and its bills are its lines, so these lines post once per shift [decision POS-1] | Till gross | Retail revenue + O | F |
| `J004` | Card or UPI tender | Accepted against posted sale or combined with unposted sale. For a counter bill under the per-shift summary, the same lines post once per shift [decision POS-1] | Settlement clearing gross | AR gross if posted, otherwise sales + O | F once on sale |
| `J005` | Card payout | Bank file matched | Bank net + gateway fees + I | Settlement clearing gross | P on fee |
| `J006` | Invoice discount | Supply with recorded deduction | AR net invoice total | Sales after discount + O on reduced base | F |
| `J007` | Commercial rebate | Approved after sale, no tax relief yet | Rebates | AR or refund payable | Hold tax |
| `J008` | Tax credit note | Rebate conditions satisfied later | Output GST relief | AR or refund payable | Reverse O once |
| `J009` | Goods return | Accepted return with approved tax adjustment | Sales returns + reversed O | AR gross | Credit note |
| `J010` | Return stock | External receipt at recoverable cost | Goods | COGS control | – |
| `J011` | Price increase | Underbilling confirmed | AR incremental | Revenue delta + O | Debit note |
| `J012` | Advance receipt | Cash before performance | Bank | Customer advance | Test advance tax separately |
| `J013` | Advance GST | If tax due before invoice on net advance plus tax received | Advance liability tax portion | O | F on tax portion |
| `J014` | Apply customer advance | Final gross invoice already posted | Advance remaining + previously posted O | AR applied gross | Offset prior O only, zero for an untaxed advance |
| `J015` | Refund advance | Cancellation without tax balance | Advance liability | Bank | Review prior O |
| `J016` | Annual plan billed | Unconditional due before service | AR | Deferred subscriptions + O | F if due |
| `J017` | Allocate bundle | At billing, obligations not satisfied | AR | Deferred licence + deferred support + O | F, split net by policy |
| `J018` | Subscription release | Each fulfilled interval | Deferred subscriptions | Subscription income | – |
| `J019` | Over-time progress | New earnings equal cumulative earned less prior recognition, before billing | Contract asset for new earnings | Contract revenue for same amount | Separate time of supply |
| `J020` | Progress bill | Recognised right becomes unconditional | AR collectible + unconditional retention receivable | Contract asset released + O due | F |
| `J021` | Conditional holdback | Right becomes unconditional | Retention receivable | Contract asset | Test unbilled tax |
| `J022` | Expected contract loss | Approved AS 7 estimate | Loss expense | Loss provision | – |
| `J023` | Agent collection | Principal proceeds including any fee to be retained | Bank gross | Principal payable gross | Review principal tax outside books |
| `J024` | Agent fee retained | Earned and deducted from J023 only | Principal payable for gross fee | Commission income + O | F |
| `J025` | Principal remittance | Pay J023 less any J024 | Principal payable remaining | Bank for same amount | – |
| `J026` | Marketplace sale | Seller controls sale, open settlement key | Marketplace clearing gross | Sales + O | F |
| `J027` | Platform fee bill | Approved deduction on J026 key | Commission expense + I | Marketplace clearing gross fee | P |
| `J028` | Seller settlement | Match payout on J026 key after fees | Bank net + GST TCS receivable + TDS suffered + reserve held | Marketplace clearing for matched balance | Only evidenced deductions |
| `J029` | Reserve release | Hold expires | Bank | Reserve held | – |
| `J030` | Kitchen aggregator | Fulfilled order, restaurant owes tax | Aggregator clearing | Food sales + O | F if restaurant liable |
| `J031` | Hotel folio | Night delivered, apply deposit and prior tax once | Room advance net of tax posted + AR for gross folio less gross deposit applied | Room income + incremental O | F less tax already posted |
| `J192` | Delivered, not invoiced | Delivered lines that meet the recognition test. Raised at period end (default) or at each delivery, by entity setting [decision TRD-1]. Reversed by the invoice that bills the line | Unbilled sales accrual | Revenue | – [decision CAT] |
| `J193` | Invoiced before delivery | Invoice posts before delivery, only where the entity defers revenue until delivery | Receivable | Deferred revenue + O | F [decision CAT] |
| `J194` | Release of deferred revenue | Delivery of goods invoiced under `J193` | Deferred revenue | Revenue | – [decision CAT] |
| `J197` | Bill with several tenders | One counter bill, several tenders. With the per-shift summary, the same lines post once per shift [decision POS-1] | Till + settlement clearing, by tender | Revenue + O | F once on sale [decision CAT] |
| `J199` | Counter refund | Return refunded at the counter | Sales returns + O reversed | Till (cash), settlement clearing (card or UPI) or voucher liability (voucher) | Credit note [decision CAT] |
| `J228` | Refund above what was paid | A refund above what was paid and not yet refunded, or above the unrefunded credit it pays back, goes through its check. Only the excess posts here [decision SWEEP-R1-13] [decision SWEEP-R4-3] | Sales allowance (contra revenue: it reduces revenue) | Till, bank, settlement clearing or voucher liability (by tender), or the customer account | – [decision SWEEP-R1-13] |
| `J200` | Exchange at the counter | Return leg and new bill | Return leg: sales returns + O reversed. New bill: exchange clearing + tender | Return leg: exchange clearing. New bill: revenue + O. Where the new bill is smaller than the return, the remainder is refunded by default; it may be kept as customer credit only when the bill names a customer ([exchange remainder](#exchange-remainder)) [decision POS-6] | Credit note; F on the new bill [decision CAT] |
| `J201` | Loyalty points earned | Each sale, on a counter bill or a core invoice, at the entity's stated value per point | Loyalty deferral | Loyalty liability | – [decision CORE-12] |
| `J202` | Loyalty points redeemed | Redemption on a bill | Loyalty liability + till for the rest | Revenue + O | F. The tax engine decides the effect of the redemption [decision CAT] |
| `J203` | Loyalty points expired | Expiry run | Loyalty liability | Breakage income | – [decision CAT] |
| `J225` | Commission accrual | Optional. Raised only when the entity switches accrual on | Commission expense | Commission payable | – [decision TRD-4] |

### Purchases

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J032` | Stock supplier bill | Accepted and no separate receipt accrual | Inventory (purchases for a periodic entity [decision INV-7]) + I or invoice credit pending | AP gross | P. For goods in transit owned, move cost to trading stock on receipt and release pending credit separately under J046 |
| `J033` | Goods receipt unbilled | External receipt before bill | Inventory (purchases for a periodic entity [decision INV-7]) | Unbilled trade accrual | No I yet |
| `J034` | Match goods bill | Receipt amount agrees. A different exchange rate does not stop the match: the bill posts at its own rate and the exchange difference is recorded [decision CORE-9] | Unbilled trade accrual + I. For an entity running selling and buying, a price difference adds charge clearing, or purchase price difference for a standard-cost item (a credit when the bill is lower) [decision CAT] | AP | P |
| `J035` | Expense bill | Service consumed | Expense + I | AP | P |
| `J036` | Purchase return | Supplier credit confirmed | AP. For an entity running inventory, a debit note that itself moves stock at a different price adds price difference (a credit when the supplier credits more than cost) [decision CAT] | Stock or expense + reversed I. In that module case, stock is inventory at its cost [decision CAT] | Reverse prior I only |
| `J037` | Supplier discount | Qualifying note for stock still held | AP | Inventory + reversed I. For an entity running selling and buying: charge clearing + reversed I, then `J187` debits charge clearing and credits inventory [decision CAT] | Review §15 and §34 |
| `J038` | Advance to vendor | Disbursement | Stock advances, service advances or capital advances, gross | Bank net + vendor TDS payable if withheld | W once, J039 applies the gross advance and J056 clears TDS |
| `J039` | Advance application | Invoice recorded | AP | Supplier advance | No duplicate I |
| `J191` | Supplier return of stock | A supplier return document posts, before or after the bill | Unbilled trade accrual + purchase price difference (a credit when cost is below the accrual) | Inventory | – [decision CAT] |
| `J195` | Drop-shipped goods billed | The supplier bill posts | Cost of goods sold + I | AP | P [decision CAT] |

### GST credit, reverse charge and settlement

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J040` | Reverse charge bill | Service accepted, recipient liable | Expense net | Supplier AP net | RCM separate |
| `J041` | RCM accrual | Statutory trigger, recoverable candidate | RCM pending | RCM due | R |
| `J042` | RCM payment | Cash settlement confirmed | RCM due | GST cash balance | R |
| `J043` | RCM eligibility | Paid and credit gates pass | Input tax eligible | RCM pending | R release |
| `J044` | RCM denied | Permanent denial | Expense or asset cost | RCM pending | No I |
| `J045` | ITC suspense | Vendor invoice awaiting validation | Expense + pending ITC | AP | P pending |
| `J046` | ITC unlock | All conditions pass | I | Pending ITC | P release |
| `J047` | Nonpayment reversal | Approved computation after the rule pack's supplier-payment period (`in.gst.itc_payment_period`) | Reclaimable reversal + interest expense | GST payable + interest payable | Exclude RCM |
| `J048` | ITC reclaim | Vendor paid and eligibility reconfirmed | I | Reclaimable reversal | Reference reversal |
| `J049` | Permanent ITC block | Denied share of prior claim, including exempt use | Irrecoverable GST or asset | I or payable if consumed | No reclaim of the denied share. At final review post the shortfall or reverse any excess |
| `J050` | GST utilisation | Approved offset by registration | Output tax | I permitted by matrix | Exhaust IGST first |
| `J051` | GST deposit | Bank confirms challan | GST cash balance | Bank | No tax expense |
| `J052` | GST cash offset | Return liability discharged | GST payable or outstanding O | GST cash balance | Reconcile portal |

### Withholding and collection at source

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J053` | Vendor TDS | Approved withholding trigger on accrued invoice | AP | Vendor TDS payable | W |
| `J054` | Vendor remittance | Pay balance after withholding | AP | Bank net | Reverse against the same bill on confirmed bank return. Do not re-withhold |
| `J055` | TDS suffered | Customer settles with evidence | Bank net + TDS suffered | AR gross | W |
| `J056` | TDS deposit | Challan confirmed | TDS payable by section | Bank | W |
| `J057` | Income tax TCS billed | Approved collection event | AR incremental | TCS payable | Separate from GST TCS |
| `J058` | TCS suffered on purchase | Collection documented | Income tax TCS suffered | AP | Tax asset review |
| `J059` | Tax collection deposit | Challan posted | TCS payable | Bank | Match collection kind |

### Rounding and credit losses

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J060` | Positive round-off | Invoice rounded up | AR delta | Round-off gain | Do not infer GST change |
| `J061` | Negative round-off | Invoice rounded down | Round-off loss | AR delta | Do not infer GST change |
| `J062` | Loss allowance | Reporting date eligible portfolio | Credit loss expense | ECL allowance | – |
| `J063` | Debt written off | Approved, partly provided | Allowance + uncovered loss | AR | No automatic GST relief |
| `J064` | Recovery | Previously written off | Bank | Recovery income | Review tax independently |

### Cash and bank

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J065` | Cash deposit | Till handed over | Cash in transit | Till | – |
| `J066` | Bank confirms deposit | Statement match | Bank | Cash in transit | – |
| `J067` | Cash withdrawal | Cash received | Petty cash | Bank | – |
| `J068` | Petty expense | Approved receipt | Supplies + I | Petty cash | P if eligible |
| `J069` | Bank transfer | Both legs settled | Destination bank | Source bank | – |
| `J070` | Bank fee | New unmatched debit approved | Bank fees + I | Bank | P if documented |
| `J071` | Cheque received | Accepted under collection policy | Cheque in collection | AR | – |
| `J072` | Cheque cleared | Bank value date | Bank | Cheque in collection | – |
| `J073` | Cheque bounced | Return unpaid before clearance | AR restored | Cheque in collection | Reopen same bill |
| `J074` | PDC logged | Future-dated instrument received | Memo only | No GL | No settlement |
| `J075` | PDC presented | Maturity and acceptance | Cheque in collection | AR | – |
| `J076` | Cheque issued | Approved book-date release | AP | Bank | Reconcile as outstanding |
| `J077` | Bank reconciliation | Existing voucher matched | No new debit | No new credit | Match only |
| `J196` | Till float issued or cash paid in | A shift opens with a float, or cash is paid in | Till | Main cash | – [decision CAT] |
| `J198` | Cash short or over | A shift closes with a difference | Short: cash short and over. Over: till | Short: till. Over: cash short and over | – [decision CAT] |

### Borrowing and interest

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J078` | Loan draw | Funds received at par | Bank | Term debt | – |
| `J079` | Interest cut-off | Period elapsed | Finance costs or supplier delay interest | Interest payable | W check |
| `J080` | EMI | Approved schedule, interest accrued, check prior withholding | Debt principal due + accrued interest still payable | Bank net + withholding payable newly due | W once, separate fees |
| `J081` | Current maturity | Reporting date classification | Long-term debt | Current maturity | Presentation reclass |
| `J082` | Interest earned | Accrual on eligible instrument | Interest receivable | Interest income | W on settlement as applicable |

### Fixed and intangible assets

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J083` | PPE invoice | Ready for use | PPE net + I | Capital creditor | P, block double benefit |
| `J084` | Asset build bill | Construction underway | CWIP + I | Capital creditor | P |
| `J085` | Direct installation | Qualifies before readiness | CWIP + I | AP | P |
| `J086` | Qualifying interest | During active development | CWIP | Accrued interest | W check |
| `J087` | Suspended development | Extended interruption | Finance costs | Accrued interest | W check |
| `J088` | Commissioning | Available for intended use | PPE by component | CWIP | – |
| `J089` | Depreciation | Period schedule | Depreciation expense | Accumulated depreciation | – |
| `J090` | Asset sale gain | Control transferred | AR gross + accumulated depreciation | PPE gross cost + O + gain | F on approved base |
| `J091` | Asset sale loss | Control transferred | AR gross + accumulated depreciation + loss | PPE gross cost + O | F |
| `J092` | Asset scrapped | No remaining benefit or proceeds | Accumulated depreciation + residual loss | PPE cost | Review disposal GST |
| `J093` | Research | Research services consumed | Research expense + I | AP | P |
| `J094` | Eligible development | After all recognition gates | Intangible under development | Payroll allocation or AP | Review I separately |
| `J095` | Software release | Available under approved policy | Software asset | Intangible under development | – |
| `J096` | Amortisation | Approved period schedule | Amortisation | Accumulated amortisation | – |
| `J217` | Capitalising consumed items | A capitalisation posts | Asset cost or capital work in progress + accumulated depreciation of a consumed asset | Inventory + consumed asset cost + service expense | – [decision CAT] |
| `J218` | Tax layer adjustment | At year end by default; a monthly provisional posting is an option | Tax charge higher: depreciation expense, tax layer. Lower: accumulated depreciation, tax layer | Tax charge higher: accumulated depreciation, tax layer. Lower: depreciation expense, tax layer | – [decision CAT] |
| `J219` | Asset transfer between branches | A movement changes branch | Destination asset cost + source accumulated depreciation + inter-branch at source | Source asset cost + destination accumulated depreciation + inter-branch at destination | Check registration [decision CAT] |
| `J220` | Asset revaluation | An approved valuation posts | Up: asset cost. Down: revaluation surplus, then revaluation loss | Up: revaluation surplus, or gain that reverses an earlier loss. Down: asset cost | – [decision CAT] |
| `J221` | Impairment and reversal | An approved assessment posts. A reversal is capped | Impairment: impairment loss. Reversal: accumulated impairment | Impairment: accumulated impairment. Reversal: impairment loss | – [decision CAT] |
| `J222` | Repair capitalised | A completed repair that adds value posts | Asset cost | Inventory + repair expense | – [decision CAT] |
| `J223` | Repair parts expensed | A repair that adds no value uses parts | Repair expense | Inventory | – [decision CAT] |
| `J224` | Asset split | Part of a quantity becomes its own asset | New asset cost + old accumulated depreciation | Old asset cost + new accumulated depreciation | – [decision CAT] |

### Accruals, prepayments and provisions

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J097` | Prepayment | Insurance paid upfront | Prepayment + I | Bank | P |
| `J098` | Prepaid release | Coverage period elapsed | Insurance expense | Prepayment | – |
| `J099` | Expense accrual | Service received before bill | Expense | Accrual | No unsupported I |
| `J100` | Accrual unwind | Next period if bill will post in full | Accrual | Expense | – |
| `J101` | Warranty provision | Recognition criteria met | Warranty cost | Warranty provision | – |
| `J102` | Warranty settlement | Claim satisfied | Provision + excess cost | Bank | P separately |
| `J103` | Provision release | Approved excess re-estimate | Provision | Original expense | – |

### People

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J104` | Payroll | Service period approved | Gross employee cost | Net pay + employee PF + employee ESI + salary TDS + professional tax due | W per payroll file |
| `J105` | Employer dues | Payroll accrual | Employer PF + employer ESI | PF due + ESI due | Approved file |
| `J106` | Salary payment | Bank run | Salary payable | Bank | No repeat W |
| `J107` | Statutory settlement | Challan accepted | PF + ESI + payroll tax liabilities | Bank | Trace by authority |
| `J108` | Employee advance | Cash released | Staff advance | Bank | – |
| `J109` | Expense claim | Approved claim exceeds advance | Travel expense + I | Advance applied + staff payable | P per receipt |
| `J110` | Reimbursement | Employee paid | Staff payable | Bank | – |
| `J111` | Benefit remeasurement loss | Actuarial report, Ind AS | OCI remeasurement | Benefit obligation | Tax effect separately |
| `J211` | Recoveries and claims in the register | Same event as `J104` | Claims paid with pay: staff payable. Recoveries: salary payable | Claims: salary payable. Recoveries: staff advance + staff loan | – [decision CAT] |
| `J212` | Staff loan disbursed | Loan paid | Staff loan | Bank | – [decision CAT] |
| `J213` | Staff loan interest | Interest falls due | Staff loan | Interest income | – [decision CAT] |
| `J214` | Benefit provision | Monthly rule approved; for gratuity, a supplied actuarial figure replaces the rule | Employee benefit expense | Gratuity, leave or bonus provision | – [decision CAT] |
| `J215` | Provision used | Gratuity, encashment or bonus becomes payable | Provision + expense for any shortfall | Salary payable + salary tax payable | W per payroll file [decision CAT] |
| `J216` | Recovery at exit | Settlement posts notice pay or asset recovery | Salary payable | Staff advance + recovery income | Tax from the tax engine [decision CAT] |

### Foreign currency

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J112` | FX invoice | Sale translated at transaction rate | Foreign AR in base | Sales + O | F with separate tax rate source |
| `J113` | FX close loss | Payable strengthens | FX loss | Foreign AP base adjustment | No foreign units |
| `J114` | FX settlement gain | AR collected above carrying amount or AP paid below it | Bank on receipt or AP carrying amount on payment | AR carrying amount + FX gain on receipt or bank + FX gain on payment | No new invoice tax |
| `J180` | FX close gain | Revaluation: receivable or foreign bank balance strengthens, or payable weakens | Foreign asset or liability base adjustment | FX gain | No foreign units. Functional amount only, like `J113` [gap GL-A-080] |

### Branch and group

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J115` | Branch dispatch or service allocation | Same entity at cost, match transfer key | Due from branch at origin + goods in transit or allocated expense at destination | Goods or allocated expense at origin + due to branch at destination | Check registration. Pair and eliminate branch balances by key. Only goods go through J116 |
| `J116` | Branch receipt | Destination accepts J115 units at dispatch cost | Destination goods | Destination goods in transit | No second due-to |
| `J117` | Distinct registration tax | Taxable transfer, origin | Due from branch tax portion | O | F on approved value |
| `J118` | Destination tax | Distinct registration, matching evidence | I or pending | Due to branch tax portion | P |
| `J119` | Intercompany recharge | Provider earns | Group AR | Revenue + O | F |
| `J120` | Intercompany acceptance | Recipient accepts | Expense + I | Group AP | P |
| `J121` | Group elimination | Elimination book only, match balances and sales separately | Group AP for matched debt. Intra-group income for sale | Group AR for matched debt. For sale, matched expense or seller cost of sales + unrealised margin against inventory or asset | Preserve third-party taxes |

### Owners, equity, grants and funds

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J122` | Owner contribution | Cash introduced | Bank | Owner capital | – |
| `J123` | Drawings | Authorised withdrawal | Owner drawings | Bank | – |
| `J124` | Partner remuneration | Earned under deed | Partner remuneration | Partner current | Check W separately |
| `J125` | Capital interest | Entitlement and profit checks pass | Partner finance cost | Partner current | Check W separately |
| `J126` | Partner withholding | Approved trigger | Partner current | Partner TDS payable | W on covered amount |
| `J127` | Partner profit allocation | Approved distributable balance | Unallocated surplus | Partner current by share | No inferred W |
| `J128` | LLP contribution | Receipt under agreement | Bank | Partner contribution | – |
| `J129` | Share application | Qualifying funds received | Bank | Application pending | Refund terms gate classification |
| `J130` | Share issue | Allotment authorised | Application pending | Nominal capital + premium | – |
| `J131` | ESOP vesting | Employee service received | Compensation expense | Option reserve | Payroll review |
| `J132` | ESOP exercise | Approved equity issue | Bank strike + option reserve applied | Capital + premium residual | Review employee tax |
| `J133` | Dividend declared | Valid obligation arises | Retained earnings | Dividend payable | W check, block §8 |
| `J134` | Dividend funding | Separate bank deposit | Dividend bank | Bank | – |
| `J135` | Dividend paid | Beneficiary settlement | Dividend payable | Dividend bank net + TDS payable | W |
| `J136` | Grant receipt | Assured depreciable asset grant, deferral policy | Bank | Deferred grant | Taxability review |
| `J137` | Grant release | Matched eligible expense period | Deferred grant | Grant income | – |
| `J138` | Fund receipt | Qualifying non-refundable capital donation | Bank with fund tag | Special purpose fund | Donor terms required |
| `J139` | Fund spend | Approved programme service | Programme cost with fund tag | AP | P if eligible |

### Leases

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J140` | Operating lease AS | Straight-line service period | Rent expense | Rent payable | P and W separately |
| `J141` | Finance lease AS | Inception, simple case | Leased asset | Finance lease liability | P separately |
| `J142` | Ind AS lease | Commencement, no prepayments or incentives | ROU asset | Lease liability | Separate I review |
| `J143` | Lease interest | Accrual per schedule | Lease interest | Lease liability | – |
| `J144` | Lease payment | Post-accrual payment | Lease liability + I | Bank net + withholding | P and W if applicable |
| `J145` | ROU depreciation | Approved usage schedule | ROU depreciation | Accumulated ROU depreciation | – |

### Production and stock values from modules or external systems

These rules apply to events from the [inventory](/modules/inventory/) and [manufacturing](/modules/manufacturing/) modules and to values sent by an external system through a feed. "External" in a timing or gate below, and in `J010` and `J033`, covers the module's event too.

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J146` | Raw material issue | Valued external consumption | Production WIP | Raw materials | No second purchase |
| `J147` | Labour application | Validated production allocation | Production WIP | Labour recovery contra expense | No duplicate wages |
| `J148` | Overhead absorption | Workstation rates (default), or a normal-capacity calculation where the entity chooses it [decision MFG-4] | Production WIP | Factory overhead recovery | – |
| `J149` | Production receipt | Completed cost accepted | Finished goods | Production WIP | – |
| `J150` | Stock sold | External issue linked to sale | COGS control | Stock | No sales tax replay |
| `J151` | Abnormal spoilage | External loss approved | Abnormal waste | Stock. For an entity running manufacturing, a loss taken from order cost credits work in progress, order cost [decision CAT] | ITC review |
| `J152` | NRV adjustment | Close below cost | Stock write-down | NRV allowance | – |
| `J153` | NRV restoration | Approved capped recovery | NRV allowance | Stock write-down reduction | – |
| `J154` | Job work dispatch | Principal tracking cost | Stock at job worker | Materials | §143 eligibility check |
| `J155` | Job work receipt | Return plus qualifying conversion bill | Processed inventory + I | Stock at worker + AP gross | P |
| `J181` | Stock receipt without supplier | Stock is found, donated or returned from internal use | Inventory | Stock adjustment | – [decision CAT] |
| `J182` | Repack | A repack posts | Inventory (output) | Inventory (input) + charges absorbed | – [decision CAT] |
| `J183` | Internal consumption | Stock is used by the business | Expense | Inventory | – [decision CAT] |
| `J184` | Location transfer between stock accounts | A move within a branch where the accounts differ | Destination inventory | Source inventory | – [decision CAT] |
| `J185` | Count difference | A count posts | Surplus: inventory. Shortage: stock adjustment | Surplus: stock adjustment. Shortage: inventory | – [decision CAT] |
| `J186` | Stock valuation adjustment | The engine finds a changed value. This includes the revaluation posted by a change of valuation method: the difference between the stock value under the old and new method is posted between the inventory account and the stock adjustment role, the one `J185` uses (value up: debit inventory, credit stock adjustment; value down: the reverse) [decision INV-4] | Value up: the debit role of the adjusted movement. Value down: its credit role | Value up: the credit role of the adjusted movement. Value down: its debit role | – [decision CAT] |
| `J187` | Added cost on stock | Landed cost or a price difference reaches a receipt. Raised by inventory or by selling and buying | Added: inventory. Reduced: charge clearing | Added: charge clearing. Reduced: inventory | – [decision CAT] |
| `J188` | Standard cost revaluation | A new standard cost takes effect | Cost up: inventory. Cost down: revaluation | Cost up: revaluation. Cost down: inventory | – [decision CAT] |
| `J189` | Opening stock | The inventory module is enabled | Inventory | Opening difference | – [decision CAT] |
| `J190` | Source cut-over from a feed | The inventory module takes over from the feed | Inventory + stock adjustment for a shortfall | Inventory held for the feed | – [decision CAT] |
| `J204` | Material consumed | A consumption or manufacture entry posts | Work in progress, order cost | Work in progress, material (or the store account if not transferred first) | – [decision CAT] |
| `J205` | Secondary item received | A manufacture entry has co-products, by-products or scrap | Item inventory | Work in progress, order cost | – [decision CAT] |
| `J206` | Order cost residual at close | A work order or job work order closes with cost left | Cost left: production variance. Negative balance: work in progress, order cost | Cost left: work in progress, order cost. Negative balance: production variance | – [decision CAT] |
| `J207` | Standard cost output with variance | Output of a standard-cost item posts | Inventory at standard + production variance if adverse | Work in progress, order cost + production variance if favourable | – [decision CAT] |
| `J208` | Disassembly | A disassembly posts, at source values | Component inventory | Finished goods inventory | – [decision CAT] |
| `J209` | Job work receipt not yet billed | Processed goods are accepted and no bill has come | Processed inventory | Stock at job worker + unbilled trade accrual | – [decision CAT] |
| `J210` | Goods returned to job worker | A return receipt posts | Before billing: stock at job worker + unbilled trade accrual. After billing: stock at job worker + AP, by debit note | Processed inventory | Debit note where one is raised [decision CAT] |
| `J226` | Under-absorbed overhead allocation | Posted only when the accountant accepts the year-end proposal to allocate it to closing stock. The same event writes a value-only adjustment in the stock ledger [decision MFG-5] | Inventory: work in progress and finished goods | Production overhead variance | – [decision MFG-5] |
| `J227` | Period-end stock entry | Periodic accounting only, at period end, per inventory account, for stock value less ledger balance | Stock risen: inventory. Stock fallen: inventory change | Stock risen: inventory change. Stock fallen: inventory | – [decision INV-7] |

### Income tax, year-end and opening

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J156` | Current tax | Approved computation | Current tax charge | Current tax payable | Separate tax book |
| `J157` | Deferred liability increase | Taxable difference through earnings | Deferred tax charge | DTL | Respect origin |
| `J158` | Deferred asset increase | Recognition threshold met | DTA | Deferred tax credit | Respect origin |
| `J159` | Year-end income sweep | Optional physical close | Income accounts | Closing result | Net contra separately |
| `J160` | Year-end cost sweep | Same close batch | Closing result | Expense accounts | Net contra separately |
| `J161` | Year-end profit | Final approved result | Closing result | Retained earnings or owner surplus | Reverse for loss |
| `J162` | Opening import | Cutover trial balance | All debit balances including contra equity | All credit balances including contra assets | Bring open taxes by reference |
| `J163` | Continuous opening | Already carried in live book | No journal | No journal | Snapshot controls only |

### Additions from the scenario catalogues

Use the [sales scenarios](/workflows/sales-scenarios/) and [purchase scenarios](/workflows/purchase-scenarios/) for the documents behind each event. Each later leg uses the original reference and clears only the matched amount. Bank means the current bank account in these examples.

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J164` | S16 Trial dispatch | Goods sent on approval at cost | Stock on approval | Trading stock | Reverse on return. On sale J150 credits stock on approval and J001 bills the customer |
| `J165` | S19 Promotional issue | Samples released at cost | Advertising | Finished goods or trading stock | Review prior I separately under J049 |
| `J166` | S23 Customer deducts GST | Match net receipt to gross bill and deduction | Bank net + GST TDS receivable | AR gross | On confirmation debit GST cash balance and credit GST TDS receivable. J052 uses the cash balance |
| `J167` | S27 Gift card | Issue against funds received | Bank | Voucher liability | On redemption debit liability and credit retail sales + O for the redeemed total. On approved expiry debit residual liability and credit voucher breakage income |
| `J168` | S28 Composition levy | Assessment approved | Composition levy expense | Composition levy payable | On confirmed offset debit composition levy payable and credit GST cash balance |
| `J169` | S31 Late charge | Collect fee without prior accrual | Bank gross | Late-fee income + O | F on approved charge only |
| `J170` | S33 Unknown payer | Confirm bank receipt without a party match | Bank | Unidentified receipts | On matching a bill debit unidentified receipts and credit AR. For an advance credit customer advances instead and test J013 |
| `J171` | S34 Refundable security | Receive refundable funds | Bank | Refundable cash deposits | On release debit deposits and credit bank for refund or AR for authorised application to a bill. Review tax on application |
| `J172` | S38 Pure agent outlay | Pay documented customer cost | Customer outlays recoverable | Bank | On reimbursement debit bank and credit customer outlays recoverable. Review fees separately |
| `J173` | P06 Customs assessment | Match import assessment to lot | Trading stock for non-recoverable duty + input IGST for eligible tax. For an entity running selling and buying, the duty goes to charge clearing, and `J187` then debits inventory and credits charge clearing [decision CAT] | Customs clearing for total assessment | P. On payment debit customs clearing and credit bank |
| `J174` | P11 Supplier default | Approved temporary reversal of credit already taken | Reclaimable ITC reversal | GST net payable | J052 settles the payable. On qualifying filing debit I and credit reclaimable ITC reversal. Exclude amounts still reversed under J047 |
| `J175` | P12 Pending credit expires | Confirm permanent expiry before claim | Irrecoverable GST | Invoice credit pending | Close the pending line without J046 |
| `J176` | P20 Withholding delays | Approve interest and fees by period | Withholding delay interest + filing fees | Interest payable + filing fees payable | On payment debit each due and credit bank for the total. Keep J056 principal separate |
| `J177` | P27 Input service distribution | Allocate the distributable input tax debited on the original bill by beneficiary | Due from branch at distributor + I and any irrecoverable GST at recipient | Distributable input tax at distributor + due to branch at recipient | Match both legs by allocation. In the combined book debit due to branch and credit due from branch for the same total |
| `J178` | P29 Corporate card | Match card charge to posted supplier bill | AP | Card payable | On repayment debit card payable and credit bank. No repeat I |
| `J179` | P30 Works retention | Reclassify the approved holdback on J084 | Capital creditors | Subcontract retention payable | On payment debit subcontract retention payable and credit bank. Review W separately |

## Worked tests


All amounts below are synthetic INR test inputs. Tax values are supplied by the test fixture and imply no statutory rate. D and C denote debit and credit.

| Scenario | Balanced fixture | Assertions |
|---|---|---|
| Marketplace 04-145, 04-176, 04-363 | D clearing 1,180 / C sales 1,000 and O 180. D fee 100 and I 18 / C clearing 118. D bank 997, GST TCS asset 5, TDS asset 10 and reserve 50 / C clearing 1,062. | Clearing ends at zero. Trade revenue remains 1,000. Reserve is still due. The two tax assets have different match keys. |
| Advance 04-113 | D bank 118 / C advance 118. If tax due, D advance 18 / C O 18. Final D AR 590 / C service 500 and O 90. D advance 100 and O 18 / C AR 118. | Outstanding 472, net O 90, deferred balance zero. No duplicate tax. |
| Component disposal 04-064, 04-289 | Cost 900, accumulated 600. D AR 413 and accumulated 600 / C PPE 900, O 63 and gain 50. | Both sides 1,013. Carrying amount 300 and net proceeds 350. |
| Accrual and partial collection 04-051, 04-123 | D AR 1,000 / C earned fees 1,000. D bank 400 / C AR 400. | Accrual fee 1,000. Under approved simple cash illustration release 400, outstanding 600. No second GL income line. |
| WIP 04-053, 04-231–232 | Opening 300, D WIP 800 / C raw 500, labour recovery 200 and overhead recovery 100. D finished goods 950 / C WIP 950. D waste expense 20 / C raw 20. | WIP 150. Abnormal waste stays outside conversion. Reject replay of the same external batch. |
| Progress 04-055, 04-057, 04-112 | Reviewed cumulative earned 700, previously posted 450. D contract asset 250 / C revenue 250. D due AR 180 and unconditional retention 20 / C contract asset 200. | Net new conditional asset 50. If 20 still conditional, reclassify only 180. |
| FX 04-065–066, 04-096 | Foreign payable 100 at 80. D expense 8,000 / C AP 8,000. At 82 D FX loss 200 / C AP 200. At 81 D AP 8,200 / C bank 8,100 and gain 100. | Foreign balance zero and cumulative loss 100. Do not use original amount twice. |
| Year-end close 04-163–164, 04-356 | D income 800 / C result 800. D result 600 / C costs 600. D result 200 / C surplus 200. | Nominal balances zero. Opening equity already includes 200. Replaying a carry-forward cannot credit another 200. |
| Stock and customer deduction J164 to J166 | D stock on approval 80 / C trading stock 80. On return D trading stock 80 / C stock on approval 80. D advertising 20 / C finished goods 20. D bank 98 and GST TDS receivable 2 / C AR 100. D GST cash balance 2 / C GST TDS receivable 2. | Debits = credits = 282. Approval stock and GST TDS receivable clear. |
| Gift card, levy and fee J167 to J169 | D bank 2,000 / C voucher liability 2,000. D liability 1,500 / C retail sales 1,400 and O 100. D liability 500 / C breakage income 500. D levy expense 20 / C levy payable 20. D levy payable 20 / C GST cash balance 20. D bank 110 / C late-fee income 100 and O 10. | Debits = credits = 4,150. The voucher liability and levy payable clear. |
| Customer funds J170 to J172 | D bank 90 / C unidentified receipts 90. D unidentified receipts 90 / C AR 90. D bank 50 / C deposits 50. D deposits 50 / C bank 50. D outlays recoverable 30 / C bank 30. D bank 30 / C outlays recoverable 30. | Debits = credits = 340. All three temporary balances clear. |
| Customs and credit J173 to J175 | D stock 30 and input IGST 10 / C customs clearing 40. D customs clearing 40 / C bank 40. On separate bills D reclaimable reversal 8 / C GST net payable 8. On qualifying filing D I 8 / C reclaimable reversal 8. D irrecoverable GST 4 / C pending 4. | Debits = credits = 100. Customs and reversal clear. The 8 payable settles separately through J052. |
| Fees, distribution and supplier payments J176 to J179 | D interest 6 and fees 4 / C interest payable 6 and fees payable 4. D due from branch 60 / C distributable input tax 60. D I 50 and irrecoverable GST 10 / C due to branch 60. D due to branch 60 / C due from branch 60 on combination. D AP 80 / C card payable 80. D card payable 80 / C bank 80. D capital creditors 20 / C retention payable 20. D retention payable 20 / C bank 20. | Debits = credits = 390. Branch, card and retention balances clear. Interest and fees of 10 remain due. |

## Review notes

- **J004** clears AR of 118 on a posted sale. Only a combined sale and tender credits sales 100 and O 18, and J005 clears 118 either way.
- **J019 and J020** recognise 700 less 450 already recognised, then transfer 200 to receivables. The contract asset grows by 50.
- **J023 to J025** credit the principal 100, retain a gross fee of 10 and remit 90, leaving zero. For a separate earned fee, debit bank 10 and credit commission plus O totalling 10, skip J024 and remit all principal proceeds.
- **J026 to J028** use one marketplace clearing account and settlement key. The balance is 1,180 − 118 − 1,062 = 0.
- **J031** applies a deposit of 118 with 18 tax already posted. Debit advance 100 and AR 472 against room income 500 and additional O 72.
- **J080** clears interest of 20 with bank 18 and withholding payable 2, plus equal principal legs. If 2 was withheld at accrual, clear only 18 against bank.
- **J115 and J116** pair both branch balances of 100 at dispatch. At cut-off the destination holds 100 in transit, then moves it to local goods once on receipt.
- **J121** clears matched AP against AR separately and credits the matched expense for an expensed service. For an internal sale of 100 at cost 80 still held by the buyer, debit income 100 and credit cost of sales 80 and inventory 20.

## Detailed rules

### Opening entries

- A `J162` import dated at the start of a fiscal year with lines on income or expense accounts raises a check at level warn, naming the account. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R3-12] A mid-year cut-over carries year-to-date income and expense, so they are allowed there. A reversal of an opening journal is not tested again. [gap GL-A-003]
- `J162` dated in a closed or locked period, or entered after a year-end close, is never refused. An actor with the right to post there (an access permission) posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note. [decision SWEEP-R3-11] A late opening correction posted in an open period this way is an adjustment journal, with a reason and a link to the original import. It is not marked as opening, and an effect on a closed year's profit goes to retained earnings or owner surplus. [gap GL-C-018]

### Rounding lines

- The entity maps the `round_off` and `opening_difference` roles at set-up, but posting does not wait for this. If one is not mapped, the line posts to the unassigned postings account and an exception is raised. [decision CORE-15] The entity also sets a round-off cost centre at set-up. If a cost centre is required and none is available, the line takes the entity's default cost centre and an exception is raised. [decision CORE-15] If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one. [decision CORE-15] A rounding difference goes to `round_off`, or to `opening_difference` when any line of the journal is opening. It takes the document's cost centre unless the entity chooses always to use its round-off cost centre; that setting is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration), dated and audited [decision CORE-7]. A journal carries one such line: the difference is netted with any line already on the role, and no line is written if the net is below the smallest currency unit. Closing journals keep their own separate line. [gap GL-A-013]
- When the line net amounts converted to functional currency do not add up to the document net total converted at the invoice rate and rounded, the difference must be its own line, with role `conversion_rounding` and no party. It is kept apart from invoice total rounding (`J060`, `J061`). [gap GL-C-031]

### Merging journal lines

Merging lines from different document lines is an entity setting. By default there is one journal line per document line, for simple drill-back. With the option on, lines that match on everything else are merged. [decision CORE-5]

Lines are merged only as [canonical journal](/core/posting-engine/#canonical-journal) sets out: every part of its merge key must match, tax component and rate included. With the option on, the source document line is left out of the key. The journal must keep the link from every source document line to the journal line it went into, with the option on or off, so drill-back still works. [gap GD-C-012] [decision CORE-5]

### Inventory accounts

- Documents that receive or return stock, such as bills and supplier notes, may post to inventory accounts. [decision CORE-8]
- A manual journal to an inventory account is allowed. The check is at level ask for a reason: it warns and takes a reason. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision CORE-8]
- For an entity on perpetual stock accounting, the stock-to-ledger reconciliation shows its amount on a "manual inventory adjustment" line, so that the reconciliation still ties. For an entity on periodic accounting, the period-end stock entry is worked out against the ledger balance and so absorbs a manual journal; no separate line is shown. [decision CORE-8]

### Loyalty points

- `J201` posts a liability at each sale at the entity's stated value per point. [decision CORE-12]
- The entity maps the loyalty deferral role to a contra-revenue account (default) or to an expense account. [decision CORE-12]
- A period-end adjustment for points expected to lapse is optional. It debits loyalty liability and credits the loyalty deferral role. [decision CORE-12]

### Exchange remainder

At the counter, the new bill in an exchange (`J200`) may be smaller than the return. The remainder left on exchange clearing is refunded by default. It may be kept as customer credit only when the bill names a customer: [decision POS-6]

- By default it is refunded under the counter refund rule (`J199`): debit exchange clearing; credit till, settlement clearing or voucher liability. The return leg has already posted sales returns and output tax, so they are not posted again. [decision POS-6]
- Where the bill names a customer, it may instead be kept as customer credit: debit exchange clearing; credit the customer's receivable, as a credit [open item](/core/open-items/). [decision POS-6]

### Periodic stock accounting

Perpetual accounting is the default. An entity may choose periodic accounting, where stock is valued in the books at period end and not at each movement. Quantities are tracked either way. For a periodic entity: [decision INV-7]

- Purchases post to a purchases account. Where a rule that records a purchase, a supplier return, a supplier note or an added cost debits or credits inventory (for example `J032`, `J033`, `J037`, `J187` and `J191`), the purchases account takes the place of inventory. `J034` still clears the receipt accrual. [decision INV-7]
- A stock movement alone, such as a sale, issue, count or production entry (for example `J010`, `J150`, `J183`, `J185` and `J204`), writes its stock entry and no journal to an inventory account. [decision INV-7]
- Opening and closing stock are posted by the period-end stock entry `J227`. It brings each inventory account from the opening stock it carries to the closing stock value. [decision INV-7]

### Year-end sweep

`J159` to `J161` must run for each combination of dimension values, branch included. [gap GL-A-033]

- Each income or expense account with a non-zero balance in functional or transaction currency gets one reversing line. The two currencies are signed independently.
- Each combination then gets one line on the closing result account for its net functional amount. No line is needed when the net is zero.
- Lines are dated on the period end, in the closing period. [gap GL-A-033]

### Discounts

By default `J006` keeps the discount netted in sales, with no separate discount line. [gap GL-A-063] If a pack offers a gross presentation, it is an option of `J006`, not a second rule. It must leave the receivable, the tax base and output tax unchanged. [gap GD-B-009]

### Advance application

- The posting date of `J014` and `J039` follows an entity setting that a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change, dated and audited [decision CORE-7]. The options are: the later of the advance payment date and the invoice posting date (default), the advance payment date, or the date the application is made. [gap GL-A-073]
- If that date falls in a closed or locked period, or the application is entered after a year-end close that covers the date, it is never refused. An actor with the right to post there (an access permission) posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note that names the period. The platform never moves it silently. [gap GD-A-016] [decision SWEEP-R3-11]
- An advance keeps its historic rate. On application, the difference = units × advance rate − units × invoice rate, each rounded in functional currency. It is realised at once. For a customer advance a positive difference is a gain; for a supplier advance it is a loss. [gap GD-C-028]

### Receipt accruals and bill matching

These rules apply to `J033`, `J034` and `J099`. Accruing receipts of non-stock items is an entity setting, off by default, that a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change, dated and audited [decision CORE-7]. [gap GD-A-037]

- Release is per receipt line, dated on the bill date: the smaller of billed and received quantity × receipt price × receipt rate. It never exceeds what is still accrued on that line. A bill quantity beyond the open receipts posts as an ordinary bill.
- Open quantity = received quantity less supplier returns less quantity already billed. A return before billing reverses its part of the accrual.
- A bill that names only the order line consumes that line's receipts oldest first. A negative quantity releases them newest first.
- A credit note linked to a bill line restores that line's released amount × returned quantity ÷ billed quantity, never more than all of it. [gap GD-A-037]

A bill whose exchange rate differs from the receipt's is not refused. It posts at its own rate and `J034` records the exchange difference. [decision CORE-9]

When the bill differs from the receipt, `J034` adds these lines. [gap GD-A-038]

| Difference | Line |
|---|---|
| Same price, different exchange rate | Quantity × price × (receipt rate − bill rate) to exchange gain (positive) or loss (negative), so the accrual clears at its own rate [decision CORE-9] |
| Different price, standard-cost item | Purchase price variance |
| Different price, other items | The line's inventory or expense account, reported to the stock system as a value adjustment. For an entity running selling and buying, a stock difference goes to charge clearing and `J187` then adds it to stock [decision CAT] |
| Stock-updating bill or return whose expected value differs from the value the stock system reports | Stock variance |
| Both price and exchange rate differ | The price difference first, at the receipt rate: quantity × (bill price − receipt price) × receipt rate, posted as in the price rows above. What remains is the exchange difference: quantity × bill price × (receipt rate − bill rate) to exchange gain (positive) or loss (negative) [decision CORE-9] |
In this table, the stock system is the [inventory module](/modules/inventory/) or the external system that sends the [feed](/core/external-subledgers/).

### Deferral proration

For `J018` and `J098`, an entity setting chooses the basis: days (default) or months. A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change it; the change is dated and audited [decision CORE-7]. Service dates are required, the end must not precede the start, and a stop date may not be after the service end. [gap GL-A-085]

- **Days:** period amount = net × days in the period ÷ days of service, both counted including the first and last day. [gap GL-C-054]
- **Months:** effective months = calendar months touched × (service end − service start) ÷ (last day of the end month − first day of the start month), rounded to one decimal. The monthly share is net ÷ effective months, limited to the amount not yet recognised. In a partial period, multiply the share by (period end − period start) ÷ (last day of its end month − first day of its start month), rounded to one decimal. The differences here do not add a day. [gap GL-C-054] Where the effective months round to zero, as for a few days across a month end, the schedule must use the days basis instead. A calculation error fails only its own line, as in [deferred revenue and expense runs](/workflows/period-close/#deferred-revenue-and-expense-runs). [gap GP-C-022]
- Each period amount is rounded to the currency precision, separately for transaction and functional currency. The final period takes exactly what remains, even if negative, so the schedule totals the net. [gap GL-A-085]
- A stop date earlier than the service end must not release the whole balance. The period that reaches it recognises only the part up to and including the stop date, on the chosen basis, and the rest stays deferred until a credit note, refund or explicit forfeiture entry clears it. The rule that the final period takes what remains applies only to the period reaching the service end. [gap GP-C-021]

### Exchange differences

A difference is computed for each settled item: settled units × settlement rate − settled units × item rate, each product rounded in functional currency. [gap GL-A-082]

| Item | Positive difference | Negative difference |
|---|---|---|
| Receivable or other asset-side item | Gain | Loss |
| Payable or other liability-side item | Loss | Gain |

- The sign follows the account type of the item, not the kind of settlement document. Each difference links both the settled item and the settling document.
- The gain or loss account must be in the entity's functional currency. If it is missing or in another currency, the line posts to the unassigned postings account and an exception is raised; the posting is not refused. [gap GL-A-082] [decision SWEEP-R3-10]
- A draft receipt or payment whose two sides differ shows one exchange-difference line. It is recalculated on every change and removed when zero. A gain or loss account that is missing or in the wrong currency gives a warning on the draft. At posting, the line goes to the unassigned postings account and an exception is raised. [decision CORE-15] [decision SWEEP-R3-10] A missing cost centre gives a warning on the draft. At posting it does not stop: the line takes the entity's default cost centre and an exception is raised. [decision CORE-15] If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one. [decision CORE-15] [gap GL-A-100]
- Revaluation and realisation lines (`J113`, `J114`, `J180`) change the functional amount only. Their transaction-currency amount is zero, so the foreign balance does not move, and the amount is not rounded again. [gap GL-C-051]

### Bank statement lines

A statement line holds the net cash movement and the fee included in it. [gap GL-A-092]

- A fee reported outside the amount is folded in once: it reduces a deposit or increases a withdrawal, and is added to the included fee. With neither amount, it becomes a withdrawal.
- The import must refuse a fee larger than the deposit, a line with both a deposit and a withdrawal, and an included fee larger than the withdrawal. Equal amounts are allowed.
- For a receipt, the journal shows the bank at the deposit, the fee on bank fees (with eligible input tax) and the counterparty at deposit plus fee. For a payment, the bank is at the withdrawal and the counterparty at withdrawal less fee. [gap GL-A-092]

Entries created from a statement line are for its unallocated remainder only, journals included. A zero or negative remainder is refused. [gap GL-A-096]

- The bank-side amount is fixed. The other side = bank amount × bank-side rate ÷ other-side rate, rounded to that currency's precision.
- For an own-account transfer, the platform proposes the mirror line only if exactly one unreconciled line on another own bank account has the opposite amount within the matching window. The window is a setting, default 3 days each side; zero means the same day. A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) changes it, and the change is dated and audited [decision CORE-7].
- The transfer and both matches commit together. A mirror line that is already reconciled is refused. [gap GL-A-096]

## How rules are extended

| Need | Mechanism |
|---|---|
| Different account for a class of items or parties | Rows in account determination tables |
| Extra lines on an existing event (for example, a cess) | Tenant extension lines at the declared extension point. Commission accrual is a catalogue rule, `J225` [decision TRD-4] |
| A new event for a custom document | Custom posting template composed from allowed primitives; must balance; cannot touch control accounts except through sub-ledgers. A bank ledger is the exception: an event may post to it, and the line is a book entry to be matched in reconciliation [decision CORE-10] |
| Industry behaviour | Industry pack adds events (night audit, aggregator settlement, job-work value movements) |
| Law change | Pack version with dated rule; old periods keep the old version |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PRC-01 | Events J001 to J110 (sales, purchases, tax, cash, assets, accruals, people) as versioned rules with golden tests | P0 |
| PRC-02 | Events for foreign currency, branch and group, owners and equity, year-end and opening | P0 |
| PRC-03 | Events for leases, grants and funds, production values, deferred tax | P1 |
| PRC-04 | Replay recognition by composite event key | P0 |
| PRC-05 | Tenant extension lines and custom templates within guard rails | P1 |
| PRC-06 | Catalogue published as a machine-readable resource for agents | P0 |
