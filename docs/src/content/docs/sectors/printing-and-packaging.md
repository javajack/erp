---
title: "Printing and packaging"
description: "Sector pack for commercial printers, carton, label and flexible packaging converters, flex and signage printers, and book publishers and printers."
sidebar:
  order: 25
---

[pack] SEC-PRT requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: manufacturing]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the printing and packaging sector pack. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; current values are shown with their claim ids.

Terms used on this page:

| Term | Meaning |
|---|---|
| Job card | The record of one print order: specification, materials, processes, quantities and cost |
| GSM, BF | Grams per square metre and burst factor, the two usual measures of paper and board |
| Deckle | The usable width of a paper reel or corrugating machine |
| Make-ready | Paper and time used to set up a press before good copies come out |
| Wastage | Paper or film lost in make-ready, running and finishing |
| Converter | A unit that turns paper, board or film into cartons, boxes, labels or pouches |
| Customer-supplied material | Paper, board, film, plates or dies that stay the customer's property |
| POD | Print on demand: copies are printed only when ordered |
| EPR | Extended producer responsibility: a duty to see that packaging waste is recycled or disposed of |

## Who this covers

Sizes, staffing and visit frequency are common practice, not sourced. They are design assumptions.

| Sub-type | Structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Commercial job printer (offset or digital) | Owner-run shop or small company | Owner or a billing clerk | Monthly | Many small orders, advances, goods or service question |
| Carton and corrugated box converter | Factory with stores | In-house accountant | Weekly to daily | Reels, board grades, inverted tax rates, long customer credit |
| Label and flexible packaging converter | Factory | In-house team | Daily | Film reels, cylinders and dies, plastic packaging registration |
| Flex, signage and banner printer | Shop with a wide-format machine | Owner | Monthly or quarterly | Area pricing, installation, hoarding and site work |
| Book or journal printer | Press serving publishers | In-house accountant | Monthly | Exempt books, customer paper, job work |
| Publisher, including self-publishing and POD services | Office; printing bought out | Accountant | Monthly | Exempt output, author royalty, returns, stock of titles |
| Newspaper or periodical publisher with its own press | Company or firm | In-house team | Daily | Exempt copies, taxable advertisement space, press filings |

## How money moves

~~~mermaid
flowchart LR
  E["Enquiry and estimate"] --> O["Order and proof approval"]
  O --> A["Advance receipt"]
  A --> J["Job card"]
  M["Paper, board, film, ink, plates"] --> J
  C["Customer's own material"] --> J
  J --> P["Press and finishing"]
  P <--> V["Outside processor"]
  P --> F["Finished goods or work done"]
  F --> D["Invoice, challan, e-way bill"]
  D --> R["Collection and deductions"]
  P --> S["Waste and plate scrap sale"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Estimate | Estimate with specification and quantity breaks | Daily | Owner or estimator |
| Advance received | Receipt voucher (`S-PRT-038`) | Daily | Cashier |
| Material bought | Supplier invoice, weighment, reel list | Daily to weekly | Stores |
| Material received from a customer | Customer's challan | Per job | Stores |
| Material issued to a job | Issue slip against job card | Daily | Production |
| Outside processing | Challan out, challan back, processor's invoice | Weekly | Production and accounts |
| Dispatch and billing | Tax invoice or bill of supply, e-way bill | Daily | Billing |
| Waste sale | Weighment slip and invoice | Weekly to monthly | Stores and accounts |
| Author royalty or designer fee | Statement or bill | Monthly to yearly | Accounts |
| Month end | Job margin, ageing, GST reversal, returns | Monthly | Accountant |

## Masters and documents

### Extra master fields

| Master | Fields | Why |
|---|---|---|
| Item: paper and board | GSM, BF, size, deckle, reel number, grain, mill, unit (kg, sheet, ream) | Costing and stock are by grade, not by name |
| Item: film and substrate | Width, micron, material, reel number | Flex and pouch costing |
| Item: finished product | Customer, artwork version, size, ply, die and plate references, HSN | Repeat orders and rate |
| Tool: die, cylinder, plate | Owner (ours or customer), location, cost, life | Value of supply and returns |
| Customer | Own-material flag, over and under delivery tolerance, deduction habit, credit days | Disputes |
| Vendor | Process type, Udyam class and activity, job worker GSTIN | MSME date and job work returns |
| Title (publishing) | ISBN, price, author terms, royalty basis, print run history | Royalty and returns |
| Party | Plastic packaging portal registration number where obligated | Dealing check (`S-PRT-060`) |

### Documents and print fields

| Document | Statutory fields or content | Basis |
|---|---|---|
| Tax invoice | GST invoice fields including HSN or service code, quantity and unit, values and tax by component | `01-064`, `01-029` |
| Bill of supply | For wholly exempt supplies such as printed books | `01-065`, `S-PRT-024` |
| Receipt voucher | On every advance | `S-PRT-038` |
| Delivery challan | Goods moved for job work | `S-PRT-079`, `S-PRT-041` |
| E-way bill | Above the value limit; job work across States at any value | `S-PRT-078`, `01-112` |
| Election pamphlet or poster | Names and addresses of printer and publisher on the face | `S-PRT-049` |
| Publisher's election declaration | Signed and attested, taken before printing | `S-PRT-050` |
| Periodical | Printer, place of printing, editor, publisher, place of publication | `S-PRT-053` |
| Multilayered plastic packaging | Manufacturer's name and registration number, or for producers, importers and brand owners a barcode or QR code, brochure or printed unique number | `S-PRT-062` |
| Estimate, proof approval, job card | Internal, not statutory | Common practice, not sourced |

## Accounting treatment

### Chart-of-accounts overlay

The pack uses the Manufacturing overlay in [chart of accounts](/core/chart-of-accounts/) and, for job printers, the Job work overlay.

| Account | Core group | Note |
|---|---|---|
| Paper, board and film stock | Inventories | By reel or lot |
| Ink, chemicals, plates and packing stock | Inventories | Consumed to jobs |
| Printing work in progress | Inventories | By job card |
| Finished print and packaging stock | Inventories | Customer-specific lines flagged |
| Books and titles stock | Inventories | By title and location |
| Customer material held | Memorandum quantity only | Not an asset of the printer |
| Customer advances | Other current liabilities | By order |
| Dies, cylinders and moulds owned | Fixed assets or inventories by policy | Policy set by accountant |
| Author advances | Other current assets | Recovered from royalty |
| Printing income, goods sales, job work income, advertisement income, installation income | Income | Kept separate by GST treatment |
| Waste and scrap sales | Other income | With tax collected at source |
| Normal wastage | Stays in job cost | Within the norm |
| Abnormal wastage and reprints | Expenses | Above the norm, with reason |
| Ineligible input credit | Cost or expense | Exempt supplies |
| Reverse charge tax payable | Duties and taxes | Royalty, waste, metal scrap, freight |

### Valuation and revenue timing

- Value paper, board and film by reel or lot, at the lower of cost and net realisable value. Job cost is materials issued at lot cost, plates, ink, outside processing, machine and finishing hours, and a share of overhead. Design decision: overhead basis (machine hour, impression or weight) is a firm setting.
- Normal wastage is loaded on good output. Abnormal wastage and reprints are expensed.
- Customer material never enters the printer's stock value.
- Revenue on goods is recognised on dispatch or delivery as per terms. Revenue on a job charge is recognised when the work is done. Design decision: long orders delivered in lots are billed lot by lot.
- GST time and book revenue differ: an advance for a service is taxable on receipt (`S-PRT-037`), while non-composition suppliers of goods do not pay on an advance (`01-043`).

### Dimensions

| Dimension | Used for |
|---|---|
| Job card | Estimate against actual, margin |
| Customer and product | Repeat order profit |
| Machine or line | Hours, wastage |
| Title and print run | Publishing margin and royalty |
| Site (hoarding or installation) | Signage work |
| Tax treatment (goods, service, job work, exempt) | Reversal and returns |

### Worked journals

Amounts are illustrations for intra-State supplies. Rates come from the rule pack.

**1. Advance for a brochure order.** The customer supplies the content and the printer the paper, so it is a printing service at 18% (`S-PRT-001`, `S-PRT-004`). Advance of ₹23,600 including tax.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹23,600 | |
| Customer advances | | ₹20,000 |
| CGST payable | | ₹1,800 |
| SGST payable | | ₹1,800 |

**2. Final invoice for that order.** Value ₹1,00,000, tax ₹18,000, less the advance and tax already paid on it.

| Account | Debit | Credit |
|---|---|---|
| Trade receivable | ₹94,400 | |
| Customer advances | ₹20,000 | |
| Printing service income | | ₹1,00,000 |
| CGST payable | | ₹7,200 |
| SGST payable | | ₹7,200 |

**3. Sale of 10,000 printed cartons as goods.** ₹12 each, printer's board, 5% (`S-PRT-002`, `S-PRT-012`).

| Account | Debit | Credit |
|---|---|---|
| Trade receivable | ₹1,26,000 | |
| Sales of cartons | | ₹1,20,000 |
| CGST payable | | ₹3,000 |
| SGST payable | | ₹3,000 |

**4. Board bought for cartons.** Kraft board at 18% (`S-PRT-016`), so input tax is well above output tax.

| Account | Debit | Credit |
|---|---|---|
| Board stock | ₹80,000 | |
| Input CGST | ₹7,200 | |
| Input SGST | ₹7,200 | |
| Supplier payable | | ₹94,400 |

**5. Materials issued to a job card.**

| Account | Debit | Credit |
|---|---|---|
| Printing work in progress | ₹62,000 | |
| Board stock | | ₹55,000 |
| Ink stock | | ₹4,000 |
| Plate stock | | ₹3,000 |

**6. Outside printing by a registered job worker.** Charge ₹10,000 on the converter's board at 5% (`S-PRT-006`). The job worker is a company, so tax is deducted at 2% on the charge excluding GST; the yearly limit is taken as already crossed (`02-038`).

| Account | Debit | Credit |
|---|---|---|
| Printing work in progress | ₹10,000 | |
| Input CGST | ₹250 | |
| Input SGST | ₹250 | |
| Tax deducted at source payable | | ₹200 |
| Job worker payable | | ₹10,300 |

**7. Job completed with some abnormal waste.** Work in progress of ₹72,000 closes; ₹2,000 is above the wastage norm.

| Account | Debit | Credit |
|---|---|---|
| Finished goods | ₹70,000 | |
| Abnormal wastage | ₹2,000 | |
| Printing work in progress | | ₹72,000 |

**8. Sale of paper trimmings as scrap.** Value ₹4,000, GST at 5% (`S-PRT-075`), tax collected at source at 2% (`02-268`). This example collects it on the amount including GST, which is the default. The Act speaks of the amount payable by the buyer (`S-LIT-007`) and does not settle whether GST counts, and many exclude it; on that view the tax would be ₹80. The setting is `tcs.base`.

| Account | Debit | Credit |
|---|---|---|
| Scrap buyer receivable | ₹4,284 | |
| Scrap sales | | ₹4,000 |
| CGST payable | | ₹100 |
| SGST payable | | ₹100 |
| Tax collected at source payable | | ₹84 |

**9. Author royalty in a publisher's books.** Royalty ₹1,00,000, author has not opted for forward charge, so the publisher pays GST at 18% (`S-PRT-030`, `S-PRT-080`). The books are exempt, so the tax is part of cost. Tax deducted at 10% (`02-040`). The entry assumes the publisher holds a GST registration; for an unregistered publisher of exempt books see [registration](#composition-registration-and-exemptions).

| Account | Debit | Credit |
|---|---|---|
| Royalty expense | ₹1,18,000 | |
| CGST payable (reverse charge) | | ₹9,000 |
| SGST payable (reverse charge) | | ₹9,000 |
| Tax deducted at source payable | | ₹10,000 |
| Author payable | | ₹90,000 |

**10. Reversal of common credit.** A printer also sells its own exempt books. Common input tax is ₹18,000 and the exempt share is 25% (`S-PRT-033`).

| Account | Debit | Credit |
|---|---|---|
| Ineligible input tax expense | ₹4,500 | |
| Input CGST | | ₹2,250 |
| Input SGST | | ₹2,250 |

**11. Sale of advertisement space by a periodical publisher.** ₹50,000 at 5% (`S-PRT-028`).

| Account | Debit | Credit |
|---|---|---|
| Trade receivable | ₹52,500 | |
| Advertisement income | | ₹50,000 |
| CGST payable | | ₹1,250 |
| SGST payable | | ₹1,250 |

**12. Collection where the advertiser deducts tax at 2%.** Advertising is "work" for deduction (`S-PRT-048`, `02-038`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹51,500 | |
| Tax deducted at source receivable | ₹1,000 | |
| Trade receivable | | ₹52,500 |

## GST

### Classification and rates

First decide what is being supplied. An order with the customer's content is a composite supply, and the principal supply decides it (`S-PRT-003`).

| Situation | Treatment | Rate now | Basis |
|---|---|---|---|
| Books, pamphlets, brochures, annual reports; customer's content, printer's paper | Service (heading 9989) | 18% | `S-PRT-001`, `S-PRT-004` |
| Envelopes, boxes, tissues, napkins and like; customer's design, printer's material | Goods of chapter 48 or 49 | Rate of the goods | `S-PRT-002` |
| Printing newspapers, books, journals on the owner's material | Job work | 5% | `S-PRT-005`, `S-PRT-007` |
| Printing other chapter 48 or 49 goods taxed at 5% or nil, on the owner's material | Job work | 5% | `S-PRT-006` |
| Other job work, including printing of goods taxed at 18% | Job work | 18% | `S-PRT-008` |
| Work on goods of an unregistered owner, other than the printing listed above | Service, not job work | 18% | `S-LGS-033`, `S-LGS-032` |
| Own publication sold | Goods | Rate or nil | Table below |
| Advertisement space in print media | Service | 5% | `S-PRT-028` |
| Printed PVC banners and trade advertisements, customer's content | Disputed: service in West Bengal, goods in Karnataka | 18% either way for heading 4911 | `S-PRT-009`, `S-PRT-010`, `S-PRT-011`, `S-PRT-019`, `S-PRT-004` |

Traps:

- The same brochure is a 5% good when a publisher sells its own brochure (`S-PRT-013`), and an 18% service when a printer prints a customer's content (`S-PRT-001`, `S-PRT-004`).
- A printed book is nil as goods (`S-PRT-024`), but printing a publisher's book on the printer's own paper is a taxable service (`S-PRT-001`).
- The difference between the two job work entries turns on the rate of the goods printed, not on the process.
- Lamination, die cutting and pasting done alone on another's goods may not be "printing". Default: 5% for a registered owner when the product is a listed chapter 48 or 49 item at 5% or nil, otherwise 18%. For an unregistered owner only the listed printing is at 5% and everything else is at 18% (`S-LGS-032`, `S-LGS-033`). The accountant may change it with a reason.
- Advance rulings bind only the applicant and the officer. Record the position and its basis on the item.

| Goods | Rate | Claim |
|---|---|---|
| Cartons, boxes, cases of paper or paperboard | 5% | `S-PRT-012` |
| Brochures and leaflets (4901) | 5% | `S-PRT-013` |
| Paper sacks and bags, biodegradable bags | 5% | `S-PRT-014` |
| Waste and scrap paper (4707) | 5% | `S-PRT-075` |
| Uncoated writing and printing paper (4802) | 18% | `S-PRT-015` |
| Kraft paper (4804); coated paper (4810) | 18% | `S-PRT-016`, `S-PRT-017` |
| Labels of paper or board | 18% | `S-PRT-018` |
| Trade advertising material, catalogues, posters (4911); calendars | 18% | `S-PRT-019`, `S-PRT-020` |
| Registers, diaries, account books, folders | 18% | `S-PRT-021` |
| Plastic film and sheet (3920); plastic packing articles (3923) | 18% | `S-PRT-022`, `S-PRT-023` |
| Printing ink; printing machinery | 18% | `S-PRT-076`, `S-PRT-077` |
| Printed books; newspapers and periodicals | Nil | `S-PRT-024`, `S-PRT-025` |
| Exercise books and notebooks; paper used to make them | Nil | `S-PRT-026`, `S-PRT-027` |

These goods rates date from the revision of 22 September 2025.

### Composition, registration and exemptions

- Registration limits are parameters: over ₹20 lakh generally (`01-003`), and a conditional ₹40 lakh for suppliers of goods only (`01-004`). A printer with any job or service billing needs care with the higher limit.
- A person dealing only in exempt goods, such as printed books, need not register (`S-PRT-036`). A duty to pay under reverse charge brings compulsory registration (`S-PRT-081`), but whether that reaches a business with only exempt sales, such as a publisher paying author royalty, is unsettled: the exemption from registration is not overridden in terms (`S-LGS-025`, `S-LGS-026`). Default for an unregistered publisher of exempt books: post no reverse charge, show the amount at stake for the year, warn, and store the adviser's decision.
- Composition has a ₹1.5 crore ceiling, lower in named States (`01-012`), manufacturers pay 1% in total (`01-014`), and it bars tax collection, input credit and inter-State sales of goods (`01-015`). Makers of ice cream, pan masala, tobacco goods, fly ash goods, bricks and roofing tiles are shut out (`S-LGS-080`, `S-LGS-098`); printed goods are not in that list. A supplier outside the ordinary scheme may pay 6% up to ₹50 lakh with no inter-State supply and no operator supply (`S-LGS-103`). The accountant decides for a printer with both goods and services.
- Services to an educational institution for admission or examinations are exempt (`S-PRT-031`). Printing admit cards and question papers for an examination board is exempt (`S-LGS-078`). The same work for a private coaching centre is taxed. The system asks what kind of institution the buyer is.

### Reverse charge

| Supply | Who pays | Basis |
|---|---|---|
| Author's copyright in literary work to a publisher | Publisher, unless the author is registered and opted for forward charge | `S-PRT-030` |
| Composer, photographer or artist's copyright to a music company or producer | Recipient | `S-PRT-029` |
| Plastic waste, waste tyres and similar from an unregistered person, from 1 November 2026 | Registered recipient | `01-282` |
| Metal scrap from an unregistered person | Registered recipient | `01-381` |

A registered buyer of plastic or metal scrap from a registered seller may also have to deduct GST at source (`01-183`, `01-184`). A printer selling aluminium plate scrap or film waste should expect this.

### Input credit

- Credit on inputs used for both taxable and exempt supplies is restricted to the taxable part (`S-PRT-033`). Exempt supply includes nil-rated (`S-PRT-032`).
- Common credit is worked monthly and recalculated for the year by the September that follows (`S-PRT-034`). Common capital goods, such as a press printing both books and labels, are spread over five years (`S-PRT-035`).
- A publisher with only exempt output takes no credit. Tax on printing bills is part of the cost of the book.
- Unpaid supplier invoices beyond 180 days trigger reversal (`01-225`).

### Inverted duty and refund

Carton converters buy board at 18% and sell cartons at 5% (`S-PRT-012`, `S-PRT-016`), so credit piles up. Rule 89(5) gives the refund formula, and since 1 November 2026 credit on input services availed from that date counts too (`01-305`). A provisional 90% applies to eligible claims (`01-302`). The capital goods part starts separately and must not be assumed. [core] The tax engine computes inversion from actual rates.

### Documents, e-invoice, place of supply and movement

- E-invoicing applies above ₹5 crore aggregate turnover (`S-PRT-045`). From 1 January 2027 covered persons also report self-invoices for reverse-charge purchases from unregistered persons, such as waste or an unregistered author's royalty, and for imported services (`S-PRT-082`). From ₹10 crore, documents must be reported within 30 days (`01-103`).
- A service invoice is normally due within 30 days of supply (`01-061`).
- E-way bill: needed above ₹50,000 (`S-PRT-078`). For job work across States it is needed at any value (`01-112`). The rule text exempts nil-rate goods by reference to the 2017 exemption list (`S-PRT-044`); that list was replaced on 22 September 2025 (`S-PRT-084`). Default: use the 2025 exempt list with a note, and warn for goods that became nil only then. Limits within a State are a dated State table; Delhi needs none up to ₹1 lakh (`S-LGS-062`).
- A new e-way bill cannot be built on a document older than 180 days (`01-125`).
- Place of supply: an ordinary printing service to a registered customer follows the customer's location (`01-039`). Goods follow the movement. Installation and hoarding work tied to a site may follow the site; this was not verified here.
- Delivery to a third party on the customer's instruction, such as cartons sent to the customer's co-packer, needs bill-to and ship-to on the invoice.

### Job work

Job work means treatment or process on goods of another registered person (`S-PRT-039`). Work on an unregistered person's goods is classified separately; the printing entry for another person's goods is in `S-PRT-007`.

- Goods go under the principal's challan (`S-PRT-041`). Inputs not returned within one year, or within an extension of up to one year allowed by the Commissioner, are treated as supplied on the day sent (`S-PRT-040`); the clock for direct supply to a job worker starts on receipt (`05-093`).
- Form ITC-04 is half-yearly above ₹5 crore turnover and yearly otherwise (`01-193`), due by the 25th (`01-194`).
- Free moulds and dies from a customer are not added to the printer's value where their cost was not the printer's to bear (`S-PRT-042`). If the contract priced goods made with the printer's own tooling and the customer gave it free, the amortised cost is added (`S-PRT-043`).

### Returns and credit notes

GSTR-1 needs HSN or service codes (`01-029`, `01-031`) and the document-issue table (`01-258`). GSTR-3B carries exempt outward supplies, reversals and reverse charge. Credit notes for returns, short supply or quality claims must meet the time limit and the recipient's reversal condition (`01-070`, `01-071`).

## Income tax and other levies

| Item | Rule | Basis |
|---|---|---|
| Printing to a customer's specification with that customer's material | "Work": tax deducted by the customer at 1% (individual or HUF printer) or 2% (others), above ₹30,000 once or ₹1 lakh in a year. Old section 194C, now section 393 | `S-PRT-046`, `02-038` |
| Printed goods made with the printer's own or a third party's material | Not "work": treat as a purchase | `S-PRT-047` |
| Advertisement bills | "Work" | `S-PRT-048`, `02-038` |
| Royalty and professional fees | 10%, 2% for technical services, on the thresholds in the rule pack (old 194J) | `02-040` |
| Commission to print brokers | 2% above ₹20,000 (old 194H) | `02-025` |
| Purchases from one seller by a buyer above ₹10 crore turnover | 0.1% above ₹50 lakh (old 194Q) | `02-043` |
| Sale of scrap | Seller collects 2% (old 206C(1)); scrap is manufacturing or mechanical waste unusable as such. An individual or HUF collects only if turnover was above ₹1 crore in the preceding year | `02-268`, `02-288`, `S-PRT-085` |
| Presumptive income | Eligible small resident businesses within the turnover limits, with exclusions | `02-126` |
| Tax audit | Turnover limit, raised where cash is small | `02-130` |
| Cash receipts and payments | No cash receipt of ₹2 lakh or more; payments above ₹10,000 a day to a payee in cash are disallowed | `02-137`, `02-139` |
| Micro and small suppliers | Pay by the agreed date, at most 45 days; interest and tax disallowance follow | `02-214`, `02-215`, `02-217`, `02-219` |

Large parts of the 2026 amendment to the MSME Act are in force from 15 October 2026 (`S-PRT-067`). A printer registered as a micro or small enterprise can itself claim the payment protection from its buyers.

State levies: professional tax applies in some States (for example `03-247`). Municipal advertisement or hoarding charges vary by city and were not verified.

## Licences, registers and regulators

| Registration or register | Who needs it | Regulator | Basis |
|---|---|---|---|
| GST registration | Taxable suppliers above limits, or with reverse charge duty | GST department | `01-003`, `S-PRT-081` |
| Factory registration | 20 or more workers with power, 40 or more without; States may vary | State labour department | `S-PRT-066` |
| Printing press intimation | Printer of a periodical, within 30 days of starting; a press is asked once whether it prints a periodical, and if not no task is raised | Press Registrar General and local authority | `S-PRT-052`, `S-PRT-054` |
| Election printing record | Any press printing election pamphlets or posters | Chief Electoral Officer or District Magistrate | `S-PRT-083`, `S-PRT-050`, `S-PRT-051` |
| Book delivery | Publisher: copies to four public libraries within 30 days; continued default after notice leads to suspension of ISBN registration | Central government | `S-PRT-055`, `S-PRT-056` |
| Plastic packaging registration | Producers, importers, brand owners (not micro or small ones) and processors | CPCB or State board | `S-PRT-057`, `S-PRT-059` |
| Udyam | Optional, for micro, small and medium units | Ministry of MSME | `02-212` |
| Shops and establishment, trade licence, fire and pollution consents | As the State and city require | Local bodies and State boards | Not verified |

Plastic packaging points for a printer or converter:

- "Producer" covers makers of multilayered packaging and plastic sheets and those who use them to package goods (`S-PRT-058`). A converter of film pouches or laminates is likely caught; a printer handling only paper with no plastic layer is not caught by the plastic rules. Plastic-laminated paper can count as multilayered packaging, so check lamination.
- A registered entity must not deal with an unregistered one (`S-PRT-060`). The annual return is due 30 June (`S-PRT-061`). Registration lasts one year at first and three on renewal (`S-PRT-063`).
- The rules were amended on 31 March 2026 (`S-PRT-064`). Targets come from the rule pack, never from the ledger code.
- Paper, glass and metal packaging have draft producer rules only (`S-PRT-065`).

## Branches, chains and franchises

Printing groups often run a factory, a city booking office and a second unit, sometimes as separate firms of one family. Use [multi-entity patterns](/multi-entity/patterns/): branches under one GSTIN transfer stock without tax; a unit in another State or a separate firm is a separate GST person with tax invoices. Paper moved between sister firms for printing is job work or a sale, never a silent stock journal. Franchise copy and print shops keep their own books; the franchisor's royalty is a service income to it.

## Reports owners and accountants expect

| Report | Question it answers | Frequency |
|---|---|---|
| Job-wise estimate against actual | Which jobs lose money | Per job, weekly |
| Paper and board stock by GSM, size and reel | What can be run today | Daily |
| Wastage by machine and job | Where material is lost | Weekly |
| Customer material account | What belongs to whom | Weekly |
| Goods pending with job workers | What is out and how old | Weekly |
| Open orders and advances | What is owed in work | Daily |
| Receivable ageing and deductions | Cash and disputes | Weekly |
| Tax treatment summary and reversal working | Is the return right | Monthly |
| Accumulated credit and refund working | Cash locked in GST | Monthly or quarterly |
| Title-wise sales, stock, returns and royalty | Publishing profit | Monthly |
| Plastic packaging quantity by category | EPR return | Quarterly and yearly |

## Pain points and tools in use today

- Hand-written job cards lead to wrong material quantities and margin loss seen late, as one vendor case study of a corrugated converter reports (`S-PRT-073`).
- Paper price swings squeeze fixed-price orders, as the national printers' federation complained in 2021 (`S-PRT-074`).
- Goods-or-service disputes persist where authorities differ (`S-PRT-010`, `S-PRT-011`).
- Board at 18% against cartons at 5% locks working capital (`S-PRT-012`, `S-PRT-016`).

| Tool | What it advertises | Claim |
|---|---|---|
| BUSY packaging edition | Film by reel, micron and width; board by GSM, BF and deckle; trim waste per job | `S-PRT-068`, `S-PRT-069` |
| Indus Print | Estimating, bindery and pre-press estimates, paper planning | `S-PRT-070` |
| Pothi.com (print on demand) | Printing cost taken from price before royalty; short runs on demand, offset for bulk | `S-PRT-071`, `S-PRT-072` |

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledger, parties, open items, GST returns | [core] · India statutory pack | Standard settings | Day one |
| Goods, service and job work classification on order lines | [core] [module: trade] · India statutory pack, sector configuration | Classification parameters | Day one |
| Estimate, order, advance and job card | [core] [module: trade] [module: manufacturing] · sector configuration | Order and job templates | Day one |
| Paper, board and film attributes and reel stock | [module: inventory] · sector configuration | Master fields | Day one |
| Customer material and job worker registers | [module: manufacturing] | Stock locations, reports | Day one |
| Exempt and common credit reversal | [core] · India statutory pack | Rule references | Day one |
| MSME due date and interest | [core] · India statutory pack | Rule references, report | Day one |
| Wastage norms and abnormal loss | [core] · sector configuration | Parameters, account bindings | Next |
| Inverted duty refund working | [core] · India statutory pack | Report | Next |
| Publishing: titles, returns and royalty | [core] [module: trade] · sector configuration | Master fields, parameters, templates | Next |
| Election and statutory print registers | [core] · sector configuration | Register, checklist | Next |
| Plastic packaging quantity capture | [core] · sector configuration | Item attributes, report | Next |
| Area-based flex estimating and site work | [core] · sector configuration | Pricing parameters | Later |
| Print on demand order integration | [core] · sector configuration | File map | Later |

The pack builds on the [posting engine](/core/posting-engine/), [external subledgers](/core/external-subledgers/), [pack architecture](/compliance/pack-architecture/) and [rule packs](/adaptability/rule-packs/).

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Classification and tax

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-001 | [India] Each sales order line must record supply nature (own goods, printing service, job work, space sale, mixed) chosen from facts: whose content, whose material, what article. | `S-PRT-001`, `S-PRT-002`, `S-PRT-003` |
| SEC-PRT-R-002 | [India] The rate and code are derived by default from supply nature, goods heading and tax date through a rule pack. Changing either by hand is a check at level warn. [decision SWEEP-SEC5-25] | `S-PRT-004`, `S-PRT-006` |
| SEC-PRT-R-003 | [India] The job work rate must be chosen by the rate class of the goods printed and by whether the owner is registered. | `S-PRT-005`, `S-PRT-006`, `S-PRT-008`, `S-LGS-033` |
| SEC-PRT-R-004 | [India] A user override of classification asks for a reason and stays on the document. Review by a named second person is an option the entity may set. [decision SWEEP-SEC5-50] | Design decision: positions are disputed |
| SEC-PRT-R-005 | [India] For printed advertising material the order must store the firm's chosen goods or service position and its basis. | `S-PRT-010`, `S-PRT-011` |
| SEC-PRT-R-006 | [India] A mixed invoice must show goods, service, job work and exempt lines separately with their own codes. | `01-064`, `01-029` |
| SEC-PRT-R-007 | [India] A wholly exempt sale produces a bill of supply by default. Issuing a tax invoice for it is a check at level warn. [decision SWEEP-SEC5-25] | `01-065`, `S-PRT-024` |
| SEC-PRT-R-008 | [India] Sale of advertisement space must be a separate item type with its own rate. | `S-PRT-028` |

### Estimate, order and advance

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-009 | An estimate must hold specification, quantity breaks, paper quantity including wastage, processes and price, and be versioned. | `S-PRT-070`, Design decision: repeat orders reuse it |
| SEC-PRT-R-010 | A confirmed estimate must become an order without retyping, keeping proof approval date and tolerance. An estimate holds a validity date and the paper, board or film rate it was priced on. Confirming it after the validity date, or when the latest purchase or quoted rate of that material is above the estimate rate by more than a tolerance setting, is a check at level warn that shows the margin at today's rate. | Design decision: disputes turn on them |
| SEC-PRT-R-011 | [India] An advance must produce a receipt voucher, with tax on it only where the supply nature requires. | `S-PRT-037`, `S-PRT-038`, `01-043` |
| SEC-PRT-R-012 | [India] The final invoice must adjust advances and the tax already paid on them. | `S-PRT-037` |
| SEC-PRT-R-013 | Billed quantity outside the agreed over or under tolerance is at level ask for a reason; approval is an option the entity may set. [decision SWEEP-SEC5-51] | Design decision: common source of short payment |

### Job card, material and stock

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-014 | Each production order gets a job card that collects material, plates, ink, outside process charges, hours and wastage. A cost booked with no job card is accepted against the order, with an exception until a card is set. [decision SWEEP-SEC5-52] | `S-PRT-073`, Design decision: margin needs one record |
| SEC-PRT-R-015 | Paper and board must be stocked by GSM, size, BF and reel, with unit conversion between kilograms and sheets. A part-used reel stays in stock at its remaining weight under the same reel number. Usable offcuts and cut sheets returned from a job come back into stock at their weight or count and reduce that job's material cost; trim that is not usable goes to waste stock by weight. | `S-PRT-069` |
| SEC-PRT-R-016 | Film must be stocked by reel, width and micron. | `S-PRT-068` |
| SEC-PRT-R-017 | Wastage norms must be parameters by process and run length. Excess posts to abnormal loss by default and asks for a reason; the user may reclassify it with a reason. [decision SWEEP-SEC5-53] | Design decision: keeps job cost honest |
| SEC-PRT-R-018 | The system must show estimate against actual by cost head for every job. | `S-PRT-073` |
| SEC-PRT-R-019 | Reprints and rejections must link to the original job and record who bears the cost. | Design decision: reprint cost must be visible |
| SEC-PRT-R-020 | Dies, cylinders and plates must record owner, location and linked products. | `S-PRT-042`, `S-PRT-043` |

### Customer material and job work

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-021 | [India] Customer material must be received, issued and returned in quantity only, with no stock value. | `S-PRT-039`, Design decision: not the printer's asset |
| SEC-PRT-R-022 | [India] Goods sent to a job worker must go on a numbered challan and remain the sender's stock. | `S-PRT-041`, `S-PRT-079` |
| SEC-PRT-R-023 | [India] Ageing of goods with job workers must warn before the return period parameter, plus any recorded extension, expires. | `S-PRT-040`, `05-093` |
| SEC-PRT-R-024 | [India] The system must prepare ITC-04 data at the frequency set by turnover. | `01-193`, `01-194` |
| SEC-PRT-R-025 | [India] Where customer tooling was part of a priced contract, the amortised value must be added to the taxable value. | `S-PRT-043` |

### Movement, returns and credit

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-026 | [India] E-way bill need must be decided from value, goods rate status, movement purpose and State rule parameters. | `S-PRT-078`, `S-PRT-044`, `01-112` |
| SEC-PRT-R-027 | [India] E-invoice applicability and reporting age limit must be checked at posting, including reverse-charge self-invoices where the rule pack requires registration on the portal. | `S-PRT-045`, `01-103`, `S-PRT-082` |
| SEC-PRT-R-028 | [India] Uninvoiced completed services must be listed before the invoice time limit expires. The same list must show every job delivered or dispatched on a challan, in full or in part, that has no invoice, with quantity, value at the order rate and age. Closing a job card with delivered quantity not invoiced is a check at level ask for a reason. | `01-061` |
| SEC-PRT-R-029 | [India] Credit notes must state reason and be checked against the adjustment time limit. After it, the default is no tax reduction; a tax-reducing note is a check at level warn that shows the consequence before sending. [decision SWEEP-SEC5-24] | `01-070`, `01-071` |

### Input credit and refunds

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-030 | [India] Each purchase is tagged taxable use, exempt use or common use. An untagged one is taken as common use, with an exception asking for the tag. [decision SWEEP-SEC5-54] | `S-PRT-033` |
| SEC-PRT-R-031 | [India] Monthly and yearly reversal of common credit, including capital goods, must be computed with its working. | `S-PRT-034`, `S-PRT-035` |
| SEC-PRT-R-032 | [India] The system must compute an inverted duty refund working from actual rates and parameters, separating inputs, input services and capital goods. | `01-305`, `01-302` |

### Publishing

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-033 | A title master must hold ISBN, price, author terms and print runs, with stock by location. | Design decision: title is the profit unit |
| SEC-PRT-R-034 | Royalty must be computed from a stated basis (price, net receipts, or profit after print cost), net of returns and advances. | `S-PRT-071` |
| SEC-PRT-R-035 | [India] Author payments must apply reverse charge unless the author's forward charge declaration is on file for the year. | `S-PRT-030` |
| SEC-PRT-R-036 | [India] Royalty and fees must apply tax deduction using rule-pack rates and thresholds. | `02-040` |
| SEC-PRT-R-037 | [India] A published book must raise a library delivery task with a due date from a parameter. | `S-PRT-055` |

### Statutory print registers

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-038 | [India] Releasing an election print job to production without the publisher's declaration on file is a check at level warn that shows what the law forbids. [decision SWEEP-SEC5-55] | `S-PRT-050`, `S-PRT-083` |
| SEC-PRT-R-039 | [India] The election job must check the imprint, with a warning if it is missing, and keep the copy and declaration dispatch record. [decision SWEEP-SEC5-55] | `S-PRT-049`, `S-PRT-050` |
| SEC-PRT-R-040 | [India] A periodical job must carry the imprint fields as a checklist. | `S-PRT-053` |
| SEC-PRT-R-041 | [India] Licences and intimations must be held with due dates and documents. | `S-PRT-052`, `S-PRT-066` |

### Plastic packaging

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-042 | [India] Plastic items must record packaging category, weight and recycled content, so quantities can be totalled by period. | `S-PRT-057`, `S-PRT-064` |
| SEC-PRT-R-043 | [India] Where the firm is obligated, buying from or selling to a party without a recorded portal registration is a check at level warn; the entity may raise it. [decision SWEEP-SEC5-56] | `S-PRT-060` |
| SEC-PRT-R-044 | [India] The annual return due date and registration expiry must raise reminders. | `S-PRT-061`, `S-PRT-063` |

### Money, deductions and compliance

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-045 | [India] Receipts must record tax deducted by the customer separately from short payment and quality claims. Each short payment is recorded against its invoice with a type (rate difference, quantity, quality, freight, late delivery, other) and the customer's debit note reference where there is one. It stays open on the receivable until a credit note is issued, the customer pays, or a person writes it off with a reason; it is never cleared silently. The ageing report totals open deductions by customer and type. | `S-PRT-046`, `02-038` |
| SEC-PRT-R-046 | [India] Vendor bills must classify "work" against purchase by the source of material before deducting tax. | `S-PRT-046`, `S-PRT-047` |
| SEC-PRT-R-047 | [India] Scrap sales must use a scrap item type that applies GST rate, tax collected at source and reverse charge or deduction flags. The collection base is a parameter that includes GST by default and warns that the point is unsettled. | `S-LIT-007`, `02-268`, `02-288`, `01-282`, `01-381` |
| SEC-PRT-R-048 | [India] Due dates for micro and small suppliers default to no later than the payment-days parameter and show interest exposure. A later date is a check at level warn, and the exposure is still shown. [decision SWEEP-SEC5-57] | `02-214`, `02-215` |
| SEC-PRT-R-054 | [India] Where the entity records its own Udyam registration as a micro or small enterprise, receivable ageing must show, per buyer, invoices unpaid beyond the agreed date or the payment-days parameter counted from acceptance, and the statutory interest on them at the rule-pack rate and compounding, as a memorandum figure. Nothing is posted until a person raises an interest claim or debit note. | `02-214`, `02-215`, `02-217`; Design decision: the printer is usually the small supplier waiting on a large buyer |
| SEC-PRT-R-049 | [India] Cash receipts and payments over the limit parameters are a check at level warn that shows the consequence in law. [decision SWEEP-SEC5-16] | `02-137`, `02-139` |

### Reports

| Id | Requirement | Basis |
|---|---|---|
| SEC-PRT-R-050 | Job, customer and machine profit must be available with drill-down to source documents. | `S-PRT-073` |
| SEC-PRT-R-051 | A customer material statement must show opening, received, used, wasted, returned and balance. | Design decision: needed to settle disputes |
| SEC-PRT-R-052 | [India] A tax treatment report must list turnover by supply nature and rate, reconciled to the returns. | `S-PRT-003`, `01-031` |
| SEC-PRT-R-053 | [India] All rates, limits and due dates on this page must be dated rule-pack parameters. | Design decision: rates changed in 2025 |

## Edge cases and scenarios

| No | Scenario | Expected handling |
|---|---|---|
| 1 | Printer prints annual reports on its own paper with the company's content | Service at 18%, not 4901 goods (`S-PRT-001`) |
| 2 | Same printer prints envelopes with the company's logo | Goods, rate of the envelope (`S-PRT-002`) |
| 3 | Publisher gives paper and asks only for book printing | Job work at 5% (`S-PRT-005`) |
| 4 | Customer gives board for cartons, printer also supplies ink and finishing | Job work; rate by the goods printed; for die cutting alone the default above applies, with review (`S-PRT-006`) |
| 5 | Banner printed and also erected on a building | Printing and installation lines; place of supply and works contract treatment reviewed by the accountant |
| 6 | Advance received for cartons sold as goods | No GST on the advance for a regular supplier of goods (`01-043`) |
| 7 | Order changes from printer's paper to customer's paper midway | Supply nature changes; revise order, rate and any advance tax |
| 8 | Customer rejects a lot for shade variation | Credit note or reprint; link to the job and record cost bearer |
| 9 | Election posters ordered without the publisher's declaration | Warn on release to production that the declaration is required (`S-PRT-050`); the job stays on the exception list until it is on file [decision SWEEP-SEC5-55] |
| 10 | Publisher returns unsold books to a school-book distributor account | Return against original bill of supply; reverse royalty accrued |
| 11 | Author registers mid-year and asks to charge GST | Forward charge applies by default only as the declaration conditions allow (`S-PRT-030`); applying it outside them warns. Forward charge then replaces the publisher's reverse charge on that royalty, so one supply is never taxed both ways [decision SWEEP-SEC5-25] |
| 12 | Laminate converter buys from a film supplier with no portal registration | Warn if the firm is obligated (`S-PRT-060`) [decision SWEEP-SEC5-56] |
| 13 | Aluminium plate scrap changes hands | A registered seller charges GST and collects tax at source. A registered buyer from a registered seller may have to deduct GST at source (`01-183`, `01-184`), so the printer's receipt is short by that amount and the credit is claimed from the cash ledger. A registered buyer from an unregistered seller pays reverse charge (`01-381`, `02-268`) |
| 14 | Books and labels printed on one press | Common capital goods reversal each month (`S-PRT-035`) |
| 15 | Paper lost in a fire while held for a customer | Memorandum quantity written off with insurance claim; contract decides who bears it |

## Not verified and open questions

- The 5% rate on advertisement space in print media was not re-read in a current consolidated notification, so it is a dated parameter that the accountant confirms (needs live access).
- Whether a printed banner or sign is goods or a service is decided differently in different States, so the order stores the firm's choice and reason; the rate is 18% either way (unsettled law).
- Lamination, die cutting or binding done alone follows the default stated above, which no circular addresses directly (needs adviser).
- The e-way rule names the replaced exempt list, so the 2025 list is used with a note (unsettled law).
- E-way limits for movement within each State are a dated State table (State-specific).
- Whether tax on scrap sales is collected on the amount with or without GST is not settled, so the base is a parameter that includes GST by default and warns (unsettled law).
- Whether a press that prints no periodical owes any intimation under the Press Act is read as no from its words (needs adviser).
- The 2026 plastic rules, including marking by barcode or QR code, were read only in summaries, so plastic checks only warn and targets come from the rule pack (needs live access).
- No final producer rules for paper, glass and metal packaging were found, so the draft targets are not loaded (needs live access).
- The start date of the new consequence for not delivering books was seen in listings only, and reports differ between April and June 2026, so the library task only reminds (needs live access).
- Pollution consent, shops registration, hoarding charges and fire licences are State and city entries, shown as not loaded where missing (State-specific).
- Whether composition is open to a printer with both goods and service billing is decided by the accountant (needs adviser).
- Whether an unregistered publisher of exempt books must register because of reverse charge is argued both ways, so nothing is posted by default and the amount at stake is shown (unsettled law).

## Verification

Checked on 27 December 2026: 57 statutory claims re-opened; 54 confirmed, 3 corrected, 0 unconfirmed. One claim added (`S-PRT-082`).

- `S-PRT-040`: the one year job work period can be extended by up to one year.
- `S-PRT-056`: the fine of up to ₹50 plus book value is replaced by ISBN suspension after 30 days' notice.
- `S-PRT-062`: since 1 July 2025 a barcode or QR code, brochure or unique number may replace printed packaging particulars.

Further check on 28 December 2026: the job work entries and the 2025 and 2026 rate notifications were read in the official list, and no change to the printing or copyright entries was found; the text of the 2021 printing entry is from a State copy. The exemption for board examination printing was read in the circular (`S-LGS-078`). The election printing rule was read in the Act (`S-PRT-083`). The Karnataka ruling on banners and the book delivery law were read on secondary sites.

## Sources

### Primary

- [CBIC Circular 11/11/2017-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circularno-11-gst.pdf)
- [Circular 47/21/2018-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular_no.47.pdf)
- [Notification 9/2025-Central Tax (Rate)](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%209_2025-CENTRAL%20TAX%20(RATE)1759486688.pdf)
- [Notification 10/2025-Central Tax (Rate)](https://cdn.taxo.online/wp-content/uploads/2025/09/NN-10-2025_CT_R.pdf)
- [Notification 15/2025-Central Tax (Rate)](https://bcasonline.org/wp-content/uploads/2025/09/No.15-2025-Central-Tax-Rate.pdf)
- [Notification 6/2021 State Tax (Rate), Maharashtra](https://www.mahagst.gov.in/public/uploads/mvatservices/17691660736-2021.pdf)
- [Notification 11/2017, consolidated](https://gstcouncil.gov.in/sites/default/files/2024-02/11-rate_notification-cgst-01.04.2019.pdf)
- [Notification 13/2017, consolidated](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [Notification 22/2019-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-05/download_2024-05-17t162508.123.pdf)
- [Notification 12/2017, consolidated](https://gstcouncil.gov.in/sites/default/files/2024-02/12-exemption_cgst-01.04.2019-revised.pdf)
- [CGST Act as on 1 November 2026](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules, Part A](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 10/2023-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)
- [56th Council FAQs](https://gstcouncil.gov.in/sites/default/files/2025-09/faq.pdf)
- [West Bengal advance ruling](https://www.gstcouncil.gov.in/sites/default/files/AAR/wb_aar_15_2019_mmdipl_19.08.2019.pdf)
- [West Bengal appellate ruling](https://gstcouncil.gov.in/sites/default/files/2024-02/wb_aaar_12_2019_19.09.2019.pdf)
- [Income-tax Act, 2025](https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf)
- [Press and Registration of Periodicals Act, 2023](https://PRSINDIA.org/files/bills_acts/acts_parliament/2023/The%20Press%20and%20Registration%20of%20Periodicals%20Act,%202023.pdf)
- [Press Registrar General: press intimation](https://prgi.gov.in/node/656)
- [Goa government release on election printing](https://www.goa.gov.in/wp-content/uploads/2026/03/DEO-SOUTH-GOA-ISSUES.pdf)
- [CPCB reply annexing plastic rules and guidelines](https://www.greentribunal.gov.in/sites/default/files/news_updates/REPLY%20BY%20R-2%20CPCB%20IN%20OA%20NO.%201179%20of%202024%20HARIYALI%20WELFARE%20SOCIETY%20VS%20UNION%20OF%20INDIA.pdf)
- [MPCB: plastic EPR registration](https://mpcb.gov.in/sites/default/files/producer_importer.pdf)
- [OSH Code, 2020](https://cjp.org.in/wp-content/uploads/2025/12/251128-OSH-Code-2020.pdf)
- [Jan Vishwas (Amendment of Provisions) Act, 2026](https://prsindia.org/files/bills_acts/bills_parliament/2026/Jan_Vishwas_Act_2026.pdf)

### Product documentation

- [BUSY packaging](https://busy.in/accounting-software/manufacturing/packaging/)
- [Indus Print listing](https://www.sourceforge.net/software/product/Indus-Print)
- [Pothi.com royalty FAQ](https://pothi.com/faq/n55/how-much-royalty-do-i-get-if-i-publish-my-print-bo)
- [Pothi.com printing FAQ](https://pothi.com/pothi/faq/printing-books)
- [Aaxonix corrugated converter case study](https://aaxonix.com/resources/case-studies/corrugated-packaging-converter-zoho-job-costing/)

### Secondary

- [Plastic rules amendment of January 2025](https://www.corporateprofessionals.com/regulatoryupdate/enhancing-transparency-and-traceability-new-amendments-in-plastic-waste-management-rules-notified-on-23rd-january-2025/)
- [Plastic rules amendment of 2026](https://www.corporateprofessionals.com/regulatoryupdate/plastic-waste-management-amendment-rules-2026-strengthening-epr-recycled-content-and-reuse-obligations/)
- [Dhruva Advisors on the 57th GST Council notifications](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [Karnataka appellate ruling report](https://www.patronaccounting.com/case-laws/aaar/macro-media-digital-imaging-pvt-ltd-5-2020-21-dated-28-09-2020)
- [Delivery of Books Act text](https://tilakmarg.com/acts/delivery-of-books-and-newspapers-public-libraries-act-1954/)
- [Chambers: plastic EPR](https://chambers.com/articles/an-overview-of-extended-producer-responsibility-for-plastic-waste-management)
- [Draft paper, glass and metal EPR rules](https://thepulpandpapertimes.com/news/epr-rules-2242)
- [MSMED amendment commencement](https://teamleaseregtech.com/updates/article/60351/ministry-of-msme-commencement-of-provisions-of-the-msmed-amendment-act/)
- [PrintWeek on paper prices](https://www.printweek.in/news/aifmp-condemns-hike-in-paper-prices-seeks-intervention-54285?amp=1)
