---
title: "Salons, gyms and membership businesses"
description: "What the platform must do for salons, spas, gyms, fitness studios, co-working spaces and other businesses that sell memberships and prepaid packages in India."
sidebar:
  order: 18
---

[pack] SEC-MEM requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: inventory], [module: point of sale], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Membership | A right to use a facility or receive services for a fixed period, paid at once or in instalments |
| Package | A prepaid count of named services, for example ten facial sessions, with an expiry date |
| Gift card or stored value | A prepaid money amount that can be spent later on any listed service or product |
| Voucher | In GST law, an instrument the supplier is obliged to accept as payment |
| Redemption | Using a session, visit or stored value |
| Contract liability (deferred revenue) | Money received for services not yet given; a liability until the service is given (`S-MEM-034`) |
| Breakage | Prepaid value that the customer never uses |
| Freeze | A pause of a membership, usually with the end date pushed out |
| Mandate | The customer's standing permission to debit a card, UPI account or bank account |
| Chair rental | A stylist or trainer pays the business to use its space and works on their own account |
| Revenue share | The business and the stylist or trainer split the billing on an agreed ratio |

## Who this covers

The size and staffing columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Neighbourhood salon or parlour | Single outlet, owner works on the floor | Owner or front desk | For returns, monthly or quarterly |
| Salon chain | Company and franchise outlets | Central accounts team | Continuous |
| Spa and wellness centre | One or few outlets, therapists on salary or commission | Manager and clerk | Monthly |
| Gym | Single outlet or chain; annual and monthly plans | Owner or front desk | Monthly |
| Fitness or yoga studio | Class packs; freelance trainers | Owner | Monthly or quarterly |
| Co-working space | Seats and cabins on monthly contracts, deposits, room credits | Community manager and accountant | Monthly |
| Other membership business (library, play area, car wash plan) | Small outlet | Owner | Quarterly |

Members' clubs and resident associations are a separate sector and are not covered here.

## How money moves

~~~mermaid
flowchart TD
  S["Sale: membership, package, gift card, product"] --> C["Cash, UPI, card, payment link, mandate"]
  C --> L["Liability: deferred revenue or voucher balance"]
  L --> R["Redemption: visit, session, day of membership"]
  R --> V[Revenue]
  R --> P["Staff commission"]
  L --> E["Expiry, refund or transfer"]
  R --> D[Day close]
  D --> B["Bank and gateway reconciliation"]
  B --> M["Month end: revenue release, commission, royalty, returns"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Walk-in bill for service and product | Tax invoice | Many times a day | Front desk |
| Sale of membership or package | Membership contract, invoice or receipt | Daily | Front desk, sales staff |
| Sale of gift card | Gift card receipt (not a tax invoice) | Occasional | Front desk |
| Session or visit redemption | Check-in or appointment record | Daily | Front desk, system |
| Recurring collection | Mandate debit file, gateway settlement | On due dates | System, accountant |
| Failed debit follow-up | Bank or gateway return | Daily | Front desk, accounts |
| Freeze, transfer, upgrade, cancel | Signed request; approval if the entity sets it | As requested | Manager [decision SWEEP-SEC4-1] |
| Stylist and trainer commission | Commission statement | Weekly or monthly | Accounts |
| Product and consumable purchase | Supplier invoice | Weekly | Manager |
| Franchise royalty | Sales statement, royalty invoice | Monthly | Franchisor, franchisee |
| Rent and deposits | Agreement, rent invoice or self-invoice | Monthly | Accounts |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Customer (member) | Member number, mobile, home outlet, consent record, guardian for a minor, GSTIN for corporate members | Redemption, mandate consent, B2B invoice |
| Plan or package | Type (time, count, stored value, hybrid), services covered, validity, price, tax class, joining fee, freeze rules, transfer rule, upgrade rule, refund and cancellation terms, terms version | Revenue release, GST, consumer terms |
| Membership or package sold | Plan snapshot, start and end date, sessions bought and used, freeze days, outlet of sale, outlets allowed, salesperson | Liability and commission |
| Mandate | Rail (card, UPI, NACH), reference, maximum amount, frequency, validity, status | Recurring billing |
| Service item | SAC, tax class, standard duration, consumables used, commission rule | Tax, costing, payouts |
| Retail product | HSN, MRP, batch and expiry, commission rule | Rate, pricing |
| Staff or provider | Relationship (employee, commission agent, revenue-share contractor, chair renter), PAN, GSTIN if any, rates | Payroll or vendor treatment, tax deduction |
| Outlet | State, GSTIN, ownership (own or franchise), royalty terms, rent agreement and landlord GST status | Place of supply, settlement, reverse charge |

### Documents and what must print

| Document | When | Must show |
|---|---|---|
| Tax invoice | Taxable supply of service or goods by a regular taxpayer | Core GST fields, SAC or HSN, rate and tax, place of supply |
| Bill of supply | Composition or exempt supply (`01-065`, `01-066`) | Parties, serial, date, description, value, signature; no tax |
| Receipt voucher | Advance received without an invoice (`S-MEM-008`) | Particulars in `01-066` |
| Refund voucher | Advance returned before any invoice (`S-MEM-020`) | Receipt voucher reference, amount, tax (`01-067`) |
| Credit note | Refund or price reduction after invoice (`S-MEM-019`) | Original invoice reference |
| Gift card receipt | Sale of stored value (`S-MEM-016`) | Card number, amount, validity, terms; no GST |
| Membership contract | At sale (design) | Plan, dates, price with tax, freeze, transfer, refund and expiry terms, mandate terms |
| Self-invoice and payment voucher | Rent or other reverse charge from an unregistered supplier (`01-058`) | Core reverse-charge fields |

A receipt or bill must be given for services: failing to issue one as prescribed is listed as an unfair trade practice (`S-MEM-031`).

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Use |
|---|---|---|
| Deferred revenue: memberships | Current liabilities | Unserved part of time-based plans |
| Deferred revenue: packages | Current liabilities | Unused sessions |
| Gift card and stored value balance | Current liabilities | Money not yet spent |
| Refunds payable to members | Current liabilities | Approved, unpaid refunds |
| Tips payable | Current liabilities | Tips collected for staff |
| Staff and provider payouts payable | Current liabilities | Commission and revenue share |
| Security deposits received | Liabilities (current or non-current by term) | Co-working and locker deposits |
| Membership, session and service revenue | Revenue from operations | Separate by service line |
| Retail product sales | Revenue from operations | Separate from services |
| Breakage income | Revenue from operations | Expired package and card value |
| Cancellation, freeze and late fee income | Revenue from operations | Each separate |
| Chair rental income | Other operating revenue | Stylists and trainers paying for space |
| Commission and revenue-share expense | Direct expenses | By provider |
| Consumables used | Direct expenses | Stock used in services |
| Franchise royalty expense or income | Expenses or revenue | By outlet |
| GST not creditable | Indirect expenses | Credit lost on a no-credit rate |
| GST on late fees, not yet due | Current liabilities | Tax on charged but unreceived late fees |

### Revenue timing and stock

- A prepayment is a contract liability until the service is given (`S-MEM-034`). Companies on Ind AS follow this; other entities recognise service revenue as the service is performed, by the proportionate or completed method (`S-MEM-050`).
- A time-based membership is a promise to stand ready, so revenue is released over the days of the plan, excluding frozen days. Using days is a design decision; the standard does not fix the measure.
- A joining fee is normally an advance for future services and is released with them (`S-MEM-036`).
- Expected breakage is released in step with the pattern of use; if none is expected, when use becomes remote (`S-MEM-035`). The pack defaults to the second, because a small business rarely has the history for an estimate.
- Retail products and consumables are inventory under the core stock rules. Consumables are expensed when used; a standard usage per service is optional.
- Revenue timing in the books and GST timing differ. GST falls on the advance (`S-MEM-004`); revenue follows the service. The deferred balance is therefore held net of GST.

Dimensions: outlet, service line, provider, plan, sales channel, and franchise or own.

### Worked journals

All examples are intra-State. The beauty and fitness rate is 5% (`S-MEM-015`), split here as 2.5% central and 2.5% State. Rates are parameters; the figures are examples.

**1. Annual gym membership ₹12,000 plus joining fee ₹1,500, plus GST, paid by UPI**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | 14,175.00 | |
| Deferred revenue: memberships | | 13,500.00 |
| Output CGST | | 337.50 |
| Output SGST | | 337.50 |

**2. Month-end release, one twelfth (same member)**

| Account | Debit | Credit |
|---|---:|---:|
| Deferred revenue: memberships | 1,125.00 | |
| Membership revenue | | 1,125.00 |

**3. Ten-facial package ₹10,000 plus GST sold; eight used; two expire**

| Event and account | Debit | Credit |
|---|---:|---:|
| Sale: Bank | 10,500.00 | |
| Sale: Deferred revenue: packages | | 10,000.00 |
| Sale: Output CGST | | 250.00 |
| Sale: Output SGST | | 250.00 |
| Eight sessions: Deferred revenue: packages | 8,000.00 | |
| Eight sessions: Service revenue | | 8,000.00 |
| Expiry: Deferred revenue: packages | 2,000.00 | |
| Expiry: Breakage income | | 2,000.00 |

No further GST arises on expiry here: tax was paid on the advance, and forfeiture for an unused service is assessed as the principal supply (`S-MEM-021`). Keeping the tax as paid is a design reading of that paragraph.

**4. Gift card ₹5,000 sold; ₹4,200 spent on a ₹3,000 service and a ₹1,000 shampoo plus GST; ₹800 expires**

| Event and account | Debit | Credit |
|---|---:|---:|
| Sale: Bank | 5,000.00 | |
| Sale: Gift card balance | | 5,000.00 |
| Redemption: Gift card balance | 4,200.00 | |
| Redemption: Service revenue | | 3,000.00 |
| Redemption: Retail product sales | | 1,000.00 |
| Redemption: Output CGST (75.00 + 25.00) | | 100.00 |
| Redemption: Output SGST (75.00 + 25.00) | | 100.00 |
| Expiry: Gift card balance | 800.00 | |
| Expiry: Breakage income | | 800.00 |

The card sale is not a supply (`S-MEM-016`), shampoo is at 5% (`S-MEM-046`), and breakage bears no GST (`S-MEM-018`).

**5. The member in journal 1 cancels after four months; ₹9,000 is unserved; the contract keeps a ₹1,000 cancellation fee plus GST**

| Event and account | Debit | Credit |
|---|---:|---:|
| Credit note: Deferred revenue: memberships | 9,000.00 | |
| Credit note: Output CGST | 225.00 | |
| Credit note: Output SGST | 225.00 | |
| Credit note: Refunds payable | | 9,450.00 |
| Fee invoice: Refunds payable | 1,050.00 | |
| Fee invoice: Cancellation fee income | | 1,000.00 |
| Fee invoice: Output CGST | | 25.00 |
| Fee invoice: Output SGST | | 25.00 |
| Payment: Refunds payable | 8,400.00 | |
| Payment: Bank | | 8,400.00 |

The fee takes the rate of the principal supply (`S-MEM-021`). The credit note is allowed only within the time limit (`S-MEM-012`).

**6. Monthly plan ₹2,000 plus GST falls due; the debit fails; a ₹200 late fee plus GST is charged**

| Event and account | Debit | Credit |
|---|---:|---:|
| Invoice on due date: Member receivable | 2,100.00 | |
| Invoice: Deferred revenue: memberships | | 2,000.00 |
| Invoice: Output CGST | | 50.00 |
| Invoice: Output SGST | | 50.00 |
| Bank return charge: Bank charges | 295.00 | |
| Bank return charge: Bank | | 295.00 |
| Late fee charged: Member receivable | 210.00 | |
| Late fee charged: Late fee income | | 200.00 |
| Late fee charged: GST on late fee, not yet due | | 10.00 |
| Late receipt: Bank | 210.00 | |
| Late receipt: Member receivable | | 210.00 |
| Late receipt: GST on late fee, not yet due | 10.00 | |
| Late receipt: Output CGST | | 5.00 |
| Late receipt: Output SGST | | 5.00 |

The invoice is due on the contract due date (`S-MEM-006`) and the late fee takes the principal rate (`S-MEM-022`). GST on the late fee falls due only when the fee is received (`S-MEM-052`). The last five lines are the receipt of the late fee alone. The bank charge figure is an example.

**7. Rent ₹80,000 for a month from an unregistered landlord, tenant a company**

| Account | Debit | Credit |
|---|---:|---:|
| Rent | 80,000.00 | |
| Landlord | | 72,000.00 |
| Tax deducted at source payable | | 8,000.00 |
| GST not creditable | 14,400.00 | |
| Reverse charge CGST payable | | 7,200.00 |
| Reverse charge SGST payable | | 7,200.00 |

Commercial rent from an unregistered person to a registered regular taxpayer is under reverse charge (`01-073`, `01-269`); the rate is 18% (`S-MEM-042`); deduction on building rent is 10% above ₹50,000 a month for the payers covered by `02-027`. The credit is treated as lost because the outlet supplies only at a no-credit rate.

**8. Stylist rents a chair for ₹15,000 a month**

| Account | Debit | Credit |
|---|---:|---:|
| Stylist receivable | 17,700.00 | |
| Chair rental income | | 15,000.00 |
| Output CGST | | 1,350.00 |
| Output SGST | | 1,350.00 |

The 18% used here follows the commercial renting rate (`S-MEM-042`). Letting a chair with common facilities is read as renting or as a support service; both carry 18%, so the entry is the same. In a revenue share the party named on the customer's bill is treated as the supplier to the customer, and the contract and the bill must say the same thing. This is a reading for an adviser to confirm.

**9. Commission on a ₹4,000 service and ₹1,000 product sold by one stylist, at 10% and 5%**

| Account | Debit | Credit |
|---|---:|---:|
| Staff commission expense | 450.00 | |
| Staff payouts payable | | 450.00 |

**10. Franchisee books royalty of 6% on ₹8,00,000 of sales**

| Account | Debit | Credit |
|---|---:|---:|
| Royalty expense | 48,000.00 | |
| GST not creditable | 8,640.00 | |
| Franchisor | | 51,840.00 |
| Tax deducted at source payable | | 4,800.00 |

Royalty is shown with 18% GST (`01-276`) and 10% deduction (`02-040`). The example assumes that royalty already paid in the tax year has crossed the deduction threshold.

**11. Tips of ₹1,500 collected by UPI and paid to staff**

| Event and account | Debit | Credit |
|---|---:|---:|
| Collection: Bank | 1,500.00 | |
| Collection: Tips payable | | 1,500.00 |
| Payout: Tips payable | 1,500.00 | |
| Payout: Cash | | 1,500.00 |

**12. Co-working: ₹10,000 seat fee plus 18% GST and a ₹20,000 refundable deposit, both by bank transfer**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | 31,800.00 | |
| Co-working revenue | | 10,000.00 |
| Output CGST | | 900.00 |
| Output SGST | | 900.00 |
| Security deposits received | | 20,000.00 |

## GST

### Classification and rates

| Supply | Parameter and current value | Claim |
|---|---|---|
| Beauty and physical well-being, including salons, gyms, fitness centres and yoga (group 99972) | gst.rate = 5% without input tax credit from 22 September 2025; 18% with credit before. The 5% rate is mandatory: there is no choice of 18% with credit | `S-MEM-015`, `S-MEM-043`, `S-LGS-017` |
| Gym and fitness: limited same-line input credit | Not in force. The 57th GST Council recommended it on 8 October 2026, but notification 06/2026, in force from 1 November 2026, gives the credit to hotels, restaurants, catering and electric vehicle services and does not touch group 99972. The credit setting stays off | `S-MEM-055`, `S-LGS-021` |
| Hair oil, shampoo, toilet soap bars | gst.rate = 5% | `S-MEM-046` |
| Talcum powder, face powder and shaving goods | gst.rate = 5% | `S-LGS-112` |
| Other make-up and skin-care preparations | gst.rate = 18% | `S-LGS-112` |
| Kajal, kumkum, bindi and any other retail product | gst.rate by HSN and date from the rate table | `S-LGS-112`; the rate comes from the item's own heading |
| Co-working seats and cabins (commercial renting) | gst.rate = 18% | `S-MEM-042` |
| Intellectual property use, such as franchise royalty | gst.rate = 18% | `01-276` |

The 5% rate is without credit, so credit on inputs used for those services is not taken. Credit on inputs shared with other supplies, such as retail sales, is apportioned as if the no-credit service were exempt (`S-MEM-045`). Credit on goods bought for resale stays available under the normal rules.

### Time of supply, invoices and advances

- An advance for a service is taxed when received, to the extent paid (`S-MEM-004`).
- A plan longer than three months with periodic payments is a continuous supply (`S-MEM-005`). Where the due date is in the contract, the invoice is issued by that date (`S-MEM-006`), even if the debit later fails.
- Other service invoices are normally due within 30 days of supply (`01-061`).
- If service stops midway, the part supplied is invoiced then (`S-MEM-007`).
- The voucher time-of-supply rule was omitted from 1 October 2025 (`S-MEM-048`).
- A late fee or interest for delayed payment is taxed when it is received, not when it is charged (`S-MEM-052`).
- A refundable deposit is not payment for a supply until the business applies it as consideration (`S-MEM-053`).
- When a rate changes, a plan both invoiced and paid before the change keeps the old rate, even for later sessions. If only the invoice or only the payment came before the change, the later event fixes the time of supply and so the rate (`S-MEM-054`).
- An instalment plan is tested instalment by instalment on three dates: service, invoice and payment (`S-LGS-119`). Service given before the change keeps the old rate if either its invoice or its payment was also before the change. Service given after the change takes the new rate unless both were before it.

### Vouchers, packages and gift cards

| Instrument | GST treatment |
|---|---|
| Stored-value gift card | Sale is not a supply; tax on the redemption at the rate of what is bought (`S-MEM-016`), on the money value redeemed (`S-LGS-086`). The separate voucher time rule was omitted from 1 October 2025 (`S-LGS-064`), so the money taken for the card fixes no tax date |
| Gift card sold through a reseller on own account | The reseller's margin is not taxed (`S-MEM-017`) |
| Gift card sold by an agent for commission | The agent pays GST on the commission (`S-MEM-017`) |
| Unused card balance | No GST (`S-MEM-018`) |
| Prepaid package of named services | Treated by the pack as an advance for those services, taxed at sale (a reading that needs an adviser; see Not verified) |
| Membership | Advance or continuous supply, taxed on receipt or invoice (`S-MEM-004`, `S-MEM-006`) |

### Credit held on 22 September 2025

A salon or gym whose services moved from 18% with credit to 5% without credit may have held consumables and capital goods on which it had taken credit. Credit used only for the 5% service must not be kept, and common credit is reversed as if that service were exempt (`S-LGS-018`). The reversal for businesses moving to composition or to wholly exempt supplies (`S-LGS-019`) is a different rule and is not the reason used here. No circular fixes the working for opening stock, and the official questions and answers speak only of supplies that became exempt (`S-LGS-020`), so SEC-MEM-R-060 prepares a proposal and an adviser approves the figure.

### Composition and registration

- The general registration threshold for services is aggregate turnover above ₹20 lakh, ₹10 lakh in named special category States (`S-MEM-044`).
- A salon or gym cannot normally use goods composition; it can opt under section 10(2A) if preceding-year turnover is up to ₹50 lakh, with no non-taxable or inter-State outward supply and no services through a tax-collecting operator, and if it is not a notified, casual or non-resident supplier (`S-MEM-001`). The rate is 3% central tax plus 3% State tax (`01-014`; the State half is taken to mirror it).
- All registrations on one PAN must opt together (`S-MEM-003`). No tax is collected from the customer and no credit is taken (`S-MEM-002`).
- At 6% borne by the business on all turnover, composition can cost more than the 5% normal rate that is charged to the customer. The pack must show the comparison before the owner opts.
- A composition taxpayer is outside the reverse charge on commercial rent from an unregistered person (`01-269`).

### Reverse charge, credit and documents

- Commercial rent from an unregistered landlord: reverse charge for registered regular taxpayers (`01-073`, `01-269`). A residential dwelling rented to a registered person is also under reverse charge (`01-382`).
- A corporate customer paying for staff gym or salon benefits has its credit blocked unless an exception applies (`S-MEM-011`).
- E-invoicing applies to B2B supplies of a business above the notified turnover, currently ₹5 crore (`07-130`).
- E-way bills arise only for movement of goods, under the core rules.
- From 1 January 2027, a business covered by e-invoicing also reports its reverse-charge self-invoices for supplies from unregistered persons, such as rent, for e-invoice registration (`01-309`).
- Where a booking or marketplace platform collects the money for services or goods sold through it, it collects GST at source under section 52 (central rate 0.25%, with a matching State rate) (`01-191`, `01-190`). [core] The tax engine must record it for credit to the cash ledger. A composition taxpayer cannot supply services through such an operator (`S-MEM-001`).

### Place of supply

Personal grooming, fitness, beauty and health services are supplied where performed (`S-MEM-013`). A registered corporate customer in another State does not change this. Co-working, treated as a grant of rights to use property, is supplied where the property is (`S-MEM-014`).

### Returns

| Event | GSTR-1 | GSTR-3B |
|---|---|---|
| Sales to unregistered and registered customers | B2C and B2B tables; HSN summary in Table 12 (`01-031`) | 3.1(a) (`01-388`) |
| Advance with receipt voucher and no invoice in the period | Table 11A (`11-075`) | 3.1(a) |
| Invoice against an earlier advance | Invoice, with adjustment in Table 11B (`11-077`) | Net in 3.1(a) |
| Credit notes | Credit note tables | Reduce 3.1(a) |
| Rent under reverse charge | Not an outward supply | 3.1(d) (`01-239`) |
| Gift card sale and breakage | Not reported (design decision: not a supply) | Not reported |

A composition taxpayer files CMP-08 quarterly and GSTR-4 yearly (`01-169`, `01-170`).

## Income tax and other levies

| Payment or receipt | Provision | Current value |
|---|---|---|
| Salary of employed stylists and trainers | section 392 (old 192) | Slab-based (`02-017`) |
| Commission to an agent or referrer | section 393(1), Table 1(ii) (old 194H) | 2% above ₹20,000 (`02-025`) |
| Contract work, such as housekeeping or manpower | section 393(1), Table 6(i) (old 194C) | 1% or 2%; ₹30,000 single, ₹1 lakh total (`02-038`) |
| Professional fees and royalty | section 393(1), Table 6(iii) (old 194J) | 10% for professional fees and most royalties, above ₹50,000 (`02-040`) |
| Rent paid by specified payers | section 393(1), Table 2(ii) (old 194I) | 10% on building, ₹50,000 a month (`02-027`). Worked on the rent without GST where the GST is shown separately (`S-LIT-004`, `S-LIT-002`). A co-working fee defaults to rent of a building; the user may choose contract work, with a reason, where services outweigh the space |
| Rent paid by other individuals and HUFs | section 393(1), Table 2(i) (old 194IB) | 2% above ₹50,000 a month (`02-026`) |
| Sales through a booking or marketplace platform, deducted by the platform | section 393(1), Table 8(v) (old 194O) | 0.1% of gross; nil for an individual or HUF with PAN or Aadhaar and annual gross up to ₹5 lakh (`02-046`) |

The test for which individuals and HUFs must deduct is in `02-021`.

- Presumptive taxation under section 58 (old 44AD) is open to eligible resident individuals, HUFs and non-LLP firms up to ₹2 crore, or ₹3 crore where cash receipts are at most 5%; agency and commission businesses are excluded (`02-126`).
- Receipts of ₹2,00,000 or more from a person in a day, for one transaction or one occasion must not be in cash (section 186, old 269ST) (`02-137`).
- Loans and deposits of ₹20,000 or more, counting amounts outstanding, must be accepted and repaid by account-payee or electronic modes (sections 185 and 188) (`02-138`). Test refundable deposits against this.
- Tips that customers give through the employer are not salary for tax deduction (`S-MEM-049`).
- Under the Code on Wages, commission is among the listed exclusions from wages, subject to the rule that adds back exclusions above half of total pay (`03-016`, `03-017`).
- Professional tax is a State levy and is run by the payroll module from State parameters.

## Licences, registers and regulators

| Item | Effect on software |
|---|---|
| GST records | Keep for 72 months from the annual return due date, longer if proceedings are open (`S-MEM-047`) |
| Consumer protection | Plan terms must not require manifestly excessive deposits, disproportionate penalties or unreasonable conditions (`S-MEM-029`) |
| Refunds for deficient service | Refusing to withdraw and refund within the stated period, or 30 days if none, is an unfair trade practice (`S-MEM-030`) |
| Online subscriptions | Cancellation must not be made impossible, hidden or complex (`S-MEM-032`) |
| Card and UPI mandates | RBI e-mandate framework (`S-MEM-024` to `S-MEM-027`) |
| Own gift cards | A closed system instrument needs no RBI authorisation but cannot pay for third-party services (`S-MEM-028`). The Reserve Bank describes the class as not permitting cash withdrawal (`S-LGS-053`), so a card that can be cashed may fall outside it. As of 28 December 2026 the Reserve Bank's draft 2026 directions were not found in final form; the text in force is the one cited |
| State registrations (shops and establishments, trade licence) | Store number, expiry and renewal reminder; contents differ by State |

### Recurring collection

- The e-mandate framework covers cards, prepaid instruments and UPI (`S-MEM-024`). Registration and the first debit need additional factor authentication; the mandate has a validity period and can be withdrawn at any time (`S-MEM-025`).
- The issuer gives notice at least 24 hours before a debit and the customer may opt out of that debit (`S-MEM-026`).
- Debits up to ₹15,000 need no further authentication (`S-MEM-027`). An annual fee above that needs it.
- UPI AutoPay is the UPI form of such mandates (`10-250`).
- Bank-account mandates (e-NACH) are registered with a one-time authentication (`S-MEM-041`). They run on NPCI rules that were not verified here.
- A failed electronic transfer for want of funds can be an offence, with a procedure like cheque dishonour, only if it paid a legally enforceable debt, the business gives written notice within 30 days and the member does not pay within 15 days of the notice (`S-MEM-033`). The software records the bank's return reason and date; it does not start legal action.

## Branches, chains and franchises

See [organisation patterns](/multi-entity/patterns/).

| Arrangement | Money terms |
|---|---|
| Own outlets, one company | One ledger with outlet dimension; separate GSTIN per State; transfers of stock between States are supplies between distinct registrations under core rules |
| Franchise, franchisee operates | Franchisee bills the member and owes the GST; pays royalty, marketing fee and product cost to the franchisor |
| Franchisor operates, investor owns (managed) | Operator collects; settlement to owner by contract |
| Chain-wide membership or card | Selling outlet holds the liability; the serving outlet earns it on redemption through an inter-outlet settlement |

Where the selling and serving outlets are different legal persons, a brand-wide gift card pays for a third party's service. The closed system test (`S-MEM-028`) may then not be met. [core] The compliance check on the voucher programme must flag this; enabling it with no legal view recorded is a check at level warn, and the entity may raise it. [decision SWEEP-SEC4-36]

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Deferred revenue roll-forward | Opening, sold, earned, refunded, expired, closing | Monthly |
| Unused sessions and balances by customer and expiry | What service do we still owe | Weekly |
| Expiring in the next 30 days | Whom to call for renewal | Daily |
| Collections against revenue | Why cash and profit differ | Monthly |
| Mandate status and failed debits | What to chase | Daily |
| Provider commission statement | What each stylist or trainer earned | Weekly or monthly |
| Service line and product margin | Which services make money after consumables and commission | Monthly |
| Consumable usage against standard | Is product being wasted or taken | Monthly |
| Freeze, transfer, refund and discount log | Who approved what | Weekly |
| Active members, renewals and churn | Is the base growing | Monthly |
| Royalty and inter-outlet settlement | What each outlet owes | Monthly |

## Pain points and tools in use today

- Salon software already reports liability for gift cards and deposits and expired value (`S-MEM-039`), and sets commission rules by item type (`S-MEM-040`).
- Gym software handles freeze with billing pause and end-date extension (`S-MEM-037`, `S-MEM-038`).
- The gap this pack targets is the link from these operational records to a ledger with correct GST and deferred revenue. That gap is common practice, not sourced.
- Added in audit as the reviewer's judgement, not researched: the owner's sharpest daily worry is services given and not billed, sessions marked used without the member present, and discounts given freely at the desk. SEC-MEM-R-059 answers this.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledger, GST returns, bank reconciliation | [core] | Standard settings | Day one |
| Retail and consumable stock | [module: inventory] | Standard settings | Day one |
| Counter billing and split payment | [core] [module: point of sale] | Standard settings | Day one |
| Payroll for employed staff | [module: payroll and HR] | Standard settings | Next |
| Accounts overlay | [core] · sector configuration | Chart overlay | Day one |
| Plans, packages, gift cards | [core] · sector configuration | Field definitions | Day one |
| Deferred revenue schedule and redemption | [core] · sector configuration | Account bindings, register | Day one |
| Receipt, refund, credit note, gift receipt, contract | [core] · sector configuration | Document template | Day one |
| Rates and thresholds | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| Freeze, transfer, upgrade, cancel | [core] · sector configuration | Account bindings, review settings | Day one |
| Mandates and failed debits | [core] · sector configuration | File map | Next |
| Commission, revenue share, chair rent | [core] · sector configuration | Account bindings, report | Next |
| Franchise royalty and inter-outlet settlement | [core] · sector configuration | Account bindings | Next |
| Appointment or access-control app feed | [core] · sector configuration | File map | Later |
| Liability and renewal agent | [core] · sector configuration | Job template | Later |

## Requirements

Checks named here are at the default level and the entity may raise them. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/).

### Plans and sales

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-001 [India] | Every plan must have a type (time, count, stored value or hybrid) that fixes its tax and revenue rule. A sale with no type goes through: the money is held unreleased in deferred revenue, tax follows the plan's tax class (else it is marked "tax undetermined"), and an exception asks for the type. [decision SWEEP-SEC4-37] | `S-MEM-016`, `S-MEM-004` |
| SEC-MEM-R-002 | A sale must snapshot the plan terms and terms version; later plan edits must not change sold contracts. | Design decision: refunds and disputes turn on the terms agreed |
| SEC-MEM-R-003 | The contract document must print price with tax, validity, freeze, transfer, upgrade, refund, cancellation and expiry terms. | `S-MEM-029`, `S-MEM-030` |
| SEC-MEM-R-004 [India] | Every payment received must produce a tax invoice, bill of supply, receipt voucher or gift card receipt before the transaction closes. | `S-MEM-008`, `S-MEM-031` |
| SEC-MEM-R-005 | A mixed bill of services and products must compute tax line by line at each line's rate. | `S-MEM-015`, `S-MEM-046` |
| SEC-MEM-R-006 [India] | A discount given at sale must show on the invoice and reduce taxable value. | `S-MEM-010` |
| SEC-MEM-R-007 | A bundle of a plan and a product must split the price by stated standalone prices, with the split stored; rounding difference goes to the largest line. | Design decision: rate and revenue timing differ per part |

### Deferred revenue and redemption

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-008 | Money for unserved services must post to a contract liability, net of GST, not to revenue. | `S-MEM-034` |
| SEC-MEM-R-009 | Time plans must release revenue per active day; the last release must absorb rounding so that released total equals the deferred amount. | Design decision: exact clearing of the liability |
| SEC-MEM-R-010 | Count plans must release the per-session value on each recorded redemption; the last session absorbs rounding. | `S-MEM-050` |
| SEC-MEM-R-011 | A joining or registration fee must be deferred with the plan unless a distinct service is delivered for it and documented. | `S-MEM-036` |
| SEC-MEM-R-012 | Redemption against an expired, frozen, cancelled or fully used plan is a check at level warn; the person or caller may go on. [decision SWEEP-SEC4-38] | Design decision: the record protects the liability register |
| SEC-MEM-R-013 | Free or bonus sessions must be added to the count and the price spread over all sessions. | Design decision: no zero-value session hides consideration |
| SEC-MEM-R-014 | The deferred revenue register must reconcile to the ledger balance at every period close; a difference is a check at level ask for a reason. [decision SWEEP-SEC4-18] | Design decision: control account rule |
| SEC-MEM-R-015 | On expiry the unused value must move to breakage income by a dated job with a preview; an estimate-based method must be opt-in with its rate stored. | `S-MEM-035` |
| SEC-MEM-R-016 [India] | Package expiry must not reverse GST already paid; stored-value expiry must not create GST. | `S-MEM-018`, `S-MEM-021` |

### Gift cards and vouchers

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-017 [India] | A gift card sale must post to a liability with no GST and must not print as a tax invoice. | `S-MEM-016` |
| SEC-MEM-R-018 [India] | Redemption must tax the underlying service or product at the rate on the redemption date. | `S-MEM-016` |
| SEC-MEM-R-019 | A redemption that would take a card balance below zero is a check at level warn, and the negative balance shows on the exception list; the same redemption is never counted twice; a part-payment by card must be one tender in a split payment. [decision SWEEP-SEC4-31] | Design decision: overspending must be visible |
| SEC-MEM-R-020 [India] | Cards are for the issuing legal entity by default; allowing other sellers with no recorded legal approval is a check at level warn that shows the consequence. [decision SWEEP-SEC4-36] | `S-MEM-028` |
| SEC-MEM-R-021 | Redeeming a card for cash where the terms do not allow it asks for a reason (level: ask for a reason); the entity may set ask for approval. [decision SWEEP-SEC4-1] The message says that cashing out may take the card outside the closed-system class. Sending money back to the payment source for a cancelled purchase is a refund, not cash redemption, and raises no check. | Design decision: fraud control; `S-LGS-053`, `S-LGS-054` |
| SEC-MEM-R-022 [India] | Commission paid to a card reseller acting as agent must be booked as a purchase of service; a principal-to-principal sale at discount must book the discount, not a service. | `S-MEM-017` |

### GST determination

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-023 [India] | Rates must come from parameter gst.rate by SAC or HSN and supply date, never from code. | `S-MEM-015` |
| SEC-MEM-R-024 [India] | Place of supply for grooming, fitness and beauty must default to the outlet where performed; for a chain-wide plan paid in advance, the selling outlet, flagged for review if another State serves it. | `S-MEM-013`; design decision for the advance |
| SEC-MEM-R-025 [India] | For plans that are a continuous supply (period above parameter gst.continuous_supply.min_months, with due dates), invoices must be raised on or before each due date whether or not the money has arrived. | `S-MEM-005`, `S-MEM-006` |
| SEC-MEM-R-026 [India] | Advances without invoices must flow to Table 11A and their adjustment to 11B. | `11-075`, `11-077` |
| SEC-MEM-R-027 [India] | Common credit must be apportioned treating no-credit-rate services as exempt, with the working kept per month. | `S-MEM-045` |
| SEC-MEM-R-028 [India] | Composition eligibility must test turnover against the parameter, inter-State supply, tax-collecting operator supply and all registrations on the PAN. Before the owner opts, the system must show a comparison for the last twelve months of sales: tax borne at the composition rate on all turnover, against the tax charged to customers at the normal rate plus the input credit given up. When turnover crosses the limit the system must say so the same day and show that the option lapses from that day; switching to tax invoices is the default, and issuing a bill of supply after that day is a check at level warn. | `S-MEM-001`, `S-MEM-003` |
| SEC-MEM-R-029 [India] | A composition outlet must print a bill of supply with no tax line. | `S-MEM-002`, `01-066` |
| SEC-MEM-R-030 [India] | Rent from an unregistered landlord must raise a self-invoice and reverse-charge liability for a regular taxpayer, and none for a composition taxpayer. | `01-073`, `01-269` |

### Freeze, transfer, upgrade, cancel and refund

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-031 | A freeze must stop revenue release and mandate billing where the terms say so, extend the end date by the frozen days and check the plan's limits; a freeze beyond them is a check at level warn. [decision SWEEP-SEC4-39] | `S-MEM-037`, `S-MEM-038` |
| SEC-MEM-R-032 [India] | Freeze, transfer and upgrade fees must be invoiced as separate taxable lines. | Design decision: each is consideration charged to the member |
| SEC-MEM-R-033 | A transfer must move the remaining liability to the new member with both histories linked and no new revenue. | Design decision: same obligation, new holder |
| SEC-MEM-R-034 | An upgrade must credit the unserved value of the old plan against the new one and invoice only the difference. | Design decision: avoids double tax and double revenue |
| SEC-MEM-R-035 [India] | A refund after invoice must issue a credit note; before invoice, a refund voucher. | `S-MEM-019`, `S-MEM-020` |
| SEC-MEM-R-036 [India] | After the credit note time limit, the software refunds by default without reducing GST and says so before the user confirms; reducing GST is a check at level warn. [decision SWEEP-SEC4-15] | `S-MEM-012` |
| SEC-MEM-R-037 [India] | Cancellation and late fees must be taxed at the rate of the plan, with tax on a late fee falling due only on receipt; a cheque dishonour penalty must be booked without GST. A bounce charge on a failed card, UPI or bank mandate is booked the same way by default, with a note that the circular names cheques only; the entity may choose to tax it. | `S-MEM-021`, `S-MEM-022`, `S-MEM-023`, `S-MEM-052`, `S-LGS-070` |
| SEC-MEM-R-038 | Every refund must show a computation (paid, used, fees, tax, net). Above a set limit it asks for a reason (level: ask for a reason); the entity may set ask for approval. [decision SWEEP-SEC4-1] | Design decision: dispute evidence |
| SEC-MEM-R-039 [India] | An online-sold plan must be cancellable online. | `S-MEM-032` |

### Recurring collection

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-040 [India] | A mandate record must hold rail, reference, maximum, validity and status; a debit above the maximum or past validity must not be sent. This stays a block: the mandate is the customer's permission to debit, and no more than it gives may be drawn. [decision SWEEP-SEC4-40] | `S-MEM-025` |
| SEC-MEM-R-041 [India] | For card and UPI debits above the free limit parameter, the software must expect customer authentication and not treat the debit as collected until confirmed. | `S-MEM-027` |
| SEC-MEM-R-042 [India] | A debit date should be at least mandate.predebit_notice_hours after the request to the issuer; an earlier date is a check at level warn, and the user is told before the request is sent that the issuer gives notice at least 24 hours before a debit (`S-MEM-026`). [decision SWEEP-SEC4-41] | `S-MEM-026` |
| SEC-MEM-R-043 | A failed debit must reopen the receivable, store the reason, stop retries after a set number and suspend access only as the terms allow. | Design decision: no surprise debits or lockouts |
| SEC-MEM-R-044 | Withdrawal of a mandate must stop future debits but must not cancel the contract by itself. | Design decision: payment permission and contract are separate |
| SEC-MEM-R-045 | Gateway settlements must reconcile gross, fee, GST on fee and net, item by item. | Design decision: core bank reconciliation |

### Providers, tips and franchise

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-046 | Commission rules must be set by item type and event (sale or redemption), and a refund must claw back the related commission. | `S-MEM-040`; design decision on clawback |
| SEC-MEM-R-047 [India] | Each provider must have a relationship type that routes pay to payroll, vendor payment with deduction, or rent receivable. | `02-017`, `02-025`, `02-038` |
| SEC-MEM-R-048 [India] | Deduction rates and thresholds must be parameters tracked cumulatively per payee and tax year. | `02-025`, `02-040` |
| SEC-MEM-R-049 | Tips must post to a liability, never to revenue, with a payout sheet per person. | `S-MEM-049` |
| SEC-MEM-R-050 | Royalty must be computed from a defined base (collections or redeemed revenue, net of GST and refunds) stored in the franchise terms. | Design decision: the two bases differ for prepaid plans |
| SEC-MEM-R-051 | Cross-outlet redemption must create a settlement entry between selling and serving outlets. | Design decision: liability follows the seller |

### Daily control

Added in audit as the reviewer's judgement of what the owner of such a business most needs; not researched.

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-059 | The day close for an outlet must list, per provider: appointments marked done and member check-ins that have no bill and no redemption against them; bills with a discount above the provider's or cashier's set limit; bills cancelled or credit notes raised that day with the user; redemptions recorded with no check-in or appointment; and takings by tender against the till count, UPI and card settlements. Appointments and check-ins come from the system's own records or from an imported feed; where neither exists the list shows bills and tenders only and says that visits are not being compared. Closing the day with items on the list is a check at level warn, and the items stay on the exception list. | Design decision: unbilled services, false redemptions and free discounts are the main leak in a service counter |

### Limits and reporting

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-052 [India] | A cash receipt at or above parameter it.cash_receipt.limit per person per day, transaction or occasion must raise a check at level warn that shows the bar. [decision SWEEP-SEC4-5] | `02-137` |
| SEC-MEM-R-053 [India] | Refundable deposits at or above parameter it.loan_deposit.mode_limit, counting outstanding amounts, are accepted and repaid by banked modes by default; a cash one is a check at level warn that shows the breach. [decision SWEEP-SEC4-5] | `02-138` |
| SEC-MEM-R-054 | The pack must give the reports in the reports section, each tracing to vouchers. | Design decision: core audit trail |
| SEC-MEM-R-055 | Health notes, photos and biometrics must not be copied into accounting records. | Design decision: finance needs only identity and amounts |

### Platforms, deposits and rate changes

| Id | Requirement | Basis |
|---|---|---|
| SEC-MEM-R-056 [India] | A platform settlement must record gross, commission, GST collected at source and income tax deducted at source separately, and match the two tax amounts to the portal statements. | `01-191`, `02-046` |
| SEC-MEM-R-057 [India] | A refundable deposit must carry no GST until an authorised adjustment applies it to a charge; that adjustment must call the tax engine. | `S-MEM-053` |
| SEC-MEM-R-058 [India] | On a rate change the tax engine must fix each plan's rate from the invoice date and payment date, and must not recompute a plan that was invoiced and paid before the change. For an instalment plan the test runs on each instalment and the three dates are kept with the invoice. | `S-MEM-054`, `S-LGS-119` |
| SEC-MEM-R-060 [India] | Opening balances of a salon, gym or other 5% no-credit business must include a step that lists the consumables and capital goods held on 22 September 2025 with the credit taken on each. It proposes a reversal for stock later used for the 5% service, and for capital goods the share for the remaining months under the capital goods rule. The proposal posts only when a person accepts it; loading without it is a check at level warn. The working is marked for the adviser. | `S-LGS-017`, `S-LGS-018` |

## Edge cases and scenarios

The levels named here are defaults; the entity may raise them.

| Situation | Correct treatment |
|---|---|
| 1. Member cancels an annual plan sold last financial year, after 30 November | Refund the agreed amount; no credit note reducing tax (`S-MEM-012`). Debit the deferred balance; the GST share is a cost |
| 2. Rate changes between sale of a gift card and redemption | Tax at the rate applying to the redemption (`S-MEM-016`) |
| 3. Package invoiced and paid at 18% before 22 September 2025, sessions used after | No recomputation; the old rate stands (`S-MEM-054`). Release revenue as sessions are used. If only the invoice or only the payment preceded the change, the tax engine applies section 14 |
| 4. Gym closes an outlet with members unserved | Offer transfer or refund; keep the liability until settled. Refusing refund for discontinued service risks a consumer claim (`S-MEM-030`) |
| 5. Customer pays with a gift card for a product and returns it | Credit note for the product; restore the card balance, not cash |
| 6. Debit fails on the 5th; member keeps attending | Invoice stands (`S-MEM-006`); receivable open; revenue still releases, with a doubtful-debt review under AS 9 collection doubt (`S-MEM-051`) |
| 7. Debit succeeds twice | Second amount is a liability to the member; refund or adjust on consent |
| 8. Freeze requested after sessions already booked | Warn that sessions are booked and offer to cancel the bookings first; freeze does not reverse used sessions [decision SWEEP-SEC4-39] |
| 9. Corporate buys 50 annual gym passes | B2B invoice with GSTIN; tell the buyer credit is generally blocked (`S-MEM-011`); place of supply is the outlet (`S-MEM-013`) |
| 10. Cash of ₹2,40,000 offered for a spa package | Warn that the receipt is barred at or above the limit (`02-137`); if the user goes on, it posts and shows on the exception list [decision SWEEP-SEC4-5] |
| 11. Stylist leaves; her clients' packages remain | Liability stays with the business; reassign provider; commission on redemption goes to the person who serves |
| 12. Commission already paid, then sale refunded | Recover in the next payout; show as negative line |
| 13. Member dies or relocates | Apply the contract; transfer or refund with documents; record the reason, and approval if the entity sets it [decision SWEEP-SEC4-1] |
| 14. Turnover crosses ₹50 lakh mid-year under composition | Composition lapses that day (`01-015`); start tax invoices at 5% and take no retrospective change to earlier bills of supply |
| 15. Franchisee-sold brand card redeemed at another franchisee | Warn that no legal approval is on record (SEC-MEM-R-020); if the redemption goes on, settle between the two entities [decision SWEEP-SEC4-36] |
| 16. Owner offers an unlimited lifetime plan | The sale goes through. Until a release period is chosen the money is held unreleased in deferred revenue, and an exception asks the accountant for it [decision SWEEP-SEC4-37] |

## Not verified and open questions

- How much credit on stock and capital goods held on 22 September 2025 must be reversed when a service moved to 5% without credit is not worked out in any circular (needs adviser).
- A prepaid package of named services is taxed on receipt as an advance, and that it is not a voucher is a reading no circular confirms (needs adviser).
- Who supplies the customer in a stylist revenue share, and whether a chair is let or a support service given, depends on the contract; the rate is 18% either way (needs adviser).
- Whether a bounce charge on a failed card, UPI or bank mandate is outside GST like a cheque dishonour penalty is not stated in the circular, which names cheques only (needs adviser).
- NPCI limits, retry rules and return codes for bank-account mandates are held as parameters until the member circulars are read (needs live access).
- A voluntary tip shown on the bill and passed on in full is kept out of the taxable value, a reading that no official text confirms (needs adviser).
- Licences for salons, spas and gyms, police or municipal rules and music licences are loaded from the State overlay (State-specific).

## Verification

Checked on 27 December 2026. 46 statutory claims of the first draft were re-opened at source: 44 confirmed, 2 corrected, 0 unconfirmed. Four claims were added (`S-MEM-052` to `S-MEM-055`). The draft had missed the 57th GST Council recommendation on gym input credit. The Ind AS 115 text was read from a copy because the ministry site refused automated access, and the payment systems Act from a PRS India copy.

- `S-MEM-001`: composition under section 10(2A) has five disqualifications, not two.
- `S-MEM-033`: the electronic-transfer offence needs a legally enforceable debt, notice within 30 days and non-payment within 15 days.
- Worked journal 6: GST on the late fee now falls due on receipt, not when charged (`S-MEM-052`).

## Sources

### Primary

- [CGST Act, 2017, as on 1 November 2026](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Act, 2017, State department copy](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [RBI Digital Payments E-mandate Framework, 2026](https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=13374)
- [Dark patterns guidelines, Gazette](https://www.ccpa.doca.gov.in/files/The%20Guidelines%20for%20Prevention%20and%20Regulation%20of%20Dark%20Patterns,%202023_1732707717.pdf)
- [57th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- [FAQ on the 56th GST Council](https://gstcouncil.gov.in/sites/default/files/2025-09/faq_0.pdf)
- [Consolidated rate notification 11/2017](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_11.pdf)
- [AS 9, Revenue Recognition](https://resource.cdn.icai.org/251as9new.pdf)
- [Central tax notification 15/2024](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf)
- [IGST Act, 2017](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)
- [Circular 243/37/2024-GST on vouchers](https://gstcouncil.gov.in/sites/default/files/2025-01/circular-no-243-2024.pdf)
- [Circular 137/07/2020-GST](https://cbic-gst.gov.in/pdf/Circular_Refund_137_7_2020.pdf)
- [Circular 178/10/2022-GST](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-178-08-2022-cgst.pdf)
- [56th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [RBI Master Directions on prepaid instruments](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12156)
- [Consumer Protection Act, 2019](https://goacivilsupplies.gov.in/wp-content/uploads/2025/05/Consumer-Protection-Act-2019.pdf)

### Product documentation

- [Gymdesk freezing members](https://docs.gymdesk.com/en/help/docs/freezing-unfreezing-members)
- [GymPoint managing memberships](https://gympoint.ai/knowledge-base/members/managing-memberships/)
- [Fresha liability summary](https://www.fresha.com/help-center/knowledge-base/reports/349-liability-summary-article-1)
- [Zenoti commission management](https://www.zenoti.com/platform/commission-management)
- [PhonePe on e-NACH](https://business.phonepe.com/articles/what-is-an-e-nach-mandate-complete-guide-for-subscription-businesses)
- [BUSY on commercial rent GST](https://busy.in/gst-rates/commercial-rent/)

### Secondary

- [Ind AS 115, copy](https://webtel.in/Image/INDAS115.pdf)
- [Payment and Settlement Systems Act, PRS India copy](https://prsindia.org/files/bills_acts/acts_parliament/2007/the-payment-and-settlement-systems-act-2007.pdf)
- [A2Z Taxcorp on Notification 06/2026](https://a2ztaxcorp.net/services-rate-notification-amended-itc-in-the-same-line-of-business-allowed-for-5-hotel-accommodation-restaurant-and-outdoor-catering-services-5-option-for-passenger-transport-and-renting-of-electr/)
- [ITC Limited v. CIT report](https://itatonline.org/archives/itc-limited-vs-cit-supreme-court-s-15-17-192-concept-of-salary-explained-held-that-as-tips-are-paid-to-employees-of-the-assessee-from-an-outsider-on-a-voluntary-basis-and-the-employees-ha/)
