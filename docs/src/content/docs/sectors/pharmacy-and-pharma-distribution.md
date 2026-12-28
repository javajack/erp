---
title: "Pharmacies and pharma distribution"
description: "What the platform needs on day one for chemists, pharmacy chains, hospital pharmacies, drug wholesalers and C&F agents."
sidebar:
  order: 3
---

[pack] SEC-PHA requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: point of sale]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the pharmacy sector pack. Figures are as the law and our sources stood on 27 December 2026. Every statutory number is a rule-pack parameter with effective dates, never a constant in code. See [Rule packs](/adaptability/rule-packs/).

Terms used here:

- **MRP**: maximum retail price printed on the pack, inclusive of all taxes.
- **PTR** and **PTS**: price to retailer and price to stockist. The price control order defines price to retailer as including duties and excluding local taxes (`S-PHA-038`).
- **Stockist**: a wholesaler who buys from the company or its agent and sells to retailers.
- **C&F agent**: carrying and forwarding agent who holds a company's stock and despatches it to stockists.
- **Schedule H, H1, X**: lists in the Drugs Rules, 1945 that restrict sale to prescription, with extra registers for H1 and X.
- **FEFO**: first expiry, first out.

## Who this covers

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Retail chemist | One counter, proprietor or partnership | Owner or billing clerk | Monthly, for GST |
| Pharmacy chain | Company-owned outlets with a central warehouse | Head-office accounts team | In-house; auditor periodically |
| Franchised pharmacy | Brand owner plus franchisee-owned outlets | Each franchisee; brand sees sales | Monthly at franchisee |
| Hospital pharmacy | Department or separate firm inside a hospital | Hospital accounts | In-house |
| Wholesale stockist or distributor | One or more depots, sales staff on routes | Accountant on staff | Daily staff; CA for returns |
| C&F agent | Holds principal's stock in a state | Agent's accountant, reporting to principal | Daily staff |

The structure and visit frequency columns are common practice, not sourced. Hospital billing itself is in [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/).

## How money moves

~~~mermaid
flowchart LR
  CO["Company or C&F agent"] --> ST["Stockist"]
  ST --> RT["Retail counter"]
  RT --> PT["Patient"]
  PT --> TD["Cash, UPI, card, credit"]
  TD --> BK["Bank and cash book"]
  RT -- "expiry and breakage" --> ST
  ST -- "claim" --> CO
  CO -- "credit note or replacement" --> ST
  ST -- "credit note" --> RT
  BK --> GST["GST returns"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Counter sale | Cash or credit memo | Continuous | Pharmacist or billing clerk |
| Day close and tender reconciliation | Till report, UPI and card statements | Daily | Owner |
| Purchase receipt with batches | Supplier invoice | Daily | Storekeeper |
| Supplier payment | Bank transfer against open bills | Weekly or fortnightly | Owner or accountant |
| Route collection from retailers | Receipt against bill | Daily | Salesman, then accountant |
| Near-expiry and expiry return | Delivery challan or return invoice | Monthly | Storekeeper |
| Scheme and expiry claim on company | Claim statement, credit note | Monthly or quarterly | Distributor accounts |
| Ceiling price change | NPPA notification, price list | April each year and as notified | Pricing staff |
| GST return | Sales and purchase registers | Monthly or quarterly | Accountant |

Frequencies are common practice, not sourced, except the April revision (`S-PHA-032`).

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Item | Salt composition, strength, dosage form | Substitute search (`S-PHA-054`) |
| Item | Company (marketer) and manufacturer | Company-wise claims; registers need manufacturer (`S-PHA-003`) |
| Item | Drug schedule flags: H, H1, X, C, NDPS | Registers and warnings (`15-124`) |
| Item | HSN and tax class, exempt-drug flag | Rate by HSN and date (`S-PHA-041`) |
| Item | Price control status: scheduled, non-scheduled, margin-capped | Price checks (`S-PHA-030`, `S-PHA-040`) |
| Item | Pack size and units per pack | Loose sale at pro-rata price (`S-PHA-037`) |
| Item | Medical device flag | Separate registration (`S-PHA-051`) |
| Batch | Batch number, manufacture and expiry month, MRP, PTR, PTS, cost, barcode or QR data | `15-078`, `S-PHA-023`, `S-PHA-024` |
| Customer or retailer | Drug licence numbers and forms, GSTIN, credit limit, route | `S-PHA-008`, `S-PHA-055` |
| Supplier | Drug licence numbers | `S-PHA-007` |
| Prescriber | Name, address, registration number (optional) | `S-PHA-002`, `S-PHA-005` |
| Patient | Name, address | `S-PHA-013` |
| Own branch | Licence numbers by form, pharmacist, retention-fee due date | `S-PHA-019`, `S-PHA-020`, `S-PHA-021` |

### Documents and what must print

| Document | Must print | Basis |
|---|---|---|
| Retail cash or credit memo | Dealer name, address, sale licence number, serial number, drug name and quantity | `S-PHA-006` |
| Memo used in place of the prescription register | Date, prescriber, patient, drug, quantity, pharmacist signature; for C, H and H1 also manufacturer, batch and expiry | `S-PHA-002`, `S-PHA-003`, `S-PHA-004` |
| Wholesale memo or invoice | Own licence number; buyer name, address, licence number; drug, quantity, batch, manufacturer; signature of competent person | `S-PHA-008` |
| Tax invoice | GST particulars, including HSN and tax by component | `01-062`, `01-064`, `01-029` |
| Bill of supply | For exempt drugs or a composition dealer | `01-065`, `01-066` |
| Delivery challan | Expiry return on the credit-note route | `15-219` |
| Price list display | Company price list and supplementary list, shown on the premises | `S-PHA-035` |

The Drugs Rules memo does not list expiry date for wholesale supply. Printing it is common practice, not sourced.

## Accounting treatment

### Chart overlay

| Account to add | Core group |
|---|---|
| Pharmacy stock (role `A075`), with sub-accounts for saleable and in transit | Inventories |
| Expired and damaged stock awaiting return | Inventories |
| Expiry and breakage claims on suppliers | Other current assets |
| Scheme and rate-difference claims on companies | Other current assets |
| Online marketplace receivable | Trade receivables or clearing |
| Sales, taxable and exempt, as separate accounts | Revenue |
| Purchase discounts and rebates | Cost of goods sold (contra) |
| Expiry, breakage and shrinkage loss | Expenses |
| Ineligible input tax written off | Expenses |

See the [chart of accounts library](/core/chart-of-accounts/).

### Stock valuation and timing

- Value stock by batch at cost. For income tax, inventory is at the lower of actual cost and net realisable value under notified standards (`15-130`); the listed cost formulae include specific identification, FIFO and weighted average (`15-132`).
- FEFO is a picking order, not a valuation method. [module: inventory] Inventory keeps the two settings apart. Design decision.
- Expired stock cannot be sold (`S-PHA-017`), so its net realisable value is only what can be recovered from the supplier.
- Revenue is recorded at the counter sale or at despatch to the retailer. A supplier claim is recorded as an asset only when the supplier's terms allow it; otherwise the stock is written down. Design decision.

Dimensions: branch, drug licence, company (marketer), prescriber, salesman and route. The first is core; the rest are reporting tags.

### Worked journals

Rates in these examples come from parameter `gst.rate`: 5% for medicines (`01-024`, `S-PHA-042`) and nil for listed drugs (`S-PHA-041`), intra-State unless stated.

**J1. Counter sale by UPI: a 5% medicine at ₹1,050 inclusive and an exempt drug at ₹500.**

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| UPI settlement clearing | 1,550.00 | |
| Sales, taxable | | 1,000.00 |
| Sales, exempt | | 500.00 |
| Output CGST | | 25.00 |
| Output SGST | | 25.00 |

The stock event posts cost of goods sold ₹1,100 against pharmacy stock ₹1,100.

**J2. Retailer buys 100 strips at PTR ₹80 with 10 strips free on the same invoice.** Stock receives 110 strips at ₹72.73 average.

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Pharmacy stock | 8,000.00 | |
| Input CGST | 200.00 | |
| Input SGST | 200.00 | |
| Stockist payable | | 8,400.00 |

**J3. Later discount given by a GST credit note; retailer reverses the credit.**

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Stockist payable | 525.00 | |
| Purchase discounts and rebates | | 500.00 |
| Input CGST | | 12.50 |
| Input SGST | | 12.50 |

**J4. Later discount given by a financial credit note with no GST.**

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Stockist payable | 500.00 | |
| Purchase discounts and rebates | | 500.00 |

**J5. Expired stock sent back on a challan (credit-note route): despatch.** Cost ₹2,000.

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Expiry claims on suppliers | 2,000.00 | |
| Pharmacy stock | | 2,000.00 |

**J6. Stockist's credit note arrives, with GST; retailer reverses input tax.**

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Stockist payable | 2,100.00 | |
| Expiry claims on suppliers | | 2,000.00 |
| Input CGST | | 50.00 |
| Input SGST | | 50.00 |

**J7. The same return on the fresh-supply route: the retailer raises a tax invoice at the original value.**

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Stockist payable | 2,100.00 | |
| Pharmacy stock | | 2,000.00 |
| Output CGST | | 50.00 |
| Output SGST | | 50.00 |

**J8. Retailer destroys expired stock with no recovery.** Credit on goods destroyed is blocked today (`01-217`).

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Expiry and breakage loss | 1,050.00 | |
| Pharmacy stock | | 1,000.00 |
| Input CGST | | 25.00 |
| Input SGST | | 25.00 |

**J9. Near-expiry discount: a pack with MRP ₹210 is sold for ₹147 in cash.**

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Cash | 147.00 | |
| Sales, taxable | | 140.00 |
| Output CGST | | 3.50 |
| Output SGST | | 3.50 |

**J10. Inter-State transfer from a chain warehouse to an outlet on another GSTIN, taxable value ₹10,000.** Transferor side.

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Inter-registration receivable | 10,500.00 | |
| Inter-registration outward transfers | | 10,000.00 |
| Output IGST | | 500.00 |

**J11. Marketplace settlement for an online order of ₹1,050.** Commission ₹100 and its tax ₹18 are figures taken from the operator's invoice (illustrative). Tax collected at source is 0.5% of net taxable value ₹1,000 (`01-189`, `01-190`). Income tax deducted is 0.1% of the gross sale (`02-046`), worked here on ₹1,000 because the operator deducts at credit and the ₹50 of GST is shown separately (`S-LIT-006`, `S-LIT-002`). If it deducts at an earlier payment, the base is the whole ₹1,050. The sale itself was already booked to the marketplace receivable.

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Bank | 926.00 | |
| Marketplace commission | 100.00 | |
| Input CGST | 9.00 | |
| Input SGST | 9.00 | |
| GST operator TCS receivable | 5.00 | |
| TDS suffered | 1.00 | |
| Marketplace receivable | | 1,050.00 |

**J12. Month-end reversal for exempt sales.** Common credit ₹1,800 and exempt share of turnover 10% (`01-228`).

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Ineligible input tax written off | 180.00 | |
| Input CGST | | 90.00 |
| Input SGST | | 90.00 |

**J13. Distributor's customer deducts purchase tax at source.** Invoice ₹1,05,000 including ₹5,000 GST; the buyer is already past the threshold and deducts ₹100 (`02-043`).

| Account | Debit ₹ | Credit ₹ |
|---|---|---|
| Bank | 1,04,900.00 | |
| TDS suffered | 100.00 | |
| Trade receivables | | 1,05,000.00 |

## GST

### Rates and classification

| Supply | Parameter | Value on 27 December 2026 | Basis |
|---|---|---|---|
| Medicines, headings 3003 and 3004, and vaccines | `gst.rate` by HSN and date | 5% | `01-024`, `S-PHA-042` |
| Drugs listed in the exemption annexure | `gst.exempt.drugs` | Nil, from 22 September 2025 | `S-PHA-041` |
| Specified medical devices and equipment | `gst.rate` | 5% recommended; apply the notified entry per HSN | `S-PHA-042` |
| Cosmetics, foods and other front-shop goods | `gst.rate` | By HSN; not covered by this page | Design decision: item master decides |

The exempt list is by drug name, not by HSN alone. The item master needs a flag that a person confirms. Design decision.

### Composition, invoicing and movement

- A retailer may opt for composition if preceding-year turnover is within ₹1.5 crore, or ₹75 lakh in the listed States (`01-012`). The rate for a trader is 0.5% central on taxable turnover, with a matching State levy (`01-014`). A composition dealer cannot collect tax or take input credit (`01-015`).
- HSN on invoices: 4 digits up to ₹5 crore turnover, 6 above (`01-029`).
- E-invoicing applies to registered-buyer and export supplies once turnover exceeds ₹5 crore in any year from 2017-18 (`01-084`, `01-076`). A stockist is often covered; counter sales to consumers are not B2B.
- E-way bill: movement with consignment value above ₹50,000 (`01-110`). State variations are not covered here.
- Place of supply: counter delivery and home delivery follow the goods rules (`01-036`, `01-037`). An online order shipped to another State is inter-State.

### Credit notes, discounts and schemes

- A tax credit note must be declared by the earlier of 30 November after the financial year of supply and the annual return filing (`01-070`). It reduces the supplier's tax only if the recipient reverses the related credit and the incidence has not been passed on (`01-071`).
- From 1 November 2026 a discount given after supply reduces value where the supplier issues a credit note and the recipient reverses the credit; the earlier condition of a prior agreement is gone (`01-288`, `01-289`, `01-290`).
- A financial credit note that leaves value and tax unchanged needs no reversal by the buyer (`01-341`, `S-LGS-091`). The circular speaks of discounts. Goods that physically go back still need a credit note with tax or a fresh supply.
- Free samples given without consideration are not a supply, outside Schedule I, and credit on them is not available (`S-PHA-045`).
- Buy one, get one is two or more supplies for one price, with credit available (`S-PHA-046`). An invoice showing eleven units for the price of ten follows the same reasoning, though the circular's own example is buy one, get one (`S-LGS-072`). Goods given with no purchase at all are samples or gifts, and the credit on them is reversed.

### Expiry and breakage returns

CBIC Circular 72/46/2018 allows two routes, and applies to returns for other reasons too (`S-PHA-043`).

| Route | Returner | Document | Tax effect |
|---|---|---|---|
| Fresh supply | Regular dealer | Tax invoice; original value may be used (`S-PHA-044`) | Returner charges tax; recipient may take credit (`15-141`) |
| Fresh supply | Composition dealer | Bill of supply | Composition tax paid; no credit to recipient (`15-142`) |
| Fresh supply | Unregistered | Commercial document | No tax (`15-143`) |
| Credit note | Any buyer; supplier issues the note | Delivery challan from returner (`15-219`) | Supplier reduces tax only within the time limit and if credit is reversed (`15-277`) |

- After the time limit a credit note may still be issued, without tax adjustment (`15-145`).
- If the manufacturer destroys goods received as a fresh supply, it reverses the credit taken on that return (`15-144`). On the credit-note route it reverses the credit attributable to manufacture (`15-146`).
- The 57th GST Council on 8 October 2026 recommended removing the credit block on free samples and on goods destroyed or written off on expiry as required by law (`S-PHA-047`). The change is in the amendment bill that Parliament approved on 28 December 2026, with a proposed start of 1 April 2027; assent was not found (`S-LGS-058`). It must be treated as announced, not in force.

The circular predates the 2026 amendments and the September 2025 rate change. The two routes may be used for returns made for other reasons (`S-LGS-071`). When a pack bought before 22 September 2025 comes back, a tax credit note reverses the original supply, so it carries the original rate. A fresh supply takes the rate on its own date, nil or 5%, and so a different tax from the one first paid.

### Agents, exempt sales and returns

- A C&F or commission agent that invoices in its own name is an agent under Schedule I: goods moved to it are a supply (`S-PHA-048`). If the agent invoices in the principal's name, they are not (`S-PHA-049`).
- A pharmacy selling both exempt and taxable drugs apportions common input credit under rule 42 (`01-228`).
- A marketplace that collects the money collects GST at source on the net taxable value and files a monthly statement (`01-191`). The income tax it deducts is a separate matter (J11).
- When a drug moves into the exemption annexure, the credit already taken on stock of that drug held on the day before must be reversed, because the stock will now be sold exempt (CGST section 18(4), `S-LGS-019`, `S-LGS-020`; the working follows rule 44). The same applies to a dealer who moves into composition. The 22 September 2025 list is the worked case: Dr ineligible input tax written off, Cr input tax, for the tax on the purchase bills of the batches in hand.

Reverse charge: this research found no rule special to the drug trade. The core reverse charge tables apply.

### Effect on returns

| Event | GSTR-1 | GSTR-3B |
|---|---|---|
| Counter sales | Rate-wise B2C; HSN summary split B2B and B2C (`01-031`) | Taxable and exempt outward values |
| Return supply invoice | Outward invoice | Output tax |
| Tax credit note issued | Credit note | Lower output tax |
| Credit note received | None | Credit reversal |
| Expired stock destroyed, samples | None | Reversal under section 17(5) (`01-154`) |
| Exempt-share reversal | None | Reversal under rule 42 (`01-154`) |
| Marketplace collection | Supplies through operator | Operator's collection credited to cash ledger |

## Income tax and other levies

| Matter | Current provision (old) | Value | Basis |
|---|---|---|---|
| Commission paid, such as to C&F or selling agents | 393(1) (194H) | 2% above ₹20,000, for specified payers | `02-025` |
| Contract work: transport, packing | 393(1) (194C) | 1% individual or HUF, 2% others; ₹30,000 single, ₹1,00,000 a year | `02-038` |
| Purchases of goods | 393(1) (194Q) | 0.1% above ₹50,00,000 if buyer turnover exceeds ₹10 crore | `02-043` |
| Benefit or perquisite to dealers or doctors | 393(1) (194R) | 10% above ₹20,000 | `02-045` |
| Marketplace payments to a seller | 393(1) (194O) | 0.1% of gross, without GST where it is shown separately and tax is deducted at credit; small individual and HUF sellers excluded | `02-046`, `S-LIT-006` |
| Tax collected on sale of goods | 206C(1H) | Ceased | `02-263` |
| Presumptive business income | 58 (44AD) | Turnover limit ₹2 crore, or ₹3 crore with cash at most 5% | `02-126` |
| Tax audit | 63 (44AB) | ₹1 crore, or ₹10 crore with cash at most 5% | `02-130` |
| Cash receipt | 186 (269ST) | ₹2,00,000 or more may not be taken in cash; the law puts the penalty on the receiver. The system warns and does not refuse (SEC-PHA-R-058) | `02-137` |
| Cash expense | 36(4) (40A(3)) | Over ₹10,000 a payee a day disallowed | `02-139` |

CBDT guidance under old section 194R: sales and cash discounts, rebates and free quantity need no deduction; free medicine samples to doctors are a benefit, and for a doctor employed by a hospital the benefit is treated as given to the hospital (`S-PHA-053`). Guidance under the old Act continues under the new one where it is not inconsistent (`S-LIT-002`).

Professional tax and State shop registration are State levies handled by the payroll module and the State content layer. Alcohol-based preparations under State excise are not covered.

## Licences, registers and regulators

| Item | Rule | Basis |
|---|---|---|
| Sale licences | Forms 20 and 20B; 21 and 21B; 20F and 20G for Schedule X | `S-PHA-019` |
| One per place | A separate licence for each place of sale or storage | `S-PHA-020` |
| Validity | Retention fee before each five-year period ends; late fee of 2% of the licence fee a month up to six months, then deemed cancelled | `S-PHA-021` |
| Pharmacist | Prescription supply by or under a registered pharmacist | `S-PHA-001` |
| Wholesale competent person | Pharmacist or qualified person | `S-PHA-022` |
| Medical devices | Registration certificate MD-42 unless a rule 87 licence is held | `S-PHA-051` |
| Online sale | No separate e-pharmacy licence; draft only | `S-PHA-052` |

| Register or record | Keep for | Basis |
|---|---|---|
| Prescription register or memo book | At least 2 years | `S-PHA-002`, `S-PHA-004`, `S-PHA-010` |
| Schedule H1 register | 3 years | `S-PHA-005` |
| Schedule X register; duplicate prescription | 2 years | `S-PHA-015`, `S-PHA-011` |
| Signed orders from doctors and hospitals | 2 years | `S-PHA-012` |
| Purchase records; bills serially numbered by the licensee and filed in date order | At least 2 years | `S-PHA-007`, `S-PHA-057`, `S-PHA-010` |
| Schedule C drugs sold without prescription: register or memo book with batch and expiry | At least 2 years | `S-PHA-056`, `S-PHA-010` |
| Wholesale memos | 3 years | `S-PHA-009` |
| Essential narcotic drug forms (recognised medical institutions) | 2 years; annual return by 31 March | `S-PHA-028`, `S-PHA-029` |
| GST books | 72 months from annual return due date | `S-PHA-050` |
| Company books | 8 financial years | `02-152` |

The longest applicable period wins.

### Price control

| Rule | Basis |
|---|---|
| Scheduled formulations: not above ceiling price plus local taxes. The ceiling includes a 16% retailer margin | `S-PHA-030`, `S-PHA-031` |
| Ceilings revised by wholesale price index on or before 1 April; for 2026 the change was 0.64956% | `S-PHA-032`, `S-PHA-039` |
| Makers may raise scheduled MRP once, in April; on a fall, within 45 days | `S-PHA-033` |
| Non-scheduled: MRP rise of no more than 10% in 12 months | `S-PHA-034` |
| No sale above the lower of price list and label price; loose sale at most pro-rata | `S-PHA-036`, `S-PHA-037` |
| 137 non-scheduled anticancer drugs: trade margin capped at 30%, from 9 November 2026 | `S-PHA-040` |

### Changes dated after the compiled Rules

| Change | From | Basis |
|---|---|---|
| Pregabalin in Schedule H1 | 180 days after 13 May 2026 | `15-314`, `15-315` |
| Oral preparations above 12% alcohol in packs over 30 ml in Schedule H1 | Six months after 9 July 2026, so January 2027 | `S-PHA-026` |
| Syrups dropped from the small-village household remedy exemption in Schedule K; prescription status is not changed by this | 9 June 2026 | `S-PHA-027`, `S-PHA-058` |
| QR codes on all vaccines, NDPS and anticancer drugs; antimicrobials later | 1 July 2027; 1 July 2028 | `S-PHA-025` |

Schedule membership must therefore be an effective-dated table.

Watched and not in force on 28 December 2026: drafts for four more H1 drugs, compulsory cameras at sales premises and an antimicrobial label strip. The Jan Vishwas (Amendment of Provisions) Act, 2026 also changes penalties in the drugs law, including a civil penalty of ₹3 lakh to ₹5 lakh for records not kept or not disclosed; a trade report gives the start as 30 June 2027 (`S-PHA-061`). No check in this pack depends on a penalty amount.

## Branches, chains and franchises

- Each outlet and depot carries its own drug licences (`S-PHA-020`). A licence is not a GSTIN and the two must be separate records.
- Stock moved between outlets on one GSTIN is a location transfer. Between GSTINs it is a supply (J10; `15-275`).
- A chain buys centrally and moves short-dated stock between outlets (`05-193`, `15-067`). Moving drugs between two legal entities is a wholesale sale and needs the sender to hold a wholesale licence; this is our reading of the licence conditions and should be confirmed.
- A franchisee is normally the seller of its own stock. The brand's royalty or fee is a service invoice. See [organisation patterns](/multi-entity/patterns/), patterns 13, 14 and 19.
- A C&F agent's stock belongs to the principal until invoiced. [module: inventory] Custody excludes it from the agent's inventory value.

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Near-expiry by batch and supplier | What must go back now | Weekly |
| Expiry and breakage claims ageing | Which credits are still due | Weekly |
| Schedule H1 and X registers | Can we face an inspection | On demand |
| Sales by prescriber | Which practices bring demand | Monthly |
| Company-wise sales, stock and margin | Which lines earn | Monthly |
| Scheme claims receivable | What the company owes for schemes | Monthly |
| Price compliance exceptions | Any pack billed above the permitted price | Daily |
| Rate-wise and exempt sales | GST return support | Monthly |
| Retailer outstanding by route | Whom to collect from | Daily |
| Non-moving and reorder list | What to buy or return | Weekly |

The prescriber and company-wise reports are common practice, not sourced.

## Pain points and tools in use today

- Expiry recovery runs through bill adjustment or credit note in Marg (`08-221`), with bulk return to suppliers (`15-049`) and warnings for scheduled drugs while billing (`15-124`).
- GoFrugal covers substitutes, short-expiry blocking and central indents for retail (`S-PHA-054`), and schemes, credit limits and supplier claims for wholesale (`S-PHA-055`, `08-222`).
- Marg advertises branch price lists, branch transfers and merged accounts for chains (`05-191`, `05-192`, `05-194`).
- Users of a general product report trouble returning expired batches and expiry checks blocking sales returns (`15-288`, `15-289`).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Batch and expiry stock, FEFO | [module: inventory] | Field definitions | Day one |
| Counter billing with MRP and loose sale | [core] [module: point of sale] | Document template | Day one |
| Drug schedule master, salt and substitute search | [core] · sector configuration | Field definitions | Day one |
| Licence master and expiry alerts | [core] · sector configuration | Field definitions | Day one |
| Retail and wholesale memo formats | [core] · sector configuration | Document template | Day one |
| Prescription, H1 and X registers | [core] · sector configuration | Register | Day one |
| Price control checks | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| Expiry and breakage returns, both routes | [core] [module: trade] · sector configuration | Account bindings, document template | Day one |
| Schemes, free quantity, claims | [core] [module: trade] · sector configuration | Account bindings | Day one |
| Exempt drug flag and rule 42 | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| Chart overlay | [core] · sector configuration | Chart overlay | Day one |
| Supplier invoice import (SEC-PHA-R-060) | [core] [Bill capture](/core/documents/#purchase-bill-capture) · sector configuration | [pack] Supplier file map | Day one |
| Price list import | [module: trade] · sector configuration | [pack] Column map | Next |
| Marketplace settlement feed | [core] | File map | Next |
| C&F principal statements | [core] · sector configuration | Report | Next |
| Barcode and QR capture | [module: inventory] | File map | Next |
| Narcotic forms for medical institutions | [core] · sector configuration | Register | Next |
| Expiry claim and reorder agents | [core] [module: inventory] · sector configuration | Job template | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Masters and licences

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-001 | [India] Each item must carry effective-dated drug schedule flags (C, H, H1, X, NDPS), so that a bill is judged by the flags on its date. | `S-PHA-011`, `15-314`, `S-PHA-026` |
| SEC-PHA-R-002 | Each item must carry salt composition, strength and form, and search must list in-stock items with the same three. | `S-PHA-054` |
| SEC-PHA-R-003 | [India] Every stock line, inward and outward, must carry batch and expiry month and year. A drug line without them is accepted, marked "batch not recorded" and raised as an exception until completed. [decision SWEEP-SEC2-27] | `S-PHA-003`, `S-PHA-007`, `S-PHA-008` |
| SEC-PHA-R-004 | [India] A batch expiring in a month must be treated as usable through the last day of that month and expired from the next day. | `S-PHA-023` |
| SEC-PHA-R-005 | A batch must hold MRP, PTR, PTS and cost separately; a price change must create or version a batch price, never overwrite history. | Design decision: old and new MRP co-exist |
| SEC-PHA-R-006 | [India] Each branch must record drug licences by form, number, issue date, next retention-fee date and licensing authority. | `S-PHA-019`, `S-PHA-020`, `S-PHA-021` |
| SEC-PHA-R-007 | [India] The system must warn before a retention-fee date. A sale of a drug class for which the branch has no live licence is a check at level warn that shows what the law requires. Warning days are a setting. [decision SWEEP-SEC2-28] | `S-PHA-021`, Design decision: the warning makes an unlicensed sale visible |
| SEC-PHA-R-008 | [India] A wholesale sale of drugs to a buyer with no recorded licence number, unless the buyer is marked as a permitted institution or practitioner, is a check at level warn. [decision SWEEP-SEC2-29] | `S-PHA-008` |
| SEC-PHA-R-009 | [India] Prescription billing must record the supervising registered pharmacist on the transaction. Billing without one is a check at level ask for a reason by default. The screen states that the law requires prescription supply to be by or under a registered pharmacist. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-30] | `S-PHA-001` |

### Counter billing and dispensing

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-010 | [India] A retail memo must print dealer name, address, sale licence number, serial number, drug name and quantity. | `S-PHA-006` |
| SEC-PHA-R-011 | [India] A Schedule H, H1 or X line must ask for prescriber, patient and prescription date. Completing it without them is a check at level ask for a reason by default. The screen states that the law allows these drugs to be sold by retail only on prescription. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. The register entry is marked incomplete until filled. [decision SWEEP-SEC2-31] | `S-PHA-011`, `S-PHA-013` |
| SEC-PHA-R-012 | [India] Billing a one-time prescription for these schedules again, or repeating beyond the recorded number or interval, is a check at level ask for a reason by default. The screen states that such a prescription is dispensed once unless the prescriber states otherwise. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-32] | `S-PHA-014` |
| SEC-PHA-R-013 | [India] Substitution on a Schedule H, H1 or X prescription line is a check at level ask for a reason by default. The substitute screen must say why: the law bars supplying another preparation in its place, even one with the same substances. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-33] | `15-247` |
| SEC-PHA-R-014 | [India] Selecting an expired batch for sale or dispatch is a check at level ask for a reason by default. The screen states in plain words what the law forbids. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Returning expired or recalled stock to the supplier, or writing it off, is the normal route and is not checked. [decision SWEEP-SEC2-12] | `S-PHA-017` |
| SEC-PHA-R-015 | A near-expiry batch must warn at billing; the warning days are a setting by item group. | `15-260` |
| SEC-PHA-R-016 | [India] A loose sale must be priced by default at no more than pack price multiplied by units sold over units in pack, rounded down to the paisa. A higher price is a check at level ask for a reason by default. The screen states in plain words that a loose quantity may not be charged above the pro-rata price. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-13] | `S-PHA-037`, Design decision: rounding down keeps within the cap |
| SEC-PHA-R-017 | [India] A billed price above the lower of label MRP and current price list is a check at level ask for a reason by default. The screen shows the excess and states in plain words that no sale may be above the lower of the price list and label price. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-13] | `S-PHA-036` |
| SEC-PHA-R-018 | [India] For tax-inclusive MRP, tax must be derived from the net billed amount after discount; taxable value plus tax must equal the amount collected. | `15-118`, `01-046` |
| SEC-PHA-R-019 | [India] Exempt and taxable lines must print and post separately; an exempt-only memo must use bill of supply wording. | `01-065`, `S-PHA-041` |

### Registers

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-020 | [India] The prescription register (and the Schedule C non-prescription record) must be built from bills, with a running serial that is shown for writing on the prescription. | `S-PHA-002`, `S-PHA-003`, `S-PHA-056` |
| SEC-PHA-R-021 | [India] A memo-book option must be a branch setting recording the date of the written option. | `S-PHA-004` |
| SEC-PHA-R-022 | [India] The H1 register must be separate, written in the same transaction as the sale, with prescriber name and address, patient, drug and quantity. | `S-PHA-005` |
| SEC-PHA-R-023 | [India] The X register must keep a separate numbered page set per drug with receipts, supplies, running balance, batch, patient, prescription reference and bill number. | `S-PHA-015` |
| SEC-PHA-R-024 | [India] Register entries must not be edited or deleted; a correction must be a new dated entry that refers to the old one. | `S-PHA-015`, Design decision: bound numbered register equivalent |
| SEC-PHA-R-025 | [India] Supply of scheduled drugs to a doctor or institution without a reference to the signed order is a check at level warn. [decision SWEEP-SEC2-34] | `S-PHA-012` |
| SEC-PHA-R-026 | [India] Retention must be set per record type from the pack, and the longest period that applies must win. | `S-PHA-005`, `S-PHA-009`, `S-PHA-010`, `S-PHA-050` |
| SEC-PHA-R-027 | [India] A recognised medical institution must be able to keep patient-wise and receipt-issue records of essential narcotic drugs and prepare the annual return. | `S-PHA-028`, `S-PHA-029` |

### Price control

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-028 | [India] Ceiling prices must be a dated table (`dpco.ceiling`) with notification reference; a notification load must list affected stock batches. | `S-PHA-031`, `S-PHA-039` |
| SEC-PHA-R-029 | [India] The margin cap list and percentage must be parameters (`dpco.margin_cap`), checked against the company's revised price list. | `S-PHA-040` |
| SEC-PHA-R-030 | [India] A non-scheduled MRP rise above the parameter `dpco.nonscheduled.max_rise` within 12 months must raise an exception for review. | `S-PHA-034` |
| SEC-PHA-R-031 | [India] Company price lists and supplements must be stored by date and be printable for display. | `S-PHA-035` |

### Purchases, schemes and discounts

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-060 | A purchase bill must be enterable without retyping: from the supplier's file (CSV or spreadsheet), from the e-invoice data of a registered supplier, or from a photo or PDF read by the system. Each line is matched to an item by the supplier's code, then barcode, then name, pack and MRP; batch, expiry, MRP, PTR, free quantity and scheme discount are carried per line. A line that cannot be matched, or whose MRP, rate or expiry differs from the last purchase beyond a set tolerance, is shown for a person to confirm and is not posted silently. For a different bill with the same or a similar number from the same supplier in the same year, [ask for a reason](/workflows/purchases-and-payables/) by default. Apply F5 on conflicting levels and record the override. One original still posts once. The bill total must agree with the supplier's total to the rupee or the difference is shown before posting. | Design decision: answers the daily purchase-entry load; added in audit |
| SEC-PHA-R-032 | A purchase must record supplier licence number, batch, expiry and manufacturer per line, and give each purchase bill the licensee's own serial number in date order. A missing detail is marked "not recorded" and raised as an exception; the purchase is still booked. [decision SWEEP-SEC2-27] | `S-PHA-007`, `S-PHA-057` |
| SEC-PHA-R-033 | Free quantity on an invoice must enter stock and spread the line cost over billed and free units. | Design decision: true unit cost |
| SEC-PHA-R-034 | Schemes must be dated, by item and party, and must record who funds them so the claim on the company is raised. | `S-PHA-055`, Design decision: claim follows funding |
| SEC-PHA-R-035 | [India] Free samples and institutional-supply stock are kept out of saleable stock at a licensed counter by default, except for the stated permitted holders, kept separate. Moving such stock to saleable is a check at level warn. [decision SWEEP-SEC2-35] | `S-PHA-018` |
| SEC-PHA-R-036 | [India] A post-sale discount must be entered as either a tax credit note or a financial credit note, and the choice must drive tax. | `01-289`, `01-341` |
| SEC-PHA-R-037 | [India] A received tax credit note must reverse input credit in the same event; an issued one must track the recipient's reversal. | `01-071`, `01-289` |
| SEC-PHA-R-038 | [India] A tax credit note after the cut-off date is offered as a financial note by default. Keeping a tax adjustment is a check at level warn; the user is told before it is sent that the time limit for the adjustment has passed. [decision SWEEP-SEC2-22] | `01-070`, `15-145` |
| SEC-PHA-R-039 | [India] Gifts and benefits to practitioners or dealers must be recorded by recipient and counted toward the withholding threshold; discounts and free quantity must be excluded. | `02-045`, `S-PHA-053` |

### Expiry and breakage

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-040 | [India] Expired stock must move to a non-saleable location and print a "Not for sale" label for its carton. | `S-PHA-017` |
| SEC-PHA-R-041 | A return must be validated against the original purchase or sale batch. An unmatched batch is a check at level ask for a reason; a named approver is an option the entity may set. [decision SWEEP-SEC2-36] | `15-038`, Design decision: fraud control |
| SEC-PHA-R-042 | [India] The user must choose the fresh-supply or credit-note route per return, and the document type must follow. A credit note takes the rate of the original bill; a fresh supply takes the rate on its own date. A different rate on either is a check at level warn. | `15-141`, `15-219`, `S-LGS-071` |
| SEC-PHA-R-043 | [India] A composition or unregistered returner is offered the documents the circular gives them. Using another document is a check at level warn. [decision SWEEP-SEC2-37] | `15-142`, `15-143` |
| SEC-PHA-R-044 | [India] Each claim must stay open until credit note, replacement or write-off, and age from despatch. This covers scheme and rate-difference claims on a company as well as expiry and breakage claims. A credit note received must be matched to the claim lines it settles (claim number, bill, item and batch); a note that cannot be matched is held as unallocated against the supplier, and the part of a claim it does not cover stays open. | `08-222`, Design decision: track recovery |
| SEC-PHA-R-045 | [India] Destruction or write-off must reverse input credit from the batch's purchase record, under the dated parameter `gst.itc.blocked.expired`. | `01-217`, `15-144` |
| SEC-PHA-R-046 | [India] The recommended removal of that block must be held as announced, dated 1 April 2027 as proposed, with no automatic effect until a notified commencement date is loaded. | `S-PHA-047`, `S-LGS-058` |
| SEC-PHA-R-047 | A short or rejected claim must post the difference to expiry loss with the reason. | Design decision: explain lost margin |

### Distribution, chains and channels

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-048 | A customer credit limit and overdue days are a check at level warn on a new despatch. [decision SWEEP-SEC2-38] | `S-PHA-055` |
| SEC-PHA-R-049 | [India] A wholesale memo must print own and buyer licence numbers, batch, manufacturer and a competent person signature field. | `S-PHA-008` |
| SEC-PHA-R-050 | [India] A C&F setup must record whether invoices are in the agent's or principal's name, and tax the principal-to-agent movement accordingly. | `S-PHA-048`, `S-PHA-049` |
| SEC-PHA-R-051 | [India] Agent-held principal stock must be excluded from the agent's inventory value and reconciled to the principal. | Design decision: ownership |
| SEC-PHA-R-052 | [India] A transfer between GSTINs must raise a tax invoice; within one GSTIN only a challan and stock movement. Stock sent to an outlet of a different legal entity for resale is treated as a wholesale sale by default, with a wholesale memo and both licence numbers; doing it without a wholesale licence on file is a check at level warn. | `15-275`, `S-PHA-060` |
| SEC-PHA-R-053 | [India] A marketplace payout must reconcile gross orders, returns, fees, tax on fees, GST collection and income tax deducted to the bank credit; an unexplained rupee stays open. The expected income tax is worked on the sale without separately shown GST, and the operator's own figure is booked. | `01-191`, `02-046`, `S-LIT-006` |
| SEC-PHA-R-054 | [India] An online or home-delivery sale must meet the same prescription and register rules as a counter sale. | `S-PHA-052`, Design decision: no separate legal regime exists |

### Tax and close

| Id | Requirement | Basis |
|---|---|---|
| SEC-PHA-R-055 | [India] Rate and exemption must be resolved by item, HSN and date of supply. | `01-024`, `S-PHA-041` |
| SEC-PHA-R-056 | [India] The period close must compute rule 42 reversal from exempt and total turnover per registration. | `01-228` |
| SEC-PHA-R-057 | [India] A composition registration must by default put no tax on memos and take no input credit on purchases. Doing either is a check at level warn. [decision SWEEP-SEC2-39] | `01-015` |
| SEC-PHA-R-058 | [India] Cash receipts must be totalled per person, day, transaction and occasion, and a receipt reaching the cash limit parameter is a check at level warn that shows the consequence in law. [decision SWEEP-SEC2-1] | `02-137` |
| SEC-PHA-R-061 | [India] When an item's exemption flag takes effect, or the registration moves to composition, the system must list the stock of affected batches held on the previous day with the input tax on their purchase bills, and propose the reversal journal for a person to post. Not posting it is a check at level warn that shows the amount. | `S-LGS-019`, `S-LGS-020`; rule 44 for the working |
| SEC-PHA-R-059 | Near-expiry stock must be written down to recoverable value at period end where the supplier will not take it back. | `15-130` |

## Edge cases and scenarios

The entity may raise any check named below. Overrides are recorded as described under Requirements.

1. **Sale return after month end of a batch that has since expired.** Accept against the original bill, place in non-saleable stock by default; moving it back to saleable is a check at level ask for a reason by default, and the screen states that no drug may be sold or stocked after expiry (`S-PHA-017`). The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-12] Credit note within the time limit: Dr sales returns ₹200, Dr output CGST ₹5, Dr output SGST ₹5, Cr cash ₹210. Then claim on the supplier or write off.
2. **Expiry return after the credit-note cut-off.** Supplier issues a financial note: Dr stockist payable ₹2,100, Cr expiry claims ₹2,000, Cr claim difference income ₹100 if the supplier pays tax-inclusive by agreement. No tax lines (`15-145`). The circular on financial notes covers discounts (`S-LGS-091`), not goods sent back, so the retailer still tests whether credit must be reversed on goods it no longer holds; a person decides.
3. **Supplier accepts only 70% of the claim.** Dr stockist payable ₹1,470, Dr expiry loss ₹600, Cr expiry claims ₹2,000, Cr input CGST ₹35, Cr input SGST ₹35, when the credit note carries tax on ₹1,400. The ₹600 stock also needs its ₹30 credit reversed if destroyed (`01-217`).
4. **Replacement instead of credit.** Receive new batches against the claim: Dr pharmacy stock ₹2,000, Cr expiry claims ₹2,000. The tax document for the replacement needs a decision; [core] the document service keeps it as a proposal for a person to confirm and never posts it unseen [decision OPUS-17].
5. **Same item with two MRPs after a price change.** Each batch keeps its MRP. The counter picks FEFO and prints the batch's MRP, subject to the lower current ceiling (`S-PHA-036`).
6. **Ceiling price falls while old stock is on the shelf.** List affected batches. Billing above the new permitted price is a check at level ask for a reason by default (`S-PHA-031`, `S-PHA-036`); the screen states in plain words that the price is above the new permitted price. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-13]
7. **Pharmacist absent.** Billing a prescription line is a check at level ask for a reason by default, and the screen states that the law requires prescription supply to be by or under a registered pharmacist; non-prescription items are sold without one (`S-PHA-001`). The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-30]
8. **Patient asks for another brand of an H1 antibiotic.** Substitution is a check at level ask for a reason by default. The screen states that the law bars it on this prescription and that the prescriber can issue a fresh one (`15-247`). The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-33]
9. **Cough syrup sold over the counter.** The June 2026 change to Schedule K only means a cough syrup can no longer be sold without a sale licence in a small village (`S-PHA-027`, `S-PHA-058`). Whether a given syrup needs a prescription still depends on its schedule flags (H, H1, X, or the high-alcohol entry). Do not demand a prescription merely because the form is a syrup.
10. **Mouthwash or tonic above the alcohol limit, billed in January 2027.** The item's H1 flag takes effect by date, and the H1 register starts from that date (`S-PHA-026`).
11. **Stockist sends 10+2 but the invoice shows only 10.** By default the 2 extra units are not added to stock without a document; they are held as excess receipt for the supplier. Taking them into stock at nil cost is a check at level warn. [decision SWEEP-SEC2-40]
12. **Home delivery order without a prescription upload.** Supplying a scheduled line without the prescription is a check at level ask for a reason by default, and the screen states that the law allows these drugs to be sold by retail only on prescription. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Until supply or refund, an advance received is a liability. [decision SWEEP-SEC2-31]
13. **Composition retailer returns expired stock.** Fresh-supply route issues a bill of supply and pays composition tax; the stockist gets no credit (`15-142`).
14. **Chain moves short-dated stock to a sister company.** This is a sale between entities: tax invoice, licence check on both, inter-company pair. Not a stock transfer.
15. **Recall of a batch.** Mark the batch recalled in all branches, so that selling it is a check at level ask for a reason by default, with the screen stating that the batch is recalled. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-12] Then list buyers from wholesale memos and prescription registers, and return through the normal route.
16. **Free sample found on the retail shelf.** Warn on billing and raise an exception (`S-PHA-018`). [decision SWEEP-SEC2-35]

## Not verified and open questions

- The Drugs Rules were read as amended to 1 July 2024, and later amendments other than pregabalin were read only in the trade press (needs live access).
- The first day of the alcohol-preparation entry in Schedule H1, six months after 9 July 2026, is our computation and is held as a dated parameter until the Gazette text is read (needs live access).
- Whether a retailer must reverse credit when goods physically go back but the supplier settles only by a financial note is not covered by the circular, which speaks of discounts (needs adviser).
- The start date and amounts of the 2026 penalty changes in the drugs law were read only in trade reports that do not agree (needs live access).
- The current Schedule X list and the NDPS rules for psychotropic substances at retail are loaded from official texts not yet read, and State narcotic permits from the State overlay (needs live access).
- Shops and establishments rules, professional tax and State excise on medicinal preparations are loaded from the State overlay (State-specific).
- Whether stock moved between two legal entities without a sale needs a wholesale licence is not stated in the rule that defines wholesale dealing (needs adviser).

## Verification

Checked on 27 December 2026 by a second reviewer. 53 statutory claims were re-opened: 50 confirmed, 3 corrected, 0 unconfirmed. Three claims were added (`S-PHA-056` to `S-PHA-058`). Several confirmations rest on secondary copies or press reports, as marked in the claims file. The syrups notification (`S-PHA-027`) was read in a consultancy's copy, and some press reports called it a general prescription requirement, which its text does not support. The narcotics bureau's copy of the NDPS rules carries no amendment date.

Corrections:

- Syrups and Schedule K (`S-PHA-027`): the June 2026 change affects only the small-village licence exemption; it does not make syrups prescription drugs.
- Essential narcotic drug records and annual return (`S-PHA-028`, `S-PHA-029`): the provision is rule 52R(1), not rule 52H. The forms and dates are unchanged.

## Sources

Primary

- [Drugs Rules, 1945, CDSCO compilation](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules%201945_2024%2009.09.2024.pdf)
- [Drugs (Prices Control) Order, 2013, NPPA](https://nppa.gov.in/storage/uploads/pdf/DPCO-inclusive-of-all-ammendmentscompressedpdf-6f9edc1bf7c000eb02b7eee6c180b527.pdf)
- [NPPA e-newsletter, April 2026](https://nppa.gov.in/storage/uploads/library/pdf/nppa-newsletter-apr-26-68bb3d17571c2deb86a74488d3ca3095.pdf)
- [CBIC Circular 72/46/2018-GST](https://cbic-gst.gov.in/pdf/Circular-72-46-EXPIRED-DRUGS.pdf)
- [CBIC Circular 92/11/2019-GST](https://cbic-gst.gov.in/pdf/circular-cgst-92.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [57th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- [CGST Act, Maharashtra GST copy](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [NDPS Rules, 1985, Central Bureau of Narcotics](https://cbn.gov.in/pdf/ndpsrules1985.pdf)
- [Goa FDA notice on MD-42](https://www.goa.gov.in/wp-content/uploads/2022/11/MANDATORY-REGISTRATION-CERTIFICATE.pdf)

Product documentation

- [GoFrugal pharmacy](https://www.gofrugal.com/retail/pharmacy-software/)
- [GoFrugal pharma wholesale](https://www.gofrugal.com/distribution/wholesale-pharma-software.html)

Secondary

- [Notification 10/2025 gazette copy](https://bcasonline.org/wp-content/uploads/2025/09/No.-10-2025-Central-Tax-Rate.pdf)
- [CBIC Circular 57/31/2018, copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/33_31_20181727087728.pdf)
- [Schedule H2 dates](https://aopl.tech/blog/schedule-h2-qr-code-2026-vaccines-antimicrobials-narcotics-and-cancer-drugs)
- [High-alcohol preparations](https://medicaldialogues.in/news/health/health-ministry-makes-doctors-prescription-mandatory-for-high-alcohol-medicines-174734)
- [Syrups and Schedule K](https://cliniexperts.com/regulatory-update/2026-06-09-g-s-r-477e_notification-for-removal-of-syrup-exemption-under-schedule-k-in-the-drugs-rules1945/)
- [Anticancer margin cap](https://medicaldialogues.in/news/industry/pharma/nppa-orders-strict-monitoring-of-30-trade-margin-cap-on-137-cancer-drugs-warns-of-penal-action-183260)
- [Online pharmacy status](https://www.trumachealthcare.net/online-pharmacy-licence-india/)
- [CBDT Circular 12/2022, reproduction](https://www.aubsp.com/cbdt-circular-no-12-2022/)

Claims reused from earlier research are cited by their numeric ids; their sources are in `research/deep/claims`.
