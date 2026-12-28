---
title: "Real-estate brokers and channel partners"
description: "What the platform must do for property brokers, developers' channel partners, resale and leasing brokers and rental agents in India."
sidebar:
  order: 21
---

[pack] SEC-BRK requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Deal | One sale, resale or letting that the business is trying to close |
| Channel partner | A broker empanelled by a developer to sell its units |
| Sub-broker | Another broker who shares the fee on a deal |
| Slab | A brokerage rate that changes with the number or value of bookings |
| Clawback | Recovery of brokerage already billed or paid when a booking fails |
| Token money | A small sum a buyer or tenant pays to hold a property |
| Client money | Money received that belongs to someone else, such as a token or rent collected for a landlord |
| TDS | Tax deducted at source |
| RERA | The Real Estate (Regulation and Development) Act, 2016, and the State authority under it |
| PMLA | The Prevention of Money-laundering Act, 2002 |

## Who this covers

The size, structure and visit columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Channel partner for developers | Proprietor, firm or company with a sales team | Accounts executive | Monthly |
| Large channel partner or mandate firm | Company, several cities, many sub-brokers | In-house finance team | Continuous |
| Resale broker | One person or a small office | Owner or part-time clerk | Quarterly |
| Leasing broker, residential or commercial | Small office | Owner | Quarterly |
| Rental or property manager | Firm that collects rent and pays owners | Clerk | Monthly |

Under RERA a real estate agent includes anyone who introduces buyers and sellers of a plot, apartment or building for payment, including property dealers, brokers and middlemen (`S-BRK-001`).

## How money moves

~~~mermaid
flowchart TD
  L["Lead and client registration"] --> B["Booking, token or letting"]
  B --> M["Milestone reached"]
  M --> S["Brokerage sanction note"]
  S --> I["Tax invoice to developer, owner or buyer"]
  I --> R["Receipt net of TDS"]
  R --> P["Sub-broker and staff payouts"]
  B --> C["Client money held and paid over"]
  B --> X["Cancellation and clawback"]
  X --> I
  R --> T["TDS matched with annual statement"]
  I --> G["GSTR-1 and GSTR-3B"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Client registration with developer | Registration record with date | Per lead | Sales |
| Booking, token receipt | Booking form, receipt | As it happens | Sales, accounts |
| Brokerage sanctioned | Sanction note (`S-BRK-038`) | On milestone | Developer issues; accounts records |
| Brokerage billing | Tax invoice | Monthly or per milestone | Accounts |
| Collection net of TDS | Bank statement, payment advice | Weekly | Accounts |
| Sub-broker settlement | Sub-broker invoice or payout statement | On collection | Owner; approval if the entity sets it [decision SWEEP-SEC4-1] |
| Clawback | Developer's debit advice, credit note | On cancellation | Accounts |
| Rent collection and remittance | Rent demand, receipt, owner statement | Monthly | Rental desk |
| TDS statement match | Form 168 and Form 131 (`02-009`, `02-100`) | Quarterly | Accountant |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Developer (customer) | GSTIN and State, brokerage agreement, rate card and slabs, base definition, milestone, clawback window, payment days, TDS section | Billing and recovery |
| Project | RERA project registration number, State, property location, tower and unit list | Printing and place of supply |
| Entity | Agent RERA registration number per State, validity, competency certificate number where required | Printing and lapse warnings |
| Deal | Type (primary sale, resale, lease, management), property address and State, buyer, seller, consideration, stamp duty value, basic sale price, booking, agreement and registration dates, status | Base, TDS and clawback |
| Sub-broker | PAN, GSTIN or unregistered, RERA number, share rule | Payouts and tax |
| Client | PAN, resident or non-resident, KYC documents, beneficial owner, risk grade | TDS help and PMLA |
| Landlord and tenant | Rent, deposit held, due day, management fee, TDS category of tenant | Rent run |
| Bank account | Own or client money | Segregation |

### Documents and what they must print

| Document | When | Points |
|---|---|---|
| Tax invoice | Taxable brokerage or fee | GSTIN, service code, place of supply and State, tax split, reverse charge flag (`01-064`); agent and project RERA numbers where the sale is of a RERA project (`S-BRK-004`, `S-BRK-012`); PAN (`02-313`) |
| Bill of supply | Supplier under the 6% service scheme | No tax charged (`S-BRK-033`, `01-066`) |
| Receipt voucher | Advance against own fee | Amount, rate, tax, place of supply (`01-066`) |
| Client money receipt | Token, rent or deposit for another person | States that it is held for the named principal and is not the agent's income. Design decision |
| Credit note | Brokerage reduced or clawed back | Refers to the invoice (`01-069`, `01-070`) |
| Owner statement | Rent management | Collected, fee, tax, expenses, paid over, balance |
| Advertisement copy | Marketing of a RERA project | Agent number and project number (`S-BRK-012`) |

In Maharashtra, taken here as the worked State, the registration number is displayed at the principal and branch offices (`S-BRK-011`) and quoted with the project number on advertising, marketing, sale and purchase documents (`S-BRK-012`). Other States have their own rules, held as rule-pack text.

## Accounting treatment

### Chart-of-accounts overlay

The library already has agency commission (`R234`) and agent principal payable (`L136`); see the [chart of accounts library](/core/chart-of-accounts/).

| Account to enable or add | Core group | Note |
|---|---|---|
| Brokerage: primary sales, resale, lease, management fee | Revenue from operations | Separate accounts |
| Developer incentive income | Revenue from operations | Cash and kind |
| Brokerage reversals and clawback | Revenue from operations (contra) | Keeps gross and reversals visible |
| Clawback payable to developers | Other current liabilities | Set off against later bills |
| Sub-brokerage and referral cost | Expenses | By deal |
| Client money bank | Restricted deposits | Not for own expenses; such a payment is a check at level ask for a reason by default. The screen states that the money is held for others and is not the agent's own. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC4-11] |
| Client money payable, by principal | Other current liabilities (`L136`) | Equals the client bank |
| Advance brokerage | Contract liabilities | Tax already paid on it |
| Brokerage accrued, not yet invoiced | Contract assets | Only where earned |
| TDS suffered by tax year | Income tax | Ties to the statement |
| Unrecovered GST on late clawbacks | Expenses | Tax that can no longer be reduced |

### Revenue timing

Under AS 9 an agent's revenue is the commission, not the value of the property (`04-059`), and service revenue follows performance (`04-060`). Brokerage is therefore never the unit price. A developer's terms may make the fee payable only after full payment and registration (`S-BRK-041`), or after another milestone, and agreement registration is commonly the first point at which it can be invoiced (`S-BRK-037`). Design decision: revenue is recognised when the contractual condition that earns it is met. A booking alone records an expected fee off the ledger. Where a clawback window is open and reversals are material, the accountant may book a provision under the entity's policy.

Stock is not held. Dimensions are deal, project, developer, sales person, sub-broker, branch and State registration.

### Worked journals

Figures are illustrations. GST is at the parameter value of 18% (`S-BRK-028`, `S-BRK-045`) and TDS on brokerage at 2% (`02-025`). Supplies are within one State unless stated.

**1. Brokerage invoice to a developer: 2% of ₹80,00,000**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables, developer | ₹1,88,800 | |
| Brokerage, primary sales | | ₹1,60,000 |
| Output CGST | | ₹14,400 |
| Output SGST | | ₹14,400 |

**2. Developer pays net of TDS on ₹1,60,000**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,85,600 | |
| TDS suffered | ₹3,200 | |
| Trade receivables, developer | | ₹1,88,800 |

**3. Slab true-up: a further 0.5% on ₹2,40,00,000 of earlier bookings**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables, developer | ₹1,41,600 | |
| Developer incentive income | | ₹1,20,000 |
| Output CGST | | ₹10,800 |
| Output SGST | | ₹10,800 |

**4. Booking in journal 1 cancelled; credit note issued within the time limit**

| Account | Debit | Credit |
|---|---|---|
| Brokerage reversals | ₹1,60,000 | |
| Output CGST | ₹14,400 | |
| Output SGST | ₹14,400 | |
| Clawback payable to developer | | ₹1,88,800 |

TDS of ₹3,200 already deducted stays in TDS suffered until it is claimed or the developer corrects its statement. The developer sets the ₹1,88,800 off against later bills.

**5. The same cancellation after the credit note time limit: no tax adjustment (`01-070`)**

| Account | Debit | Credit |
|---|---|---|
| Brokerage reversals | ₹1,60,000 | |
| Unrecovered GST on late clawbacks | ₹28,800 | |
| Clawback payable to developer | | ₹1,88,800 |

Journal 5 is the worse case, where the developer deducts the gross amount. Where the developer has kept its input credit on the original invoice, the recovery should be ₹1,60,000 only, by a credit note without tax, and then no tax is lost. The accountant should ask for that before accepting the gross deduction.

**6. Registered sub-broker takes 40% of journal 1; the firm must deduct TDS**

| Account | Debit | Credit |
|---|---|---|
| Sub-brokerage cost | ₹64,000 | |
| Input CGST | ₹5,760 | |
| Input SGST | ₹5,760 | |
| Sub-broker payable | | ₹74,240 |
| TDS payable | | ₹1,280 |

**7. Unregistered sub-broker, same share**

| Account | Debit | Credit |
|---|---|---|
| Sub-brokerage cost | ₹64,000 | |
| Sub-broker payable | | ₹62,720 |
| TDS payable | | ₹1,280 |

**8. Token of ₹1,00,000 received by bank transfer for a seller**

| Account | Debit | Credit |
|---|---|---|
| Client money bank | ₹1,00,000 | |
| Client money payable, seller | | ₹1,00,000 |

**9. With the seller's written authority, the fee invoice of ₹47,200 (₹40,000 plus GST) is taken from the token and moved to the own bank**

| Account | Debit | Credit |
|---|---|---|
| Client money payable, seller | ₹47,200 | |
| Trade receivables, seller | | ₹47,200 |
| Bank | ₹47,200 | |
| Client money bank | | ₹47,200 |

The invoice itself was posted to receivables, income and output tax in the usual way.

**10. Advance of ₹59,000 against the firm's own fee**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹59,000 | |
| Advance brokerage | | ₹50,000 |
| Output CGST | | ₹4,500 |
| Output SGST | | ₹4,500 |

**11. Lease brokerage on a property in another State: ₹2,00,000 plus integrated tax**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables | ₹2,36,000 | |
| Brokerage, lease | | ₹2,00,000 |
| Output IGST | | ₹36,000 |

**12. Rent of ₹30,000 collected, 8% management fee, balance paid to the owner**

| Account | Debit | Credit |
|---|---|---|
| Client money bank | ₹30,000 | |
| Client money payable, owner | | ₹30,000 |
| Client money payable, owner | ₹2,832 | |
| Management fee | | ₹2,400 |
| Output CGST | | ₹216 |
| Output SGST | | ₹216 |
| Client money payable, owner | ₹27,168 | |
| Client money bank | | ₹27,168 |
| Bank | ₹2,832 | |
| Client money bank | | ₹2,832 |

**13. Developer gives a holiday with an open market value of ₹1,00,000 as a sales reward, is billed the GST on it and asks for the TDS in cash**

| Account | Debit | Credit |
|---|---|---|
| Drawings or staff welfare, by who travels | ₹1,00,000 | |
| Trade receivables, developer | ₹18,000 | |
| Developer incentive income | | ₹1,00,000 |
| Output CGST | | ₹9,000 |
| Output SGST | | ₹9,000 |
| TDS suffered | ₹10,000 | |
| Bank | | ₹10,000 |

Tax is deducted at 10% on benefits above the threshold (`02-045`). A reward given for a stated service, here selling the developer's units, is payment in kind, so the broker's supply is taxed at 18% on its open market value. If the agreement makes the reward tax-inclusive, or the developer refuses the ₹18,000, the tax is worked out of the value and the broker bears it. On 28 December 2026 this replaced an entry that carried no GST.

## GST

### Classification, rate and registration

- Brokerage is a real estate service on a fee or commission basis: building sales 997222, land sales 997223, property management 997221 (`S-BRK-029`).
- The rate comes from parameter gst.rate by service code and date. Brokerage falls in the residual item (iii) of the heading 9972 entry. On 27 December 2026 it is 18%, 9% central plus 9% State or 18% integrated (`S-BRK-028`, `S-BRK-045`). The rate notifications of 2025 and 2026 did not change this entry (`S-LGS-017`, `S-LGS-021`).
- Registration is required above the aggregate turnover parameter: ₹20 lakh, or ₹10 lakh in special category States, which for this purpose are Manipur, Mizoram, Nagaland and Tripura (`S-BRK-030`).
- The 6% service scheme needs turnover of ₹50 lakh or less (`01-013`). It bars inter-State outward supplies, tax collection and input credit (`S-BRK-033`). A broker who bills for property in another State cannot use it.
- Composition dealers under the goods scheme may supply only limited services (`01-321`).

### Place of supply

| Situation | Place of supply | Basis |
|---|---|---|
| Property in India, both parties in India | Where the property is | `S-BRK-024` |
| Property outside India, both parties in India | Recipient's location | `S-BRK-025` |
| Property in several States | Each State, in proportion to the values in the contract; if the contract gives none, in proportion to the area in each State | `S-BRK-026`, `S-BRK-047` |
| Non-resident client or foreign broker, property in India | Where the property is | `S-BRK-027` |

The traps: a developer registered in one State may have a project in another, so tax follows the project and not the developer's address. A fee from a non-resident buyer for an Indian flat is not an export, whatever currency is paid. The 2026 change to intermediary services does not move this rule, because property services are decided by location (`S-BRK-027`; reading of the two provisions).

### Time of supply, credit notes, e-invoice

- Tax on a service arises at the earlier of payment, including an advance, and timely invoice (`01-044`).
- A credit note reduces tax only if declared by the earlier of 30 November after the financial year and the annual return (`01-070`). A later discount now also needs the recipient to reverse the related credit (`01-289`).
- A clawback cuts the broker's own supply, so the broker issues the credit note. Tax falls only if a registered developer has reversed the credit it took (`S-LGS-002`). A debit note from the developer is commercial evidence and does not by itself change the broker's tax.
- E-invoicing applies above the turnover parameter of ₹5 crore (`07-130`). At ₹10 crore and above, documents must be reported within 30 days (`01-331`).
- Service code digits on invoices follow turnover (`01-029`).
- From 1 January 2027 a broker already within e-invoicing also reports its self-invoices for reverse charge supplies from unregistered persons, such as office rent (`S-LGS-005`).
- There is no e-way bill for brokerage, and no reverse charge on the broker's own brokerage supply was found in the sources read. On what the broker buys, only the general reverse charge list in the core applies, such as office rent from an unregistered landlord (`S-BRK-048`).

### Client money and recoveries

A deposit is not payment for a supply unless applied as consideration (`S-BRK-031`). A token held for a seller is not the broker's consideration at all. Where the broker pays stamp duty or a society charge for a client and recovers it, it stays out of value only if the pure-agent conditions are met (`S-BRK-032`).

Token money forfeited because a buyer walks away is a deterrent and not payment for a supply, so the seller who keeps it charges no GST (`S-LGS-070`). A part the broker keeps under its agreement is different: it is the broker's fee for its work and is taxed at 18% by default. Where the agreement calls that part damages owed to the broker, an adviser should decide.

### Rent run for landlords

The GST on a landlord's rent is the landlord's or tenant's matter, not the agent's income. Where a registered tenant rents a non-residential property from an unregistered landlord, the tenant pays the tax under reverse charge (`S-BRK-048`); a tenant under the composition levy is excluded (`S-BRK-049`). The rent demand therefore adds no GST for an unregistered landlord by default; a user who adds it gets a check at level warn that states the reverse charge rule. [decision SWEEP-SEC4-6] Residential letting follows separate entries that this page has not checked.

### Input credit

Credit is blocked on passenger vehicles with up to 13 seats except for listed uses (`01-214`), and on food, club membership and similar items (`01-215`).

### Returns

Developer and other registered-client invoices go to GSTR-1 as business supplies with place of supply; buyers and owners without GSTIN go as supplies to unregistered persons. Credit notes reduce GSTR-1 and 3B in the month of issue within the limit. Sub-broker tax invoices are input credit. Entities up to ₹5 crore may file quarterly with monthly payment (`01-017`).

## Income tax and other levies

### Tax deducted from the broker

| What | Provision | Rate and threshold |
|---|---|---|
| Brokerage received from a specified payer | Section 393(1) (old 194H) | 2%, above ₹20,000 (`02-025`) |
| Brokerage from an individual or HUF not otherwise liable | Section 393(1) (old 194M) | 2%, above ₹50 lakh (`02-039`) |
| Benefits and rewards from a developer | Section 393(1) (old 194R) | 10%, above ₹20,000 (`02-045`) |
| No valid PAN | Section 397(2) | Higher of the normal rate and 20% (`02-113`) |

A specified person is anyone other than an individual or HUF, and an individual or HUF whose previous year business exceeded ₹1 crore or profession ₹50 lakh (`02-021`).

### Tax the broker deducts

The broker deducts on sub-brokerage when it is a specified person. Once the year's total to one payee crosses ₹20,000, tax falls on the entire total, so the crossing payment also carries the tax on earlier sums (`S-BRK-051`). GST shown separately is left out (`S-LIT-004`, `S-LIT-002`). Ordinary deposits are due within seven days of month end, and March tax by 30 April (`02-096`). The quarterly statement is Form 140, due 31 July, 31 October, 31 January and 31 May (`02-090`, `02-095`). The certificate is Form 131 (`02-100`).

### Facilitation data for clients

Brokers are often asked to help buyers and tenants with their own deduction. The [core] [withholding service](/compliance/withholding-tax/) prepares the data; the client pays and files [decision OPUS-17].

| Case | Rate and test | Statement |
|---|---|---|
| Buyer of non-agricultural property from a resident | 1% on the higher of consideration and stamp value, if either is ₹50 lakh or more; all buyers and sellers added together (`02-028`) | Form 141 (`02-098`) |
| Individual or HUF tenant, not a specified person | 2% where rent exceeds ₹50,000 a month, deducted on the last month of the tax year or tenancy (`02-026`) | Form 141 (`02-294`) |
| Specified person as tenant | 10% on land or building, ₹50,000 a month or part (`02-027`) | Form 140 (`02-090`) |

Consideration includes incidental charges such as club, parking and maintenance charges (`02-287`). Form 141 and the tax are due within 30 days of month end (`S-BRK-034`, `S-BRK-052`), and Form 132 follows within 15 days of that date (`S-BRK-035`). A non-resident seller falls under a different provision; from October 2026 Form 141 has a schedule for some such purchases (`02-149`). [core] The tax engine must mark these cases as undetermined, and the exception list must assign them to the accountant [decision OPUS-17].

### Own return

Agency business and commission income are outside the presumptive business scheme (`02-126`). Audit is triggered above ₹1 crore of business receipts, or ₹10 crore where cash receipts and payments are each within 5% (`02-130`). Advance tax instalments apply (`02-124`).

### Cash limits

- No person may receive ₹2 lakh or more in cash for a day, a transaction or an occasion from one person (`02-137`).
- Property sums and advances of ₹20,000 or more, including amounts outstanding, must not be taken or repaid in cash (`02-138`).

State levies such as professional tax apply as for any employer and are not specific to brokers.

## Licences, registers and regulators

### RERA

| Duty | Effect on software | Basis |
|---|---|---|
| Register before facilitating sales in a registered project | A deal without a live number is a check at level warn that shows the consequence; the entity may raise it [decision SWEEP-SEC4-12] | `S-BRK-002` |
| One registration per State | Numbers held by State | `S-BRK-003` |
| Quote the number in every sale | Print rule | `S-BRK-004` |
| Do not sell in an unregistered project | A missing project number or an unregistered project is a check at level warn [decision SWEEP-SEC4-12] | `S-BRK-005` |
| Keep prescribed books and records | Retention | `S-BRK-006` |
| No false or misleading claims | A reason is asked before advertising text is released (level: ask for a reason); the entity may set ask for approval [decision SWEEP-SEC4-1] | `S-BRK-007` |
| Help the buyer get documents at booking | Document checklist on the deal | `S-BRK-046` |

Failure to register or to follow these duties costs ₹10,000 a day, up to 5% of the unit's cost (`S-BRK-008`). A promoter cannot take more than 10% as advance without a registered agreement (`S-BRK-009`), so a developer's booking receipt above that before agreement is a warning sign.

In Maharashtra: books for each project separately (`S-BRK-010`); books as required by general law, produced on grant or renewal (`S-BRK-014`); registration and renewal valid five years, renewal applied for 60 days before expiry (`S-BRK-013`); and a competency certificate for registration and renewal (`S-BRK-015`).

### PMLA

A real estate agent with annual turnover of ₹20 lakh or more is a reporting entity (`S-BRK-016`, `S-BRK-050`) under the guidelines of 29 November 2023 (`S-BRK-017`). The duties under the unlawful activities and weapons laws apply to every agent (`S-BRK-018`).

| Duty | Parameter and value | Basis |
|---|---|---|
| Principal Officer and Designated Director | Named and intimated | `S-BRK-019` |
| Cash transaction report | Over ₹10 lakh, or connected cash in a month; by the 15th of the next month | `S-BRK-020` |
| Suspicious transaction report | Promptly, without telling the client | `S-BRK-021` |
| Client due diligence | At the start of a relationship, or occasional transaction of ₹50,000 or more | `S-BRK-022` |
| Records | Five years from the transaction; identity papers five years after the relationship ends | `S-BRK-023` |

## Branches, chains and franchises

Branches in one State share a GSTIN; each State registration has its own invoice series and return. A RERA registration covers one State (`S-BRK-003`), so a firm working in two States holds two numbers. Franchise brokerages (common practice, not sourced) either bill the client from the franchisee and pay a royalty, or have the franchisor bill and share the fee. [core] The document service records who the client's contract is with; that entity books the gross fee and the other books the royalty or the share. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Deal pipeline with expected fee | What should come in, and when | Weekly |
| Brokerage register: sanctioned, invoiced, received | Where each deal is stuck | Weekly |
| Developer ledger with clawbacks set off | What each developer really owes | Monthly |
| Slab position by developer and period | How many more bookings reach the next slab | Weekly |
| Clawback exposure | Fees still inside a recovery window | Monthly |
| Sub-broker statement | Share earned, paid, held | Per payout |
| Client money reconciliation | Does the client bank equal what is owed | Daily |
| TDS reconciliation with annual statement | Which deductions are missing | Quarterly |
| PMLA register | Which clients and receipts need reporting | Monthly |
| Registration and certificate expiry | What lapses soon | Monthly |
| Margin by deal, project and person | What actually earns | Monthly |

## Pain points and tools in use today

Context only.

- Partners and developers disagree on the base: all-inclusive price against basic sale price (`S-BRK-039`).
- Slab terms need to say whether counts are gross or net of cancellations and when they freeze (`S-BRK-040`).
- Contested leads are settled by written rules, for example a 90-day registration and an equal split (`S-BRK-043`), and some terms pay nothing on early cancellation (`S-BRK-042`).
- Broker software tracks commission by builder, project and agreement with disputed status (`S-BRK-044`). Books are usually kept separately in an accounting package (common practice, not sourced).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Brokerage and clawback accounts | [core] · sector configuration | Chart overlay | Day one |
| Developer terms, deal and project fields | [core] · sector configuration | Field definitions | Day one |
| Invoice and credit note with RERA numbers | [core] · sector configuration | Document template | Day one |
| Place of supply from property | [core] · India statutory pack, sector configuration | Account bindings | Day one |
| Client money accounts and owner statements | [core] · sector configuration | Account bindings, report | Day one |
| TDS both ways | [core] · India statutory pack | Rule-pack parameter | Day one |
| Slabs, sanction notes, clawback | [core] · sector configuration | Register, account bindings | Day one |
| Sub-broker splits | [core] · sector configuration | Account bindings | Day one |
| PMLA register and report data | [core] · India statutory pack, sector configuration | Register, report | Next |
| Buyer and tenant TDS worksheets | [core] · India statutory pack, sector configuration | Report, job template | Next |
| Rent run for managed properties | [core] · sector configuration | Account bindings | Next |
| Developer portal or CRM feed | [core] · sector configuration | File map | Later |
| Agent that drafts follow-ups and matches payouts | [core] | Job template | Later |

## Requirements

Checks named here are at the default level and the entity may raise them. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/). Checks that protect a patient, a client's money, a lender or a donor are at ask for a reason by default.

Rates and limits come from rule-pack parameters. Amounts are rounded as the tax engine rounds: tax payable to the nearest rupee, 50 paise upward (`11-014`, `11-015`).

### Registration and parties

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-001 | [India] The entity must hold one agent registration number per State with its validity dates. | `S-BRK-003` |
| SEC-BRK-R-002 | [India] Invoicing a sale deal in a RERA-registered project when the entity has no registration valid on the facilitation date in that State must raise a check at level warn that shows the consequence. The invoice still posts. [decision SWEEP-SEC4-12] | `S-BRK-002` |
| SEC-BRK-R-003 | [India] A primary-sale deal must ask for the project registration number; a missing number or a project marked unregistered is a check at level warn. [decision SWEEP-SEC4-12] | `S-BRK-005` |
| SEC-BRK-R-004 | [India] The system must warn before expiry at a configurable lead not shorter than the State renewal lead, parameter rera.agent_renewal_lead_days held by State. | `S-BRK-013` |
| SEC-BRK-R-005 | [India] Where the State requires a competency certificate, the number and validity must be recorded. | `S-BRK-015` |

### Deals, fees and slabs

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-006 | Each developer agreement must store the rate, slabs, fee base (agreement value, total consideration or basic price), milestone, clawback rule and payment days, with effective dates. | `S-BRK-039`, `S-BRK-037` |
| SEC-BRK-R-007 | Each slab rule must state whether it counts gross or net of cancellations, the counting period, the freeze date and whether it applies to all units or only those above the step. | `S-BRK-040`; Design decision: the last choice changes the amount |
| SEC-BRK-R-008 | A booking must create an expected fee that posts no journal. | Design decision: nothing is earned yet |
| SEC-BRK-R-009 | Meeting the milestone must create a sanction note showing base, rate, slab, amount and expected release date. | `S-BRK-038` |
| SEC-BRK-R-010 | A slab step reached later must produce a true-up line per earlier deal, linked to its invoice. | Design decision: traceability |
| SEC-BRK-R-011 | A slab fall on cancellation must recompute the other deals and show the difference before posting, with a reason (level: ask for a reason; the entity may set ask for approval). [decision SWEEP-SEC4-1] | Design decision: contracts differ |
| SEC-BRK-R-012 | Fee income must never include the property price or money held for others. | `04-059` |
| SEC-BRK-R-013 | Client registration with a developer must record date, time and expiry, and flag two claims on one buyer. | `S-BRK-043` |

### Invoicing and GST

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-014 | [India] Place of supply must default from the property's State, not the recipient's address. | `S-BRK-024` |
| SEC-BRK-R-015 | [India] Property outside India with both parties in India must default to the recipient's location. | `S-BRK-025` |
| SEC-BRK-R-016 | [India] A fee covering property in several States must be split by the contract values; where the contract gives none, by the area in each State. Until the areas are recorded the invoice is kept as a draft and an exception asks for them; a user may instead enter the split by hand, with a reason. [decision SWEEP-SEC4-13] | `S-BRK-026`, `S-BRK-047` |
| SEC-BRK-R-017 | [India] A brokerage invoice for Indian property is not treated as an export, whatever the currency. Marking it as export is a check at level warn that shows the place of supply. [decision SWEEP-SEC4-6] | `S-BRK-027` |
| SEC-BRK-R-018 | [India] Invoices for a RERA project must print the agent and project registration numbers. | `S-BRK-004`, `S-BRK-012` |
| SEC-BRK-R-019 | [India] A 6% scheme entity must issue bills of supply and charge no tax by default; charging tax, or an inter-State supply, is a check at level warn that shows the consequence for the scheme. [decision SWEEP-SEC4-14] | `S-BRK-033` |
| SEC-BRK-R-020 | [India] The system must track aggregate turnover and warn before the registration, scheme, e-invoice and PMLA thresholds. | `S-BRK-030`, `01-013`, `07-130`, `S-BRK-016` |
| SEC-BRK-R-021 | [India] An advance against own fee must issue a receipt voucher and post tax, reversed on the final invoice. | `01-044`, `01-066` |
| SEC-BRK-R-022 | [India] A credit note after the tax cut-off posts by default without reducing output tax and says so on the document; reducing the tax is a check at level warn, with the consequence shown before anything is sent. [decision SWEEP-SEC4-15] | `01-070` |
| SEC-BRK-R-055 | [India] A fee whose milestone is met and which is not invoiced within parameter gst.service_invoice_days (30 days) must raise a check at level warn. The check states the invoice time limit and that tax can fall due on the date the service was provided, even without an invoice. | `01-061`, `01-044` |
| SEC-BRK-R-056 | The brokerage register must show, for each unpaid invoice, the output tax already paid on it and the days outstanding, with a total per developer. A fee claim the developer has not yet accepted may be sent as a pro forma that posts nothing and takes no invoice number. | Design decision: brokers pay tax on invoices that developers settle months later |

### Clawback

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-023 | A cancellation must test each linked fee against the agreement's window and show fee, tax and sub-broker shares at risk. | `S-BRK-036`, `S-BRK-042` |
| SEC-BRK-R-024 | Recovery must be posted as a reversal linked to the original invoice, never as an unlinked expense. The tax document is the broker's credit note; a developer's debit note is attached as evidence. | `01-069`, `S-LGS-002` |
| SEC-BRK-R-025 | A developer set-off must clear the clawback against named later invoices, with TDS on the gross invoices kept visible. | Design decision: reconciliation |
| SEC-BRK-R-026 | A fee not yet invoiced must be cancelled without a journal. | Design decision: nothing was posted |

### Sub-brokers and staff

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-027 | A deal must support several shares, by percentage or amount. A total above the fee is a check at level ask for a reason; the entity may set ask for approval. [decision SWEEP-SEC4-1] | Design decision: co-broking |
| SEC-BRK-R-028 | A share must say whether it is payable on invoice or only on collection, and whether it is recovered on clawback. | Design decision: contracts differ |
| SEC-BRK-R-029 | [India] TDS on shares must be computed only where the entity is a specified person and the year's total crosses the threshold, on the value excluding GST shown separately. The payment that crosses the threshold carries the tax on the year's earlier sums. | `02-021`, `02-025`, `S-BRK-045`, `S-BRK-051`, `S-LIT-004` |
| SEC-BRK-R-030 | [India] A payee without a valid PAN must attract the higher rate. | `02-113` |
| SEC-BRK-R-031 | [India] Sales staff incentives go through payroll by default; paying them as sub-brokerage is a check at level warn. [decision SWEEP-SEC4-16] | Design decision: salary has its own deduction rules |
| SEC-BRK-R-032 | A share to a person without an agent registration, on a RERA project sale, must raise a warning. | `S-BRK-002` |

### Client money and cash

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-033 | Money received for another person must post to client money payable with principal and deal, never to income. | `S-BRK-031`, `04-059` |
| SEC-BRK-R-034 | The client bank balance must be reconciled daily with the sum of client payables. A payment that would overdraw one principal is a check at level ask for a reason by default. The screen states that one client's money would be funding another. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. The negative balance also shows on the exception list. [decision SWEEP-SEC4-11] | Design decision: one client's money should not fund another |
| SEC-BRK-R-035 | Taking a fee from client money with no recorded authority or no invoice is a check at level ask for a reason by default. The screen states that the money belongs to the principal and that the authority or invoice is missing. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC4-11] | Design decision: consent and audit |
| SEC-BRK-R-036 | [India] A cash receipt taking one person to the limit in parameter it.cash_receipt_limit or above, for a day, transaction or occasion, must raise a check at level warn that shows the bar. [decision SWEEP-SEC4-5] | `02-137` |
| SEC-BRK-R-037 | [India] A property advance or its repayment in cash at or above parameter it.cash_loan_limit, including amounts outstanding, must raise a check at level warn that shows the bar. [decision SWEEP-SEC4-5] | `02-138` |

### TDS received and reconciliation

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-038 | [India] Each receipt must record the TDS deducted, its section and tax year. | `02-025` |
| SEC-BRK-R-039 | [India] The system must match TDS suffered with the annual statement and list missing, short and unknown entries. It must also compare, by developer and tax year, the amount the statement shows as paid or credited with the fees invoiced and recognised, and list the difference, since a deductor may deduct on a provision before any invoice. | `02-009`, `02-100` |
| SEC-BRK-R-040 | [India] A reward in kind must be recorded at its open market value with its TDS, and with GST on that value where it is given for a stated service. A user may record it as a gift with no service, which is a check at level warn. | `02-045`, `S-LGS-091` |

### Buyer and tenant help

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-041 | [India] A buyer worksheet must test parameter tds.property_threshold on consideration and stamp value across all buyers and sellers and apportion by person. | `02-028`, `02-295` |
| SEC-BRK-R-042 | [India] A tenant worksheet must pick the case by the tenant's category and show rate, month of deduction and due date. | `02-026`, `02-027`, `S-BRK-034` |
| SEC-BRK-R-043 | [India] A non-resident seller or landlord falls outside the worksheet: it warns, leaves the tax amount blank, marks the case for the accountant and raises an exception. A user may enter the amount by hand, with a reason. [decision SWEEP-SEC4-17] | `02-149` |
| SEC-BRK-R-044 | Worksheets must be labelled as the client's duty; the agent must not show the tax as its own liability. | Design decision: the deductor is the client |

### PMLA

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-045 | [India] When the entity is a reporting entity, closing a deal without due diligence of buyer and seller, including beneficial owners, is a check at level ask for a reason. [decision SWEEP-SEC4-18] | `S-BRK-016`, `S-BRK-022` |
| SEC-BRK-R-046 | [India] The system must aggregate cash through its books by client and month and list those above the report parameter, due by the 15th. | `S-BRK-020` |
| SEC-BRK-R-047 | [India] Suspicious-transaction notes must be visible only to the officers named, and never on client documents. | `S-BRK-021`, `S-BRK-019` |
| SEC-BRK-R-048 | [India] Deletion of transaction and identity records must be blocked within the retention period. This stays a block: posted history and records held by law are not deleted. [decision SWEEP-SEC4-19] | `S-BRK-023` |

### Records, advertising and management

| Id | Requirement | Basis |
|---|---|---|
| SEC-BRK-R-049 | [India] Books and documents must be filterable and exportable per RERA project. | `S-BRK-010` |
| SEC-BRK-R-050 | [India] Advertisement text generated by the platform must include the agent and project numbers. | `S-BRK-012` |
| SEC-BRK-R-051 | A deal must carry a document checklist for what the buyer is entitled to at booking. | `S-BRK-046` |
| SEC-BRK-R-052 | A managed property must run monthly demand, receipt, fee, expense and remittance, with an owner statement. | Design decision: rental agents' daily cycle |
| SEC-BRK-R-053 | A security deposit held for a landlord or tenant stays in client payables until refunded or adjusted under a signed statement; doing either without one is a check at level ask for a reason by default. The screen states that the deposit is held for the landlord or tenant and that there is no signed statement. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC4-11] | `S-BRK-031` |
| SEC-BRK-R-054 | [India] A rent demand raised for a landlord must carry GST only as the landlord's registration and the tax engine decide; for a non-residential letting by an unregistered landlord it adds none by default, adding it being a check at level warn, and it must flag reverse charge to a registered tenant not under composition. [decision SWEEP-SEC4-6] | `S-BRK-048`, `S-BRK-049` |

## Edge cases and scenarios

The levels named here are defaults; the entity may raise them.

1. **Cancellation after the credit note cut-off.** Booked in 2025-26, cancelled in January 2027. Post journal 5. Output tax is not reduced.
2. **Cancellation drops the slab.** Eleven bookings earned the higher slab; two cancel. Recompute all, show the difference, and post only what the contract recovers.
3. **Developer set off a clawback short.** It deducts ₹1,88,800 from a later payment without any paper. Hold the difference as an unallocated deduction on the developer ledger; writing it off is a check at level ask for a reason. [decision SWEEP-SEC4-1]
4. **TDS deducted on the GST too.** Record what was actually deducted; flag the excess for the developer to correct.
5. **Two brokers claim the buyer.** Mark both shares as disputed; paying one before the owner records the split rule is a check at level warn. [decision SWEEP-SEC4-20]
6. **Registration lapsed between booking and invoice.** The facilitation date decides: if it was valid then, allow the invoice with a note; a new booking is a check at level warn that shows the lapse. [decision SWEEP-SEC4-12]
7. **Buyer pays ₹2,50,000 token in cash.** Warn that the Act bars the receipt; if the user goes on, the journal posts and shows on the exception list. Splitting it over two days for one transaction gets the same warning. [decision SWEEP-SEC4-5]
8. **Token forfeited.** Money moves from client payable to whoever is contractually entitled. No GST arises on the seller's share. If the broker keeps part as its fee, raise a tax invoice at 18%: Dr Client money payable ₹11,800, Cr Brokerage ₹10,000, Cr Output CGST ₹900, Cr Output SGST ₹900. Leaving out the tax is a check at level warn.
9. **Non-resident pays brokerage in dollars for a flat in India.** Domestic tax by property location; no export.
10. **Developer in State A, project in State B, broker in State A.** Invoice carries integrated tax with place of supply B. The developer's credit position is its own matter.
11. **Sub-broker crosses ₹20,000 in the third payout.** Deduct on the year's total from that payout, so the third payout carries the tax on all three, and show the catch-up (`S-BRK-051`).
12. **Agent firm below ₹20 lakh last year crosses it mid-year.** PMLA and possibly GST duties start; the system raises tasks and does not rewrite past entries.
13. **Developer cancels the empanelment with fees unbilled.** Sanctioned notes stay as claims; unsanctioned expected fees are closed with a reason.
14. **Flat bought by three co-owners from two sellers for ₹60 lakh.** The test applies to the total, then shares are apportioned (`02-028`).
15. **Rent for part of a month.** The tenant worksheet applies the per month or part test and does not prorate the limit by default. The law sets the limit for a month or part of a month (`02-027`), so prorating it is a check at level warn that says so, and the case is marked for the accountant. [decision SWEEP-SEC4-21]

## Not verified and open questions

- Agent duties, half-yearly reports and advertisement formats under the real estate rules of States other than Maharashtra are State parameters (State-specific).
- Whether a share of forfeited token money that an agreement calls damages owed to the broker is outside GST has no direct authority (needs adviser).

## Verification

Independent check on 27 December 2026. 36 statutory claims were re-opened: 35 confirmed, 1 corrected, 0 unconfirmed. Three claims were added (`S-BRK-047` to `S-BRK-049`). Claims reused from the core research were not re-opened. The Maharashtra rules were read from a hosted copy, not the gazette. The money laundering notification of 2022 was read in summaries, not in the Gazette.

Corrections:

- `S-BRK-028`: the source was the rate entry as first issued; brokerage now falls in serial 16(iii). The 18% rate is unchanged.
- A fee for property in several States with no contract split is now apportioned by area (`S-BRK-047`), not refused outright.
- Reverse charge on non-residential rent from unregistered landlords was added to the rent run.

## Sources

### Primary

- [Real Estate (Regulation and Development) Act, 2016](https://indiacode.gov.in/server/api/core/bitstreams/de5ac79e-cede-454c-8b3b-929e93dd43d0/content)
- [AML/CFT/CPF Guidelines for Real Estate Agents, 2023](https://hprera.nic.in/CommonControls/ViewOpenFile?path=0V6wXPUoUys6fW2%2FDbBBU9sYpMxXS89az2QjhCR6nL3J%2FqQv9ebxvGwOiOgClng+GEx6ywck93Ho0+JZ7X6hcTsNmCJFhOZ8)
- [MahaRERA agent training and certification guidelines](https://maharera.maharashtra.gov.in/sites/default/files/Orders_and_circulars/120.pdf)
- [IGST Act, 2017](https://cbic-gst.gov.in/aces/Documents/IGST-bill.pdf)
- [CGST Act, 2017](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf)
- [CGST Rules, 2017](https://cbic-gst.gov.in/pdf/01062021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 11/2017-Central Tax (Rate)](https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification11-CGST.pdf)
- [Classification of services annexure](https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification11-CGST-Annexure.pdf)
- [Notification 7/2025-Central Tax (Rate)](https://www.gstcouncil.gov.in/sites/default/files/2025-01/ctr07-2025.pdf)

Income tax points use the claims in the existing research on direct tax.

### Product documentation

- [Channel partner brokerage payouts, Sell.Do](https://www.sell.do/blog/channel-partner-brokerage-payouts-india-2026)
- [Channel partner commission tracking, Sthan](https://sthan.org/blog/channel-partner-commission-tracking-real-estate-india)
- [Makanify for channel partners](https://makanify.com/for-channel-partners)

### Secondary

- [Maharashtra agent rules, hosted copy](https://aptsocy.com/web/Act&Rules/RERA%20Act,%20Rules%20Circular%20&Regulation/Maharashtra%20Real%20Estate%20Rules.pdf)
- [Notification 11/2017, consolidated hosted copy](https://indiagst.com/admin/uploads/Consolidated%20notification%2011-2017-CT(R).pdf)
- [IGST Rules, 2017, ICAI compilation](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/The%20Integrated%20Goods%20and%20Services%20Tax%20Rules,%202017%20(updated%20till%2016-08-2024).pdf)
- [Notification 9/2024-Central Tax (Rate), ICAI copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%209_2024-%20CENTRAL%20TAX%20(RATE)%20%5BG.S.R%20(1)1732705859.pdf)
- [Notification 2/2019, reproduced](https://gstzen.in/a/central-tax-notification-rate-022019-to-give-composition-scheme-for-supplier-of-services-with-a-tax-rate-of-6-having-annual-turn-over-in-preceding-year-upto-rs-50-lakhs.html)
- [TDS on property transfers, Forms 141 and 132](https://taxguru.in/income-tax/tds-property-transfers-01-04-2026-forms-141-132.html)
