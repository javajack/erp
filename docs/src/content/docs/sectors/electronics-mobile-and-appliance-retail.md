---
title: "Electronics, mobile and appliance retail"
description: "Sector pack for mobile phone shops, consumer electronics and appliance dealers and computer shops, from single counters to small chains."
sidebar:
  order: 27
---

[pack] SEC-ELR requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: point of sale]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the pack for shops that sell phones, televisions, appliances, computers and accessories. It builds on the [retail counters and chains](/sectors/retail-counter-and-chains/) pack and adds what high-value, serial-numbered goods need. A sector pack is configuration; it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids.

| Term | Meaning |
|---|---|
| Serial or IMEI | The maker's unique number for one unit. IMEI identifies a mobile device |
| Brand | The manufacturer or its distributor that runs the scheme |
| Price protection | A brand's compensation to a dealer when it cuts the price of stock the dealer already holds |
| Sell-out support | A brand's payment to a dealer for units sold to customers under an offer |
| Activation | A telecom operator's paid event when a new connection or device goes live |
| Subvention | Interest or a fee borne by the dealer or brand so that the buyer pays less or nothing on a loan or EMI |
| Demo unit | A unit opened for display and trial |
| DOA | Dead on arrival: a unit found faulty when first opened |
| Protection plan | Extended warranty or damage cover sold with or after the goods |

## Who this covers

Sizes are common practice, not sourced. They are design assumptions.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Mobile phone shop | One counter, owner and a few staff | Owner or part-time accountant | Monthly | IMEI, finance sales, exchange, activations, accessories |
| Electronics and appliance dealer | Showroom with store or warehouse | In-house accountant | Weekly to monthly | Serials, delivery and installation, brand schemes, finance |
| Computer and accessory shop | One or two outlets | Owner or accountant | Monthly | Assembled systems, warranty returns to distributor, business buyers |
| Small chain | Several stores, central purchase | Head-office team | Continuous | Stock transfers, store-wise schemes and margins |
| Brand-exclusive franchise outlet | Franchisee-owned | Franchisee | Monthly | Brand price control, targets, incentive statements |

## How money moves

~~~mermaid
flowchart TD
  P["Purchase from distributor with serials"] --> S["Stock by serial"]
  S --> B["Bill at counter or delivery"]
  B --> T["Cash, UPI, card, card EMI, finance company, old goods"]
  T --> R["Settlements matched"]
  B --> C["Scheme and support claims"]
  C --> D["Brand credit notes"]
  S --> W["Warranty, DOA and demo movements"]
  R --> M["Month end: claims, stock by serial, GST returns"]
  D --> M
  W --> M
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Serial-wise sale | Tax invoice | Every sale | Cashier or salesperson |
| Finance or EMI sale | Invoice, finance approval, delivery order | Daily | Salesperson, then accounts |
| Settlement by finance company or card acquirer | Settlement report | Daily | Accounts |
| Exchange or buy-back | Valuation slip, identity record, invoice | Daily | Store |
| Purchase with serials | Supplier invoice and serial list | Several times a week | Store keeper |
| Scheme, price protection and sell-out claims | Claim sheet, brand statement, credit note | Weekly to monthly | Accounts |
| Activation and connection commission | Operator statement | Monthly | Accounts |
| Protection plan sale and remittance | Plan certificate, provider statement | Daily and monthly | Store and accounts |
| Warranty and DOA movement | Job sheet, delivery challan, brand advice | As needed | Service desk |
| Serial stock count | Scan sheet | Weekly or monthly | Store |

Serial tracking in current products accepts identifiers such as IMEI `15-052` and keeps per-unit warranty and sale history `15-221`.

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | Serial tracking and number type (one serial, two IMEIs, indoor and outdoor unit pair); brand; model; HSN; warranty months and who gives it; new, demo, refurbished or used condition; e-waste producer flag for own-brand or imported lines |
| Serial unit | Numbers, purchase invoice and cost, scheme eligibility, store, status (in stock, demo, sold, returned, with brand, written off), sale invoice, warranty end |
| Brand or distributor | Scheme calendar, claim format, claim window, settlement route (GST credit note, financial credit note, bank), end-customer offer agreements |
| Finance company and card acquirer | Settlement cycle, subvention and fee terms, who bears each share, statement format |
| Customer | Mobile number, identity record where the entity collects it for exchange, finance application reference |
| Plan provider | Whether the dealer is agent or principal, commission rate, remittance terms |
| Operator | Commission events and rates, clawback terms |

### Documents and what must print

| Document | When | Must print or carry |
|---|---|---|
| Tax invoice | Every taxable sale | Rule 46 particulars `01-064`; serial or IMEI on each line (design decision, for warranty and returns); warranty terms; exchange value shown separately |
| Purchase record for old goods | Exchange or buy-back | Seller, device, serial or IMEI, value, result and time of the IMEI check made before purchase (`S-ELR-030`) |
| Margin-scheme invoice | Used goods sold under rule 32(5) | Invoice particulars; the margin working is held with it |
| Credit note | Return or price reduction | Link to original invoice `01-069` |
| Delivery challan | Warranty replacement, repair, demo movement, transfer in one registration | Serial numbers |
| E-way bill | Consignment above ₹50,000 `01-110` | Parameter by State |
| E-invoice | Business buyers, turnover above ₹5 crore `01-076` `01-084` | IRN and QR |

## Accounting treatment

### Chart-of-accounts overlay

The retail overlay applies. The pack adds these.

| Account | Core group | Note |
|---|---|---|
| Used and exchanged goods stock | Inventories | Separate from new stock |
| Demo units | Fixed assets or inventories | Policy choice, see R-041 |
| Input credit reversal due | Liabilities | Credit note received, reversal not yet made; cleared once |
| Goods with brand for warranty | Inventories | By serial |
| Finance company receivable, one per financier | Trade receivables | Must clear on settlement |
| Brand claims receivable | Other current assets | By scheme, aged |
| Operator commission receivable | Other current assets | |
| Plan provider payable | Liabilities | Agent sales |
| Deferred protection-plan revenue | Liabilities | Own plans |
| Warranty provision | Liabilities | Own warranty only |
| Subvention and finance charges | Expenses | Net of brand share |
| Scheme and price-protection income | Purchases, contra, or other income | By nature of the scheme |
| Commission income: activation, plans, finance | Income | |

### Stock and revenue norms

- Serial units are carried at specific cost; interchangeable accessories by first-in first-out or weighted average `04-054`. All at the lower of cost and net realisable value `04-052`.
- A price cut with no protection can push net realisable value below cost. Write down at period end `04-052`.
- An agent records commission only `04-059` `04-115`.
- A brand rebate that relates to units still in stock reduces their cost. Design decision: it avoids profit on unsold goods.

### Worked journals

Amounts are illustrations with 18% tax split equally (`S-ELR-001`). Commission and fee figures are examples, not parameters.

**J1. Phone sale with serial**, ₹23,600 including tax, cost ₹17,000.

| Account | Debit | Credit |
|---|---|---|
| UPI clearing | ₹23,600 | |
| Sales | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |
| Cost of goods sold | ₹17,000 | |
| Trading stock | | ₹17,000 |
| **Total** | **₹40,600** | **₹40,600** |

**J2. Sale with exchange.** The new phone sells at ₹23,600 without exchange; the old phone is taken at ₹5,000. Tax is on the full value (`S-ELR-006`).

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹18,600 | |
| Used goods stock | ₹5,000 | |
| Sales | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |
| **Total** | **₹23,600** | **₹23,600** |

**J3. Old phone resold under the margin scheme** for ₹6,180. Margin ₹1,180 including tax (`S-ELR-007`).

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹6,180 | |
| Sales, used goods | | ₹6,000 |
| Output CGST | | ₹90 |
| Output SGST | | ₹90 |
| Cost of goods sold | ₹5,000 | |
| Used goods stock | | ₹5,000 |
| **Total** | **₹11,180** | **₹11,180** |

**J4. Finance sale.** Invoice ₹59,000, ₹9,000 down payment. The financier keeps a ₹2,000 subvention fee plus ₹360 tax, and the brand bears ₹1,000 of the fee.

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹9,000 | |
| Finance company receivable | ₹50,000 | |
| Sales | | ₹50,000 |
| Output CGST | | ₹4,500 |
| Output SGST | | ₹4,500 |
| Bank | ₹47,640 | |
| Subvention and finance charges | ₹2,000 | |
| Input CGST | ₹180 | |
| Input SGST | ₹180 | |
| Finance company receivable | | ₹50,000 |
| Brand claims receivable | ₹1,000 | |
| Subvention and finance charges | | ₹1,000 |
| **Total** | **₹1,10,000** | **₹1,10,000** |

**J5. Price protection** by financial credit note: ₹1,000 on each of 8 unsold units. No tax changes (`S-ELR-016`).

| Account | Debit | Credit |
|---|---|---|
| Brand or distributor payable | ₹8,000 | |
| Trading stock | | ₹8,000 |
| **Total** | **₹8,000** | **₹8,000** |

**J6. Offer the brand has agreed with the customer.** Customer pays ₹21,240 and the brand credits ₹2,360 to the dealer. Both are consideration for the sale (`S-ELR-018`).

| Account | Debit | Credit |
|---|---|---|
| Card clearing | ₹21,240 | |
| Brand claims receivable | ₹2,360 | |
| Sales | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |
| **Total** | **₹23,600** | **₹23,600** |

**J7. Post-sale discount as a GST credit note** of ₹10,000 plus 18% (`S-ELR-020`), with the input credit reversed when the note is accepted. If the claim was already accrued as income, credit Brand claims receivable instead of income.

| Account | Debit | Credit |
|---|---|---|
| Brand or distributor payable | ₹11,800 | |
| Scheme income (purchases, contra) | | ₹10,000 |
| Input CGST | | ₹900 |
| Input SGST | | ₹900 |
| **Total** | **₹11,800** | **₹11,800** |

**J8. Third-party protection plan sold as agent.** ₹2,360 collected for the provider; commission ₹500 plus 18%. The provider deducts ₹10 tax when the commission crosses the yearly threshold `02-025`.

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹2,360 | |
| Plan provider payable | | ₹2,360 |
| Plan provider payable | ₹590 | |
| Commission income | | ₹500 |
| Output CGST | | ₹45 |
| Output SGST | | ₹45 |
| Plan provider payable | ₹1,770 | |
| Tax deducted at source receivable | ₹10 | |
| Bank | | ₹1,780 |
| **Total** | **₹4,730** | **₹4,730** |

**J9. Dealer's own 24-month plan sold with the goods**, ₹1,180 including tax at the goods rate (`S-ELR-014`). One month's release follows.

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹1,180.00 | |
| Deferred protection-plan revenue | | ₹1,000.00 |
| Output CGST | | ₹90.00 |
| Output SGST | | ₹90.00 |
| Deferred protection-plan revenue | ₹41.67 | |
| Protection-plan income | | ₹41.67 |
| **Total** | **₹1,221.67** | **₹1,221.67** |

The release pattern is an accounting judgement; straight line is shown.

**J10. Activation commission** ₹5,000 plus 18%, received less 2% tax `02-025`.

| Account | Debit | Credit |
|---|---|---|
| Operator commission receivable | ₹5,900 | |
| Commission income | | ₹5,000 |
| Output CGST | | ₹450 |
| Output SGST | | ₹450 |
| Bank | ₹5,800 | |
| Tax deducted at source receivable | ₹100 | |
| Operator commission receivable | | ₹5,900 |
| **Total** | **₹11,800** | **₹11,800** |

**J11. Demo unit sold** that was held as a fixed asset: cost ₹30,000, depreciation ₹12,000, sold for ₹15,000 plus tax. The example assumes tax on the sale price is higher than the credit-reversal figure (`S-ELR-024`).

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹17,700 | |
| Accumulated depreciation | ₹12,000 | |
| Loss on disposal | ₹3,000 | |
| Demo units | | ₹30,000 |
| Output CGST | | ₹1,350 |
| Output SGST | | ₹1,350 |
| **Total** | **₹32,700** | **₹32,700** |

**J12. Warranty replacement from the dealer's own stock**, later replenished by the brand without charge. No GST arises (`S-ELR-013`).

| Account | Debit | Credit |
|---|---|---|
| Brand warranty replacement due | ₹17,000 | |
| Trading stock | | ₹17,000 |
| Trading stock | ₹17,000 | |
| Brand warranty replacement due | | ₹17,000 |
| **Total** | **₹34,000** | **₹34,000** |

## GST

### Rates

| Goods | Rate on 27 December 2026 | Claim |
|---|---|---|
| Mobile and other phones (8517) | 18% | (`S-ELR-001`) |
| Televisions, monitors, projectors (8528), computers (8471); televisions of any screen size | 18% | (`S-ELR-003`) `S-LGS-111` |
| Air-conditioners, refrigerators, washing machines | 18% | (`S-ELR-002`) |
| Accumulators (8507) | 18% | (`S-ELR-004`) |
| Air-conditioners, dishwashers, and televisions and monitors larger than 32 inches, before 22 September 2025 | 28% | (`S-ELR-005`) |
| Televisions and monitors up to 32 inches, from 1 January 2019 | 18% | (`S-ELR-036`) |

The rate comes from parameter `gst.rate` by HSN and date. A return of goods sold before 22 September 2025 reverses tax at the rate on the original invoice. Services (commission, plans sold later, installation) take their own service-code rate; the pack loads it and does not assume 18%.

### Valuation, schemes and discounts

| Situation | Treatment |
|---|---|
| Old goods taken in exchange | Value of the new item is its price without exchange; tax on that (`S-ELR-006`) |
| Used goods resold as such or after minor processing that does not change their nature, no input credit taken | Margin scheme: selling price less purchase price, negative ignored (`S-ELR-007`) |
| Old goods bought from unregistered sellers by a margin-scheme dealer | Exempt from tax under section 9(4) (`S-ELR-008`) |
| Discount shown on the invoice | Outside value `01-047` |
| Discount after sale, credit note issued before 1 November 2026 | Outside value only if agreed at or before supply, linked to invoices, and the recipient reverses credit `01-047` |
| Discount after sale, credit note issued from 1 November 2026 | Outside value only with a supplier's GST credit note and the recipient's credit reversal (`S-ELR-020`) (`S-ELR-021`) `S-LGS-001` `S-LGS-003` |
| The same, where the supply itself was before 1 November 2026 | No transition rule was found in the amending sections or the notification that started them `S-LGS-004`. The pack applies the law in force on the date of the note and warns where the older supply had no agreement linked to the invoice. This is a default, not settled law |
| Margin-scheme sale to a business | The invoice shows tax on the margin only, and the buyer's credit cannot exceed the tax charged. The bar on credit reaches the used item, not rent, repairs or marketing: a circular on used vehicles says so, and the pack reads it the same way for used devices `S-LGS-069` |
| Telecom recharge and SIM sales | Set on the operator master. As agent, the dealer bills commission at 18%; as principal, tax is already in the operator's price and the dealer's margin is not billed again. The agreement decides, and an adviser should confirm it |
| Dealer or brand money paid to a financier to lower the customer's interest | Follows the financier's invoice: a fee with tax carries credit, interest is exempt. The dealer's own price cut on the bill is an ordinary discount |
| Financial or commercial credit note | Supplier's tax unchanged; no reversal by the recipient (`S-ELR-016`) |
| Brand discount to dealer, no agreement with customer | Not consideration for the dealer's sale (`S-ELR-017`) |
| Brand has agreed a price with the end customer and credits the dealer | Credit is added to the dealer's value (`S-ELR-018`) |
| Dealer incentive for promotion | Taxable service only where specific activities and their price are agreed (`S-ELR-019`) |
| Free samples and gifts | Not a supply; no input credit (`S-ELR-022`) `01-217`. Where the free disposal is a supply under Schedule I, tax is charged and credit stays (`S-ELR-032`) |
| Buy one, get one | Two supplies for one price (`S-ELR-023`) |

### Warranty and protection plans

| Situation | Treatment |
|---|---|
| Free repair or part under maker's warranty | No further GST; maker reverses no credit (`S-ELR-009`) |
| Dealer or distributor replaces free for the maker | No GST to that extent (`S-ELR-010`); replenishment without charge is also free (`S-ELR-013`) |
| Goods replaced as such | Same rule (`S-ELR-012`) |
| Maker gives a credit note, not replacement parts | Maker adjusts tax only if the distributor reverses the credit (`S-ELR-034`) |
| Dealer charges the maker for parts or repair | Taxable supply (`S-ELR-010`) (`S-ELR-011`) |
| Extended warranty by the goods seller at sale | Composite supply at the goods rate (`S-ELR-014`) |
| Extended warranty by another person, or sold later | Separate service (`S-ELR-015`) |
| Dealer sells another company's plan | Dealer's supply is its commission; the plan is the provider's supply. Design decision, to be confirmed against the contract |

### Credit, documents and returns

- Credit is blocked for goods lost, stolen, destroyed or written off, and for gifts and samples `01-217`. A write-off of a stolen or damaged unit therefore reverses its credit.
- A free disposal of a business asset on which credit was taken is a supply; gifts to an employee up to ₹50,000 a year are not (`S-ELR-032`). One disposal gets one treatment: output tax with credit kept, or credit reversal with no output tax. Never both.
- A demo unit used in business is not a gift. When a capital good on which credit was taken is sold, tax is the higher of the reduced credit and tax on the price (`S-ELR-024`). The reduction comes from parameter `gst.capital_goods.reduction`: rule 40(2) states 5 points per quarter or part, and rule 44(6) points to a months-based computation (`S-ELR-033`) `S-LGS-083` `S-LGS-084`. Both stand and neither is given priority. The pack uses rule 40(2), the rule written for a supply of capital goods, and shows the other figure beside it.
- A credit note is declared by 30 November after the year or the annual return, if earlier `01-070`. It reduces output tax only if a registered recipient has reversed the credit, or, for others, the tax was not passed on (`S-ELR-031`).
- Reverse charge on old goods bought from consumers does not apply to an ordinary retailer; the unregistered-vendor charge is limited to notified classes `11-025`.
- Consumer sales go to the consolidated table in GSTR-1; inter-State consumer invoices above ₹1 lakh are reported one by one `01-151`. Online or home-delivery sales to another State are inter-State.

## Income tax and other levies

| Topic | Rule on 27 December 2026 |
|---|---|
| Cash received | No receipt of ₹2 lakh or more in cash from one person in a day, for one transaction or one occasion, section 186 (old 269ST) `02-137` `11-093` |
| Reporting of cash sales | A business under tax audit reports cash receipts above ₹2 lakh for goods in Form 165 by 31 May `02-144` |
| Electronic payment facility | Required where business turnover exceeds ₹50 crore `02-279` |
| Commission paid or received | Section 393 (old 194H): 2% above ₹20,000 `02-025` |
| Benefits from brands (trips, gifts, free goods) | Section 393 (old 194R): 10% of value above ₹20,000 `02-045` |
| Tax collected at source on notified goods | 1% where consideration exceeds ₹10 lakh `02-081`; home theatre systems are on the April 2025 list `02-296`, which continues under the 2025 Act because no new list was found `S-LIT-002` |
| Customer's PAN | Quoted on a sale or purchase of goods or services above ₹2,00,000 in one transaction; a person without PAN, other than a company or firm, gives Form 97 `S-LIT-028` |
| Presumptive income | Section 58 limits `02-126`; a dealer with commission income should check the exclusions |
| Tax audit | Section 63 thresholds `02-130` |

## Licences, registers and regulators

| Item | What the software does |
|---|---|
| Telecom Cyber Security Rules | A person selling or buying a used phone must check its IMEI against the government database of restricted IMEIs before the sale or purchase, and pay the fee (`S-ELR-030`). Record the check, reference and date for both |
| E-Waste (Management) Rules, 2022 | A dealer that sells under its own brand or sells imported equipment is a producer (`S-ELR-027`) and registers on the portal (`S-ELR-028`). An ordinary reseller of branded goods has no registration duty found in the material read |
| Battery Waste Management Rules, 2022 | Dealers are within scope; producers run take-back schemes (`S-ELR-029`). A dealer selling batteries under its own brand is a producer and registers; one selling under the maker's brand need not (`S-ELR-035`) |
| Serial register | Unit history from purchase to sale, return, demo and write-off |
| Old-goods purchase register | Seller, device, value, IMEI check |
| GST accounts and records | Stock account including losses and gifts; retention as under GST |
| Finance offers | The 2008 instruction asking banks to refrain from zero-interest consumer loans (`S-ELR-025`) was repealed with the earlier circulars in 2025 and no replacement ban was found, so the software does not object to such an offer. A card instalment plan that carries interest may not be called zero-interest or no-cost (`S-LIT-058`), so the bill and the offer text use the lender's own wording and show any part borne by the seller or brand. A commentary describes it as a discount funded by seller or brand (`S-ELR-026`) |

## Branches, chains and franchises

See [organisation patterns](/multi-entity/patterns/).

| Arrangement | Money treatment |
|---|---|
| Stores in one registration | Transfer by delivery challan with serials; no tax |
| Stores in several States | Taxable transfer between distinct persons `01-048` |
| Brand-exclusive franchise | Franchisee books own sales; brand support follows the discount rules above |
| Service desk or authorised service centre | Separate service income; warranty work billed to the maker is taxable (`S-ELR-011`) |
| Central claim filing for a chain | Head office files; each store's share is credited by store dimension |

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Serial stock and ageing | Which units are old or missing? | Daily, weekly |
| Serial trace | Where did this IMEI come from and go? | On demand |
| Model-wise margin after schemes | Which models earn after support and subvention? | Weekly |
| Scheme and claim ageing | What does the brand still owe? | Weekly |
| Finance and card settlement | Which financed sales are unpaid or short-paid? | Daily |
| Price-drop exposure | Which stock is above the new price? | On each price change |
| Exchange stock and margin | What is old stock worth and earning? | Weekly |
| Activation and commission reconciliation | Did the operator pay every activation? | Monthly |
| Plan liability | What cover is still unearned or unremitted? | Monthly |
| Demo and warranty units | Which units are out of saleable stock? | Weekly |
| Large cash receipts | Any receipt near or above the cash limit? | Daily |

## Pain points and tools in use

- Serial numbers typed by hand are error-prone; a vendor guide advises scanning them `15-055`.
- Products in this line offer serial and IMEI tracking, sometimes only on higher editions `15-081` `15-221`.
- No-cost EMI is often an interest amount given up as discount, which complicates what the dealer's sale value is (`S-ELR-026`). This is commentary, not measured data.
- Auditor judgement on 28 December 2026, not researched: the dealer keys each sale again into the brand's portal, and support is lost on units the portal did not register (SEC-ELR-R-051).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Serial and IMEI capture at purchase, sale and return | [module: inventory] · sector configuration | Field definitions | Day one |
| Billing with serial, warranty and exchange | [core] [module: point of sale] | Document template | Day one |
| Finance and card EMI settlement | [core] · sector configuration | Account bindings, file map | Day one |
| Brand schemes, price protection, claims | [core] [module: trade] · sector configuration | Register, account bindings | Day one |
| Post-sale discount and offer valuation rules | [core] · India statutory pack | Rule-pack parameter | Day one |
| Cash receipt check | [core] · India statutory pack | Rule-pack parameter | Day one |
| Old goods and margin scheme | [core] · sector configuration | Account bindings, register | Next |
| Protection plans, agent and principal | [module: trade] · sector configuration | Account bindings | Next |
| Warranty, DOA and demo movements | [module: inventory] · sector configuration | Register, account bindings | Next |
| Activation commission reconciliation | [core] · sector configuration | File map, report | Next |
| Record of the IMEI database check before purchase and sale | [core] · sector configuration | Register | Day one |
| IMEI database check by integration | [core] · sector configuration | File map | Later |
| Agent skills: raise claims, match settlements, find stock exposed to a price cut | [core] · sector configuration | Job template | Next |

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). A "check" has a level: off, inform, warn, ask for a reason, ask for approval or stop. The default is warn and the entity may change it. Checks protecting a person outside the business are at ask for a reason by default. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/). Missing set-up goes to a named holding place with an exception.

### Serial tracking

| Id | Requirement | Basis |
|---|---|---|
| SEC-ELR-R-001 | An item must declare whether units carry one serial, two IMEIs or a set of serials. | Design decision: makers differ |
| SEC-ELR-R-002 | Purchase receipt must capture serials by scan or file and compare the count with quantity. A missing serial must not stop the receipt; the unit goes to a pending-serial list. | `15-052` `15-055` |
| SEC-ELR-R-003 | A sale line of a serial item must carry the serial and print it. Billing without it must be a check at level warn and raise an exception. | Design decision: warranty and returns need it |
| SEC-ELR-R-004 | Selling a serial that is not in stock at that store must be a check at level ask for a reason. | Design decision: it points to a swap or a missed transfer |
| SEC-ELR-R-005 | The same sale sent twice must post only once (firm point: an event is counted once). A serial already sold that is billed again without a return must be a check at level ask for a reason. | Design decision: unit identity |
| SEC-ELR-R-006 | A return must be matched to the sale invoice by serial. A different serial must be a check at level ask for a reason. | `01-069` |
| SEC-ELR-R-007 | Each serial must show its full history and current status. | `15-221` |
| SEC-ELR-R-008 | A serial count must list missing, extra and wrong-store units and post shrinkage only after confirmation. [India] | `01-217` |

### Schemes, price protection and support

| Id | Requirement | Basis |
|---|---|---|
| SEC-ELR-R-009 | A scheme must record brand, models, dates, basis (purchase, sell-out, activation, target), rate and settlement route. | Design decision |
| SEC-ELR-R-010 | Claims must be computed from eligible serials and keep claimed, accepted, short and rejected amounts. A serial must count once for the same scheme and period (firm point: an event is counted once). | Design decision: brands settle by serial |
| SEC-ELR-R-011 | A brand credit must be classified as GST credit note or financial credit note, and tax and credit effects derived from the class. A credit that settles an accrued claim must clear the claim receivable and not post income or a cost reduction again. [India] | `S-ELR-016` `S-ELR-020` |
| SEC-ELR-R-012 | For a GST credit note for a post-sale discount the system must compute the recipient's credit reversal and hold it as reversal due until reversed. The reversal must post once, whether raised from the note, a task or a portal import. The rule applied is the one in force on the date of the note; a note issued from 1 November 2026 for an earlier supply with no prior linked agreement is a check at level warn, and the choice made is recorded. [India] | `S-ELR-020` `S-ELR-021` `S-LGS-001` |
| SEC-ELR-R-013 | Each offer must say whether the brand has agreed the price with the end customer. If yes, the brand's share must be added to the taxable value of the sale. [India] | `S-ELR-017` `S-ELR-018` |
| SEC-ELR-R-014 | A dealer incentive stated as payment for named activities must be billed as a service, and the brand's credit for it must settle that bill, not post as a discount as well. [India] | `S-ELR-019` |
| SEC-ELR-R-015 | On a price change the system must list unsold units by serial and draft the price-protection claim. | Design decision |
| SEC-ELR-R-016 | Support relating to unsold units must reduce their cost; for sold units it goes to cost of sales. Where a unit was already written down for the same price cut, the write-down must be reversed to the extent compensated, so the fall is charged once. | `04-052` |
| SEC-ELR-R-017 | An accrued claim must be reversed or written off with a reason when the claim window passes. | Design decision: stale receivables overstate profit |

### Sales, finance and settlements

| Id | Requirement | Basis |
|---|---|---|
| SEC-ELR-R-018 | A finance or EMI sale must record the financier, approval reference, down payment, financed amount and who bears subvention. | Design decision |
| SEC-ELR-R-019 | Settlement must split into bank, subvention, fees, tax on fees and short amount, and keep the balance open. A settlement line received again must not post again (firm point). | Design decision |
| SEC-ELR-R-020 | Subvention must be posted by its form: a discount on the invoice reduces value; a fee charged by the financier is an expense with its tax. [India] | `01-047` |
| SEC-ELR-R-021 | A cancelled finance sale must reverse the invoice and reopen the financier and brand claims together. | Design decision |
| SEC-ELR-R-022 | Cash receipts must be aggregated per person, day, transaction and occasion, and reaching the cash limit must be a check at level warn that states that the law forbids receiving that amount in cash and shows the consequence. [India] | `02-137` |
| SEC-ELR-R-023 | Splitting one purchase across bills or instalments must count towards the same transaction for that check. [India] | `02-137` |
| SEC-ELR-R-024 | Cash receipts reportable in Form 165 must be listed for the year where the entity is under tax audit. [India] | `02-144` |
| SEC-ELR-R-025 | Notified goods above the collection-at-source limit must raise a check at level warn and compute the tax from parameters. [India] | `02-081` |
| SEC-ELR-R-052 | A sale or purchase above `it.pan_quote.limit` (₹2,00,000 in one transaction) with no PAN and no Form 97 on record must be a check at level warn; the bill still posts. [India] | `S-LIT-028` |

### Exchange and used goods

| Id | Requirement | Basis |
|---|---|---|
| SEC-ELR-R-026 | An exchange must post the new sale at full value and the old item as a purchase at the agreed allowance; the bill must show both. [India] | `S-ELR-006` |
| SEC-ELR-R-027 | An old item must get its own stock record with serial or IMEI, condition and seller. | Design decision |
| SEC-ELR-R-028 | A used phone about to be bought (exchange or buy-back) or sold without a recorded IMEI database check must be a check at level ask for a reason that states that the law requires the check before the sale or purchase. [India] | `S-ELR-030` |
| SEC-ELR-R-029 | A blacklisted result must be a check at level ask for a reason that states the database answer as a fact; the system must not invent an answer when the database is unreachable (firm point). [India] | `S-ELR-030` |
| SEC-ELR-R-030 | The entity must choose per item whether the margin scheme applies. It applies only where no input credit was taken and the goods are sold as such or after minor processing that does not change their nature; a unit failing either test must be taxed on its full value by the tax engine. [India] | `S-ELR-007` `S-ELR-008` |
| SEC-ELR-R-031 | Margin must be computed per unit, not netted across units; a negative margin must give zero value. [India] | `S-ELR-007` |

### Warranty, plans and demo units

| Id | Requirement | Basis |
|---|---|---|
| SEC-ELR-R-032 | A free warranty replacement must move serials without a tax document, using a delivery challan. [India] | `S-ELR-009` `S-ELR-010` `S-ELR-013` |
| SEC-ELR-R-033 | A charge to the maker or customer for warranty work must be invoiced with tax. [India] | `S-ELR-010` `S-ELR-011` |
| SEC-ELR-R-034 | Units with the brand must stay on the books until credit, replacement or rejection, and be aged. | Design decision |
| SEC-ELR-R-035 | A DOA return must follow the supplier's credit note or replacement and keep the original serial linked to the new one. [India] | `01-069` `S-ELR-012` |
| SEC-ELR-R-036 | A plan must be set up as agent or principal, and who the plan supplier is must drive composite or separate treatment. [India] | `S-ELR-014` `S-ELR-015` |
| SEC-ELR-R-037 | An agent sale must post only commission as income and the balance as payable to the provider. | `04-059` |
| SEC-ELR-R-038 | An own plan must defer revenue and release it over the cover period by the entity's chosen pattern. | Design decision: the obligation runs over time |
| SEC-ELR-R-039 | A protection plan's cover must be recorded against the serial and end on return of the goods. | Design decision |
| SEC-ELR-R-040 | Own warranty must be able to carry a provision from a rate by item group. | Design decision: accountant sets the estimate |
| SEC-ELR-R-041 | A demo unit must be movable out of saleable stock, as asset or inventory by policy, and its later sale must apply the higher-tax rule where it is a capital good. The credit to compare is worked by rule 40(2) by default, the rule 44(6) figure is shown beside it, and a larger rule 44(6) figure is a check at level warn. [India] | `S-ELR-024` `S-LGS-082` `S-LGS-083` `S-LGS-084` |

### Commissions and returns

| Id | Requirement | Basis |
|---|---|---|
| SEC-ELR-R-042 | Operator statements must be matched to activations by number or serial, with clawbacks posted as negative commission. The operator master holds whether recharge and SIM sales are made as agent or as principal, and posting follows it; the default is agent, marked for the adviser. | Design decision |
| SEC-ELR-R-043 | Tax deducted on commission and benefits must be recorded and matched to certificates. [India] | `02-025` `02-045` |
| SEC-ELR-R-044 | A brand benefit in kind must be recorded at value with the deduction. [India] | `02-045` |
| SEC-ELR-R-045 | A return must use the tax rate and value of the original invoice. [India] | `S-ELR-005` |
| SEC-ELR-R-046 | The tax engine must reduce output tax on a credit note only within the statutory date and, for a registered recipient, after its credit reversal is recorded, or for others where the tax was not passed on. A note past the date must be a check at level warn that shows tax is not reduced, and offer a financial credit note. [India] | `01-070` `S-ELR-031` `S-ELR-016` |
| SEC-ELR-R-047 | Stolen, damaged or written-off units must reverse input credit with the serial listed. The reversal must post once per serial and its amount goes into the loss, not into both the loss and credit; an insurance receipt clears the claim receivable. [India] | `01-217` |
| SEC-ELR-R-048 | Items sold under the entity's own brand or imported must be flagged for e-waste producer duties. [India] | `S-ELR-027` `S-ELR-028` |
| SEC-ELR-R-049 | An agent may match settlements, draft claims and list exposed stock. It must not file a claim or return, or change a price, without the approval the entity sets. | Design decision: separation of duties |
| SEC-ELR-R-050 | A free disposal of a unit or demo asset must record recipient and value, and the tax engine must apply one treatment only: a Schedule I supply with credit kept, or a gift with credit reversed. [India] | `S-ELR-032` `S-ELR-022` |
| SEC-ELR-R-051 | Sales by serial must be exportable in each brand's sell-out format, and a brand's sell-out, activation or scheme statement must be importable and matched to the store's own sales by serial. The match must list serials sold but not credited, credited but not sold by this store, and credited at a different amount. A statement line received again must not post again (firm point: an event is counted once). | Design decision: auditor judgement, not researched; brands pay support on what their own portal shows |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | A 43-inch television sold in August 2025 at 28% is returned later | Credit note at the original rate and value; after 30 November following that year, only a financial credit note |
| 2 | An air-conditioner bought before 22 September 2025 is sold after it | Sale at the current rate (`S-ELR-005`); purchase credit stays as taken |
| 3 | DOA phone on the day of sale | Credit note and new invoice, or exchange of serial on a challan if the brand replaces free; record both serials |
| 4 | Customer returns a financed appliance | Reverse the sale: Dr Sales returns and output tax, Cr the customer for the down payment, Cr the financier for the financed amount (its receivable if it has not yet paid, a payable to it if it has). Reverse the subvention fee and its input credit against the financier's credit note, and the brand's share of the fee |
| 5 | Finance company pays short by ₹500 | Keep ₹500 open on the financier; write off only with a reason: Dr Subvention and finance charges, Cr Finance company receivable |
| 6 | Customer offers ₹2,50,000 cash for a home theatre | Check at warn showing the cash limit `02-137`. Taking ₹50,000 by bank still leaves ₹2,00,000 in cash, which reaches the limit; the cash must be below it |
| 7 | Brand rejects part of a claim | Dr Scheme income reversal (or stock cost), Cr Brand claims receivable, with the reason |
| 8 | Price drops after month end but before books close | Write down unsold units to net realisable value `04-052`; if the brand compensates, reverse the write-down to that extent before reducing cost, so the fall is charged once |
| 9 | Exchange phone turns out blacklisted after purchase | Do not resell; hold in quarantine; Dr Loss on blacklisted goods, Cr Used goods stock if no recovery from the seller |
| 10 | Used phone sold below purchase price under margin scheme | No tax; loss stays in margin (`S-ELR-007`) |
| 11 | Demo television given free to the store manager | If credit was taken and the year's gifts to the manager exceed ₹50,000, it is a supply: Dr Staff welfare, Cr Demo units or Stock, Cr output tax; no reversal. Otherwise a gift: reverse credit `01-217`, Dr Staff welfare for cost plus the reversed credit, Cr Stock, Cr input tax (`S-ELR-032`) |
| 12 | Unit stolen from the showroom with insurance claim | Dr Insurance claim receivable and loss, Cr Stock; reverse input credit `01-217` once, adding it to the loss |
| 13 | Protection plan sold two months after the phone | Separate service (`S-ELR-015`), own invoice, not a change to the old one |
| 14 | Brand credit note of ₹11,800 arrives but the dealer has not reversed credit | Dr Brand payable ₹11,800; Cr scheme income or claims receivable ₹10,000, Cr Input credit reversal due ₹1,800. When reversed, Dr Input credit reversal due, Cr input tax, once; show the unreversed amount (`S-ELR-020`) |
| 15 | Same IMEI appears on two supplier invoices | Check at ask for a reason; receive the second to quarantine until the supplier explains |

## Not verified and open questions

- Which conditions apply to a credit note issued from 1 November 2026 for an earlier supply is not stated in the amending law (needs adviser).
- Whether money a dealer or brand pays a financier to lower the customer's interest is exempt interest or a taxable service has no circular (needs adviser).
- Amendments to the battery and e-waste rules after 2022 were not read in the Gazette (needs live access).
- The Gazette text, fee and interface of the IMEI check were not opened, so the fee is a parameter and the check asks for a reason (needs live access).
- Whether rule 40(2) or rule 44(6) fixes the credit reduction when capital goods are sold is not settled, since both stand (unsettled law).
- State metrology enforcement on packaged appliances beyond the central packer declarations comes from the State overlay (State-specific).
- Whether a dealer sells recharge and SIM cards as agent or as principal turns on each distributor agreement (needs adviser).

## Verification

Independently checked on 27 December 2026. 29 statutory claims were re-opened: 24 confirmed, 4 corrected, 1 unconfirmed. 6 claims were added (`S-ELR-031` to `S-ELR-036`). Claims cited from the shared research files (ids such as `02-137`) were not re-opened. All worked journals balance; no worked amount changed.

- Television rate before 22 September 2025: 28% only above 32 inches; smaller sets and monitors were already 18%.
- IMEI check: before purchase as well as sale, with a fee.
- Margin scheme: only goods sold as such or after minor processing.
- Gifts: where Schedule I makes a disposal a supply, output tax applies and credit is kept.
- Zero-interest finance: the 2008 RBI restriction was moved to open questions, and closed on 28 December 2026 as repealed.
- Television sizes: the Council press release renders unclearly, so the size line was read with the 2019 rate cut for smaller sets; the September 2025 entry has no size test.

## Sources

### Primary

- [Notification 9/2025-Central Tax (Rate)](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%209_2025-CENTRAL%20TAX%20%28RATE%291759486688.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [CGST Rules, 2017 (Part A)](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [CBIC Circular 195/07/2023-GST: warranty replacement and extended warranty](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-195.pdf)
- [CBIC Circular 216/10/2024-GST (reproduced by Tripura State Tax)](https://taxes.tripura.gov.in/sites/default/files/2025-03/216-10-2024-Circular%20No.10-2024-GST%20%28State%29_2024_Circular.pdf)
- [CBIC Circular 251/08/2025-GST: post-sale discounts (Delhi Trade and Taxes copy)](https://delhitradetax.delhi.gov.in/sites/default/files/dvat/public-notice/circular_no_08_2025.pdf)
- [CGST Act, 2017 as amended (India Code)](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [Notification 03/2026-Central Tax (gazette copy)](https://a2ztaxcorp.net/wp-content/uploads/2026/02/Seeks-to-bring-in-force-amendment-to-CGST-Act-made-by-Finance-Act-2026.pdf)
- [CBIC Circular 92/11/2019-GST: sales promotion schemes](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)
- [Central Goods and Services Tax Act, 2017](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [RBI Master Circular on interest rates on advances, 2008](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=4343&Mode=0)
- [CPCB FAQ on the E-Waste (Management) Rules, 2022](https://eprewaste.cpcb.gov.in/assets/PDF/faqewaste.pdf)
- [CPCB FAQ on the Battery Waste Management Rules, 2022](https://eprbattery.cpcb.gov.in/upload/adminDoc/Frequently%20Asked%20Questions%20%28General%29.pdf)
- [notfctn 70 central tax english 2020 (gstcouncil.gov.in, claim 01-076)](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf)
- [10ct eng (gstcouncil.gov.in, claim 01-084)](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)
- [asb.html (indasaccess.icai.org, claim 04-054)](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105)
- [asb.html (indasaccess.icai.org, claim 04-059)](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110)
- [asb.html (indasaccess.icai.org, claim 04-115)](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15)
- [265620 (egazette.gov.in, claim 02-025)](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)
- [central tax 12 2024 11072024 (gstcouncil.gov.in, claim 01-151)](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)
- [new income tax bill 2025 navigator (incometaxindia.gov.in, claim 11-093)](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf)
- [En Notified IT Rules 2026 20 03 2026 (incometax.gov.in, claim 02-144)](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [income tax act 2025 as amended by fa act 2026 pdf (incometaxindia.gov.in, claim 02-081)](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)
- [559b833b b571 7608 835e 62b913d4c3a6 (incometaxindia.gov.in, claim 02-296)](https://www.incometaxindia.gov.in/documents/20117/42998/Tax-Collection-at-Source-TCS_2026-06-11_12-46-58_a67dda_en.pdf/559b833b-b571-7608-835e-62b913d4c3a6)

### Secondary

- [Notification 10/2017-Central Tax (Rate), reproduced](https://taxcharcha.com/10-2017-central-tax-ratedt-28-06-2017-cgst-exemption-for-dealers-operating-under-margin-scheme-notified-under-section-11-1/)
- [No-cost EMI sends the bill somewhere (commentary)](https://shubhamsaraswat.substack.com/p/no-cost-emi-sends-the-bill-somewhere)
- [Battery Waste Management Rules, 2022 (reproduction)](https://www.elaw.in/waste/batrules.htm)
- [Telecom Cyber Security Amendment Rules, 2025 (SCC Online)](https://www.scconline.com/blog/post/2025/10/25/telecommunications-telecom-cyber-security-amendment-rules-2025-legal-news/)
- [GST rates from 1 January 2019 (CorpCounsel)](https://corpcounsel.wordpress.com/2019/01/10/gst-notification-on-revised-tax-rates-for-various-goods-and-services-with-effect-from-1-january-2019/)
- [how to add item batches serial numbers in vyapar (vyaparapp.in, claim 15-052)](https://vyaparapp.in/guides/how-to-add-item-batches-serial-numbers-in-vyapar)
- [best inventory management software (mybillbook.in, claim 15-221)](https://mybillbook.in/s/best-inventory-management-software/)
- [electronic store management with vyapar (vyaparapp.in, claim 15-055)](https://vyaparapp.in/blog/electronic-store-management-with-vyapar/)
- [inventory management software (getswipe.in, claim 15-081)](https://getswipe.in/inventory-management-software)
