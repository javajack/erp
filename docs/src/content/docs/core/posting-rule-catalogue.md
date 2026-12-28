---
title: "Posting-rule catalogue"
description: "The posting engine’s 228 base events and their variants, from a cash sale to a year-end close, with the journal each produces and how tax is treated."
sidebar:
  order: 12
---

[core] All base rules and variants. Module names identify event producers under [C1](/modules/module-contract/).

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
- [review S1-46] Use the [command contract](/core/posting-engine/#command-contract). Document version, line and rule identify evidence for a source effect. Editing them cannot authorise another original posting.
- Where an entity requires a cost centre and a line has none, the posting is not stopped. The line takes the entity's default cost centre and an exception is raised. [decision CORE-15] If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one [decision CORE-15].
- Rules that debit or credit inventory show perpetual accounting, the default. See [periodic stock accounting](#periodic-stock-accounting) for an entity that chooses periodic. [decision INV-7]
- A reclassification, scenario, post-dated-cheque memo or snapshot never creates a second supply for tax.
- Every chart has an **unassigned postings** account. When a posting rule cannot resolve an account, the line posts there, the journal is marked and an exception is raised. An exception is an item on a list that someone must look at and clear. The event is not refused. The account's role code is `unassigned_postings`. [decision CORE-15] A tax role account, or an exchange gain or loss account, that is missing or in the wrong currency is treated the same way [decision SWEEP-R3-10]. A journal difference above the round-off bound is placed on this account only when the user chooses that, or an API caller asks for it, with a reason; otherwise the journal is returned for correction [decision SWEEP-R3-9].
- A balance on the unassigned postings account or on the opening-balance difference account is a check at period close, at level ask for a reason by default. At that level it does not stop the close. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision CORE-15]

[review S1-46] Each single pair uses the same measured amount on both sides. For splits, identify the source total, value each component independently and reconcile to that total before rounding. Treat alternatives as exclusive per source share. Use one sale path, one collection path and one cost path. A tender on existing AR credits AR. A combined tender sale replaces the invoice and receipt. Similarly J045 replaces the corresponding bill entry, J155 and J209 are alternatives, and J204 replaces J146 for the same consumption. Deduplicate tax, stock and withholding effects across modules and feeds.

:::note[Status]
These 228 base patterns are design proposals reviewed here for double-entry consistency. Each becomes a golden test case with worked numbers before release. The entity chooses its accounting policies, including when to recognise revenue for each contract type. [decision CAT]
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
| `J006` | Invoice discount | Supply with recorded deduction | AR net invoice total | Sales after discount + O on independently determined base [review S1-47] | F |
| `J007` | Commercial rebate | Approved after sale, no tax relief yet | Rebates | AR or refund payable | Hold tax |
| `J008` | Tax credit note | Rebate conditions satisfied later | Output GST relief | AR or refund payable for incremental benefit, or rebates if J007 already covered the gross [review S1-47] | Reverse O once |
| `J009` | Goods return | Accepted return with approved tax adjustment | Sales returns + reversed O | AR gross | Credit note |
| `J010` | Return stock | External receipt at recoverable cost | Goods | COGS control | – |
| `J011` | Price increase | Underbilling confirmed | AR incremental | Revenue delta + O | Debit note |
| `J012` | Advance receipt | Cash before performance | Bank | Customer advance | Test advance tax separately |
| `J013` | Advance GST | If tax due before invoice on net advance plus tax received | Advance liability tax portion | O | F on tax portion |
| `J014` | Apply customer advance | Final gross invoice already posted | Advance remaining + previously posted O | AR applied gross | Offset prior O only, zero for an untaxed advance |
| `J015` | Refund advance | Cancellation [review S1-47] | Remaining net advance + supported O reversal or unrecovered tax expense | Bank for gross refund | On later relief debit O and credit the expense once |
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
| `J030` | Fulfilment via operator | Seller liable, otherwise J026.1 | Operator clearing | Sales + O | F if seller liable |
| `J031` | Hotel folio | Night delivered, apply deposit and prior tax once | Room advance net of tax posted + AR for gross folio less gross deposit applied | Room income + incremental O | F less tax already posted |
| `J192` | Delivered, not invoiced | Delivered lines that meet the recognition test. Raised at period end (default) or at each delivery, by entity setting [decision TRD-1]. Reverse only billed shares before recognising them on J001. Test tax timing separately [review S1-48] | Unbilled sales accrual | Revenue | F if due [decision CAT] |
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

[review S1-48] On early billing show a recognition warning and the J193 deferral option. On progress billing use J020 for earned amounts, deferring any excess. Use J021 only for retention still conditional after J020 that later becomes unconditional. If output tax precedes billing, debit unbilled tax recoverable from customer or tax expense and credit O. At billing credit that debit for the prior portion and O only for the incremental amount.

### Purchases

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J032` | Stock supplier bill | Accepted and no separate receipt accrual | Inventory (purchases for a periodic entity [decision INV-7]) + I or invoice credit pending | AP gross | P. For goods in transit owned, move cost to trading stock on receipt and release pending credit separately under J046 |
| `J033` | Goods receipt unbilled | External receipt before bill | Inventory (purchases for a periodic entity [decision INV-7]) | Unbilled trade accrual | No I yet |
| `J034` | Match goods bill | Receipt amount agrees. A different exchange rate does not stop the match: the bill posts at its own rate and the exchange difference is recorded [decision CORE-9] | Unbilled trade accrual + I. For an entity running selling and buying, a price difference adds charge clearing, or purchase price difference for a standard-cost item (a credit when the bill is lower) [decision CAT] | AP | P |
| `J035` | Expense bill | Service consumed | Expense + I | AP | P |
| `J036` | Purchase return | Supplier credit confirmed | AP. For an entity running inventory, a debit note that itself moves stock at a different price adds price difference (a credit when the supplier credits more than cost) [decision CAT] | Stock or expense + reversed I. After J191 credit return clearing instead of stock, with the signed difference to price variance. In that module case, stock is inventory at its cost [decision CAT] [review S1-50] | Reverse prior I only |
| `J037` | Supplier discount | Qualifying note for stock still held | AP | Inventory + reversed I. For an entity running selling and buying: charge clearing + reversed I, then `J187` debits charge clearing and credits inventory [decision CAT] | Review §15 and §34 |
| `J038` | Advance to vendor | Disbursement | Stock advances, service advances or capital advances, gross | Bank net + vendor TDS payable if withheld | W once, J039 applies the gross advance and J056 clears TDS |
| `J039` | Advance application | Invoice recorded | AP | Supplier advance | No duplicate I |
| `J191` | Supplier return of stock | A supplier return document posts, before or after the bill | Before billing use unbilled trade accrual, after billing supplier return clearing at expected net credit, plus purchase price difference (debit when cost exceeds the clearing amount, credit when cost is below the accrual or agreed net credit) [review S1-50] [review S1-121] | Inventory | – [decision CAT] |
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
| `J047` | Nonpayment reversal | Approved computation after the rule pack's supplier-payment period (`in.gst.itc_payment_period`) | Reclaimable reversal + interest expense | Unused input credit or payable for utilised portion + interest payable if due [review S1-51] | Exclude RCM |
| `J048` | ITC reclaim | Vendor paid and eligibility reconfirmed | I | Reclaimable reversal | Reference reversal |
| `J049` | Permanent ITC block | Denied share of prior claim, including exempt use | Irrecoverable GST or asset | Pending, I, reclaimable reversal or payable according to actual prior state [review S1-51] | No reclaim of the denied share. At final review post the shortfall or reverse any excess |
| `J050` | GST utilisation | Approved offset by registration | Output tax | I permitted by matrix | Exhaust IGST first |
| `J051` | GST deposit | Bank confirms challan | GST cash balance | Bank | No tax expense |
| `J052` | GST cash offset | Return liability discharged | GST payable or outstanding O | GST cash balance | Reconcile portal |

[review S1-51] Track each source tax share per registration and component through pending, claimed, used, reversed, reclaimed or denied. J047 and J174 may attach several reasons to the same share but post only the incremental reversal. Release only the eligible residual when outstanding reasons clear. Reconcile offset and deposit IDs to portal evidence.

### Withholding and collection at source

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J053` | Vendor TDS | Approved withholding trigger on accrued invoice | AP | Vendor TDS payable | W |
| `J054` | Vendor remittance | Pay balance after withholding | AP | Bank net | Reverse against the same bill on confirmed bank return. Do not re-withhold |
| `J055` | TDS suffered | Customer settles with evidence. Combine with J166 on one receipt [review S1-49] | Bank net + TDS suffered | AR matched gross | W |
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

[review S1-49] Combine matched deductions under one settlement ID. On 1,000 due, debit bank 820, income-tax credit 50, GST TDS receivable 20, retention receivable 100 and credit AR 990. Leave 10 disputed on AR. If the bank movement already posted through J170 debit unidentified receipts instead of bank. Do not recognise a second retention already in J020. Match tax assets separately to statements. On confirmed GST TCS credit debit GST cash balance and credit the J028 asset.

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

[review S1-131] Use these variants for ordinary payments. Each amount is the share actually handled. Multiple tenders or deductions still cover one obligation.

| Event | Debit | Credit |
|---|---|---|
| J055 plain customer collection | Bank or till. For collector cash see J055.1 | AR by receipt share |
| J054 ordinary supplier payment | AP | Bank or cash |
| Payment released before bank confirmation under release-date policy | AP | Outgoing payments clearing |
| Bank confirms that payment | Outgoing payments clearing | Bank |
| Payment definitively fails before bank debit | Outgoing payments clearing | AP reopened |
| Customer cheque returned after clearance under J073.1 | AR reopened for the returned share | Bank |
| Customer credit refunded after an existing note | AR credit balance or refund payable | Bank or original tender clearing |
| Excess supplier advance returned | Bank | Supplier advance |
| Cashier hands in a collection under J065.1 | Main cash or deposit in transit | Collector cash |

A row without an ID is an occurrence of its parent event, J054 for supplier payments and J055 for customer money. Under PRC-04 it is keyed by the parent rule and the row's event kind. Default electronic payments to confirmed posting with an outstanding reservation. A timeout leaves the reservation open. On a bank return after debit, reverse the paid share to AP against bank and reconcile confirmed charges separately. An issued-cheque book entry under J076 already credits bank.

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

[review S1-52] For disposals and consumption debit accumulated impairment as well as accumulated depreciation. Gain equals net proceeds less remaining carrying amount. Debit a negative gain as loss. On transfer or split debit source and credit destination for each contra balance moved. In J219 reciprocal dues equal carrying amount, under full balancing only. In J222 credit unused inventory directly or clear costs already expensed, never both for the same part.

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
| `J104` | Payroll | Service period approved | Gross employee cost | Salary payable before J211 and salary withholding + employee PF + employee ESI + professional tax due [review S1-53] | Project salary tax separately |
| `J105` | Employer dues | Payroll accrual | Employer PF + employer ESI | PF due + ESI due | Approved file |
| `J106` | Salary payment | Payment [review S1-53] | Salary payable for amount discharged | Bank net + salary TDS payable newly triggered | Ordinary salary at payment `R-SIT-002` |
| `J107` | Statutory settlement | Challan accepted | PF + ESI + payroll tax liabilities | Bank | Trace by authority |
| `J108` | Employee advance | Cash released | Staff advance | Bank | – |
| `J109` | Expense claim | Approved claim exceeds advance | Travel expense + I | Advance applied + staff payable | P per receipt |
| `J110` | Reimbursement | Employee paid | Staff payable | Bank | – |
| `J111` | Benefit remeasurement loss | Actuarial report, Ind AS | OCI remeasurement | Benefit obligation | Tax effect separately |
| `J211` | Recoveries and claims in the register | Same event as `J104` | Claims paid with pay: staff payable. Recoveries: salary payable | Claims: salary payable. Recoveries: staff advance + staff loan | – [decision CAT] |
| `J212` | Staff loan disbursed | Loan paid | Staff loan | Bank | – [decision CAT] |
| `J213` | Staff loan interest | Interest falls due | Staff loan | Interest income | – [decision CAT] |
| `J214` | Benefit provision | Monthly rule approved; for gratuity, a supplied actuarial figure replaces the rule | Employee benefit expense | Gratuity, leave or bonus provision | – [decision CAT] |
| `J215` | Provision used | Gratuity, encashment or bonus becomes payable | Provision + expense for any shortfall | Salary payable gross before J106 [review S1-53] | W per payroll file [decision CAT] |
| `J216` | Recovery at exit | Settlement posts notice pay or asset recovery | Salary payable | Staff advance + recovery income | Tax from the tax engine [decision CAT] |

[review S1-53] Example with gross 100 and employee dues 10. Credit salary payable 90 and dues 10 against cost 100. For loan recovery debit salary payable 5 and credit staff loan 5. At payment debit salary payable 85 and credit bank 78 and TDS payable 7. Reconcile the register by employee even in aggregate mode. For employer dues debit employer cost separately. Keep establishment, wage period and applicable labour pack revision with the register.

### Foreign currency

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J112` | FX invoice | Sale translated at transaction rate | Foreign AR in base | Sales + O | F with separate tax rate source |
| `J113` | FX close loss | Payable strengthens or monetary asset weakens [review S1-54] | FX loss | Foreign AP or asset base adjustment | No foreign units |
| `J114` | FX settlement gain or loss [review S1-54] | AR collected or AP paid at a value different from its carrying amount | Bank on receipt or AP carrying amount on payment, plus any realised loss | AR carrying amount on receipt or bank on payment, plus any realised gain | No new invoice tax |
| `J180` | FX close gain | Revaluation: receivable or foreign bank balance strengthens, or payable weakens | Foreign asset or liability base adjustment | FX gain | No foreign units. Functional amount only, like `J113` [gap GL-A-080] |

[review S1-54] For J114 losses remove the gain credit. On collection debit bank and loss, credit AR carrying amount. On payment debit AP carrying amount and loss, credit bank. Only the FX adjustment has zero foreign units.

### Branch and group

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J115` | Branch dispatch or service allocation | Same entity at cost, match transfer key | Due from branch at origin + goods in transit or allocated expense at destination | Goods or allocated expense at origin + due to branch at destination | Check registration. Pair and eliminate branch balances by key. Only goods go through J116 |
| `J116` | Branch receipt | Destination accepts J115 units at dispatch cost | Destination goods | Destination goods in transit | No second due-to |
| `J117` | Distinct registration tax | Taxable transfer, post together with J118 [review S1-122] | Due from branch tax portion | O | F on approved value |
| `J118` | Destination tax | Distinct registration, matching evidence | I, pending or denied cost [review S1-122] | Due to branch tax portion | P |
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
| `J133` | Dividend declared | Valid obligation arises | Retained earnings | Dividend payable | W check, warn on §8 and show consequences [review S1-55] |
| `J134` | Dividend funding | Separate bank deposit | Dividend bank | Bank | – |
| `J135` | Dividend paid | Beneficiary settlement | Dividend payable | Dividend bank net + TDS payable | W |
| `J136` | Grant receipt | Assured depreciable asset grant, deferral policy | Bank | Deferred grant | Taxability review |
| `J137` | Grant release | Matched eligible expense period | Deferred grant | Grant income | – |
| `J138` | Fund receipt | Qualifying non-refundable capital donation | Bank with fund tag | Special purpose fund | Donor terms required |
| `J139` | Fund spend | Approved programme service | Programme cost with fund tag + eligible I [review S1-55] | AP | P if eligible |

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
| `J190` | Source cut-over from a feed | The inventory module takes over from the feed. With an unchanged account post only the net difference against stock adjustment [review S1-138] | Inventory + stock adjustment for a shortfall | Inventory held for the feed + stock adjustment for a surplus [review S1-56] | – [decision CAT] |
| `J204` | Material consumed | A consumption or manufacture entry posts | Work in progress, order cost | Work in progress, material (or the store account if not transferred first) | – [decision CAT] |
| `J205` | Secondary item received | A manufacture entry has co-products, by-products or scrap | Item inventory | Work in progress, order cost | – [decision CAT] |
| `J206` | Order cost residual at close | A work order or job work order closes with cost left | Cost left: production variance. Negative balance: work in progress, order cost | Cost left: work in progress, order cost. Negative balance: production variance | – [decision CAT] |
| `J207` | Standard cost output with variance | Output of a standard-cost item posts | Inventory at standard + production variance if adverse | Work in progress, order cost + production variance if favourable | – [decision CAT] |
| `J208` | Disassembly | A disassembly posts, at source values | Component inventory | Finished goods inventory | – [decision CAT] |
| `J209` | Job work receipt not yet billed | Processed goods are accepted and no bill has come | Processed inventory | Stock at job worker + unbilled trade accrual | – [decision CAT] |
| `J210` | Goods returned to job worker | A return receipt posts | Before billing: stock at job worker + unbilled trade accrual. After billing: stock at job worker + AP, by debit note | Processed inventory + applicable reversed I after billing [review S1-57] | Debit note where one is raised [decision CAT] |
| `J226` | Under-absorbed overhead allocation | Posted only when the accountant accepts the year-end proposal to allocate it to closing stock. The same event adjusts finished stock value or open order cost once [decision MFG-5] [decision OPUS-5] | Inventory: work in progress and finished goods | Production overhead variance to extent previously charged, otherwise overhead recovery. Split by open order or finished stock [review S1-138] | – [decision MFG-5] |
| `J227` | Period-end stock entry | Periodic accounting only, at period end, per inventory account, for stock value less ledger balance | Stock risen: inventory. Stock fallen: inventory change | Stock risen: inventory change. Stock fallen: inventory | – [decision INV-7] |

[review S1-123] For J226 compare actual and normal capacity, eligible conversion cost, amounts already absorbed and shares still on hand. Warn on idle or abnormal cost and show the profit impact. Default those costs to expense. For periodic books include accepted valuation changes in J227 once. For perpetual books record only the incremental stock effect and tie the remaining variance to expense.

### Income tax, year-end and opening

| Rule | Event | Timing and gate | Debit | Credit | Tax handling |
|---|---|---|---|---|---|
| `J156` | Current tax | Approved computation | Current tax charge | Current tax payable | Statutory books. Tax computation differences stay in tax layer [review S1-58] |
| `J157` | Deferred liability increase | Taxable difference through earnings | Deferred tax charge | DTL | Respect origin |
| `J158` | Deferred asset increase | Recognition threshold met | DTA | Deferred tax credit | Respect origin |
| `J159` | Year-end income sweep | Physical close when transfer policy applies [review S1-58] | Income accounts | Closing result | Net contra separately |
| `J160` | Year-end cost sweep | Same close batch | Closing result | Expense accounts | Net contra separately |
| `J161` | Year-end profit | Final approved result | Closing result | Retained earnings or owner surplus | Reverse for loss |
| `J162` | Opening import | Cutover trial balance | All debit balances including contra equity | All credit balances including contra assets | Bring open taxes by reference |
| `J163` | Continuous opening | Already carried in live book | No journal | No journal | Snapshot controls only |

[review S1-132] Extend J156 with these statutory-book settlements, using each assessment and credit share once. Debit advance tax and credit bank on payment. On application debit current tax payable and credit advance tax, TDS or TCS suffered for evidenced amounts. Settle the residual by debiting payable and crediting bank. On an accepted claim reclassify excess credit to refund receivable. On collection debit bank and credit refund receivable, splitting separately earned interest to interest income.

For a GST refund transferred from a cash or input balance debit GST refund claim and credit the source balance once. On receipt debit bank and credit the claim. Recredit, rejection and appeal are separate evidence-linked movements. Never infer cash or portal credit from filing.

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
| `J177` | P27 Input service distribution | Allocate the distributable input tax debited on the original bill by beneficiary | Due from branch at distributor + I and any irrecoverable GST at recipient | Distributable input tax at distributor + due to branch at recipient | Match both legs by allocation. Under full balancing eliminate reciprocal dues only in the combined view. Under none omit both dues as in J117 and J118 [review S1-122] |
| `J178` | P29 Corporate card | Match card charge to posted supplier bill | AP | Card payable | On repayment debit card payable and credit bank. No repeat I |
| `J179` | P30 Works retention | Reclassify the approved holdback on J084 | Capital creditors | Subcontract retention payable | On payment debit subcontract retention payable and credit bank. Review W separately |

## Settlement and custody variants

[core] PRC-01 and PRC-04 extend the base events below. Each decimal suffix identifies a variant of its parent. Use the same source claim for alternatives. Select one variant per effect. Subsequent movements reference the consumed amount and reverse by link. Debit precedes credit. Warn on missing evidence and unmatched amounts, ask for a reason on entrusted money. [Settlement matching](/core/external-subledgers/#settlement-matching) supplies the shares for retail, marketplaces, food delivery, hotels and transport.

| [core] ID and event | Debit | Credit and follow-up |
|---|---|---|
| J026.1 Operator liable for its own tax | Clearing for seller entitlement | Sales excluding operator tax. For seller liability use ordinary J026 or J030 instead. Both routes feed J027 and J028 once |
| J027.1 Previously billed fee | AP gross | Clearing. Otherwise use J027 with I, pending or denied fee cost |
| J027.2 Contested debit | Disputed clearing | Settlement clearing. On recovery debit clearing or bank and credit dispute. On acceptance debit fee and applicable I or loss and credit dispute |
| J028.1 Settlement advice before bank, after J027 | Payout transit net plus evidenced tax assets and new reserves | Remaining clearing. On confirmation debit bank or J170 holding and credit transit. J029 releases a reserve to transit or confirmed bank once |
| J005.1 Card advice before bank | Transit net plus previously unbooked fee and I, or existing fee AP | Card clearing gross. Clear transit as J028.1 |
| J028.2 Negative carry | Clearing for recovered amount | Bank on actual debit, or operator payable on reclassification. Later debit that payable and bank net against gross clearing. Carrying forward alone posts nothing |
| J028.3 Separate chargeback after refund | Dispute or loss | Bank or clearing on proven additional debit. Apply J027.2 dispositions to a dispute. No further revenue reversal |
| J055.1 Collection, including cash on delivery | Collector cash, courier or franchise due | Matched AR, otherwise unapplied receipts. At agent remittance debit bank net plus AP for billed freight or accrued commission, otherwise new fee and I, against due for supported total. Leave shortage due |
| J065.1 Signed transfer | Receiving till, holder cash or transit | Sending holder cash. J066 clears deposit transit. A second signature for the same leg is evidence only |
| J073.1 Bounce after J072 | Original AR share | Bank. Restore applications once. Pre-clearance uses J073 |
| J198.1 Admitted staff recovery after J198 or J185 | Staff receivable | Prior shortage or stock adjustment up to admitted cost. Debit cash against staff receivable on repayment. Attribution alone has no journal |
| J108.1 Issue or change holder | Advance of recipient | Till for cash issue or sending advance for transfer. For hand-back debit till or confirmed bank and credit returning advance |
| J109.1 Partial liquidation | Accepted expenses and I plus actual cash returned | Advance consumed or returned, plus staff payable only for a funded shortfall owed to staff. Keep unused unreturned cash outstanding |
| J054.1 Till paid-out | Existing AP | Issuing till. For immediate expense use J068 instead. For advance use J108.1 |
| J055.2 Entrusted tips | Cash or tender clearing | Staff tips payable. At payment debit tips payable against bank or till |
| J015.1 Retained advance | Applied net advance | Earned cancellation charge. Preserve prior O and adjust only tax differences. Refund the rest through J015 |
| J067.1 Prepaid balance | Wallet at confirmed funding | Bank. On debit charge supported expense, existing AP or disputed clearing against wallet. Refund debits wallet against the original debit role. Transfer back debits bank against wallet |
| J097.1 Unconditional hire before performance | Prepaid service | Provider AP. Release by earned share through J098 to hire expense |
| J007.1 Admitted service claim | Claim expense or applicable allowance | AR for approved offset. Review J008 separately |

[core] Check a 1,180 collection with invoiced freight 100 and net cash 1,070. J055.1 leaves 10 due. A second upload changes neither AP nor bank. An advance of 100 with verified expense 60 and hand-back 25 leaves 15 with the holder and zero staff payable.

## Claim and cost variants

[core] Apply PRC-01 and PRC-04 with [claim decisions](/core/documents/#principal-and-supplier-claims) and [cost allocation](/modules/trade/). Wholesale, manufacturing, import, insurance and transport use the same recovery and cost routes. Warn on disputed estimates or tax basis. Ask for a reason before an unsupported reduction of someone's balance.

| [core] ID and basis | Debit | Credit and follow-up |
|---|---|---|
| J037.1 Earned claim accrual | Claims receivable | Charge clearing for related inventory, otherwise affected purchase cost or earned income. J187 and J186 carry a cost reduction to stock and issues. Use J002 for a separately invoiced service instead |
| J037.2 Credited, paid or partly identified | AP reduced by evidenced note, bank received or proven third-party discharge of liability | Claim settled plus unapplied principal credit for unused net capacity and separately evidenced reversed I. Tracking-only discounts use J037 directly |
| J037.3 Later identification | Unapplied principal credit | Claim or newly confirmed cost reduction. No second AP relief |
| J037.4 Accrued shortfall withdrawn | Original cost, income or charge clearing role | Claims receivable. Reverse dependent cost effects on the withdrawn share |
| J151.1 Documented compensation | Recovery due | Loss recovery income or offset to the recorded loss under policy. Keep J151 and J049 independent |
| J151.2 Realisation | Bank, debtor clearing or discharged AP | Recovery due. For a previously uncleared insured AR at final discharge debit bank plus uncovered loss net of allowance used and debit that allowance against AR instead |
| J151.3 Award reduced | Original recovery credit role | Unpaid recovery due, or refund payable if already collected |
| J173.1 External deposit and outlay | Deposit on funding | Bank. At discharge debit assessment clearing or AP and credit deposit used or broker AP incurred. An agent paying first uses the same discharge without funding. Clear the broker once |
| J187.1 Estimate | Charge clearing | Estimated charges. Apply J187 to allocated cost |
| J187.2 Matched actual | Estimate released plus excess cost to clearing and eligible I | AP actual gross plus any estimate excess to clearing. For a 60 estimate settled at 55 debit provision 60 against AP 55 and clearing 5. Leave uncovered estimates. Apply only the signed change via J187 and J186 |
| J146.1 Stage before use | Floor material | Raw materials. Consume to order WIP against floor material via J204. Direct J146 consumption or J204 direct issue replaces both legs |
| J154.1 Deemed event with retained title, also after J164 | Supported recovery or tax expense, plus assessed interest expense | O and separate interest payable. Tie to original movement and tax period. Correct by linked tax delta only. No sale or quantity movement |
| J099.1 Assessed supplier delay | Supplier interest expense | Interest payable. Use the J079 schedule and post only the unrecognised difference. Debit payable at settlement against bank and any new withholding |
| J053.1 Direct benefit without bill | Gross promotion cost | Bank net and withholding payable. If accrued, debit the existing payable instead |

[core] For MOD-MFG-R-017 a billed conversion uses J155. Before billing J209 alone includes the accrual. J034 releases that same share and J187 routes any cost delta. J210 reverses by billing status. For a claim of 320 and credit 300 identifying 280, J037.2 leaves 40 outstanding and 20 unapplied. Identifying 20 then withdrawing 20 clears both controls.

## Rights and finance variants

[core] PRC-01 and PRC-04 use [open item rights](/core/open-items/#rights-and-deductions) for project work, government supply, equipment hire, imports and export finance. Warn on unsupported differences. Ask for a reason on forfeiture or lender exposure. J108.1 and J109.1 cover field advances.

| [core] ID | Debit | Credit and settlement |
|---|---|---|
| J171.1 Outward security or funded lien | Refundable deposit or restricted margin asset | Bank. Face value alone is a memo. On closure debit bank, authorised AP application or evidenced forfeiture loss against the asset. Inward deposits remain J171 |
| J055.3 Mixed advice with J166 | Net bank or J170 holding, new tax assets, liability discharged, refundable levy deposit or newly assessed levy cost | Matched AR, released retention or gross customer advance on first receipt. On an advance of 100 with 5 withheld debit bank 95 and tax asset 5 against advances 100. Apply that gross advance by J014. A later notice for the same 5 is only evidence |
| J179.1 Operating retention | Expense bill AP | Retention payable. Release as J179. J084 capital creditors use ordinary J179 |
| J183.1 Contract cost | Contract WIP | Stores. On earned release debit job cost and credit contract WIP. Exclude from duplicate stock close |
| J038.1 Wages paid for contractor | Contractor recoverable | Bank. Apply via J039 against supplier AP using recoverable as the credit role |
| J099.2 Levy assessed | Job cost | Levy liability. Clear through J055.3 or bank. For advance funding J097 debits prepaid levy against bank and J098 releases to cost, or to liability if already assessed |
| J078.1 Direct draw | Discharged supplier AP | Debt. J080 repays principal and accrued interest. Use J171.1 for separate margin funding |
| J055.4 Reviewed sale of receivable | Bank proceeds plus discount and supported charges | Assigned AR carrying amount. For secured funding retain AR and use J078 |

[core] On 9,240 applied, bank 8,720 plus tax assets 160 and 160, new levy cost 80 and refundable deposit 120 exhaust AR. A later deposit refund debits bank against deposit. Earlier recognised retention stays outside this split.

## Refund and currency variants

[core] PRC-02 and PRC-04 extend J112 and J114 for exporters, importers, manufacturers and service providers. Use the [tax trace](/core/tax-engine/) by head. Warn on missing proof, eligibility and proposed hedge treatment. Ask for a reason on a lender shortfall.

| [core] ID | Debit | Credit and evidence |
|---|---|---|
| J112.1 Seller-funded tax | Refund due or tax cost in place of buyer AR for this share | O. Filing does not accrue it again |
| J112.2 Late assessment | Supported recoverable or expense plus interest cost | O and interest payable. Pay each obligation once |
| J112.3 Refund debit | Claim receivable | Input control on evidenced ledger debit. No entry for a draft |
| J112.4 Settlement or recredit | Bank, evidenced offset or restored input by head | Claim. A denied unrecoverable amount goes to cost against claim |
| J112.5 Recovery and reclaim | Recoverable or cost plus interest | Bank or assessment payable. Later supported reclaim debits claim against recoverable or earlier cost, excluding interest unless separately supported |
| J112.6 Incentive | Cash entitlement due or scrip due | Incentive income on supported recognition. Debit bank or issued scrip against due on fulfilment. Debit J173 customs clearing against scrip on use |
| J079.1 Loan relief | Relief due | Finance cost. On settlement debit bank or interest payable against relief due |
| J114.1 Net proceeds | Confirmed bank or previously credited J170 holding plus included fee and any loss | AR carrying amount plus any gain. For 68,600 held and 200 fee credit AR 68,000 and gain 800. Exclude a separately booked J070 fee |
| J114.2 Bilateral set-off | AP carrying amount and any loss | AR carrying amount and any gain. Consume both original foreign amounts. No bank entry |
| J114.3 Forward premium | Premium due for earned premium, or expense for incurred premium | Premium income or premium payable respectively. Allocate by policy interval. At cancellation clear carrying balances against settlement and take only residual gain or loss |

[core] At a confirmed debit of 60,000, cash 54,000 and evidenced recredit 6,000 clear J112.3 exactly. A late scroll is evidence on the same application. Insured losses use J151.1 to J151.3.

## Periodic unfinished orders

| [core] ID | Target | Debit on rise | Credit on rise |
|---|---|---|---|
| J227.1 | Eligible unfinished conversion less assigned ledger amount | Order WIP | Inventory change. Reverse for a fall |

[core] J227.1 complements J227 under [MOD-MFG-R-005](/modules/manufacturing/). At the same committed cut, subtract assigned order WIP in the book, including earlier closes, from eligible unfinished order cost after output and losses. Exclude floor material counted by J227. Warn on unassigned amounts and reconcile separately. Target 120 against assigned 80 adds 40, then zero on replay.

[core] Split late cost by actual remaining and issued shares. In perpetual books J187 changes the receipt and J186 follows issues to COGS, losses or downstream orders. In periodic books carry the full purchase or conversion correction through expense and adjust only remaining value under J227 and J227.1. Of 100 extra with 30 held and 70 sold, 30 raises closing inventory and 70 stays in cost. Never capitalise the sold share through J226.

## Worked tests


All amounts below are synthetic INR test inputs. Tax values are supplied by the test fixture and imply no statutory rate. D and C denote debit and credit.

### Balance checks for the 228 base rules

[review S1-120] For a baseline test of each rule use the amounts below in the order of its debit and credit columns. A zero pair means no journal. For every unlisted rule use 100 on each side, selecting a single applicable pair. Where the rule has alternate directions, test the opposite pair too. Test any subsequent settlement or release as a separate event for its own matched amount. These arithmetic checks supplement the worked scenarios and the pack's full tests for eligibility, account selection and timing.

| Rules | Debit amounts | Credit amounts | Case |
|---|---|---|---|
| J074, J077, J163 | 0 | 0 | Evidence or snapshot only |
| J001, J002, J003, J004, J006, J011, J016, J024, J026, J030, J036, J037, J112, J119, J169, J193 | 110 | 100+10 | Combined sale or supplier credit |
| J005 | 98+10+2 | 110 | Fee net of recoverable input |
| J009, J014, J015, J027, J032, J034, J035, J045, J068, J070, J083, J084, J085, J093, J097, J120, J139, J173, J195, J199 | 100+10 | 110 | Matched tax share |
| J017 | 110 | 70+30+10 | Two obligations |
| J020 | 90+20 | 100+10 | Unconditional retention |
| J028 | 92+2+1+5 | 100 | Net payout and reserve |
| J031 | 20+88 | 100+8 | Deposit 22 includes prior tax 2 |
| J038, J106, J130, J135, J182, J209, J216, J222, J226 | 100 | 90+10 | Two credit components |
| J047 | 10+1 | 10+1 | Reversal with interest |
| J055, J063, J092, J102, J166, J215 | 90+10 | 100 | Two debit components |
| J080, J144 | 80+20 | 98+2 | New withholding |
| J090 | 55+60 | 100+5+10 | Disposal gain |
| J091 | 33+60+10 | 100+3 | Disposal loss |
| J104 | 100 | 85+8+4+3 | Before salary withholding |
| J105 | 8+4 | 8+4 | Employer dues |
| J176 | 9+1 | 9+1 | Interest and fees accrued |
| J107 | 8+4+3 | 15 | Dues paid |
| J109 | 100+10 | 40+70 | Advance applied |
| J114 | 110 | 100+10 | Realised gain |
| J115 | 80+80 | 80+80 | Full branch balancing |
| J121 | 100 | 80+20 | Sale elimination with all stock held |
| J132, J197, J202 | 80+30 | 100+10 | Two components on each side |
| J155 | 100+2 | 80+22 | Worker charge 20 |
| J162 | 60+40 | 70+30 | Opening balances |
| J177 | 60+50+10 | 60+60 | Distribution including denied share |
| J190 | 96+4 | 100 | Shortfall |
| J191 | 95+5 | 100 | Cost above accrual |
| J200 | 90+10+100+10 | 100+100+10 | Return 100 then sale 110 |
| J207 | 90+10 | 100 | Adverse variance |
| J210 | 80+22 | 100+2 | Return after billing |
| J211 | 10+20 | 10+12+8 | Claim and two recoveries |
| J217 | 70+40 | 30+70+10 | Consumed asset cost 70 |
| J219 | 100+40+60 | 100+40+60 | Full balancing at carrying amount |
| J220 | 60+40 | 100 | Loss after exhausting surplus |
| J224 | 100+40 | 100+40 | Split with accumulated depreciation |

### End-to-end examples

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

[review S1-56] J190 cutover with 100 held and 105 counted debits inventory 105 and credits feed inventory 100 and adjustment 5. With 96 counted debit inventory 96 and adjustment 4 against feed inventory 100. Use J190 instead of J189 or J162 for the same opening units.

[review S1-57] J210 after J155 with material 80, service 20 and input 3 debits stock at worker 80 and AP 23 against processed inventory 100 and input 3. With a commercial note only, use its evidenced amount and show any cost variance separately.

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

[review S1-133] Track release by award lot. Deduct prior estimated releases from the amount available on expiry. On redemption clear only the remaining carrying amount. For a 100 sale with 20 tender value, 15 liability and 80 cash, debit cash 80, liability 15 and loyalty discount 5 against revenue and tax totalling 100 under a gross presentation. If net sales already reflect the discount omit that leg. Reverse any prior estimate for redeemed points as needed.

### Exchange remainder

At the counter, the new bill in an exchange (`J200`) may be smaller than the return. The remainder left on exchange clearing is refunded by default. It may be kept as customer credit only when the bill names a customer: [decision POS-6]

- By default it is refunded under the counter refund rule (`J199`): debit exchange clearing; credit till, settlement clearing or voucher liability. The return leg has already posted sales returns and output tax, so they are not posted again. [decision POS-6]
- Where the bill names a customer, it may instead be kept as customer credit: debit exchange clearing; credit the customer's receivable, as a credit [open item](/core/open-items/). [decision POS-6]

### Periodic stock accounting

Perpetual accounting is the default. An entity may choose periodic accounting, where stock is valued in the books at period end and not at each movement. Quantities are tracked either way. For a periodic entity: [decision INV-7]

- Purchases post to a purchases account. Where a rule that records a purchase, a supplier return, a supplier note or an added cost debits or credits inventory (for example `J032`, `J033`, `J037`, `J187` and `J191`), the purchases account takes the place of inventory. `J034` still clears the receipt accrual. [decision INV-7]
- A stock movement alone, such as a sale, issue, count or production entry (for example `J010`, `J150`, `J183`, `J185` and `J204`), writes its stock entry and no movement journal on either side. For a combined job-work event post just conversion purchases and I against AP. [decision INV-7] [review S1-59]
- [review S1-59] Opening stock is carried or imported once. Closing stock is adjusted by the period-end stock entry `J227`. It brings each inventory account from the opening stock it carries to the closing stock value. [decision INV-7]

### Year-end sweep

`J159` to `J161` must run for each combination of dimension values, branch included. [gap GL-A-033]

- [review S1-58] Reverse nonzero functional balances by account, dimension tuple and currency. Keep remaining currency-only detail in the [linked currency register](/core/ledger-kernel/#linked-currency-register). Never force opposing signs into one line. J159 to J161 are parts of one closing journal, with the result bridge netted when appropriate.
- Each combination then gets one line on the closing result account for its net functional amount. No line is needed when the net is zero.
- Lines are dated on the period end, in the closing period. [gap GL-A-033]

### Discounts

By default `J006` keeps the discount netted in sales, with no separate discount line. [gap GL-A-063] If a pack offers a gross presentation, it is an option of `J006`, not a second rule. It must leave the receivable, the tax base and output tax unchanged. [gap GD-B-009]

### Advance application

- The posting date of `J014` and `J039` follows an entity setting that a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change, dated and audited [decision CORE-7]. The options are: the later of the advance payment date and the invoice posting date (default), the advance payment date, or the date the application is made. [gap GL-A-073]
- If that date falls in a closed or locked period, or the application is entered after a year-end close that covers the date, it is never refused. An actor with the right to post there (an access permission) posts on the date. For anyone else it posts in the first open period, linked to the intended date, with a note that names the period. The platform never moves it silently. [gap GD-A-016] [decision SWEEP-R3-11]
- An advance keeps its historic rate. On application, the difference = units × advance rate − units × invoice rate, each rounded in functional currency. Apply this to monetary advances. For a nonmonetary advance translate covered consideration at its historical rate and use that amount for release. For a customer advance a positive difference is a gain; for a supplier advance it is a loss. [gap GD-C-028] [review S1-54]

### Receipt accruals and bill matching

These rules apply to `J033`, `J034` and `J099`. Accruing receipts of non-stock items is an entity setting, off by default, that a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change, dated and audited [decision CORE-7]. [gap GD-A-037]

- Release is per receipt line, dated on the bill date: the smaller of billed and received quantity × receipt price × receipt rate. It never exceeds what is still accrued on that line. A bill quantity beyond the open receipts posts as an ordinary bill.
- Open quantity = received quantity less supplier returns less quantity already billed. A return before billing reverses its part of the accrual.
- A bill that names only the order line consumes that line's receipts oldest first. A negative quantity releases them newest first.
- [review S1-50] Restore only a billing reversal for quantities still held, by original receipt allocation shares. Physical returns reduce matched quantities and receipts together. A price-only note leaves quantities unchanged. Lock each receipt share and cap cumulative releases and restorations at original amounts. [gap GD-A-037]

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

[review S1-121] One unit received at 10 × 80 and billed at 11 × 82 before tax gives debit accrual 800, price variance or added cost 80 and FX loss 22 against AP 902. Reconcile actual rounded layer shares. After billing a return at cost 100 for agreed net credit 95 debits supplier return clearing 95 and variance 5 against inventory 100. That clearing can be a distinct debit subaccount of the receipt accrual control. J036 clears only this share with the note.

### Deferral proration

For `J018` and `J098`, an entity setting chooses the basis: days (default) or months, and for months one of the three shares below [decision OPUS-2]. A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change it; the change is dated and audited [decision CORE-7]. Warn on missing or inverted dates and hold unscheduled amounts deferred. Cap release at service end. [gap GL-A-085] [review S1-60]

- **Days:** period amount = net × days in the period ÷ days of service, both counted including the first and last day. [gap GL-C-054]
- **Months:** Sum inclusive service days in each calendar month divided by actual days in that month. Allocate net by each period's share of those weights without intermediate rounding. A single day in February has weight 1/28 or 1/29. [gap GL-C-054] This day-weighted share is the default within the months basis. The entity may choose one of two other shares [decision OPUS-2]:
  - **Equal whole months:** every calendar month that the service touches takes one equal share, however many of its days are served. Service from 16 January to 15 April touches four months, so each takes one quarter.
  - **Effective months rounded:** effective months = calendar months touched × (service end − service start) ÷ (last day of the end month − first day of the start month), rounded to one decimal. A month takes net ÷ effective months, limited to what is not yet recognised. In a partial period, multiply that share by (period end − period start) ÷ (last day of its end month − first day of its start month), rounded to one decimal. These differences do not add a day. Where the effective months round to zero, the schedule uses the days basis. [gap GL-C-054] [gap GP-C-022]
- A schedule keeps the basis it started with until it ends. A change of the setting applies to schedules created after it. A schedule brought in by migration keeps the basis of the system it came from, recorded on the schedule, so its remaining months match the amounts already released. If that basis is unknown, the migration spreads the remaining balance over the remaining service on the default and lists the schedule for review. [decision OPUS-2]
- Keep errors local to the affected schedule line. [gap GP-C-022] [review S1-60]
- [review S1-60] Each period receives rounded cumulative entitlement less previous releases, calculated to the currency precision, separately for transaction and functional currency. The final period takes exactly what remains, even if negative, so the schedule totals the net. [gap GL-A-085]
- A stop date earlier than the service end must not release the whole balance. The period that reaches it recognises only the part up to and including the stop date, on the chosen basis, and the rest stays deferred until a credit note, refund or explicit forfeiture entry clears it. The rule that the final period takes what remains applies only to the period reaching the service end. [gap GP-C-021]

### Exchange differences

A difference is computed for each settled item: settled units × settlement rate − the carrying amount allocated to those units including any unreversed revaluation, both rounded in functional currency. [gap GL-A-082] [review S1-54]

| Item | Positive difference | Negative difference |
|---|---|---|
| Receivable or other asset-side item | Gain | Loss |
| Payable or other liability-side item | Loss | Gain |

- The sign follows the item's actual debit or credit exposure, including advances and credit notes, not the kind of settlement document. Each difference links both the settled item and the settling document. [review S1-54]
- Settled units include the item's rows in the [linked currency register](/core/ledger-kernel/#linked-currency-register), which carry no functional amount. [decision OPUS-3]
- The gain or loss account must be in the entity's functional currency. If it is missing or in another currency, the line posts to the unassigned postings account and an exception is raised; the posting is not refused. [gap GL-A-082] [decision SWEEP-R3-10]
- A draft receipt or payment whose two sides differ shows one exchange-difference line. It is recalculated on every change and removed when zero. A gain or loss account that is missing or in the wrong currency gives a warning on the draft. At posting, the line goes to the unassigned postings account and an exception is raised. [decision CORE-15] [decision SWEEP-R3-10] A missing cost centre gives a warning on the draft. At posting it does not stop: the line takes the entity's default cost centre and an exception is raised. [decision CORE-15] If the entity has no default cost centre either, the line posts without a cost centre and the exception still asks for one. [decision CORE-15] [gap GL-A-100]
- Revaluation and realisation lines (`J113`, `J114`, `J180`) change the functional amount only. Their transaction-currency amount is zero, so the foreign balance does not move, and the amount is not rounded again. [gap GL-C-051]

### Bank statement lines

A statement line holds the net cash movement and the fee included in it. [gap GL-A-092]

- A fee reported outside the amount is folded in once: it reduces a deposit or increases a withdrawal, and is added to the included fee. With neither amount, it becomes a withdrawal.
- [review S1-61] Warn on inconsistent or mixed signs. Keep raw evidence and split into identified movements or retain an unmatched row pending clarification. A fee exceeding proceeds can yield a net debit.
- For a receipt, the journal shows the bank at the deposit, the fee on bank fees (with eligible input tax) and the counterparty at deposit plus fee. For a payment, the bank is at the withdrawal and the counterparty at withdrawal less fee. [gap GL-A-092]

Entries created from a statement line are for its unallocated remainder only, journals included. Recheck absolute availability under lock. Return existing matches on replay and retain excess separately. [gap GL-A-096] [review S1-61]

- The bank-side amount is fixed. The other side = bank amount × bank-side rate ÷ other-side rate, rounded to that currency's precision.
- For an own-account transfer, the platform proposes the mirror line only if exactly one unreconciled line on another own bank account has the opposite amount within the matching window. The window is a setting, default 3 days each side; zero means the same day. A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) changes it, and the change is dated and audited [decision CORE-7].
- The transfer and both matches commit together. A mirror line that is already reconciled is refused. [gap GL-A-096]

[review S1-61] Where only the debit is known, debit transfer in transit and credit source bank. On arrival debit destination bank and credit transit instead of repeating J069. Treat bank feed confirmation of a booked voucher as J077.

## How rules are extended

| Need | Mechanism |
|---|---|
| Different account for a class of items or parties | Rows in account determination tables |
| Extra lines on an existing event (for example, a cess) | Tenant extension lines at the declared extension point. Commission accrual is a catalogue rule, `J225` [decision TRD-4] |
| A new event for a custom tenant document | [core] PRC-05 tenant template composed from allowed primitives; must balance; cannot touch control accounts except through sub-ledgers. A bank ledger is the exception: an event may post to it, and the line is a book entry to be matched in reconciliation [decision CORE-10] |
| Industry behaviour | Use [core] [feed coverage and settlement](/core/external-subledgers/) or [module: manufacturing] [job work](/modules/manufacturing/) under C1. [pack] Select mappings only |
| Law change | Pack version with dated rule; old periods keep the old version |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PRC-01 | Events J001 to J110 (sales, purchases, tax, cash, assets, accruals, people) as versioned rules with golden tests | P0 |
| PRC-02 | Events for foreign currency, branch and group, owners and equity, year-end and opening | P0 |
| PRC-03 | Events for leases, grants and funds, production values, deferred tax | P1 |
| PRC-04 | Replay recognition by composite event key for every base rule and numbered variant. Bind the variant to the effect so changing the variant cannot replay its origin | P0 |
| PRC-05 | Tenant extension lines and custom templates within guard rails | P1 |
| PRC-06 | Catalogue published as a machine-readable resource for agents | P0 |
