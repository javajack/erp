---
title: "Government contractors and suppliers"
description: "Sector pack for small contractors and suppliers to government departments, local bodies and public sector undertakings, including sellers on the Government e-Marketplace."
sidebar:
  order: 32
---

[pack] SEC-GVC requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: assets and projects]. Apply the [layer map](/product/layer-map/) across channels.

[Build guide and acceptance tests](/sectors/deep-dives/government-contractors-and-suppliers/)

This page specifies the sector pack for businesses whose customer is the government. A sector pack is configuration over optional modules and the shared finance core: it never changes the kernel. The law is stated as on 28 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. A government contract is also a contract: where the tender or agreement says something different from the model clauses quoted here, the contract terms are what the [core] document records.

Terms used on this page:

| Term | Meaning |
|---|---|
| GeM | Government e-Marketplace, the government's online buying portal |
| Bid security or EMD | Earnest money deposit given with a bid |
| Performance security | A guarantee or deposit given after award, for due performance |
| Security deposit or retention | Money held back from each bill until the contract's release date |
| RA bill | Running account bill: an interim bill for work done to date |
| Measurement book | The record of measured quantities on which a works bill rests |
| DLP | Defect liability period, during which the contractor repairs defects at its own cost |
| Mobilisation advance | Money paid early to start work, recovered from later bills |
| GST TDS | Tax a government deductor withholds under section 51 of the CGST Act |
| MSE | Micro or small enterprise, registered on the Udyam portal |
| TReDS | Trade Receivables Discounting System, an RBI-regulated platform to finance invoices |
| Payment advice | The department's statement of the gross bill, each deduction and the net paid |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Civil or electrical works contractor | Proprietor or firm, several sites | Site supervisor and one accountant | Monthly | RA bills, measurements, retention, cess, royalty, price variation |
| Goods supplier on GeM or by tender | Trader or small manufacturer | Owner or accountant | Monthly | Bid security, acceptance certificate, short contractual payment dates |
| Service contractor (manpower, maintenance, transport, IT support) | Firm or company, staff posted at offices | Accounts team | Monthly | Monthly bills, attendance support, statutory dues of staff, exemption questions |
| Small manufacturer supplying public sector undertakings | Single unit | In-house accountant | Weekly to monthly | MSE benefits, TReDS, delayed payment claims |
| Sub-contractor to a government contractor | Small gang or firm | Owner | Quarterly | Customer is private, though rates and exemptions can follow the main contract |

Construction businesses with their own projects are in [construction and real estate](/sectors/construction-and-real-estate/). This pack adds what a government customer changes.

## How money moves

~~~mermaid
flowchart TD
  T["Tender or GeM bid"] --> E["Tender fee and bid security"]
  E --> A["Award and performance security"]
  A --> M["Mobilisation advance"]
  A --> W["Work done or goods delivered"]
  W --> B["Measurement or acceptance certificate"]
  B --> I["RA bill and tax invoice"]
  I --> P["Payment advice with deductions"]
  P --> C["Match tax credits and deposits"]
  C --> F["Final bill and completion"]
  F --> R["Defect period then release of security"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Tender fee and bid security | Tender notice, bank challan or guarantee | Each bid | Owner or tender clerk |
| Performance security | Award letter, bank guarantee or deposit receipt | Each award | Accountant |
| Mobilisation advance | Sanction letter, receipt voucher | Once or in instalments | Accountant |
| Measurement | Measurement book or electronic record (`S-GVC-022`) | Per bill | Site engineer |
| RA bill and tax invoice | Measured quantities and agreement rates | Monthly or by stage | Accountant |
| Goods acceptance | Consignee receipt and acceptance certificate (`S-GVC-014`) | Each consignment | Buyer's consignee |
| Payment with deductions | Payment advice | Each payment | Department; accountant records |
| Tax credit acceptance | TDS and TCS credit received statement (`S-GVC-035`) | Monthly | Accountant |
| Income tax credit match | Annual tax statement, Form 168 (`02-009`, `02-108`) | Quarterly | Accountant |
| Price variation claim | Index values and formula | Quarterly or per contract | Contractor and accountant |
| Release of security | Completion certificate, end of defect period | Per contract | Owner follows up |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Customer (government office) | Kind (central, state, local body, public sector undertaking); GSTIN, including a deduction-only registration; tax deduction account number; drawing and disbursing officer and paying authority; TReDS onboarding |
| Contract or work order | Tender and agreement numbers; tendered amount; taxable contract value; start, stipulated and actual completion dates; DLP length; security deposit rate and cap; performance security rate and validity; mobilisation advance terms; price variation clause and base indices; liquidated damages terms; cess and royalty applicability; payment period |
| Bill of quantities item | Agreement item number, unit, agreed quantity and rate, HSN or SAC |
| Security instrument | Type (bid security, performance security, security deposit, advance guarantee); form (bank guarantee, deposit receipt, insurance surety bond, cash, declaration); number, issuer, amount, expiry, margin money, release condition |
| Own business | Udyam number and class (`02-207`); e-invoice applicability; construction worker welfare board, provident fund and state insurance registrations |

### Documents and what must print

| Document | When | Must print or carry |
|---|---|---|
| RA bill (claim) | Work measured | Contract and agreement numbers, bill serial, item-wise previous, current and total quantity, rates, amounts, expected recoveries; it is a claim, not a tax invoice (design assumption) |
| Tax invoice | Goods delivered or service invoice date reached | Rule 46 particulars (`01-064`); government GSTIN as recipient; e-invoice where applicable (`S-GVC-037`) |
| Receipt voucher | Advance received | Advance particulars and tax |
| Delivery challan | Own goods or plant moved to site | Rule 55 particulars (`01-068`) |
| Credit note | Quantity reduced after invoice, downward price variation | Link to the original invoice (`01-069`) |
| Bid securing declaration | Where the buyer asks for it instead of money (`S-GVC-004`) | Buyer's format |
| GSTR-7A | Issued from the deductor's return (`S-GVC-034`) | Stored against the payment |

## Accounting treatment

### Chart-of-accounts overlay

The pack enables the Construction overlay in [chart of accounts](/core/chart-of-accounts/) for works contractors and adds:

| Account | Core group | Note |
|---|---|---|
| Contract receivables | Receivables | By contract and bill |
| Security deposit and retention receivable | Other assets | Current or non-current by expected release date |
| Bid security and tender deposits | Other assets | One open item per bid |
| Deposit receipts under lien and margin money | Bank and deposits | Not free cash |
| GST TDS receivable | Tax assets | Until accepted into the electronic cash ledger |
| GST cash ledger | Tax assets | Existing role |
| Income tax deducted at source receivable | Tax assets | By deductor and tax year |
| Royalty deposit recoverable | Other assets | Recovered against a clearance certificate |
| Unbilled contract revenue | Current assets | Work done, not yet billable |
| Output GST on advances | Tax liability | Part of output GST, with no separate balance. Track the advance share for application under `J013` and `J014` |
| Mobilisation and secured advances | Liabilities | By contract |
| Sub-contractor retention payable | Liabilities | Money the contractor holds back in turn |
| Contract, supply and service revenue; price variation | Income | By contract |
| Delayed payment interest received | Other income | |
| Construction worker welfare cess, royalty | Direct costs | By contract |
| Tender fees, guarantee commission, discounting charges, liquidated damages, forfeited deposits, advance interest | Expenses | |

Guarantees issued by a bank are not ledger balances. They sit in the instrument register and are reported as contingent exposure. The margin and commission are ledger entries.

### Stock and revenue norms

- Where Accounting Standard 7 applies and the outcome can be estimated reliably, contract revenue follows the stage of completion (`04-055`). An expected loss on a contract is charged at once (`04-056`). Under Ind AS, recognition follows performance obligations (`04-108`).
- A supplier of goods recognises revenue when the goods are transferred. The acceptance certificate governs payment; whether it also governs revenue depends on the contract terms.
- Retention leaves earned revenue intact. Separate unconditional amounts due later from rights still conditional on performance. Keep the latter in contract assets until `J021` in the [catalogue](/core/posting-rule-catalogue/).
- Materials at site remain stock until used.

### Dimensions and cost centres

Contract, work site, customer office, bill number, tender and, where the contractor sublets, sub-contractor.

### Worked journals

Amounts are illustrations. The contract is an intra-state works contract of ₹50,00,000 before tax at 18% (`S-GVC-039`), and the contractor is a firm. What a department deducts, and on what base, comes from its payment advice.

**J1. Tender fee ₹1,000 and bid security ₹50,000 paid.**

| Account | Debit | Credit |
|---|---|---|
| Tender fees | ₹1,000 | |
| Bid security deposits | ₹50,000 | |
| Bank | | ₹51,000 |
| **Total** | **₹51,000** | **₹51,000** |

**J2. Performance security** of ₹2,50,000 (5%, `S-GVC-018`) as a deposit receipt under lien, and a separate bank commission of ₹5,000 plus 18%.

| Account | Debit | Credit |
|---|---|---|
| Deposit receipts under lien | ₹2,50,000 | |
| Guarantee commission | ₹5,000 | |
| Input CGST | ₹450 | |
| Input SGST | ₹450 | |
| Bank | | ₹2,55,900 |
| **Total** | **₹2,55,900** | **₹2,55,900** |

**J3. Mobilisation advance** of ₹4,72,000, which includes tax on ₹4,00,000. The department deducts GST TDS and income tax at 2% each on ₹4,00,000.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹4,56,000 | |
| GST TDS receivable | ₹8,000 | |
| Income tax deducted receivable | ₹8,000 | |
| Mobilisation advance (tax portion under `J013`) | ₹72,000 | |
| Mobilisation advance | | ₹4,72,000 |
| Output CGST | | ₹36,000 |
| Output SGST | | ₹36,000 |
| **Total** | **₹5,44,000** | **₹5,44,000** |

**J4. First RA bill invoiced**, work value ₹10,00,000 plus 18%. A quarter of the advance (₹1,18,000, tax included) is to be recovered from it, with the matching tax adjusted on application in J5. Assume no prior recognition for this bill.

| Account | Debit | Credit |
|---|---|---|
| Contract receivables | ₹11,80,000 | |
| Contract revenue | | ₹10,00,000 |
| Output CGST | | ₹90,000 |
| Output SGST | | ₹90,000 |
| **Total** | **₹11,80,000** | **₹11,80,000** |

**J5. Payment advice for that bill.** GST TDS and income tax at 2% on ₹9,00,000 (the part not already subjected on the advance), cess at 1% of ₹10,00,000, security deposit ₹25,000, advance recovery ₹1,18,000, advance interest ₹9,440 (8% on ₹4,72,000 for three months, `S-GVC-026`) and royalty ₹15,000.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹9,66,560 | |
| GST TDS receivable | ₹18,000 | |
| Income tax deducted receivable | ₹18,000 | |
| Construction worker welfare cess | ₹10,000 | |
| Security deposit and retention receivable | ₹25,000 | |
| Mobilisation advance (net under `J014`) | ₹1,00,000 | |
| Output CGST (advance applied) | ₹9,000 | |
| Output SGST (advance applied) | ₹9,000 | |
| Interest on mobilisation advance | ₹9,440 | |
| Royalty deposit recoverable | ₹15,000 | |
| Contract receivables | | ₹11,80,000 |
| **Total** | **₹11,80,000** | **₹11,80,000** |

The combined settlement includes one application of ₹1,18,000. The net liability left is ₹3,00,000 with ₹54,000 of prior tax still to apply.

**J6. GST TDS accepted** in the credit statement and filed (`S-GVC-035`).

| Account | Debit | Credit |
|---|---|---|
| GST cash ledger | ₹26,000 | |
| GST TDS receivable | | ₹26,000 |

**J7. Royalty clearance certificate produced** and the deposit refunded (`S-GVC-030`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹15,000 | |
| Royalty deposit recoverable | | ₹15,000 |

If no certificate is produced and the department remits the amount, debit Royalty and credit Royalty deposit recoverable instead.

**J8. Price variation allowed** of ₹50,000 plus 18%, billed by a supplementary invoice.

| Account | Debit | Credit |
|---|---|---|
| Contract receivables | ₹59,000 | |
| Price variation revenue | | ₹50,000 |
| Output CGST | | ₹4,500 |
| Output SGST | | ₹4,500 |
| **Total** | **₹59,000** | **₹59,000** |

**J9. Liquidated damages** of ₹30,000 adjusted by the department for delay. No GST credit note arises because damages are not a supply and do not change the value billed (`S-GVC-044`).

| Account | Debit | Credit |
|---|---|---|
| Liquidated damages | ₹30,000 | |
| Contract receivables | | ₹30,000 |

**J10. Year-end work done but not billable** of ₹3,00,000.

| Account | Debit | Credit |
|---|---|---|
| Unbilled contract revenue | ₹3,00,000 | |
| Contract revenue | | ₹3,00,000 |

**J11. Invoice of ₹5,90,000 financed on TReDS** without recourse (`10-209`), with a charge of ₹8,000 borne by the supplier in this example.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹5,82,000 | |
| Discounting charges | ₹8,000 | |
| Contract receivables | | ₹5,90,000 |
| **Total** | **₹5,90,000** | **₹5,90,000** |

**J12. Delayed payment interest of ₹4,000 received with GST at 18%**, recorded when received (design decision: an unagreed claim is not booked as income). GST on the interest falls due on the date it is received `S-LGS-063`, at the rate of the works that were paid late, on a debit note. If the payer adds no tax, the pack proposes to treat the sum as including it.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹4,720 | |
| Delayed payment interest received | | ₹4,000 |
| Output CGST | | ₹360 |
| Output SGST | | ₹360 |

**J13. Bid security forfeited.** No GST arises, because forfeited earnest money is not payment for a supply `S-LGS-070`.

| Account | Debit | Credit |
|---|---|---|
| Forfeited deposits | ₹50,000 | |
| Bid security deposits | | ₹50,000 |

**J14. Security deposit released** after the defect period.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹25,000 | |
| Security deposit and retention receivable | | ₹25,000 |

## GST

### Classification and rates

| Supply | Treatment on 28 December 2026 | Parameter |
|---|---|---|
| Composite works contract | Service; 18% total (`11-017`, `11-018`, `S-GVC-039`) | gst.rate by SAC and date |
| Government earthwork, its sub-contracts and specified offshore works | 18% from 22 September 2025 (`S-GVC-038`) | gst.rate |
| Pure services to the Central or State Government or a local authority for Panchayat or municipal functions | Exempt (`S-GVC-040`) | gst.exemption |
| Composite supply to them for those functions with goods not above 25% of value | Exempt (`S-GVC-041`) | gst.exemption.goods_share_max |
| Goods | Rate by HSN | gst.rate by HSN and date |

The exemption entries as read name governments and local authorities. A governmental authority or government entity has been outside them as a buyer since 1 January 2022 `S-LGS-110`; entry 3B later restored a short list of services to a governmental authority, which the pack loads as a dated row. A public sector undertaking is not in the entries, so the pack does not apply these exemptions to an undertaking without the user's decision.

Composition: a works contract is a service. A service supplier outside the main scheme may use the composition option only with turnover up to ₹50 lakh, no inter-State supply and no supply through a tax-collecting operator `S-LGS-103`. The pack shows this test when a small contractor's registration is set up.

### Time of supply and invoices

For a continuous supply of services the invoice is due by the contract's payment date, else at receipt, or by completion of the event to which payment is linked (`S-GVC-042`). Time of supply is the earlier of the invoice (if issued in time) and receipt (`S-GVC-043`). If the invoice is not issued in time, the date of providing the service takes the invoice's place (`S-GVC-043`). So an advance for works carries tax when received, and measured but uncertified work needs a check against the contract's billing event. Retention does not reduce the value invoiced; the pack invoices the full value (design decision).

A government body registered only to deduct tax is a registered person, so a supplier above the e-invoicing threshold issues e-invoices to it (`S-GVC-037`); the threshold is above ₹5 crore turnover (parameter gst.einvoice.threshold, `01-084`). An invoice that had to be an e-invoice and was issued any other way is not treated as an invoice (`S-GVC-060`).

### Tax deducted by the government buyer

- The deductor takes 1% central and 1% State tax where the taxable value under one contract exceeds ₹2,50,000 (parameters gst.tds.rate and gst.tds.contract_threshold, `S-GVC-031`). Between States it is 2% integrated tax (`01-268`).
- The base excludes GST. No deduction applies where the supplier's location and the place of supply are in a State other than the recipient's State of registration (`S-GVC-032`).
- The deductor files GSTR-7 by the 10th of the next month (`S-GVC-036`), now with invoice-level detail (`01-345`).
- The supplier accepts or rejects each record. The cash ledger is credited only after the statement is filed (`S-GVC-033`, `S-GVC-035`). A rejected record goes back to the deductor (`S-GVC-035`).

Section 51 reaches government departments, local authorities, government agencies and other persons as notified (`S-GVC-031`, `S-GVC-066`), which includes public sector undertakings (`S-GVC-037`). [core] The tax engine takes deductor status from the customer master and the payment advice, not from the customer's name. Since 10 October 2024 a registered buyer of listed scrap from a registered seller also deducts, and the list grew on 1 November 2026 `S-LGS-007`; this matters to a contractor that sells site scrap.

Tax on a bill stays due by the return date even if the department's GST TDS has not yet reached the cash ledger. The pack shows the shortfall to be paid in cash and warns that late payment carries interest `S-GVC-065`.

### Input credit, returns and price changes

- The block on works contract input credit concerns the recipient's immovable property; a contractor supplying works contracts is in the business that the exception is for (`01-216`).
- Where one registration has both exempt and taxable work, apportionment of input credit follows the core tax pack.
- Outward invoices to government GSTINs go to the registered-recipient tables of GSTR-1 and to table 3.1(a) of GSTR-3B; exempt work goes to 3.1(c) (`01-388`). GST TDS is not netted from turnover.
- On GeM, a GST rate change between bid end date and the delivery date is for the buyer on a documented claim. For direct purchase and L-1 purchase the window starts at the date of award. No increase is allowed in a period extended with liquidated damages, but the buyer still takes the benefit of a rate cut in that period (`S-GVC-016`). GeM offer prices include all taxes (`S-GVC-061`).
- A credit note, for example for a downward price variation, reduces output tax only if declared by 30 November after the financial year of the supply, or the annual return date if earlier, and subject to the other conditions of section 34 (parameter gst.credit_note.cutoff, `S-GVC-059`). After that the credit note is still recorded, without a tax reduction.

## Income tax and other levies

| Levy or rule | What applies |
|---|---|
| Tax deducted on works and labour contracts | Section 393(1), table 6(i) (old 194C): 1% for an individual or Hindu undivided family contractor, 2% for others, above ₹30,000 for one sum or ₹1,00,000 in the year (`02-038`). Parameters it.tds.contract.rate and .threshold |
| Professional or technical services | Table 6(iii) (old 194J), 2% or 10% by nature, threshold ₹50,000 (`02-040`) |
| GST shown separately | Left out of the base for services (`11-064`, `S-LIT-004`). That circular continues under the 2025 Act so far as it is not inconsistent (`S-LIT-002`). A bill that does not show GST separately is deducted on the whole amount |
| Retention | Tax is deducted when the full bill is credited, even to a retention account (`S-LIT-012`), and not again on release. The retained sum is part of contract revenue under the percentage of completion method, whatever its release date (`S-LIT-001`) |
| Delayed payment interest | Business income in the default mapping. When a disputed claim becomes taxable is for the accountant; the pack books it on receipt and warns at year end if a claim is agreed but unpaid |
| Purchase of goods by a large business buyer | 0.1% above ₹50 lakh (`02-043`) may apply to some buyers |
| Credit for tax deducted | Matched to Form 168 for tax year 2026-27 onwards (`02-009`) |
| Presumptive taxation | Section 58 (old 44AD) is open to resident individuals, Hindu undivided families and firms other than limited liability partnerships, up to ₹2 crore, or ₹3 crore with cash receipts not above 5% (`02-126`) |
| Tax audit | Business turnover above ₹1 crore, or ₹10 crore where cash receipts and payments are each within 5% (`02-130`) |
| Cash | Payments above ₹10,000 per payee per day in non-qualifying modes are disallowed, ₹35,000 for goods carriages (`02-139`); receipts of ₹2 lakh or more in cash are restricted (`02-137`) |

**Construction worker welfare cess.** The rate is 1% of construction cost (parameter cess.construction.rate, notification of 8 May 2026, `S-GVC-045`), within the statutory band of 1% to 2%, excluding land (`S-GVC-046`). On government and public sector work the government or undertaking deducts it from the bills it pays and deposits it with the State welfare board within 30 days (`S-GVC-046`, `S-GVC-047`, `S-GVC-057`). The employer for a work also files information within 60 days of starting it and a return within 60 days of completing it (`S-GVC-057`).

**Royalty.** Royalty on minor minerals is a State matter. In one State's model clause the department deducts it where no clearance certificate is produced and refunds it on production (`S-GVC-030`). Each State's rule is configuration.

## Licences, registers and regulators

| Item | What it changes in the software |
|---|---|
| Labour licence, provident fund, state insurance and welfare board registrations | Under the CPWD clause no running bill is paid until the applicable ones are submitted (`S-GVC-023`) |
| Contract labour licence | Needed where fifty or more contract workers were engaged on any day of the preceding twelve months (`S-SVC-024`, `S-SVC-025`). It lasts five years for a stated number of workers, and more workers need an amendment and further deposit (`S-MPW-022`). The pack holds number, worker limit, deposit and expiry, and warns as the head-count nears fifty or the limit |
| Construction cess forms | Form XV within 60 days of starting work and Form XVIII within 60 days of completion, where the business is the employer (`S-GVC-057`) |
| Measurement book | Contract register of quantities; corrections are by new entries (`S-GVC-022`) |
| Udyam registration | Unlocks MSE benefits and the delayed payment remedy; verify on the official portal (`02-212`) |
| Security instrument register | Expiry, extension and release of every guarantee and deposit |
| Contract register | Completion, extension of time, DLP and release dates |

**Bid and performance security.** Central rules put bid security for goods at 2% to 5% of estimated value (`S-GVC-001`), exempt micro and small enterprises and recognised start-ups (`S-GVC-002`), allow a declaration instead (`S-GVC-004`), and want unsuccessful bidders refunded by the 30th day after award (`S-GVC-003`). Performance security is 3% to 5% for goods and services (`S-GVC-005`), and performance security plus retention is 3% to 10% for works (`S-GVC-006`). On GeM the recommended bid security is 1%, within 0.5% to 5% (`S-GVC-009`); micro and small enterprises that make the product or provide the service may claim exemption (`S-GVC-010`); performance security is up to 5% (`S-GVC-011`), payment waits for it (`S-GVC-012`) and it is returned within 30 days of completion of obligations (`S-GVC-013`). The central procurement policy also gives registered micro and small enterprises free tender documents and exemption from earnest money for goods and services. Traders, distributors, sole agents and works contracts are outside that policy (`S-GVC-017`), and one High Court has held the same for works contracts (`S-GVC-064`), so a works contractor or trader must not rely on the MSE exemption unless the tender itself grants one. The policy gives no exemption from performance security (`S-GVC-017`). On GeM the performance security is due within 15 days of award (`S-GVC-056`). State buyers may follow their own rules.

**CPWD model terms**, used as the works template: performance guarantee 5% (`S-GVC-018`); security deposit 2.5% from each bill (`S-GVC-019`); no interim payment on works up to ₹20 lakh (`S-GVC-020`); at least 75% of a bill within 10 working days and the rest within 28, with 5% interest after 45 days (`S-GVC-021`); final bill within three months of completion or one month of the certificate (`S-GVC-024`); deposit held for twelve months after completion, six for small works other than roads (`S-GVC-025`); mobilisation advance at 8% interest (`S-GVC-026`) recovered between 10% and 80% of work (`S-GVC-027`); price adjustment both ways under clause 10CC (`S-GVC-028`), or for statutory changes under clause 10C (`S-GVC-029`).

**Delayed payment.** A buyer must pay a micro or small supplier by the agreed date, not beyond 45 days from acceptance (`S-GVC-048`); with no agreement, the appointed day follows 15 days after acceptance (`S-GVC-052`). Late payment carries compound interest with monthly rests at three times the bank rate (`S-GVC-049`). The supplier may go to the Facilitation Council, which is to decide within ninety days (`S-GVC-050`); a buyer challenging the award deposits 75% first (`S-GVC-051`). Retail and wholesale traders may register on Udyam only for priority sector lending, so the pack does not treat a trading supply as carrying these remedies (`S-GVC-058`).

**Works contracts are disputed.** High Courts differ on whether the MSMED remedy covers a composite works contract, and the Supreme Court has not settled it (`S-GVC-062`, `S-GVC-063`). For a works contract the pack therefore computes interest on the contract's own terms by default. A user may ask for the statutory working as well, and it is printed with a warning that the claim is disputed.

Central public sector enterprises must settle invoices of micro, small and medium enterprises, medium included, through TReDS (`02-299`, `08-268`), and States may notify their own bodies (`S-GVC-053`). The 2026 amendment is in force in stages (`S-GVC-054`). TReDS platforms must confirm that the seller is an MSME (`S-GVC-055`).

## Branches, chains and franchises

There is no franchise model. The multi-location forms are branch registrations in other States where work is done, joint ventures and consortia that bid together, and sub-contracting. A site under another State's registration is a branch; transfers follow [organisation patterns](/multi-entity/patterns/). A joint venture with its own PAN is a separate entity with its own books. Sub-contractor bills carry their own retention, tax deduction and measurements, mirrored on the payable side.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Contract position | Value, billed, received, deducted and balance by contract | Weekly |
| Deduction reconciliation | Do advices, books, Form 168 and the GST credit statement agree? | Monthly |
| Money held by government | Retention, deposits and royalty by release date | Monthly |
| Instrument expiry | Which guarantees need extension or return? | Weekly |
| Advance recovery | How much advance is unrecovered, with interest? | Each bill |
| Receivable ageing with statutory dates | What is past the contract date and the 45-day limit? | Weekly |
| Contract profit | Revenue against materials, labour, sub-contract, cess and financing | Monthly |
| Unbilled work | What is measured or done but not invoiced? | Month end |
| Tender register | Bids open, bid money locked, win rate | Weekly |

## Pain points and tools in use today

- A supplier reported delayed payment alongside a performance guarantee `D-GVC-001`. One government-sector user saw withholding before receipt `D-GVC-004`. These individual accounts give no frequency estimate.
- One State contract clause shows royalty held back until a certificate is produced (`S-GVC-030`).
- Contract bodies run their own portals for measurements, such as the CPWD electronic measurement book (`S-GVC-022`).
- GeM generates the acceptance and payment trail for its own orders (`S-GVC-014`, `S-GVC-015`). No import from GeM or a departmental portal has been verified.
- Auditor judgement on 28 December 2026, not researched: GST is paid on a bill months before the department pays it, and nobody has one figure for the cash locked (SEC-GVC-R-051); site cash is spent by supervisors with few bills and reaches the books late (SEC-GVC-R-052).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Government contract overlay | [core] · sector configuration | Chart overlay | Day one |
| Contract, instrument and office masters | [core] · sector configuration | Field definitions | Day one |
| RA bill from measurements | [module: assets and projects] · sector configuration | Document template | Day one |
| Payment advice with deductions | [core] · sector configuration | Deduction mapping | Day one |
| GST TDS and income tax credit matching | [core] · India statutory pack, sector configuration | Report | Day one |
| Security, deposit and retention tracking | [core] · sector configuration | Register | Day one |
| Deductor, cess and rate values | [core] · India statutory pack | Rule-pack parameter | Day one |
| Delayed payment dates and interest working | [core] · sector configuration | Report | Next |
| Price variation calculator | [core] · sector configuration | Report | Next |
| Tender register and reminders | [core] · sector configuration | Register | Next |
| GeM, TReDS and portal imports | [core] · sector configuration | File map | Later |
| Agent skill: read a payment advice and propose the entry | [core] · sector configuration | Job template | Next |

## Requirements

Checks use the levels of the [flexibility principle](/product/flexibility-principle/): off, inform, warn, ask for a reason, ask for approval, stop. An entity may raise any level. Every override is recorded with who, when, the message and the reason, and is shown on the exception list.

### Contracts and tenders

| Id | Requirement | Basis |
|---|---|---|
| SEC-GVC-R-001 | A contract record must hold the fields listed under Masters; a missing term must not stop billing and must raise an exception. | Design decision: rule F6 |
| SEC-GVC-R-002 | Each tender must record fee, bid security, mode (money, guarantee, declaration or exemption) and result. | `S-GVC-001`, `S-GVC-004` |
| SEC-GVC-R-003 | Where the user records a bid security for a tender that the business could claim exemption from, the check level is inform. As an MSE this means a goods or services tender that is not a works contract, supplied as maker or service provider and not as a trader; a recognised start-up is tested separately. [India] | `S-GVC-002`, `S-GVC-010`, `S-GVC-017` |
| SEC-GVC-R-004 | An exemption claim must record the Udyam or start-up certificate used; a claim with none on file is a check at level warn. [India] | `S-GVC-010`, `S-GVC-017` |
| SEC-GVC-R-005 | A refund of bid security not received by the parameter date after award must appear on the follow-up list. | `S-GVC-003` |
| SEC-GVC-R-006 | Each security instrument must carry amount, expiry and release condition, with a reminder before expiry set by the entity (default 30 days). | `S-GVC-007`; Design decision: the default is a setting |
| SEC-GVC-R-007 | A contract end date or extension later than a guarantee's expiry is a check at level warn. | `S-GVC-007` |
| SEC-GVC-R-008 | Bank guarantees must appear in the register and the contingent exposure report, never as a ledger balance; margin, deposit and commission must post. | Design decision: a guarantee is not a transfer of money |
| SEC-GVC-R-009 | Release of a deposit must close its open item; a forfeiture must post to expense with the department's order attached where available. | Design decision: traceability |

### Billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-GVC-R-010 | An RA bill must show agreed, previous, current and cumulative quantity and value for each item, with the current value equal to cumulative less previous. | `S-GVC-022` |
| SEC-GVC-R-011 | Cumulative quantity above agreed quantity is a check at level ask for a reason, and the excess is marked as a deviation item. | Design decision: deviations need authority under the contract |
| SEC-GVC-R-012 | A posted bill must be corrected by a later bill, credit note or reversal. This is the firm rule that posted history is not edited. | Design decision: firm point 2 |
| SEC-GVC-R-013 | The RA claim and the tax invoice must be linked but separately numbered, and the certified value may differ from the claimed value with the difference shown. | Design decision: certification is the department's act |
| SEC-GVC-R-014 | The invoice due date must be worked out from the contract's payment date or billing event; work past that point without an invoice is a check at level warn. [India] | `S-GVC-042`, `S-GVC-043` |
| SEC-GVC-R-015 | An advance must create a receipt voucher and tax on advance for services, and each later invoice must adjust it in proportion without double tax. [India] | `S-GVC-043` |
| SEC-GVC-R-016 | An e-invoice must be generated for government recipients with a GSTIN where the business is above the parameter threshold. Issuing without a reference number then is a check at level ask for a reason, saying that the document is not treated as a tax invoice. The number is never invented (firm point 4). [India] | `S-GVC-037`, `S-GVC-060`, `01-084` |
| SEC-GVC-R-017 | The rate and any exemption must come from dated parameters; choosing an exemption for a customer that is not a government or local authority, or for a works contract, is a check at level ask for a reason. [India] | `S-GVC-038`, `S-GVC-039`, `S-GVC-040`, `S-GVC-041` |
| SEC-GVC-R-018 | For a composite supply claimed as exempt, goods value as a share of the total must be shown; above the parameter the tax engine must not select the exemption, and a user choosing it is a check at level ask for a reason, saying it is not available. [India] | `S-GVC-041` |

### Payment advice and deductions

| Id | Requirement | Basis |
|---|---|---|
| SEC-GVC-R-019 | A payment advice must be entered as gross, each deduction by type, and net; the net must equal gross less deductions. Warn on a difference. Leave the unexplained share open by default. Offer unassigned postings for the difference only by explicit choice with a reason and an exception. | Design decision: firm point 1 and rule F6 |
| SEC-GVC-R-020 | The deduction types must include GST TDS, income tax, security deposit, advance recovery, advance interest, cess, royalty, liquidated damages, other recovery and a free type. | `S-GVC-019`, `S-GVC-026`, `S-GVC-030`, `S-GVC-044`, `S-GVC-047` |
| SEC-GVC-R-021 | The expected deduction must be computed from parameters and shown beside the actual; a difference beyond rounding is a check at level warn. The actual is what posts. | Design decision: the department's advice is the fact |
| SEC-GVC-R-022 | Expected GST TDS must be worked at the parameter rate on taxable value only where the taxable contract value exceeds the threshold, excluding GST, with the State exception applied, rounded to the rupee as the advice shows. [India] | `S-GVC-031`, `S-GVC-032`, `01-268` |
| SEC-GVC-R-023 | Expected income tax must use the contractor's status and the single and yearly thresholds. [India] | `02-038`, `02-040` |
| SEC-GVC-R-024 | Track a security deduction by contract and expected release. Reuse any holdback already split on the bill. Recognise a dated receivable once unconditional and leave revenue intact. | `S-GVC-019`, `S-GVC-025` |
| SEC-GVC-R-025 | Advance recovery and interest must be tracked per advance, with a schedule built from the contract terms; recovery beyond the outstanding amount is a check at level warn, and the excess must be held as recoverable from the department, not applied to the advance again. | `S-GVC-026`, `S-GVC-027` |
| SEC-GVC-R-026 | A royalty deduction must be held as recoverable until the user records a certificate and refund, or remittance to the mining department. | `S-GVC-030` |
| SEC-GVC-R-027 | The same advice must not post twice for one payment reference; this is the firm rule that an event is counted once. An advice without a reference that matches another on deductor, date, bills and net amount is a check at level ask for a reason. | Design decision: firm point 5 |
| SEC-GVC-R-028 | A liquidated damages deduction must post to its own expense account and must not by itself create a GST credit note. [India] | `S-GVC-044` |
| SEC-GVC-R-029 | A running bill recorded as submitted before the required registrations are on file is a check at level warn, showing that payment may be withheld. [India] | `S-GVC-023` |
| SEC-GVC-R-030 | When a bill is recorded as submitted, or a month is closed, for a contract on which a statutory due for its workers for that period is not recorded (wage register, provident fund or state insurance payment), the system must raise a check at level ask for a reason that names the missing item and says who is exposed. [India] | Design decision: rule F10 |

### Tax credit reconciliation

| Id | Requirement | Basis |
|---|---|---|
| SEC-GVC-R-031 | GST TDS must stay in a receivable account until accepted and filed, then move to the cash ledger account. [India] | `S-GVC-033`, `S-GVC-035` |
| SEC-GVC-R-032 | [core] The tax engine must match portal records to advices by deductor, document number and amount, and list missing, extra and mismatched records. A matched record must attach to the receivable already booked from the advice and must not create a second one. [India] | `S-GVC-035`, `01-345` |
| SEC-GVC-R-033 | A rejection must be recorded with its reason, and the amount stays open against the deductor; no second receivable is created. [India] | `S-GVC-035` |
| SEC-GVC-R-034 | Income tax deducted must be matched to Form 168 by deductor and tax year; an unmatched amount stays open. A Form 168 record must not create a second receivable for a deduction already booked from an advice. [India] | `02-009`, `02-108` |
| SEC-GVC-R-035 | A GSTR-7A certificate must be attachable to its payment. [India] | `S-GVC-034` |
| SEC-GVC-R-036 | GST TDS must never reduce outward taxable value in the returns. [India] | `S-GVC-032`, `01-388` |

### Delayed payment and finance

| Id | Requirement | Basis |
|---|---|---|
| SEC-GVC-R-037 | For a micro or small supplier, other than on a retail or wholesale trading supply, each invoice must show the acceptance date, any written objection date, the agreed date and the statutory latest date, which an agreed date cannot push beyond the parameter days from acceptance. On a works contract the statutory date is shown as disputed. [India] | `S-GVC-048`, `S-GVC-052`, `S-GVC-058`, `S-GVC-063` |
| SEC-GVC-R-038 | The interest working must compound monthly at the parameter multiple of the dated bank rate and be produced as a claim statement, not posted as income. For a works contract the default working uses the contract's interest term, and the statutory working is optional and carries a warning that courts differ. [India] | `S-GVC-049`, `S-GVC-062`, `S-GVC-063`; Design decision: collection is uncertain |
| SEC-GVC-R-039 | [core] The report service must prepare the Facilitation Council file: contract, invoice, delivery and acceptance proof, reminders and working. It must not claim to file it. A file for a works contract opens with the warning that the Council's power over such contracts is disputed. [India] | `S-GVC-050`, `S-GVC-063` |
| SEC-GVC-R-040 | Financing on TReDS without recourse must close the receivable and post the charge; financing with recourse elsewhere must keep it open with a loan. | `10-209`; Design decision: recourse decides derecognition |
| SEC-GVC-R-041 | A micro, small or medium supplier's invoice on a central public sector customer that is not routed to TReDS must be marked for follow-up. [India] | `02-299`, `08-268`, `S-GVC-058` |

### Price variation, completion and reports

| Id | Requirement | Basis |
|---|---|---|
| SEC-GVC-R-042 | The price variation working must store base and current index values, their source and date, the clause and the signed result; a downward result must be offered as a credit note. Where the department also recovers that amount in a payment advice, the recovery must settle the credit note and must not be posted as a further deduction. | `S-GVC-028`, `S-GVC-029` |
| SEC-GVC-R-043 | A change in GST rate must be shown separately from a price variation claim. [India] | `S-GVC-029`, `S-GVC-016` |
| SEC-GVC-R-044 | Recording completion must set the defect period end and the expected release date of each retention from contract terms. | `S-GVC-025` |
| SEC-GVC-R-045 | Defect repair costs during the DLP must be coded to the contract; an estimate at completion may be provided if the entity chooses. | Design decision: matches cost to contract |
| SEC-GVC-R-046 | Year-end unbilled work must be proposed from measurements and reversed by the invoice; an expected loss must be proposed in full, and closing the period without posting it is a check at level ask for a reason. | `04-055`, `04-056` |
| SEC-GVC-R-047 | The reports listed above must filter by contract, customer office and period, and drill to the source entry. | Design decision: audit trail |
| SEC-GVC-R-048 | The cess, royalty and security rates used on a contract must be stored with the contract as dated values, so a later parameter change does not restate old bills. | Design decision: history is fixed |
| SEC-GVC-R-049 | A credit note dated or declared after the parameter cut-off must not reduce output tax; the note posts without tax, and a user choosing to reduce it is a check at level ask for a reason, saying the law does not allow it. [India] | `S-GVC-059` |
| SEC-GVC-R-050 | The same cess must not be charged to cost twice. A bill deduction for work whose cess the business has already paid must be held as recoverable until adjusted or refunded. [India] | `S-GVC-057`; Design decision: firm point 5 |
| SEC-GVC-R-051 | A statement by contract and customer office must show the cash locked with the government: bills unpaid with the GST already paid on them, retention, deposits and margin money, royalty held, and GST TDS and income tax deducted but not yet available as credit. Each line shows its age and the event that releases it. | Design decision: auditor judgement, not researched; tax is paid on the invoice long before the department pays |
| SEC-GVC-R-052 | Each site must be able to run an imprest: cash given to a supervisor, expenses claimed against it with or without a bill, and the balance in hand. A claim with no bill posts with an exception. A cash payment to one payee in a day above the parameter limit is a check at level warn that says the expense is not deductible. A labour payment names the contract and the muster or wage sheet it relates to. [India] | `02-139`; Design decision: auditor judgement, not researched; site cash is where contract cost goes missing |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | The department pays ₹9,66,560 with no advice | Post the receipt on account against the customer; raise an exception; do not guess the deductions |
| 2 | GST TDS appears on the portal for a bill not in the books | Do not accept by default; hold as unmatched and ask; if wrong, reject with reason |
| 3 | The contract is below ₹2,50,000 but GST was deducted | Record it as deducted; accept if the deductor reported it and the user confirms; warn |
| 4 | A variation order takes the contract over ₹2,50,000 midway | Recompute the expectation from the revised value; the advice governs what posts |
| 5 | Work certified at less than claimed | Invoice or credit note for the difference according to what was already invoiced; keep the disputed quantity as a claim memo |
| 6 | Rate changed between work and invoice | Apply the time of supply rules from dated parameters; show the split (`S-GVC-043`) |
| 7 | A guarantee expires while the DLP is running | Warn; record extension or the deduction the department makes |
| 8 | The department invokes a performance security held as a deposit receipt | Debit the loss or disputed recovery, credit the deposit; keep a claim memo if disputed |
| 9 | A final bill recovers an earlier over-payment | Credit note if value was over-billed; otherwise settle the advance or excess receipt |
| 10 | Retention released five years later, after the books moved to the platform | Opening open item per contract with its original tax year, so the release matches |
| 11 | A sub-contractor's retention is payable but the department has not released ours | Show both sides by their own contract terms; no automatic back-to-back |
| 12 | Price indices fall below base | Negative variation posts as a credit note (`S-GVC-028`); if the department deducts it from a bill, that deduction settles the note and is not posted again |
| 13 | TDS credit appears in a later tax year than the income | Keep the receivable open with both years; let the accountant choose the claim year |
| 14 | An undertaking pays after 45 days and offers to pay principal only if interest is waived | Record the waiver as the user's decision with reason; post no interest |
| 15 | The buyer rejects goods after e-invoice | Credit note or cancellation within the portal's limits; goods return challan; the books keep both entries |
| 16 | An advance's GST was paid but the contract is terminated and the advance refunded | Refund voucher, reverse the advance and the tax paid on it, subject to the return-adjustment rules |

## Not verified and open questions

- High Courts disagree on whether a works contractor may use the MSMED delayed payment remedy, and the Supreme Court has not decided (unsettled law).
- Later amendments to the CPWD 2023 terms, the works procurement manual and State works codes were not read, so the signed contract's own clauses are entered as contract terms (needs adviser).
- A tender or a State policy may still give works contractors or traders an exemption from earnest money, and the pack accepts it when the user records the clause (State-specific).
- Registration, returns and assessment for the construction worker cess follow each State welfare board's practice, and the pack posts the deduction the department's bill shows (State-specific).
- The base for the cess and the security deposit differs by contract, so each is a contract parameter that defaults to the value before GST (needs adviser).
- When delayed payment interest that a buyer disputes becomes taxable income is left to the accountant (needs adviser).
- The current RBI bank rate is a dated parameter to be loaded from the RBI site, and no interest working is produced until it is loaded (needs live access).

## Verification

Checked independently on 27 December 2026. Statutory claims (statute, rate, threshold, deadline, licence, register) re-opened: 46. Confirmed: 42. Corrected: 4. Unconfirmed: 0. The claims marked practice were also read.

Some confirmations rest on secondary or compiled copies only: the exemption entries (`S-GVC-040`, `S-GVC-041`), liquidated damages (`S-GVC-044`) and the cess rate (`S-GVC-045`).

Corrections that changed a figure or a rule:

- `S-GVC-016`: for GeM direct and L-1 purchase the GST change window runs from the date of award, and a rate cut goes to the buyer.
- `S-GVC-017`: the MSE earnest money exemption excludes traders, distributors, sole agents and works contracts.
- `S-GVC-039`: the works contract rate now rests on the residual item (xii); the item cited before had been omitted.
- `S-GVC-043`: time of supply also turns on the date of the service when the invoice is late.
- Outside the claims file: the TReDS routing duty of central public sector enterprises covers medium enterprises too.

Claims added: `S-GVC-056` to `S-GVC-061`. Requirements added: SEC-GVC-R-049 and SEC-GVC-R-050. All worked journals were added up and balance.

Reviewed on 28 December 2026: five claims added (`S-GVC-062` to `S-GVC-066`), section 51 re-read in the India Code text of the CGST Act, and J12 changed to carry GST on the interest. Source quality to keep in mind: the CPWD terms come from another body's tender file; the 1% cess notification was read in secondary sources; the Social Security (Central) Rules, 2026 in a reproduction; the TReDS Directions of 2026 in a professional note; the 2012 procurement Order through the Ministry FAQ and a court report; entry 3B of the exemption notification was not opened. The sizes, staffing and share of cash locked in deductions are common practice, not sourced.

## Sources

### Primary

- [CGST Act, 2017, India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [Orissa High Court on works contracts and the MSMED Act, October 2025](https://www.livelaw.in/pdf_upload/wpc-no20210-of-2025-indian-oil-corporation-ltd-626339.pdf)
- [Note on the High Court split over works contracts](https://legalogic.com/post/applicability-of-the-msmed-act-2006-to-works-contracts-a-critical-analysis-of-judicial-divergence)
- [General Financial Rules, updated to January 2026](https://doe.gov.in/files/acts_rules_documents/GFRupdatedupto31012026.pdf)
- [GeM General Terms and Conditions, version 1.29](https://fulfilment.gem.gov.in/contract/slafds?fileDownloadPath=SLA_UPLOAD_PATH%2F2026%2FAug%2FGEM_2026_B_7914811%2FCLM0014%2FGTC_MCC_2bae61ca-13cd-448a-88eb1787657776256_ONGCGVK113.pdf)
- [CPWD General Conditions of Contract 2023, tender copy](https://iitk.ac.in/iwd/file/2025/04-AC-EE-2025/GCC2023.pdf)
- [Chhattisgarh PWD contract clauses](https://pwd.cg.nic.in/Acts_Rules/Rules/Vol-II/Rules-2.13.pdf)
- [CGST Act, 2017](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)
- [CGST Rules consolidated to September 2021](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [CBIC procedure on GST TDS](https://cbic-gst.gov.in/pdf/SOP-TDS-AS-ON-18-February-2019.pdf)
- [Circular 198/10/2023-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-198.pdf)
- [Notification 15/2025-Central Tax (Rate), copy](https://accounts.iith.ac.in/pdf/GST/15-2025-CTR-eng1758171762.pdf)
- [GSTR-7 FAQ](https://tutorial.gst.gov.in/userguide/returns/GSTR7_FAQ.htm)
- [TDS and TCS credit received FAQ](https://tutorial.gst.gov.in/userguide/inputtaxcredit/faq_tds_and_tcs_credit_received.htm)
- [Ministry of MSME FAQ on the procurement policy](https://msmedi-chennai.gov.in/GARMS_Admin/basictools/images/FAQonPPPforMSEs.pdf)
- [Office Memorandum on retail and wholesale traders](https://udyamregistration.gov.in/docs/OM_regarding_inclusion_of_Traders02072021.pdf)
- [MSMED Act as amended, India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)

### Product documentation

- None relied on beyond the government portals above.

### Secondary

- [Public procurement policy for micro and small enterprises, presentation](https://rskr.irimee.in/sites/default/files/Make%20in%20India%20-Public%20Procurement%20Policy%20for%20MSE%202012.pdf)
- [Social Security (Central) Rules, 2026, reproduction](https://shramkanoon.com/codes/social-security-central-rules-2026)
- [Notification 11/2017-Central Tax (Rate), compiled copy](https://gstindiapathway.com/admin/uploads/1613238118S-09(1)-N-11-2017-CT%20(Rate)-.pdf)
- [Credit note time limit analysis](https://taxguru.in/goods-and-service-tax/analysis-amendment-section-34-2-cgst-act-2017-finance-bill-2025.html)
- [Construction worker cess analysis](https://www.taxmann.com/post/blog/analysis-bocw-cess-under-code-on-social-security)
- [Code on Social Security, section 100](https://www.advocatekhoj.com/library/bareacts/codeonsocialsecurity/100.php)
- [Labour cess guide](https://ahromlabs.com/construction/labour-cess)
- [Circular 178 summary](https://sabnavis.in/wp-content/uploads/2022/10/Summary-of-Circular-No.-178_10_2022-GST.pdf)
- [MSMED amendment commencement](https://www.legal500.com/intelligence/india/litigation-mediation-arbitration/msmed-amendment-new-facilitation-council-composition-in-force-from-15-december-mediation-and-recovery-provisions-still-await-notification)
- [TReDS Directions 2026 note](https://vinodkothari.com/2026/06/treds-master-directions-issued-by-rbi/)
- [Notification 12/2017, consolidated copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2012_2017-CENTRAL%20TAX%20(RATE)1724408407.pdf)
