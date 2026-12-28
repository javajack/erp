---
title: "Manufacturing and job work"
description: "The sector pack for small and mid-size factories, principals who send goods for job work, and job workers who process them."
sidebar:
  order: 7
---

[pack] SEC-MFG requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: inventory], [module: manufacturing], [module: assets and projects]. Apply the [layer map](/product/layer-map/) across channels.

This pack sits on the finance core and the [manufacturing module](/modules/manufacturing/). The module owns bills of material (BOM, the list of inputs and outputs for a product), work orders and job cards. It sends movement facts to the kernel. This page adds what an Indian factory needs on top: statutory job-work tracking, costing norms, rule-pack parameters, registers and reports.

Terms used here. The **principal** owns goods and sends them for processing. The **job worker** processes goods belonging to another registered person. **WIP** is work in progress. An **absorbed overhead** is factory overhead charged into the cost of output. A **challan** is a delivery document that moves goods without a sale.

[Build guide for manufacturing and job work](/sectors/deep-dives/manufacturing-and-job-work/)

## Who this covers

Sizes and visit patterns in this table are common practice, not sourced.

| Sub-type | Typical structure | Who keeps books | Accountant visits |
|---|---|---|---|
| Engineering and auto components | One or two units; makes to customer schedule; uses customer tools | In-house accounts clerk | Monthly |
| Plastics and packaging | Single unit; high scrap and regrind; electricity heavy | Clerk or owner | Monthly |
| Food processing | Single unit or a few; batch and expiry control | Clerk | Monthly |
| Chemicals | Batch process; joint products; effluent cost | Accounts team | Monthly or weekly |
| Textiles and garments | Chains of job workers for dyeing, printing, stitching, finishing | Clerk plus supervisor registers | Monthly |
| Printing | Job shop; paper bought by the press or supplied by the customer | Owner or clerk | Monthly or quarterly |
| Principal with outside job workers | Any of the above with processing outsourced (`05-224`) | Principal keeps the job-work account | Monthly |
| Pure job worker | Processes customer material; bills labour and processing | Owner | Quarterly |

## How money moves

~~~mermaid
flowchart LR
  PO[Purchase order] --> GR[Goods receipt]
  GR --> PB[Supplier bill]
  GR --> ISS[Issue to production]
  ISS --> WIP[Work in progress]
  GR --> JWO["Challan to job worker"]
  JWO --> JWR["Processed goods back"]
  JWR --> WIP
  WIP --> FG[Finished goods and scrap]
  FG --> INV[Sale or export invoice]
  INV --> RC[Receipt]
  PB --> PAY["Payment within due date"]
  WIP --> CL["Month close: overhead, WIP count, job-work ageing"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Raw material bought | Purchase order, goods receipt, supplier bill | Daily | Purchase and accounts |
| Material issued to line | Issue slip or work order consumption (several issues per order are normal, `08-192`) | Daily | Stores |
| Material sent for job work | Delivery challan, e-way bill | Daily or weekly | Stores |
| Processed goods returned | Return challan, job worker invoice | Weekly | Stores, accounts |
| Production completed | Production entry | Daily | Production |
| Scrap and by-product sold | Tax invoice, weighment slip | Weekly | Stores, accounts |
| Finished goods sold | Tax invoice, e-invoice, e-way bill | Daily | Sales |
| Export shipment | Export invoice, shipping bill | Per shipment | Sales, customs agent |
| Power, fuel and wages | Utility bill, payroll run | Monthly | Accounts |
| Stock and WIP count | Count sheets | Monthly or quarterly | Stores, accountant |
| ITC-04 and GST returns | Challan register, books | Monthly, half-yearly or annual | Accountant |

## Masters and documents

### Master fields beyond the core

| Master | Field | Why |
|---|---|---|
| Item | Type: raw material, component, packing, consumable, WIP, finished, by-product, scrap, tool | Valuation, accounts and returns |
| Item | HSN, job-work service class, stock unit, alternate unit, weight per unit | Tax rate, challan and yield |
| Item | Scrap or waste flag, with the class used for reverse charge and tax deduction | Scrap tax rules |
| Item | Standard consumption and normal loss percentage (on the BOM) | Variance and abnormal loss |
| Party (supplier) | Udyam number, micro or small flag, dated classification, written credit days | 45-day rule |
| Party (job worker) | Registered or not, GSTIN, premises declared as additional place of business, default process | Section 143 conditions |
| Party (customer) | Job-work principal flag, export flag, tool ownership arrangement | Custody and billing |
| Tool or mould | Owner (self, customer, supplier), location, shots or life used, asset link | Custody, depreciation, exclusion from return limits |
| Entity | Own MSME class, factory licence number, GST export undertaking reference and year, cost-record class | Printing and applicability |
| Cost centre | Production or service, normal capacity and its unit, allocation basis | Overhead absorption |

### Documents

| Document | Issued or received | Statutory content and notes |
|---|---|---|
| Tax invoice for goods | Issued | Core GST fields, HSN to the digit count for turnover (`01-029`, `01-064`); e-invoice where applicable (`01-084`) |
| Delivery challan for job work | Issued by principal | Number up to 16 characters, date, both parties and GSTINs, HSN, description, quantity, taxable value, tax where movement is for supply, place of supply if inter-State, signature (`01-068`, `S-MFG-007`) |
| Endorsed or onward challan | Principal or job worker | Keeps the link to the original challan and its clock (`S-MFG-007`) |
| Job work invoice | Job worker to principal | Service code, taxable value of processing and of goods the job worker used; rate by class (`S-MFG-009`, `S-MFG-010`) |
| E-way bill | Principal or registered job worker | Inter-State job-work movement needs it whatever the value (`01-112`) |
| Self-invoice and payment voucher | Issued | For scrap and other reverse-charge purchases from unregistered persons (`01-058`, `01-381`, `01-282`) |
| Buyer declaration for scrap | Received by seller | Manufacturing-use declaration that removes collection at source (`02-085`) |
| Export invoice and shipping bill | Issued | Undertaking or tax-paid endorsement (`01-294`); drawback serial on the shipping bill where claimed (`S-MFG-035`) |

## Accounting treatment

### Chart overlay

The base chart already has production WIP (`A069`), stock at job worker (`A063`), manufactured sales (`R219`), job work fees (`R230`) and job work charges (`X279`). The overlay enables these and adds:

| Account role to add | Core group |
|---|---|
| Raw materials, components, packing materials, consumables, stores and spares | Inventories |
| Finished goods; by-products; scrap stock | Inventories |
| Moulds, dies, jigs and tools | Property, plant and equipment |
| Customer advance for tooling | Other current liabilities |
| Factory overhead control; production overhead absorbed | Expenses (contra pair) |
| Unabsorbed overhead; abnormal loss; purchase price variance; usage variance | Expenses |
| Power and fuel | Other expenses |
| Input tax not available (samples, destroyed goods) | Expenses |
| Export incentive receivable; export incentive income | Other current assets; other operating revenue |
| GST tax deducted credit; income-tax credit receivable; tax collected at source payable | Tax assets and liabilities |
| Interest payable to micro and small suppliers (not deductible) | Other current liabilities and finance cost |

### Valuation, cost and revenue timing

- Inventory is carried at the lower of cost and net realisable value (NRV, expected selling price less costs to complete and sell) (`04-052`), by specific identification, FIFO or weighted average (`04-054`).
- Cost includes direct labour and a systematic share of fixed and variable production overheads. Fixed overhead uses normal capacity; what is not absorbed is expensed (`S-MFG-014`, `04-053`, `04-378`).
- Abnormal waste of material, labour or other production cost is never carried in stock (`S-MFG-015`).
- Small by-products and scrap are measured at NRV and deducted from the main product's cost. Joint costs are split on a rational, consistent basis (`S-MFG-016`).
- Standard cost is acceptable only when it approximates actual, with standards reviewed regularly (`S-MFG-017`). The pack therefore keeps standards for control and restates closing stock to actual at close when the gap is material.
- Materials are not written down if the finished goods will sell at or above cost (`S-MFG-018`).
- Revenue is recognised on sale of goods under the core revenue rules. Goods sent for job work are not sold and stay in the principal's stock. A job worker never records the principal's goods as its own stock.

### Dimensions and cost centres

Branch or unit, cost centre (production line, machine group, utility, stores), product group, work order or batch, and job-work challan reference.

### Power, fuel and overhead allocation

Electricity is exempt from GST, so there is no GST credit on the energy charge (`S-MFG-036`). The power bill is coded to utility cost centres, and the [core] [allocation rules](/core/dimensions-and-books/#cost-allocation) share it by sub-meter reading, machine hours or a fixed ratio [decision OPUS-17]. The fixed portion (demand charge) goes into fixed overhead and follows the normal-capacity rule; the energy portion is variable overhead.

### Tools, dies and moulds

A mould owned by the factory is capitalised, or expensed if immaterial; small tools may be aggregated (`S-MFG-019`). Sending it to a job worker moves custody only, with no return clock (`S-MFG-002`). A customer-owned mould held by the factory is a memorandum record with no value in the books.

### Worked entries

Amounts are illustrations. Rates come from parameters; 18% goods and 2% withholding are used only to show the arithmetic.

### J1 Raw material from a micro supplier

Perpetual stock; CGST and SGST on an intra-State bill.

| Account | Debit | Credit |
|---|---:|---:|
| Raw material inventory | ₹5,00,000 |  |
| Input CGST | ₹45,000 |  |
| Input SGST | ₹45,000 |  |
| Trade payables, micro and small |  | ₹5,90,000 |
| **Total** | **₹5,90,000** | **₹5,90,000** |

### J2 Issue to production

Work order consumption.

| Account | Debit | Credit |
|---|---:|---:|
| Production WIP | ₹4,00,000 |  |
| Raw material inventory |  | ₹4,00,000 |
| **Total** | **₹4,00,000** | **₹4,00,000** |

### J3 Month-end overhead absorption

Actual fixed overhead of ₹1,20,000 is already in expense. At normal capacity of 12,000 units and output of 8,000, absorb 8,000 × ₹10 through J148. The ₹40,000 balance stays in expense under [MFG-4](/modules/manufacturing/).

| Account | Debit | Credit |
|---|---:|---:|
| Production WIP | ₹80,000 |  |
| Factory overhead recovery |  | ₹80,000 |
| **Total** | **₹80,000** | **₹80,000** |

### J4 Completion with saleable scrap

Scrap at NRV reduces the main product cost.

| Account | Debit | Credit |
|---|---:|---:|
| Finished goods | ₹4,68,000 |  |
| Scrap stock | ₹12,000 |  |
| Production WIP |  | ₹4,80,000 |
| **Total** | **₹4,80,000** | **₹4,80,000** |

### J5 Finished goods destroyed by fire

Stock cost ₹1,00,000; input tax of ₹12,600 attributable to its materials is reversed (`04-388`).

| Account | Debit | Credit |
|---|---:|---:|
| Abnormal loss | ₹1,12,600 |  |
| Finished goods |  | ₹1,00,000 |
| Input CGST |  | ₹6,300 |
| Input SGST |  | ₹6,300 |
| **Total** | **₹1,12,600** | **₹1,12,600** |

### J6 Inputs sent to a job worker

No GST; ownership unchanged.

| Account | Debit | Credit |
|---|---:|---:|
| Stock at job worker | ₹2,00,000 |  |
| Raw material inventory |  | ₹2,00,000 |
| **Total** | **₹2,00,000** | **₹2,00,000** |

### J7 Processed goods back with the job worker bill

Residual job-work rate 18% on ₹50,000; contractor tax at 2% on the value before GST, because the GST is shown separately (`S-LIT-004`). If it is not, the whole bill is the base.

| Account | Debit | Credit |
|---|---:|---:|
| Production WIP | ₹2,50,000 |  |
| Input CGST | ₹4,500 |  |
| Input SGST | ₹4,500 |  |
| Stock at job worker |  | ₹2,00,000 |
| Trade payables |  | ₹58,000 |
| Tax deducted at source payable |  | ₹1,000 |
| **Total** | **₹2,59,000** | **₹2,59,000** |

### J8 Inputs not returned within the limit

Challan value ₹40,000 at 18%. Tax is dated back to the send-out date and interest is added when computed. The job worker reimburses the tax in this example. Where the job worker does not bear it, the debit is an expense of the principal and no receivable is shown.

| Account | Debit | Credit |
|---|---:|---:|
| Receivable from job worker | ₹7,200 |  |
| Output CGST |  | ₹3,600 |
| Output SGST |  | ₹3,600 |
| **Total** | **₹7,200** | **₹7,200** |

### J9 Job worker bills textile processing

5% class. The customer material received is a quantity record only. Record our own conversion cost separately and move that cost to cost of sales on delivery (J150).

| Account | Debit | Credit |
|---|---:|---:|
| Trade receivables | ₹1,05,000 |  |
| Job work fees |  | ₹1,00,000 |
| Output CGST |  | ₹2,500 |
| Output SGST |  | ₹2,500 |
| **Total** | **₹1,05,000** | **₹1,05,000** |

### J10 Job worker receives payment net of tax deducted



| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹1,03,000 |  |
| Income-tax credit receivable | ₹2,000 |  |
| Trade receivables |  | ₹1,05,000 |
| **Total** | **₹1,05,000** | **₹1,05,000** |

### J11 Metal scrap sold to a registered buyer

Value ₹4,00,000; GST 18%; income-tax collection at 2% on ₹4,72,000, the amount payable including GST. The law speaks of the amount payable by the buyer (`S-LIT-007`) and does not settle whether GST counts, so this is the default of `tcs.base` and not a rule; the system warns that many exclude GST. On that view the tax is ₹8,000 and the receivable ₹4,80,000. Until 28 December 2026 this entry used the value before GST. The buyer deducts GST TDS at 1% plus 1%.

| Account | Debit | Credit |
|---|---:|---:|
| Trade receivables | ₹4,81,440 |  |
| Scrap sales |  | ₹4,00,000 |
| Output CGST |  | ₹36,000 |
| Output SGST |  | ₹36,000 |
| Tax collected at source payable |  | ₹9,440 |
| **Total** | **₹4,81,440** | **₹4,81,440** |

### J12 Receipt for the scrap sale



| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹4,73,440 |  |
| GST TDS credit | ₹8,000 |  |
| Trade receivables |  | ₹4,81,440 |
| **Total** | **₹4,81,440** | **₹4,81,440** |

### J13 Plastic scrap bought from an unregistered dealer

Reverse charge; credit taken where eligible.

| Account | Debit | Credit |
|---|---:|---:|
| Raw material inventory | ₹1,00,000 |  |
| Input CGST, reverse charge | ₹9,000 |  |
| Input SGST, reverse charge | ₹9,000 |  |
| Trade payables |  | ₹1,00,000 |
| Reverse charge CGST payable |  | ₹9,000 |
| Reverse charge SGST payable |  | ₹9,000 |
| **Total** | **₹1,18,000** | **₹1,18,000** |

### J14 Free samples

Cost ₹5,000; related input tax ₹900 reversed.

| Account | Debit | Credit |
|---|---:|---:|
| Samples and promotion expense | ₹5,900 |  |
| Finished goods |  | ₹5,000 |
| Input CGST |  | ₹450 |
| Input SGST |  | ₹450 |
| **Total** | **₹5,900** | **₹5,900** |

### J15 Own mould bought



| Account | Debit | Credit |
|---|---:|---:|
| Moulds, dies and tools | ₹3,00,000 |  |
| Input CGST | ₹27,000 |  |
| Input SGST | ₹27,000 |  |
| Trade payables |  | ₹3,54,000 |
| **Total** | **₹3,54,000** | **₹3,54,000** |

### J16 Export under an undertaking

No GST charged.

| Account | Debit | Credit |
|---|---:|---:|
| Trade receivables, foreign currency | ₹8,30,000 |  |
| Export sales |  | ₹8,30,000 |
| **Total** | **₹8,30,000** | **₹8,30,000** |

### J17 Interest on a late micro supplier

₹5,90,000 late for one month, assuming for illustration a 5.5% bank rate (so 16.5% a year).

| Account | Debit | Credit |
|---|---:|---:|
| Interest to micro and small suppliers (not deductible) | ₹8,113 |  |
| Interest payable |  | ₹8,113 |
| **Total** | **₹8,113** | **₹8,113** |

## GST

### Job work

| Point | Rule | Parameter |
|---|---|---|
| Return limits | Inputs 1 year; capital goods 3 years (`S-MFG-001`); extensions up to 1 and 2 more years (`S-MFG-003`) | `gst.jobwork.return_limit` |
| Excluded from limits | Moulds, dies, jigs, fixtures, tools (`S-MFG-002`) | item class |
| Direct dispatch | Clock starts when the job worker receives (`05-093`) | `gst.jobwork.clock_start` |
| Missed limit | Deemed supply on the send-out date (`S-MFG-004`) | posting rule |
| Supply from job worker premises | Needs declared additional place unless job worker is registered or goods are notified (`S-MFG-006`) | party flag |
| Waste and scrap | Registered job worker supplies it on tax; else the principal (`S-MFG-005`) | party flag |
| Intimation | ITC-04: half-yearly (April and October periods) above ₹5 crore of previous year turnover, else annual, due 25th of the following month (`01-193`, `01-194`) | `gst.itc04.period`, `gst.itc04.turnover_threshold` |
| Principal credit | Available even when goods go directly to the job worker (`S-MFG-008`) | tax rule |

Job-work rates come from `gst.rate` by service class and date. On 27 December 2026: 18% residual (`S-MFG-009`); 5% for the listed classes, which include tailoring services (`S-MFG-010`); 1.5% for diamonds (`S-MFG-011`); 18% for alcoholic liquor, with leather goods and footwear outside the 5% hides entry (`S-MFG-012`). The value of principal-owned moulds stays out of job-work value only if the job worker's price already reflects it (`S-MFG-013`).

### Other GST points

- **Composition.** The ceiling is ₹1.5 crore of preceding-year turnover, ₹75 lakh in the listed States, with exclusions (`01-012`). Makers of ice cream, pan masala, tobacco goods and aerated water, and from 1 April 2022 of fly ash goods, bricks and roofing tiles, cannot use it (`S-LGS-080`, `S-LGS-098`); the bar is on the maker, not a trader. The list is dated data, and an own-made item on it warns. A qualifying manufacturer pays 0.5% central tax, plus the State share (`01-014`), cannot collect tax or take credit and cannot make inter-State outward supplies (`01-015`). Parameters `gst.composition.threshold`, `gst.composition.rate`.
- **E-invoice.** Turnover above ₹5 crore in any year from 2017-18 brings it in (`01-076`, `01-084`).
- **E-way bill.** General threshold above ₹50,000 (`01-110`); States differ, for example West Bengal exempts specified job-work movements (`01-285`).
- **Time of supply of goods.** Advances on goods do not trigger tax for non-composition suppliers (`01-043`).
- **Reverse charge.** Metal scrap (`01-381`) and used cooking oil, plastic waste, tyre waste and e-waste (`01-282`) bought from unregistered persons.
- **GST TDS on scrap.** Specified registered buyers of metal scrap from registered suppliers deduct under section 51 (`01-183`), extended to the other waste classes (`01-184`). The general rule applies above a ₹2.5 lakh contract value (`01-182`).
- **Blocked and reversed credit.** Lost, stolen, destroyed, written-off goods, gifts and free samples lose credit (`04-388`, `11-009`). A sample that is a supply under Schedule I keeps it (`11-010`). Factory building works are largely blocked (`01-216`).
- **Pending change.** The 57th Council recommended allowing credit on free samples and goods destroyed on expiry (`S-MFG-030`). The amendment Bill covers expired goods destroyed under law (`S-MFG-031`); it passed the Lok Sabha on 24 December 2026 (`S-MFG-032`), and Parliament approved it on 28 December 2026 with a proposed start of 1 April 2027 (`S-LGS-058`). Assent was not found, so it is not yet treated as law. [core] The tax engine applies the present block by default until a commenced provision exists. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4]
- **Capital goods.** No credit on tax that is also depreciated (`01-212`). Common capital goods are apportioned over five years (`01-230`). On sale, pay the higher of the reduced credit and tax on the sale price (`11-011`, `11-012`).
- **Unpaid suppliers.** Credit is reversed if value and tax are unpaid after 180 days, and taken again on payment (`01-225`).
- **Exports.** Supply under a letter of undertaking with refund of unused credit, or with tax paid where permitted (`01-293`). The undertaking is tendered for each financial year (`01-406`). Refunds follow `01-300` and `01-392`.
- **Inverted duty.** Where input rates exceed output rates, a refund route exists; the 57th Council recommended widening it to input services and capital goods (`S-MFG-033`). That is a recommendation.
- **Place of supply.** Bill-to and ship-to dispatch, and job work on goods for foreign principals, must be resolved by the tax engine, not by the address on the challan (`01-372`).

### Returns

GSTR-1 carries sales, exports, amendments, the HSN summary and the document series, including challans where the form asks. GSTR-3B carries outward tax, reverse-charge liability, credit availed, reversals (samples, losses, 180-day) and blocked credit (`01-197`, `01-388`). ITC-04 is filed from the challan register; its tables include losses and wastes (`15-147`, `15-148`, `15-149`).

## Income tax and other levies

| Area | Rule for the pack | Claim |
|---|---|---|
| Contractor and job-work payments | Section 393(1) table 6(i) (old 194C): 1% to an individual or HUF, 2% to others, ₹30,000 single or ₹1 lakh in the year | `02-038` |
| Base for contractor tax | Without GST where the bill shows it separately; parameter `tds.base_excludes_gst`, default true | `S-LIT-004`, `S-LIT-002` |
| Buying goods | Table 8(ii) (old 194Q): 0.1% above ₹50 lakh per seller for buyers above ₹10 crore turnover. At credit the base leaves out GST shown separately; on an advance it is the whole amount | `02-043`, `S-LIT-005` |
| Selling scrap | Section 394 (old 206C): collect 2% from 1 April 2026; scrap means manufacturing waste unusable as such. An individual or HUF collects only if turnover was above ₹1 crore in the preceding year. Whether a trader who resells scrap must collect is argued both ways; the default collects and warns | `02-080`, `02-268`, `02-288`, `S-MFG-039`, `S-LIT-008` |
| Manufacturer buying scrap | Declaration of use in manufacture avoids collection | `02-085` |
| Presumptive tax | Section 58: up to ₹2 crore, or ₹3 crore with cash receipts within 5%, for eligible non-company businesses | `02-126` |
| Tax audit | Section 63: above ₹1 crore, or ₹10 crore with cash within 5% each way | `02-130` |
| Cash receipts | Section 186: ₹2 lakh or more must not be taken in cash | `02-137` |
| Late micro and small dues | Section 37(2)(g) (old 43B(h)): deductible only when actually paid if paid beyond the MSMED limit | `02-218`, `02-219` |
| MSMED interest | Not deductible | `02-217` |
| Plant and machinery | Additional allowance and half-year rule under section 33; rates are parameters | `02-141` |

State professional tax, agricultural market fee on food-processing inputs, state electricity duty and pollution consent fees are state levies and are booked as expense or as part of cost. Their rates are not stated here; see Not verified.

### Small suppliers, both sides

As **buyer**: a micro or small supplier must be paid by the agreed written date, never later than 45 days from acceptance (`S-MFG-020`). The appointed day follows 15 days from acceptance where nothing is agreed (`02-213`). Late payment attracts compound interest with monthly rests at three times the bank rate (`S-MFG-021`). Audited buyers disclose unpaid amounts and interest (`S-MFG-022`). Under the MSMED (Amendment) Act, 2026, a first failure to disclose draws a warning and later failures a penalty, rising to ₹1 lakh (`S-MFG-038`); the payment limit and interest rule are unchanged. Most sections started on 15 October 2026 and section 12 on 15 December 2026; sections 8 to 10 have no date yet (`S-LIT-038`). Some companies file MSME Form I (`02-221`). The tax rule names micro and small, not medium.

As **seller**: the factory's own class is set by both investment and turnover limits (`S-MFG-023`). If micro or small, it prints its Udyam number and due date, computes interest on overdue bills and tracks the claim. Interest is recognised as income only when the accountant decides it is realisable (design choice).

## Licences, registers and regulators

| Item | What changes in software | Claim |
|---|---|---|
| Factory | Applicability test by headcount and power; licence number on entity | `S-MFG-028` |
| Labour registers | Registers of work, hours, wages, leave, overtime, attendance; wage registers preserved five years | `S-MFG-029`, `03-215` |
| Food business | FSSAI licence number on entity and label; turnover-based category | `08-204`, `15-308` |
| Cost records | Keep product-wise cost records above the threshold; cost audit above higher limits | `S-MFG-024`, `S-MFG-025`, `S-MFG-026`, `S-MFG-027` |
| Books retention | Eight financial years for companies | `04-003` |
| Packaged goods and weighing instruments | A packer declares its name and address, net quantity, price and date on the pack. Weights, beam scales and counter machines are re-verified every 24 months and other instruments, a weighbridge included, every 12 months. These are dated settings that remind | `S-RET-031` |
| Job-work account | Principal keeps the account of goods sent | `05-224` |

Cost audit does not apply where foreign-exchange exports exceed 75% of revenue or the company operates from a special economic zone (`S-MFG-027`). The sector tables in the cost rules decide whether a product is covered; the pack asks for the product class and does not infer it.

## Branches, chains and franchises

The common shape is factory, depot and outside job worker (see [organisation patterns](/multi-entity/patterns/)). A depot under the same registration is a location transfer. A depot under another registration is a taxable supply between distinct persons (`01-048`). Franchise manufacturing (contract manufacture under a brand) is job work only when the brand owner owns the inputs; otherwise it is a sale. Royalty and brand fees post under the franchise rules.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Product cost sheet | What did one unit cost, material, labour, overhead? | Per batch and monthly |
| Yield and scrap | Where did material go, in quantity and rupees? | Weekly |
| WIP ageing and valuation | Which orders hold cash? | Monthly |
| Job-work ageing by challan | What is about to cross the return limit? | Weekly |
| Stock at job workers with confirmations | Who holds what? | Monthly |
| Overhead absorption | How much was unabsorbed and why? | Monthly |
| Standard versus actual variance | Price, usage, efficiency | Monthly |
| Micro and small dues | What is due this week, what is late, what interest? | Weekly |
| Scrap sales with tax collected and deducted | Do 26AS-type credits and GST credits match? | Monthly |
| Input tax reversals | Samples, losses, 180 days | Monthly |
| Export tracker | Shipping bill, realisation, refund, drawback, RoDTEP | Weekly |
| Tool register | Where is each mould and whose is it? | Quarterly |

## Pain points and tools in use today

These notes are context, not a comparison. Tally documents job-work flows with material-out and material-in vouchers for principal and worker (`15-040`, `15-233`). ERPNext permits several consumption entries against a work order (`08-192`); a user issue reports negative finished-goods valuation after repost on particular versions (`15-173`, medium confidence). BUSY and TallyPrime show Udyam fields and MSME ageing (`06-265`, `06-320`). A [textile worker](https://www.reddit.com/r/IndiaBusiness/comments/1r8rlo6/managing_too_many_software_and_excel_in_textile/) reports repeated entry and mismatches across tools (`D-MFG-001`). This does not establish how often challans lapse. Auditor judgement on 28 December 2026, not researched: the monthly stock statement for the bank is built by hand and does not agree with the books (SEC-MFG-R-051), and large customers pay net of debit notes that the factory learns of only from the payment advice (SEC-MFG-R-052).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Accounts and roles for stock, overhead, scrap, tools | [core] · sector configuration | Chart overlay | Day one |
| BOM, work order, job card, subcontracting | [module: manufacturing] | Standard settings | Day one |
| Stock ledger and valuation | [core] [module: inventory] | Standard settings | Day one |
| Job-work challan, clock, deemed supply | [core] [module: manufacturing] · sector configuration | Pack fields, clock settings and register | Day one |
| ITC-04 preparation | [core] · India statutory pack | Report | Day one |
| GST rates, reverse charge, TDS, TCS parameters | [core] · India statutory pack | Rule-pack parameter | Day one |
| Micro and small due dates and interest | [core] · India statutory pack | Rule references, report | Day one |
| Overhead absorption and variance | [module: manufacturing] · sector configuration | Pack settings and report | Next |
| Scrap and by-product | [module: inventory] [module: manufacturing] · sector configuration | Pack item class and valuation defaults | Day one |
| Tool and mould register | [module: assets and projects] · sector configuration | Field definitions, register | Next |
| Export incentives and refunds | [core] · India statutory pack | Register, account bindings | Next |
| Cost records and audit statements | [core] · sector configuration | Report | Later |
| Weighbridge and machine-meter feeds | [core] [module: inventory] · sector configuration | Pack mapping | Later |
| Job-work ageing and reminder agent | [core] · sector configuration | Pack template | Next |
| Cost-sheet explanation agent | [core] · sector configuration | Pack template | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). The levels are off, inform, warn, ask for a reason, ask for approval and stop. The product sets none to stop, and the entity may raise any check. Each override is recorded (who, when, what the check said, the reason) and shown on the exception list.

### Job-work custody and documents

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-001 | [India] A job-work dispatch must be a custody movement to a job-worker location that keeps the goods in the principal's stock at unchanged value and posts no revenue or output tax. | `S-MFG-001`, `05-224` |
| SEC-MFG-R-002 | [India] The system must generate the challan with the rule 55 fields and a series no longer than `gst.doc.serial_max_length`, and check both at level warn. If a mandatory field is missing or the number is too long, the movement still posts, the challan is marked incomplete and an exception asks for it to be completed. The user is told before anything a government system would reject is sent. [decision SWEEP-SEC3-27] | `01-068`, `S-MFG-007` |
| SEC-MFG-R-003 | [India] Every dispatched line must carry a challan-lot identity, and every return, onward transfer, direct supply, loss or scrap must be allocated to such lots internally, oldest first unless the user picks one. Warn on uncertain attribution and keep an unmatched quantity for review. Distinguish inferred allocations from evidence. The [ITC-04 manual](https://tutorial.gst.gov.in/userguide/inputtaxcredit/Manual_itc04.htm) allows original challan details to be omitted where one-to-one matching is impossible (`D-MFG-005`). | Design decision: the clock runs per dispatch. |
| SEC-MFG-R-004 | [India] An onward transfer between job workers must keep the original send-out date and must not restart the clock. | `S-MFG-007` |
| SEC-MFG-R-005 | [India] For direct dispatch from a supplier to the job worker the clock must start on the date of receipt by the job worker, which the user records. | `05-093` |
| SEC-MFG-R-006 | [India] Limits must come from `gst.jobwork.return_limit` by goods class and date; moulds, dies, jigs, fixtures and tools must have no limit. | `S-MFG-001`, `S-MFG-002` |
| SEC-MFG-R-007 | [India] An extension must be recorded with order reference and new date. A date beyond the parameter maximum is a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-28] | `S-MFG-003` |
| SEC-MFG-R-008 | [India] The system must warn at configurable days before expiry (default 60 and 15) and list lapsed quantities daily. | Design decision: gives time to recall goods. |
| SEC-MFG-R-009 | [India] On lapse the system must propose a deemed-supply document dated to the send-out date, at the challan taxable value and the rate then in force, with interest computed; a user with tax rights must approve it. [decision SWEEP-SEC3-29] | `S-MFG-004` |
| SEC-MFG-R-010 | [India] Posting a deemed supply must not remove the goods from physical custody records; a later return is handled as a fresh inward document. | Design decision: tax deeming does not move goods. |
| SEC-MFG-R-011 | [India] Supply to a customer from an unregistered job worker's premises must be a check at level warn, showing the statutory condition, unless that premises is recorded as an additional place of business or the goods are in the notified exception table. [decision SWEEP-SEC3-30] | `S-MFG-006` |
| SEC-MFG-R-012 | [India] Scrap at the job worker is routed by default to a sale by the job worker if registered, else by the principal. The other choice is a check at level warn that shows the statutory condition. [decision SWEEP-SEC3-30] | `S-MFG-005` |
| SEC-MFG-R-013 | [India] A principal must be able to print a job-worker statement: opening, sent, received, lost, scrap, closing, by challan, with a confirmation field. | `05-224` |

### Job work returns and billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-014 | [India] ITC-04 data must be derived from challans and returns, with period half-yearly or annual by `gst.itc04.turnover_threshold` on previous year PAN turnover and due date from `gst.itc04.due`. | `01-193`, `01-194` |
| SEC-MFG-R-015 | [India] Losses and wastes must be captured per return with registered or unregistered worker status so ITC-04 tables can be filled. | `15-147`, `15-148` |
| SEC-MFG-R-016 | [India] The job work rate must be chosen by service class and date from `gst.rate`; an unclassified service must take the residual rate and be flagged for review. | `S-MFG-009`, `S-MFG-010` |
| SEC-MFG-R-017 | For inward job work the worker must record customer material as quantity-only stock with owner, with no value in the books. | Design decision: the goods belong to the principal. |
| SEC-MFG-R-018 | [India] A job-work invoice must include in value any goods or services the worker used and recovered, and must show a price-factor note for principal-owned moulds. | `S-MFG-013` |
| SEC-MFG-R-019 | [India] The worker must be able to report billing by principal and challan, including processed but unbilled quantity. | `08-099`, `08-192` |

### Production costing

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-020 | A production entry must move inputs to WIP at actual stock cost and outputs from WIP, and the WIP of an order must reconcile to opening plus inputs plus conversion less outputs less approved losses. | `S-MFG-014` |
| SEC-MFG-R-021 | Fixed overhead must be absorbed at a rate on normal capacity; the unabsorbed amount must be expensed in the period and shown with the capacity used. | `S-MFG-014`, `04-053`, `04-378` |
| SEC-MFG-R-022 | In a period of abnormally high output the absorbed fixed overhead per unit must be reduced so that stock is not above cost. | `S-MFG-014` |
| SEC-MFG-R-023 | Normal loss percentage per BOM must be carried into output cost; by default loss above it posts to abnormal loss and not to stock. The user may reclassify any loss with a reason. [decision SWEEP-SEC3-31] | `S-MFG-015` |
| SEC-MFG-R-024 | By-products and scrap must be received at NRV and deducted from the main product cost; joint products must use a recorded allocation basis that can change only with an effective date and reason. | `S-MFG-016` |
| SEC-MFG-R-025 | Standard cost may be used for issues and receipts only with variance accounts; at close the system must report the gap to actual and propose restating closing stock when it exceeds a set tolerance. | `S-MFG-017` |
| SEC-MFG-R-026 | Closing stock must be tested against NRV per item; by default no write-down of materials is proposed when the linked finished product is expected to sell at or above cost; writing one down anyway is a check at level warn. [decision SWEEP-SEC3-32] | `S-MFG-018`, `04-052` |
| SEC-MFG-R-027 | Backdated cost entries in an open period must revalue affected production entries through linked valuation adjustments under MOD-CTR-R-007 to MOD-CTR-R-010; for a closed period, an actor with the right to post there posts on the date, and for anyone else the difference posts in the first open period, linked to the original date, with a note. [decision SWEEP-SEC3-33] | Design decision: ledger never edits posted lines. |
| SEC-MFG-R-028 | Valuation must round unit cost to six decimals and journal amounts to paise, with the residue posted to the last output line. | Design decision: keeps journals balanced and reproducible. |
| SEC-MFG-R-029 | Power and fuel must be allocated to cost centres by a chosen basis (sub-meter, machine hours or ratio) with fixed and variable parts separate. | `S-MFG-014` |
| SEC-MFG-R-030 | [India] The energy charge on an electricity bill carries no GST, so the system proposes no credit on it; a credit line entered against it is a check at level warn. | `S-MFG-036` |

### Scrap, samples and losses

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-031 | [India] A scrap item must carry its class so that reverse charge, GST TDS and income-tax collection are determined from parameters on the document date. The collection base `tcs.base` includes GST by default and warns that the point is unsettled. | `S-LIT-007`, `01-381`, `01-282`, `01-183`, `02-080` |
| SEC-MFG-R-032 | [India] A scrap sale to a buyer who has given the manufacturing-use declaration does not collect tax by default, and the declaration must be stored against the invoice. Leaving the collection off with no declaration on file is a check at level warn that shows the liability. | `02-085` |
| SEC-MFG-R-033 | [India] A purchase of listed waste from an unregistered supplier must create the self-invoice and payment voucher and the reverse-charge liability. | `01-058`, `01-282`, `01-381` |
| SEC-MFG-R-034 | [India] Disposals marked destroyed, lost, stolen, written off, gift or free sample must compute and post the input tax reversal for the goods and their inputs, with the basis shown. | `04-388`, `11-009` |
| SEC-MFG-R-035 | [India] The reversal rule must be effective-dated so that a commenced amendment changes only later events; a pending Bill must not. | `S-MFG-031`, `S-MFG-032` |
| SEC-MFG-R-036 | [India] A sample recorded as a supply under Schedule I must tax it and keep the credit. | `11-010` |

### Tools and capital goods

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-037 | A tool record must hold owner, location, life used and asset link; movement to a job worker or customer must update location only. | `S-MFG-002`, `S-MFG-019` |
| SEC-MFG-R-038 | A customer-funded tool must be configurable as customer property (advance and custody) or factory asset with tooling income, chosen per contract. Changing it after the first posting is a check at level warn; the change posts a new entry and leaves history as it was. [decision SWEEP-SEC3-34] | Design decision: the contract decides ownership. |
| SEC-MFG-R-039 | [India] One tax amount is counted once: it sits in the depreciation base or in credit, never both. Where the tax component of a capital item is capitalised for depreciation, no credit is taken on it by default. Taking it is a check at level warn that shows the statutory consequence; if the user goes on, a new entry takes that tax out of the depreciation base. [decision SWEEP-SEC3-8] | `01-212` |
| SEC-MFG-R-040 | [India] Sale of a capital item on which credit was taken must compare reduced credit with tax on price and charge the higher. | `11-011`, `11-012` |

### Small suppliers and exports

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-041 | [India] For each micro or small supplier bill the system must store acceptance date, agreed date and statutory due date, using parameters `msme.max_credit_days` and `msme.default_days`. | `S-MFG-020`, `02-213` |
| SEC-MFG-R-042 | [India] Payment runs must order micro and small bills by statutory date and warn before approval of any payment after it. | `S-MFG-020` |
| SEC-MFG-R-043 | [India] Interest must be computed at `msme.interest_multiple` times the dated bank rate with monthly rests, held as a memo until the user posts it, and marked non-deductible. | `S-MFG-021`, `02-217` |
| SEC-MFG-R-044 | [India] At year end the system must produce the micro and small disclosure and the list of amounts unpaid beyond the limit for the tax computation, and must flag a missing disclosure before accounts are finalised. | `S-MFG-022`, `S-MFG-038`, `02-219` |
| SEC-MFG-R-045 | [India] Classification must be stored with dates on the party and on the entity, from both investment and turnover limits in `msme.class_limits`. | `S-MFG-023` |
| SEC-MFG-R-046 | [India] An export without tax, with no undertaking recorded for the financial year of the invoice, must be a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-35] | `01-406` |
| SEC-MFG-R-047 | [India] Each export must carry shipping bill, port, date, realisation and incentive status; incentive rates must be dated parameters and by default RoDTEP is not accrued for exports dated after its notified end; accruing it by hand is a check at level warn. [decision SWEEP-SEC3-36] From 28 December 2026: the date tested is that of the let export order, not the invoice or shipping bill, and the system warns on December shipping bills not yet cleared. | `S-LGS-049`, `S-EXP-024`, `S-MFG-034`, `S-MFG-035` |

### Records, approvals and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-MFG-R-048 | [India] Cost-record applicability must be computed from turnover, export share, zone flag and product class; the system must warn when a threshold is within 10%. | `S-MFG-024`, `S-MFG-025`, `S-MFG-026`, `S-MFG-027` |
| SEC-MFG-R-049 | The job-work agent may draft reminders, recall requests and deemed-supply proposals but must not post or file. [decision SWEEP-SEC3-25] | Design decision: tax events need a person. |
| SEC-MFG-R-050 | [India] Every parameter used in a posting must be stored with its version on the journal explanation. | Design decision: audit reproducibility. |
| SEC-MFG-R-051 | The system must produce the monthly stock and book-debt statement for a working-capital lender from the stock ledger and the receivable ageing. The lender's margins and the items it does not count (old debts, stock at job workers, slow stock) are settings, and the drawing power is worked out and shown. Recording a statement as submitted with figures that differ from the books is a check at level ask for a reason, and the difference is kept with the statement. | Design decision: auditor judgement, not researched; rule F10, a lender relies on the statement |
| SEC-MFG-R-052 | A customer's deduction from a payment (rejection, short receipt, rate difference or other debit note) must be recorded from the payment advice against the invoices it names and held as an open disputed item by type. It stays open until it is accepted with a credit note, rebilled by a supplementary invoice or written off with a reason; it must not be posted to discount by default. A price revision with back effect must draft the supplementary invoice or credit note for each original invoice. | Design decision: auditor judgement, not researched; large customers pay net of their own debit notes |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Inputs sent on 1 April 2026; part returned on 5 April 2027 without extension | Unreturned quantity at 1 April 2027 is deemed supplied on 1 April 2026 (J8 pattern, with interest). The later return is a new inward document; do not reverse the tax silently. |
| 2 | Mould at job worker for five years | No deemed supply. It stays on the tool register with annual confirmation. |
| 3 | Job worker sends processed goods straight to the customer and is unregistered | Warn that the premises is not recorded as an additional place of business; the user may go on. [decision SWEEP-SEC3-30] |
| 4 | Sale return after month end of a batch that has since expired | Credit note within the time limit (`04-264`) reverses revenue and output tax only if the buyer reverses its credit (`04-262`). Receive stock at NRV nil. If destroyed, post the loss and reverse input tax (J5 pattern) until the amendment commences. |
| 5 | Customer free-issue material damaged in your plant | No stock entry for your books. Post the compensation as expense and a payable to the principal; report the loss quantity against the challan. |
| 6 | Production 40% below normal capacity | Keep the unit rate; expense the unabsorbed fixed overhead (J3). A setting that spreads it over actual units is a check at level warn, and the statutory statements are marked. [decision SWEEP-SEC3-37] |
| 7 | Scrap weighed at gate is less than the system scrap stock | Post the shortage to abnormal loss with reason; reverse input tax on the lost quantity. |
| 8 | Micro supplier agreement says 90 days | Store the term but compute the statutory date at 45 days from acceptance. |
| 9 | Supplier registers as micro after the bill date | Apply the classification dated at supply: supplies after the registration date are protected by default. Earlier supplies show a warning and no disallowance. The effect on earlier supplies is before a larger bench of the Supreme Court (`S-MFG-040`). |
| 10 | Scrap buyer gives declaration after collection | Do not reverse in the ledger automatically; raise a refund or adjustment proposal. |
| 11 | Composition dealer tries an inter-State sale | Warn and show the composition restriction; the user may go on. [decision SWEEP-SEC3-38] |
| 12 | Export invoice dated 2 January 2027, or a December shipping bill whose let export order is dated January 2027 | The let export order date decides (`S-LGS-049`). By default accrue no RoDTEP unless a later notification has been loaded; accruing it by hand is a check at level warn. [decision SWEEP-SEC3-36] |
| 13 | Goods sent before a rate change and returned after | Rate for the job-work invoice follows its time of supply; the deemed supply uses the rate on the send-out date. |
| 14 | Single challan returned in three lots with different yields | Allocate each lot; loss is recognised only when the lot is closed, and excess over normal loss posts to abnormal loss. |
| 15 | Job worker under composition or unregistered | No credit on the bill; reverse charge only where a notified entry applies. |

## Not verified and open questions

- Whether income-tax collection on scrap is worked with or without GST is not settled by the Act or any circular found, so `tcs.base` includes GST by default and warns, and J11 shows both figures (unsettled law).
- Whether a trader who only resells scrap must collect tax is decided both ways by tribunals, so the default collects and warns (unsettled law).
- Whether the payment limit and interest protect supplies made before the supplier registered is before a larger bench, so they only warn (unsettled law).
- Cost record and cost audit limits were read from an older study copy and no later change was found, so they are dated parameters (needs live access).
- Factory headcount limits, licence numbering, registers and returns are state entries, since a state law may set a different number (State-specific).
- Professional tax, market fee, electricity duty and pollution consent rates are state entries (State-specific).
- The plastic packaging producer rules and their invoice and registration fields were seen only in secondary sources, so they are an item flag that warns (needs live access).

## Verification

Checked on 27 December 2026. 37 statutory claims were re-opened: 36 confirmed, 1 corrected, 0 unconfirmed. One claim was added (`S-MFG-038`, MSMED (Amendment) Act, 2026).

- The 5% job-work list omitted tailoring services (`S-MFG-010`), per Notification 15/2025-Central Tax (Rate).
- Further check on 28 December 2026: the scrap collection base default was changed to include GST and J11 and J12 were recomputed; the contractor tax base is without GST shown separately; the incentive follows the let export order date; the commencement dates of the MSMED (Amendment) Act, 2026 were read in the Gazette notification (`S-LIT-038`), which also moves class limits to notification, and no new limits were found.

## Sources

Primary

- [CGST Act, 2017, section 143 (government-hosted copy)](https://cdnbbsr.s3waas.gov.in/s3b1301141feffabac455e1f90a7de2054/uploads/2025/01/202501181135469456.pdf)
- [PIB FAQs on the decisions of the 56th GST Council](https://gstcouncil.gov.in/sites/default/files/2025-09/faq.pdf)
- [Recommendations of the 56th Meeting of the GST Council](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [Recommendations of the 57th Meeting of the GST Council, 8 October 2026](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release.pdf)
- [CBIC Circular No. 38/12/2018-GST on job work](https://cbic-gst.gov.in/pdf/circularno-38-cgst.pdf)
- [Companies (Accounting Standards) Rules, 2021 (gazette copy)](https://cdn.taxguru.in/wp-content/uploads/2021/06/Companies-Accounting-Standards-Rules-2021.pdf)
- [Notification No. 15/2025-Central Tax (Rate) (gazette copy)](https://bcasonline.org/wp-content/uploads/2025/09/No.15-2025-Central-Tax-Rate.pdf)
- [Notification No. 10/2025-Central Tax (Rate) (gazette copy)](https://bcasonline.org/wp-content/uploads/2025/09/No.-10-2025-Central-Tax-Rate.pdf)

Product documentation (through existing research claims)

- [Frappe ERPNext stock entry](https://docs.frappe.io/erpnext/stock-entry.html)
- [TallyHelp job worker](https://help.tallysolutions.com/job-worker/)

Secondary

- [ICAI Handbook on Job Work under GST, June 2026 edition](https://d23z1tp9il9etb.cloudfront.net/download/pdf26/Handbook%20on%20Job%20Work%20under%20GST_June%20(4th)%202026%20Edition.pdf)
- [MSMED Act, 2006 (bare-act reproduction)](https://corridalegal.com/wp-content/uploads/2025/10/The-Micro-Small-and-Medium-Enterprises-Development-Act-2006-Bare-Act-PDF.pdf)
- [Taxmann: revised MSME classification](https://www.taxmann.com/post/blog/revised-msme-classification)
- [ICMAI study copy of the Companies (Cost Records and Audit) Rules, 2014](https://globalcma.in/wp-content/uploads/2018/05/Companies-Rules-2014.pdf)
- [Occupational Safety, Health and Working Conditions Code, 2020, as on 28 November 2025 (hosted copy)](https://cjp.org.in/wp-content/uploads/2025/12/251128-OSH-Code-2020.pdf)
- [SCC Online: MSMED (Amendment) Act, 2026](https://www.scconline.com/blog/post/2026/08/19/micro-small-medium-enterprises-development-amendment-act-2026/)
- [PRS summary of the CGST (Amendment) Bill, 2026](https://prsindia.org/files/bills_acts/bills_parliament/2026/Summary_CGST_(A)_Bill_2026.pdf)
- [News report on Lok Sabha passage of the GST amendment bills](https://newsable.asianetnews.com/business/lok-sabha-passes-gst-amendment-bills-to-simplify-business-compliance-articleshow-lxp4cuh)
- [DGFT Notification 41/2026-27 extending RoDTEP (reproduction)](https://taxguru.in/dgft/rodtep-scheme-extended-december-31-2026-dta-aa-sez-eou-exports.html)
- [All Industry Rates of duty drawback, Notification 77/2023-Customs (N.T.)](https://taxguru.in/custom-duty/customs-duty-drawback-revised-rates-implications.html)
