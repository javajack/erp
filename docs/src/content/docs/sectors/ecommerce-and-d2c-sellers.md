---
title: "E-commerce and direct-to-consumer sellers"
description: "What the platform must do for marketplace sellers, own-website brands, social-commerce sellers and quick-commerce suppliers in India."
sidebar:
  order: 10
---

[pack] SEC-ECM requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory]. Apply the [layer map](/product/layer-map/) across channels.

This pack configures the finance core and optional trade and inventory modules. It supplies account roles, field definitions, document formats, rule parameters, registers and reports. Outside systems can supply authoritative feeds. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

[Open the build-ready deep dive](/sectors/deep-dives/ecommerce-and-d2c-sellers/) for layer ownership, flows, operation contracts and acceptance tests.

Terms used on this page:

| Term | Meaning |
|---|---|
| Operator | An electronic commerce operator: a platform through which others sell. A marketplace is an operator |
| Settlement report | The operator's or gateway's statement of sales, deductions and net amount paid |
| Payout | The money actually transferred |
| TCS | Tax collected at source by the operator under section 52 of the GST law |
| TDS | Income tax deducted at source by the operator |
| COD | Cash on delivery, collected by a courier and remitted later |
| RTO | Return to origin: a parcel that was never delivered and comes back |
| Fulfilment centre | A warehouse run by or for an operator that holds the seller's stock |
| D2C | Direct to consumer: selling through the brand's own website or app |

## Who this covers

Size, structure and visit columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Single-marketplace seller | Proprietor, one state | Owner or family | Monthly for returns |
| Multi-marketplace seller | Firm or company, several states where stock sits | Accounts executive with reconciliation tools | Monthly |
| Own-website brand | Company or LLP with gateway and courier | In-house accountant | Monthly |
| Social-commerce seller | Individual selling by messaging and social media, collecting by UPI | Owner | Quarterly |
| Quick-commerce supplier | Brand or distributor selling to the platform's buying entity | Sales and accounts team | Continuous |

## How money moves

~~~mermaid
flowchart TD
  O["Order: marketplace, website or chat"] --> I["Invoice and dispatch"]
  I --> D["Delivered"]
  I --> R["RTO or return"]
  D --> S["Settlement report"]
  R --> S
  D --> C["Courier COD remittance"]
  D --> G["Gateway payout"]
  S --> B["Bank"]
  C --> B
  G --> B
  S --> T["TCS and TDS credits"]
  R --> N["Credit note and stock"]
  I --> X["GSTR-1 and GSTR-3B"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Orders and invoices | Order export, invoice from platform or own system | Daily | System |
| Marketplace payout | Settlement report | Per operator cycle | Accounts |
| Gateway payout | Gateway settlement report | Daily | Accounts |
| COD remittance | Courier remittance file | Courier's cycle | Accounts |
| Returns and claims | Return report, warehouse receipt, claim ticket | Daily | Operations |
| Operator fee invoices | Commission and service invoices | Monthly | Accounts |
| Stock moves to fulfilment centres | Delivery challan or tax invoice, e-way bill | As shipped | Operations |
| Platform purchase orders (quick commerce) | PO, goods receipt, payment advice | Per delivery | Sales and accounts |
| Returns filing | GSTR-1, GSTR-3B | Monthly or quarterly | Accountant |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Channel | Operator name, operator GSTIN for TCS, who collects, who invoices, fee rules, settlement cycle, dispute window, clearing account | Tax and matching |
| Registration | State, warehouse or place of business, rule 14B or enrolment status | Multi-state |
| Item | Operator listing codes mapped to the internal item, HSN, tax class, country of origin, best-before date | Matching and display |
| Location | Own, third-party, operator fulfilment centre, in transit | Stock ownership |
| Order | Channel order and order-item ids, shipment and tracking numbers, payment mode, ship-to state | Matching and place of supply |
| Customer | Name, address and state; GSTIN if a business | Place of supply |

### Documents and what they must print

| Document | When | Points |
|---|---|---|
| Tax invoice | Each supply by the seller | Core fields (`01-062`, `01-064`); customer details for unregistered buyers at ₹50,000 and above (`01-063`); HSN by turnover (`01-029`) |
| Bill of supply | Composition or exempt | `01-065` |
| Credit note | Return or price reduction | Linked to the invoice (`01-072`) |
| Delivery challan or invoice | Stock to another place or registration | Challan series for non-supply moves (`01-068`); invoice between registrations (`01-048`) |
| E-way bill | Movement above the threshold | `01-110`; state limits are state-pack data |
| E-invoice | Business-to-business supplies of covered sellers | `01-084` |
| Operator fee invoice (inward) | Monthly | Input credit on commission and services |

Where the platform prints the seller's invoice, from 1 January 2027 the seller's name must be as prominent as the operator's (`S-ECM-011`).

## Accounting treatment

### Chart-of-accounts overlay

Start from the e-commerce overlay in the [chart of accounts library](/core/chart-of-accounts/).

| Account to enable or add | Core group | Note |
|---|---|---|
| Marketplace settlement, one per operator | Clearing | Returns to zero when matched |
| Gateway settlement, gateway reserve | Clearing | Per gateway |
| Courier COD receivable | Clearing | Per courier |
| Marketplace reserve | Clearing | Held back against returns (`S-ECM-015`) |
| GST operator TCS receivable, then GST cash balance | Tax credits | Move only on confirmed cash credit after filing `D-ECM-010` |
| TDS suffered | Income tax | By tax year |
| Sales by channel, sales returns | Revenue | Returns shown separately |
| Commission, fixed and closing fees, collection fees, shipping, return shipping, storage, advertising, penalties, gateway fees | Expenses | One account each |
| Claims receivable (lost or damaged stock) | Other current assets | Track first, age recognised balances until settled |
| Provision for expected returns, return asset | Liability, inventory | Where the policy requires it |
| Stock at fulfilment centre, stock in transit | Inventory | Location, not a separate item |

### Valuation and revenue timing

Stock at a fulfilment centre remains the seller's until sold. Revenue on a sale of goods follows transfer of significant risks and rewards under AS 9 (`04-058`). Design: recognise on invoice at dispatch, with an optional month-end provision for expected returns and a return asset for goods expected back. RTO parcels are reversed by credit note and returned to stock or written off after inspection.

The sale is always booked **gross**. Fees are expenses, not deductions from sales.

### Dimensions

Channel, order, registration, warehouse, item category and campaign.

### Worked journals

Figures are illustrations; rates are parameters. Item tax at 18% is assumed. Home state is the supply state unless stated.

**1. Marketplace sale of goods ₹10,000 plus GST, operator collects**

| Account | Debit | Credit |
|---|---|---|
| Marketplace settlement | ₹11,800 | |
| Sales, marketplace | | ₹10,000 |
| Output CGST | | ₹900 |
| Output SGST | | ₹900 |

**2. Settlement of that sale**

Commission ₹1,000 and shipping ₹200, each plus 18% (shipping is assumed to be billed as a courier service; a delivery service that is not courier is at 5% from 1 November 2026, so the rate comes from the operator's invoice, `S-ECM-021`); TCS 0.5% of net value ₹10,000; TDS 0.1% on ₹10,000, the sale value without the GST shown separately, because the operator deducts when it credits the seller (`S-LIT-006`). If the operator's report shows another base, the reported deduction is booked and the difference is listed. Dated note, 28 December 2026: the first version took ₹11,800 as the base, with TDS ₹11.80 and bank ₹10,322.20.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹10,324.00 | |
| Commission expense | ₹1,000.00 | |
| Shipping expense | ₹200.00 | |
| Input CGST | ₹108.00 | |
| Input SGST | ₹108.00 | |
| GST operator TCS receivable | ₹50.00 | |
| TDS suffered | ₹10.00 | |
| Marketplace settlement | | ₹11,800.00 |

**3. GST portal confirms cash ledger credit after filing the TDS/TCS Credit Received statement** (`D-ECM-010`)

| Account | Debit | Credit |
|---|---|---|
| GST cash balance | ₹50 | |
| GST operator TCS receivable | | ₹50 |

**4. Customer return after settlement: goods ₹10,000 plus GST, return shipping ₹150 plus GST**

The operator recovers from the next payout.

| Account | Debit | Credit |
|---|---|---|
| Sales returns | ₹10,000 | |
| Output CGST | ₹900 | |
| Output SGST | ₹900 | |
| Marketplace settlement | | ₹11,800 |

| Account | Debit | Credit |
|---|---|---|
| Return shipping expense | ₹150.00 | |
| Input CGST | ₹13.50 | |
| Input SGST | ₹13.50 | |
| Marketplace settlement | | ₹177.00 |

**5. Returned goods received damaged; cost ₹6,000 written off**

Return to stock, then write off. Assume evidence of ₹1,080 previously credited on the destroyed units. Trace actual credit rather than deriving it from current cost.

| Account | Debit | Credit |
|---|---|---|
| Inventory | ₹6,000 | |
| Cost of goods sold | | ₹6,000 |

| Account | Debit | Credit |
|---|---|---|
| Stock write-off | ₹7,080 | |
| Inventory | | ₹6,000 |
| Input CGST (reversal) | | ₹540 |
| Input SGST (reversal) | | ₹540 |

**6. Operator accepts a claim of ₹4,000 for a unit lost in its warehouse**

By default a payment for a lost unit is compensation, with no output tax and with the credit on the unit reversed (`S-LGS-106`). Where the operator takes the goods against payment, it is entered as a sale with tax. No official text deals with operator claims, so the accountant confirms the choice, with a check at level warn. The lost unit also leaves stock at its cost, with the input credit reversal, by the second entry of journal 5; the claim is income against that loss and does not replace it.

| Account | Debit | Credit |
|---|---|---|
| Claims receivable | ₹4,000 | |
| Claim recovery income | | ₹4,000 |

**7. COD order ₹2,360 (₹2,000 plus GST); courier deducts ₹80 freight plus GST and remits**

| Account | Debit | Credit |
|---|---|---|
| Courier COD receivable | ₹2,360 | |
| Sales, website | | ₹2,000 |
| Output CGST | | ₹180 |
| Output SGST | | ₹180 |

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹2,265.60 | |
| Courier expense | ₹80.00 | |
| Input CGST | ₹7.20 | |
| Input SGST | ₹7.20 | |
| Courier COD receivable | | ₹2,360.00 |

**8. Gateway payout: website sale ₹5,900 already booked, fee ₹118 plus GST ₹21.24**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹5,760.76 | |
| Gateway fees | ₹118.00 | |
| Input CGST | ₹10.62 | |
| Input SGST | ₹10.62 | |
| Gateway settlement | | ₹5,900.00 |

**9. Chargeback of ₹5,900 lost, goods not returned**

| Account | Debit | Credit |
|---|---|---|
| Chargeback loss | ₹5,900 | |
| Bank | | ₹5,900 |

The pack proposes no output-tax reversal without a valid credit note. A manual one by a user permitted to post to tax accounts is a check at level warn. The reversals for a sale never exceed the tax booked on it, and a credit note issued later for the same event takes the manual reversal into account, so the tax is reversed once. [decision SWEEP-SEC1-1]

**10. Stock of cost ₹1,00,000 sent to own registration in another state at taxable value ₹1,00,000**

| Account | Debit | Credit |
|---|---|---|
| Inter-branch receivable | ₹1,18,000 | |
| Stock transfer clearing | | ₹1,00,000 |
| Output IGST | | ₹18,000 |

Receiving registration:

| Account | Debit | Credit |
|---|---|---|
| Stock transfer clearing | ₹1,00,000 | |
| Input IGST | ₹18,000 | |
| Inter-branch payable | | ₹1,18,000 |

This illustration uses the same transfer clearing account on both sides. For the [catalogue](/core/posting-rule-catalogue/) branch path use `J115` instead of those clearing legs. Credit origin goods ₹1,00,000 and debit destination goods in transit ₹1,00,000. On receipt `J116` moves transit to destination goods. Pair the ₹18,000 tax legs under `J117` and `J118`. Post one stock movement and no entity revenue.

**11. Seller-funded promotion of ₹500 deducted as a fee by the operator, plus GST**

Booked as a marketing service invoiced by the operator, not as a discount on the sale.

| Account | Debit | Credit |
|---|---|---|
| Promotion expense | ₹500 | |
| Input CGST | ₹45 | |
| Input SGST | ₹45 | |
| Marketplace settlement | | ₹590 |

**12. Reserve of ₹2,000 held, later released**

| Account | Debit | Credit |
|---|---|---|
| Marketplace reserve | ₹2,000 | |
| Marketplace settlement | | ₹2,000 |

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹2,000 | |
| Marketplace reserve | | ₹2,000 |

## GST

### Registration

| Situation | Rule | Basis |
|---|---|---|
| Goods seller through a collecting operator | Compulsory registration applies to specified e-commerce participants unless exempted | `01-009` |
| Small seller exemption | Below the threshold in both years, no inter-state supply, one state only through operators, PAN, enrolment number before supply | `S-ECM-005`, `S-ECM-006` |
| Composition dealer | May sell goods through an operator within the state only | `S-ECM-004`, `01-012`, `01-015` |
| Stock in another state | One registration per state where liable; registrations are distinct persons | `01-007`, `01-008` |
| Seller registered in a home state, with stock in an operator warehouse in a state where it has no physical presence (rule 14B, from 1 November 2026) | May declare a consenting operator's warehouse as principal place; monthly output tax on supplies to registered persons (other than its own registrations) must not exceed ₹2.5 lakh; one such registration per state; it is cancelled if the operator withdraws consent and the address is not amended within 30 days | `01-018`, `S-ECM-024` |

Parameters: `gst.registration.threshold`, `gst.ecom.enrolment.conditions`, `gst.rule14b.cap`.

### Classification, rates and place of supply

Rates come from `gst.rate` by HSN and date; goods schedules since September 2025 are mainly 5%, 18% and 40% integrated (`01-022`), with special rates (`01-023`). For an unregistered buyer, place of supply follows the address recorded on the invoice (state name suffices), else the supplier's location (`01-037`). Where goods are sent on a third party's direction, the bill-to and ship-to rule applies (`01-036`). Delivery or packing charged with the goods takes the principal supply's rate (`01-376`).

### Tax collected at source

| Point | Rule | Basis |
|---|---|---|
| Collection | By the operator that collects the consideration, on net taxable value | `S-ECM-001` |
| Rate | 0.25% central and 0.25% State, or 0.5% integrated | `gst.tcs.rate` (`01-190`, `01-387`) |
| Netting of returns | Per supplier; a negative figure is not declared or carried forward | `S-ECM-003` |
| Enrolled unregistered seller | The operator collects no TCS on its supplies, but reports them in GSTR-8 | `S-ECM-023` |
| Excluded | Services on which the operator itself pays tax under section 9(5) | `01-191` |
| Operator's statement | GSTR-8, within ten days after month end | `01-191`, `01-192` |
| Credit | Accept, file the credit statement and match actual electronic cash ledger credit | `S-ECM-002`, `D-ECM-010` |

### Returns, discounts and credit notes

- The tax adjustment on a credit note must be declared by 30 November after the financial year or the annual return date, whichever is earlier (`01-070`).
- The reduction is barred where a registered buyer has not reversed attributable credit it availed or the tax has been passed on (`01-071`).
- From 1 November 2026 a later discount reduces value where a credit note is issued and the recipient reverses the credit (`01-289`, `01-290`). A commercial credit note with no tax change needs no reversal (`01-341`).

### Input credit

Commission, shipping and gateway fees carry tax that is claimable subject to the ordinary conditions (`01-209`). Credit is blocked or reversed on goods lost, destroyed, written off, given free or as gifts (`01-217`). The CGST (Amendment) Bill, 2026, passed by the Lok Sabha on 24 December 2026 and approved by Parliament on 28 December 2026 (`S-LGS-058`), would lift the block for free samples and for goods destroyed or written off on shelf-life expiry as a law requires, generally from 1 April 2027. It does not cover damaged, lost or gifted goods and is **not** law on this date, because assent was not found (`S-ECM-022`).

### Filing

| Item | Where | Basis |
|---|---|---|
| Inter-state unregistered sales above ₹1 lakh per invoice | Listed invoice-wise; others consolidated | `01-151` |
| Section 52 supplies | Report liability in the applicable tables 4 to 10. Summarise by operator GSTIN in 14(a), with no automatic transfer from that summary to GSTR-3B | `D-ECM-009` corrects `S-ECM-007` |
| Section 9(5) supplies where applicable | Supplier summary net of notes in 14(b) feeds GSTR-3B 3.1.1(ii) | `D-ECM-009` |
| HSN summary | Split between business and consumer supplies | `01-031` |
| Outward liability in GSTR-3B | Auto-filled from GSTR-1 and not editable | `01-157` |

From 1 November 2026, delivery services other than postal and courier services are at 5% without input credit to the supplier where supplied through an operator by a person not liable to register, or in relation to goods supplied through an operator (`S-ECM-021`) (`S-LGS-021`). The operator pays the tax under section 9(5) where the delivery supplier is not liable to register (`01-281`) (`S-LGS-116`); local delivery was already so from 22 September 2025 (`S-LGS-090`). The seller books a delivery charge from the operator's invoice, with the rate and class shown there, and does not tax it again. The rate and its conditions are dated rule-pack data.

## Income tax and other levies

| Point | Rule | Basis |
|---|---|---|
| Operator's deduction, section 393 (old 194O) | 0.1% of gross amount, including direct payments by buyers; none for an individual or HUF with PAN or Aadhaar and gross up to ₹5 lakh. GST shown separately is left out when the deduction is made on credit; the whole amount is taken when it is made on an earlier payment. This rests on a circular under the old Act, which continues so far as it fits the new one | `02-046`, `S-LIT-006`, `S-LIT-002` |
| No valid PAN | 5% for this deduction | `02-113` |
| Presumptive business income, section 58 (old 44AD) | Resident individual, HUF or non-LLP firm within turnover limits; 6% on banking receipts and 8% otherwise; exclusions apply | `02-126` |
| Audit of a business | Above ₹1 crore, or ₹10 crore with cash at most 5% | `02-130` |
| Cash | Receipts of ₹2 lakh or more must be non-cash; relevant to large COD parcels | `02-137` |

The platform must use the operator-specific rule first and not deduct again on the same sale (`02-048`). TDS deducted by the operator is matched to the annual statement, Form 168 from tax year 2026-27 (`02-009`).

## Licences, registers and regulators

| Item | Effect on software | Basis |
|---|---|---|
| Own website selling own stock | Treated as an inventory e-commerce entity: grievance officer, complaint tracking and the entity's duties apply | `S-ECM-025` |
| Seller duties on marketplaces | No refusal of take-back or refund for defective, misdescribed or late goods; record complaints with 48-hour acknowledgement and one-month closure; show a single total price with breakup | `S-ECM-008` to `S-ECM-010` |
| Amendment from 1 January 2027 | Seller identifiers and country of origin supplied to platforms; seller name prominence on invoices | `S-ECM-011`, `S-ECM-012` |
| Books and vouchers | Companies keep eight years | `02-152` |
| Gateway settlement | Timeline is contractual; keep the agreed cycle per gateway | `S-ECM-019` |

## Branches, chains and franchises

Each state with a registration is a tax unit; fulfilment stock in that state belongs to it. Transfers between the entity's own registrations are supplies (`01-048`), so they need invoices and, above the threshold, e-way bills. A brand selling through exclusive distributors or franchise web stores books the sale in whichever party is principal; see [organisation patterns](/multi-entity/patterns/), patterns 4, 13 and 18.

A quick-commerce supplier is different from a marketplace seller: it sells to the platform's buying entity against purchase orders (`S-ECM-020`). Its books hold an ordinary business customer, goods receipts and deductions as debit or credit notes, not consumer invoices.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Order-to-payout match | Which delivered orders are unpaid? | Daily |
| Payout-to-bank match | Did each payout arrive? | Daily |
| Fee audit against rate card | Were fees charged correctly? | Per settlement |
| Return and RTO ledger | What came back, what was debited, what stock arrived? | Weekly |
| Claims tracker | Which lost or damaged units are unclaimed? | Weekly |
| TCS and TDS reconciliation | Do credits match operator reports? | Monthly |
| Contribution by channel and item | Which listings make money? | Weekly |
| Stock by location including fulfilment centres | Where is the stock? | Daily |
| State-wise sales and registration watch | Do we need a registration? | Monthly |
| COD outstanding by courier | What cash is with couriers? | Daily |

## Pain points and tools in use today

Context only.

- Flipkart settles periodically with detail at order-item level (`S-ECM-013`); Amazon payouts net fees, refunds, reserves and tax (`S-ECM-014`).
- Couriers offer earlier COD remittance for a fee (`S-ECM-016`).
- Gateways deduct refunds, fees and tax from settlements (`S-ECM-017`) and debit lost disputes (`S-ECM-018`).
- One accountant reports manual comparison across three portals (`D-ECM-001`). A seller disputes both the returned item and the credit (`D-ECM-002`).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Channel master and clearing accounts | [core] · sector configuration | Field definitions, chart overlay | Day one |
| Order and invoice import per operator | [core] [module: trade] · sector configuration | Sector file maps | Day one |
| Settlement parser and matching | [core] · sector configuration | File map, account bindings | Day one |
| TCS, TDS credit tracking | [core] · India statutory pack | Register, report | Day one |
| GSTR-1 table 14 and B2C mapping | [core] · India statutory pack | Rule-pack parameter | Day one |
| Returns, RTO and credit notes | [module: trade] [module: inventory] | Account bindings | Day one |
| Multi-registration stock transfers | [module: inventory] | Document template | Day one |
| COD and gateway matching | [core] · sector configuration | Sector formats and report | Day one |
| Fee audit and claims | [core] · sector configuration | Sector report and templates | Next |
| Quick-commerce purchase-order flow | [module: trade] · sector configuration | Document template, file map | Next |
| Registration watch and rule 14B checks | [core] · India statutory pack | Job template | Next |
| Expected-return provision | [core] | Account bindings | Later |

Feeds follow the [external sub-ledger contract](/core/external-subledgers/).

## Requirements

A check defaults to warn unless another level is stated. Checks protecting outside interests ask for a reason. The entity may raise or lower these levels. An override is recorded (who, when, what the check said and the reason) and shown on the exception list, as the [flexibility principle](/product/flexibility-principle/) requires.

### Channels and orders

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-001 | Each channel must record who sells, who collects and who invoices, and posting must follow that record | Design decision: principal and collector differ by channel |
| SEC-ECM-R-002 | Orders must be keyed by channel account, order id and order-item id; a repeat import must change nothing | Design decision: idempotency |
| SEC-ECM-R-003 | An order line with an unmapped listing code must not be posted to a default item. The order is kept as a draft for completion with an exception; a user may post it before mapping, and no stock moves for that line until the code is mapped. [decision SWEEP-SEC1-2] | Design decision: stock accuracy |
| SEC-ECM-R-004 | Sales must post gross of operator fees, at the value on the seller's invoice. A discount shown on that invoice reduces the sale; fees and promotions the operator bills or deducts must post to expense accounts | Design decision: the seller is principal, and netting hides turnover |
| SEC-ECM-R-005 [India] | An unregistered buyer's place of supply must come from the recorded invoice address state | `01-037` |
| SEC-ECM-R-006 [India] | Operator-generated invoices must be imported with their number and not renumbered. The imported invoice attaches to its order line (SEC-ECM-R-002) and posts one sale; a previously invoiced quantity share does not post a second sale. Separate invoices may cover separate fulfilled shares | `01-062` |

### Settlements and clearing

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-007 | A settlement whose lines do not add to its net to the paisa is kept unposted with the difference shown. A user may post it with the difference on the unassigned postings account, with a reason; an API caller may ask for the same. A feed message whose parts do not add up to its own control totals is kept as evidence and is not posted until it is corrected, by a new version from the source or by a person's correction, as for every [feed](/core/external-subledgers/#the-contract) [decision OPUS-15]. [decision SWEEP-SEC1-3] | Design decision: control totals |
| SEC-ECM-R-008 | Every deduction code must map to an account and tax treatment. A line with an unknown code posts to the unassigned postings account, with tax marked undetermined and an exception asking for the mapping. [decision SWEEP-SEC1-4] | Design decision: no silent expense |
| SEC-ECM-R-009 | The system must show delivered orders with no settlement after the channel's cycle | Design decision: finds unpaid orders |
| SEC-ECM-R-010 | Reserves held and released must be tracked separately from fees | `S-ECM-015` |
| SEC-ECM-R-011 | Each payout must match a bank line by reference and amount, with tolerance as a setting | Design decision: bank proof |
| SEC-ECM-R-012 | For each order line the system must work out the expected commission (by category and price band), fixed and closing fees, and shipping (by the item master's weight and dimensions, the weight slab and the zone) from the dated rate card stored for the operator or courier, compare each with the amount charged, and list the differences above a tolerance setting with the weight the operator or courier billed. The list totals by fee type and feeds the claims tracker (SEC-ECM-R-030) | Design decision: fee disputes |
| SEC-ECM-R-013 | Courier remittances must clear COD receivable per shipment, showing shortfalls | `S-ECM-016` |
| SEC-ECM-R-014 | Gateway payouts must split payment, refund, fee, tax on fee and dispute lines | `S-ECM-017`, `S-ECM-018` |

### TCS and TDS

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-015 [India] | TCS must be recorded as a receivable and moved to the GST cash balance only when the credit is confirmed on the portal | `S-ECM-002` |
| SEC-ECM-R-016 [India] | Expected TCS must be computed per operator and state as `gst.tcs.rate` times net taxable value, with returns netted and never below zero; it must be nil for an enrolled unregistered seller profile | `S-ECM-003`, `01-190`, `S-ECM-023` |
| SEC-ECM-R-017 [India] | Differences between expected and reported TCS must be listed by operator and period | `S-ECM-003` |
| SEC-ECM-R-018 [India] | TDS by operators must be booked as tax suffered, matched to the annual statement, never to expense. The expected amount uses the sale value without GST shown separately by default; a different reported base is listed and never blocks the settlement | `02-046`, `02-009`, `S-LIT-006` |
| SEC-ECM-R-019 [India] | The system must not propose a second deduction on a sale already covered by the operator rule | `02-048` |

### Registration and returns

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-020 [India] | For an unregistered seller profile, an inter-state order or an operator sale in a second state is a check at level warn that shows what the law expects. The order goes on if the user chooses. [decision SWEEP-SEC1-5] | `S-ECM-005` |
| SEC-ECM-R-021 [India] | Turnover against the threshold must be tracked per PAN, with a warning when it reaches a set share of the threshold (default 80%) and again when it is crossed | `S-ECM-005`, `01-002` |
| SEC-ECM-R-022 [India] | For a composition seller profile, an inter-state order is a check at level warn that shows the consequence. [decision SWEEP-SEC1-5] | `S-ECM-004` |
| SEC-ECM-R-023 [India] | For a rule 14B registration the system must check, at level warn, that a home-state registration exists, that the sale is through an operator and that there is only one such registration per state; warn before the cap in `gst.rule14b.cap`; and flag a withdrawn warehouse consent with its amendment due date. [decision SWEEP-SEC1-6] | `01-018`, `S-ECM-024` |
| SEC-ECM-R-024 [India] | Classify operator supplies by operator GSTIN and liability. Use 14(a) for section 52 and 14(b) for section 9(5). Only the latter feeds 3.1.1(ii). Count each supply once | `D-ECM-009` supersedes `S-ECM-007` |
| SEC-ECM-R-025 [India] | Large inter-state consumer invoices must be listed by the dated threshold | `01-151` |

### Returns, credit notes and stock

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-026 | A return must link to the original order line and record whether goods arrived, their condition and the refund | `S-ECM-013` |
| SEC-ECM-R-027 [India] | A credit note after the tax cutoff is proposed with no tax adjustment. A person may add one with a reason, as for any [tax override](/core/tax-engine/), and is warned that the law does not allow it in the return; the document still stands in the books. [decision SWEEP-SEC1-7] | `01-070` |
| SEC-ECM-R-028 | Stock is re-entered on physical receipt, not on the return request. Re-entering it before receipt is a check at level warn, and the unit is shown as in transit until the receipt is recorded | Design decision: stock accuracy |
| SEC-ECM-R-029 [India] | Writing off damaged or lost goods must propose the input credit reversal | `01-217` |
| SEC-ECM-R-030 | Claims for lost or damaged stock must be tracked from filing to settlement. Each channel holds its claim window in days. A return debited by the operator with no warehouse receipt, a receipt marked wrong, used or damaged, and a unit the operator reports lost each open a claim task with its last date, and the system warns before the window closes. A claim not filed by the window is listed with its value | Design decision: recovery |
| SEC-ECM-R-031 [India] | Transfers between own registrations must raise an invoice and an e-way bill where required. Where the operator moves the seller's stock between its fulfilment centres in different states, the system must import the operator's stock transfer report, raise the transfer invoices from it between the two registrations, and list any movement in the report that has no invoice | `01-048`, `01-110` |
| SEC-ECM-R-032 | Stock at fulfilment centres must be a location with counts reconciled to operator inventory reports | Design decision: custody |

### Consumer rules and invoices

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-033 [India] | The website channel must record complaints with a ticket number and acknowledgement and closure due times from dated parameters | `S-ECM-009`, `S-ECM-025` |
| SEC-ECM-R-034 [India] | Checkout and invoice data must give the total price with its breakup | `S-ECM-010` |
| SEC-ECM-R-035 [India] | From the date in parameter `consumer.ecom.amendment.from` (1 January 2027), item and seller identifiers and country of origin must be exportable to platforms | `S-ECM-012` |

### Quick commerce and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-036 | A platform purchase order must be matched to invoice, goods receipt and payment, with each variance typed | `S-ECM-020` |
| SEC-ECM-R-037 | Deductions on a platform payment must become draft debit or credit notes. Posting one is at level ask for a reason; approval is an option the entity may set. [decision SWEEP-SEC1-8] | Design decision: no silent write-off |
| SEC-ECM-R-038 | Agents may parse reports and propose matches and claims, and propose filings. A person signs every filing and releases every payment. Reversible write-offs follow the agent grant and policy | Design decision: control |
| SEC-ECM-R-039 | Every report figure must drill to the order line and source file | Design decision: audit |
| SEC-ECM-R-047 | The system must report contribution per order line, item and channel: sale value less returns, cost of goods, operator fees, shipping and return shipping, gateway or collection fees, write-offs of returned stock, and advertising spend allocated by the campaign or item it was spent on, or by sales value where no link exists. Each figure drills to its settlement line. | Design decision: an owner needs profit per item after returns and fees to decide what to list; common practice, not sourced |
| SEC-ECM-R-040 | A social-channel UPI receipt with no matching order is kept as an unallocated advance with an exception. A user may record it as a sale without an order, after a check at level warn. That sale takes up the advance, and an order recorded later is linked to it, so no second sale is booked. [decision SWEEP-SEC1-9] | Design decision: avoids unexplained receipts |

### Documents, cash and filing

| Id | Requirement | Basis |
|---|---|---|
| SEC-ECM-R-041 [India] | An invoice to an unregistered buyer at or above the dated value must carry name, address, delivery address and state with code | `01-063` |
| SEC-ECM-R-042 [India] | For a seller covered by e-invoicing, dispatching a business-to-business invoice that has no invoice reference number is a check at level warn that shows the consequence. The number is only ever the one the portal returns. [decision SWEEP-SEC1-10] | `01-084` |
| SEC-ECM-R-043 [India] | Marking a movement above the dated e-way bill value as dispatched with no bill and no recorded exemption is a check at level warn that shows the consequence. [decision SWEEP-SEC1-10] | `01-110` |
| SEC-ECM-R-044 [India] | The HSN summary must split business and consumer supplies | `01-031` |
| SEC-ECM-R-045 [India] | A COD or other cash receipt reaching the dated cash limit is a check at level warn, shown before acceptance with what the law requires. [decision SWEEP-SEC1-11] | `02-137` |
| SEC-ECM-R-046 [India] | Without a valid PAN on file, expected operator deduction must be computed at the higher rate, on the same base as SEC-ECM-R-018, and the gap flagged | `02-113` |

## Edge cases and scenarios

| # | Situation | Treatment |
|---|---|---|
| 1 | Return arrives after the 30 November cutoff | Propose a commercial credit note; a person who chooses a tax credit note gives a reason and is warned that the adjustment cannot be declared (`01-070`) [decision SWEEP-SEC1-7] |
| 2 | Return in a later month exceeds that month's sales through the operator | TCS net value is not negative; the excess is ignored for TCS (`S-ECM-003`) |
| 3 | Settlement covers orders not yet imported | Take in the file; lines for missing orders stay unmatched on the settlement clearing account with an exception, and match when the orders are imported [decision SWEEP-SEC1-12] |
| 4 | RTO before delivery | Credit note for the invoice; stock back on receipt; reverse shipping expensed |
| 5 | Customer returns a different or used item | Accept into quarantine stock; raise a claim; no automatic restock |
| 6 | Unit lost in the fulfilment centre, no claim by the window | Write off stock and reverse credit (`01-217`) |
| 7 | Operator TCS reported under the wrong GSTIN | Keep receivable open; ask the operator to amend (`S-ECM-002`) |
| 8 | Courier remits less than collected | Keep shortfall in COD receivable; do not net to expense |
| 9 | Chargeback after goods were already returned and refunded | Contest with evidence; if lost, show as receivable or loss, never a second sales reversal |
| 10 | Unregistered enrolled seller receives an order from another state | Warn that the enrolment does not cover it (`S-ECM-005`); the order goes on if the user chooses [decision SWEEP-SEC1-5] |
| 11 | Seller registers mid-year | Enrolment ends on registration; invoices change from the effective date (`S-ECM-006`) |
| 12 | Promotion shared between operator and seller | Book only the seller-funded part as the seller's cost. By default the operator-funded part stays in the seller's sale value and is taxed, because the operator pays that part of the price; the accountant confirms it from the operator's invoice, with a check at level warn |
| 13 | Payout arrives in the next financial year | Sale stays in the year of supply; receivable carries over |
| 14 | Price changed between order and dispatch for a rate change | Apply the change-of-rate rule (`01-045`) |
| 15 | Same order settled twice in two files | A line already posted from the first file (same provider account, settlement and stable component occurrence, even on another export) is counted once and listed. If it arrives again with a different amount it is a correction: the first is reversed and reposted, not added to. A distinct but similar line warns. A reference change cannot repeat the same underlying effect [decision SWEEP-SEC1-13] |

## Not verified and open questions

- The GST character of an operator's payment for lost, damaged or kept goods has no official text on operator statements; the default is compensation for a lost unit and a sale where the operator keeps the goods, with a warning. (needs adviser)
- How a discount paid for by the operator enters the seller's taxable value has no official text on operator statements; the default keeps it in the value, with a warning. (needs adviser)
- E-way bill limits within a State are dated State settings, with ₹50,000 for an unloaded State, and State conditions for enrolment are held the same way. (State-specific)
- Operator fee schedules, settlement cycles, report columns and how each operator labels courier and delivery charges come from vendor guides, and each is a dated setting taken from the seller's own reports. (needs live access)
- Legal Metrology declarations for online listings and packaging producer-responsibility rules were not checked in official text, so they are held as an information list by item. (needs live access)
- The gazette text of the 2026 consumer e-commerce amendment was not opened; its date and fields are settings and rest on a law firm article. (needs live access)
## Verification

On 28 December 2026 the [GSTN table advisory](https://tutorial.gst.gov.in/downloads/news/updated_advisory_new_table1415_cr23892_sj_10.01.2024.pdf#page=1) corrected the earlier interpretation of `S-ECM-007`. Use `D-ECM-009` and the [cash credit guide](https://tutorial.gst.gov.in/userguide/inputtaxcredit/manual_tds_and_tcs_credit_received.htm) `D-ECM-010` for implementation. The historical counts below predate this check.

Checked on 27 December 2026. 15 statutory claims were re-opened: 13 confirmed, 2 corrected, 0 unconfirmed. Three claims were added (`S-ECM-023` to `S-ECM-025`).

Corrections that changed a figure or status:

- `S-ECM-021`: the 5% delivery-service entry and rule 14B are notified and in force from 1 November 2026, not merely recommended.
- `S-ECM-022`: a Bill has passed the Lok Sabha; its relief is limited to free samples and legally required expiry write-offs.
- Enrolled unregistered sellers suffer no TCS (`S-ECM-023`); this was missing.

On 28 December 2026 the open points were taken up again. The November 2026 delivery notifications were read in official text. The base for the operator's income-tax deduction rests on a reproduction of CBDT Circular 20/2023, and journal 2 was recomputed on it.

## Sources

### Primary

- [57th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release.pdf)
- [CGST (Amendment) Bill, 2026](https://prsindia.org/files/bills_acts/bills_parliament/2026/CGST_(A)_Bill_2026.pdf)
- [GSTN advisory on GSTR-1 Tables 14 and 15](https://tutorial.gst.gov.in/downloads/news/updated_advisory_new_table1415_cr23892_sj_10.01.2024.pdf)
- Primary sources behind reused claim ids are in the research claim files.

### Product documentation

- [Razorpay settlements](https://razorpay.com/docs/payments/settlements/) and [disputes](https://razorpay.com/docs/payments/disputes/)
- [Shiprocket Early COD](https://www.shiprocket.in/early-cod/)
- [Flipkart reconciliation guide](https://base.com/en-IN/blog/flipkart-payment-reconciliation/), [Amazon reconciliation guide](https://robnu.com/guides/amazon-payment-reconciliation-india), [quick-commerce guide](https://filflo.in/blog/blinkit-vs-zepto-vs-instamart-for-brands)

### Secondary

- [ICAI e-commerce operators handbook](https://d23z1tp9il9etb.cloudfront.net/download/pdf26/Handbook%20on%20E-Commerce%20Operators%20under%20GST.pdf)
- [Notification 34/2023-Central Tax](https://cdn.taxo.online/wp-content/uploads/2023/08/34_2023-Central-Tax.pdf) and [37/2023-Central Tax](https://www.gstgyaan.com/pdf/Notification-No-37-2023-Central-Tax-dated-04-08-2023.pdf)
- [Notification 06/2026-Central Tax (Rate) report](https://taxguru.in/goods-and-service-tax/gst-rate-notification-06-2026-itc-conditions-hotels-catering-ev-transport-delivery-services.html)
- [Dhruva Advisors alert on the November 2026 changes](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [2026 e-commerce amendment rules, reproduction](https://gazettetracker.com/g/CG-DL-E-10092026-276125)
- [Payment aggregator directions, reproduction](https://taxguru.in/rbi/rbi-regulation-payment-aggregators-directions-2025.html)
- [Consumer Protection (E-Commerce) Rules, 2020](https://taxguru.in/corporate-law/consumer-protection-e-commerce-rules-2020.html)
- [2026 amendment article](https://www.legal500.com/intelligence/india/consumer-protection/rethinking-e-commerce-compliance-key-changes-under-the-consumer-protection-(e-commerce)-(amendment)-rules-2026)
- [Payment aggregator directions highlights](https://vinodkothari.com/wp-content/uploads/2025/09/Key-Highlights-of-PA-2025-2.pdf)
