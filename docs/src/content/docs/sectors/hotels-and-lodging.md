---
title: "Hotels and lodging"
description: "What the platform must do for budget and business hotels, lodges, resorts, serviced apartments, homestays, banquet halls and franchised or managed hotels in India."
sidebar:
  order: 6
---

[pack] SEC-HTL requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 28 December 2026. Points that are still open are listed under [Not verified and open questions](#not-verified-and-open-questions). Food outlets inside a hotel also follow [restaurants and food service](/sectors/restaurants-and-food-service/).

Terms used on this page:

| Term | Meaning |
|---|---|
| Folio | The running account of one stay or one event, with every charge and payment |
| Guest ledger | Balances of folios still open, mostly guests in house |
| City ledger | Balances moved off folios to a company, agent or platform that pays later |
| Night audit | The day-end run that posts room charges, checks outlet postings and locks the business date |
| Business date | The hotel's trading date, which changes at night audit and not at midnight |
| OTA | Online travel agent: a booking platform; in GST law usually an electronic commerce operator (ECO) |
| Specified premises | A hotel premises that meets the value test or has opted in; it changes the GST rate on food and events there |
| PMS | Property management system: front office software |

## Who this covers

The size and staffing columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Budget hotel or lodge | 10 to 40 rooms, family owned | Front desk keeps the register; owner or clerk books | Monthly, for returns |
| Business hotel | Rooms, restaurant, meeting rooms | Accounts department, night auditor | Continuous; auditor yearly |
| Resort | Rooms, several outlets, spa, events, packages | Accounts department | Continuous |
| Serviced apartment | Long stays, monthly billing | Manager and clerk | Monthly |
| Homestay | A few rooms in a home, mostly platform bookings | Owner | Quarterly or yearly |
| Banquet or marriage hall | Event-based, advances, outside or own caterer | Owner and clerk | Around events and return dates |
| Franchised hotel | Owner operates under a brand | Owner's accounts team | Continuous, plus brand audits |
| Managed hotel | Operator runs it for the owner | Operator's team; owner reviews | Continuous |

## How money moves

~~~mermaid
flowchart TD
  R["Reservation: direct, OTA, agent, company"] --> C[Check-in and folio]
  C --> P["Outlet charges: food, laundry, spa, minibar"]
  C --> N["Night audit: room charge and day close"]
  P --> N
  N --> O[Check-out and invoice]
  O --> T["Cash, UPI, card"]
  O --> L[City ledger]
  R --> A[Advance held]
  A --> O
  L --> S["Company or agent pays"]
  R --> X["OTA collects and pays out"]
  T --> B[Bank reconciliation]
  S --> B
  X --> B
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Reservation advance | Receipt voucher, booking confirmation | As booked | Front office |
| Room and package charges | Night audit posting | Every night | Night auditor |
| Outlet charges to room | Signed KOT or slip, point of sale bill | As used | Outlet cashier |
| Check-out | Tax invoice from folio, settlement receipt | Daily | Front desk |
| OTA prepaid stay | Booking, payout statement, commission invoice | Payout cycle | Accounts |
| Pay-at-hotel OTA stay | Folio receipt, commission invoice | Monthly or per cycle | Accounts |
| Corporate and agent credit | City ledger statement | Monthly | Accounts |
| Event | Booking contract, function sheet, final bill | Per event | Sales, accounts |
| Franchise and management fees | Fee statement, invoice | Monthly | Owner's accounts |
| Foreign guest reporting | Form III | Within a day of arrival and departure | Front office |

Online travel agent commission invoices can arrive two to four weeks after the stay (`S-HTL-058`).

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Property | State, GSTIN, specified-premises status by financial year with declaration reference, night audit cut-off, FSSAI number, liquor licence, Sarais or lodging registration | Rate, date and print rules |
| Room type and room | Unit identifier, capacity, extra-bed rule | Value of supply per unit per day |
| Rate plan | Meal plan (room only, with breakfast, with all meals), inclusions, cancellation and no-show terms | Composite supply and forfeiture |
| Guest | Identity document type and number (restricted), nationality, address, company, GSTIN | Register, Form III, invoice |
| Booking source | Direct, OTA, agent, company; who collects money; commission rule; operator GSTIN; country of operator | Settlement and tax |
| Company account | Credit limit, credit days, billing instructions, purchase order need | City ledger |
| Function space | Area, rent basis, whether food is supplied | Banquet rate |
| Outlet | Revenue department, tax class, specified-premises link | Posting and departmental report |
| Management or franchise contract | Fee base, percentage, exclusions, owner reserve, other charges | Fee computation |

### Documents and what they must print

| Document | When | Notes |
|---|---|---|
| Registration card and guest register entry | Check-in | Signed; identity document recorded |
| Receipt voucher and refund voucher | Advance, and advance returned without supply | `S-HTL-031` |
| Tax invoice from folio | Check-out or interim billing | GSTIN, serial, date, SAC, value, tax by rate; hotel's State tax even for a guest from another State (`S-HTL-018`); FSSAI number where food is billed (`S-HTL-037`) |
| Bill of supply | Composition lodge | No tax charged (`S-HTL-026`) |
| Credit note | Rate correction or refund after invoice | `S-HTL-033` |
| Function contract and function sheet | Event booking | Head count, menu, hall rent, cancellation terms |
| Folio and paid-out voucher | During stay | Paid-out is cash given on the guest's behalf |

## Accounting treatment

### Chart overlay

The departmental split follows the Uniform System of Accounts for the Lodging Industry (USALI), 12th edition, adopted from 1 January 2026 (`S-HTL-059`). Rooms is Schedule 1, Food and Beverage Schedule 2, Other Operated Departments Schedule 3 (`04-237`, `04-238`, `04-239`). USALI is a management reporting standard; statutory statements still follow the entity's accounting framework.

| Core group | Accounts to add |
|---|---|
| Revenue from operations | Room revenue (by source); no-show and cancellation; food; beverage; liquor; banquet and hall rent; laundry; spa and health club; minibar; transport; other operated; rental from shops |
| Current assets | Guest ledger control; city ledger control; OTA receivable by operator; card and UPI clearing; TDS and TCS receivable; food, beverage, liquor and guest supply stock |
| Current liabilities | Advance deposits; GST outputs; reverse-charge payable; state liquor tax; paid-out and staff gratuity payable; management and franchise fees payable |
| Property, plant and equipment | Building, furniture and fittings, plant and machinery, kept apart for the credit rules |
| Direct expenses by department | Guest supplies, linen, food and beverage cost, laundry cost, OTA commission, travel agent commission |
| Undistributed expenses | Administration, sales and marketing, maintenance, energy water and waste, management and franchise fees |

See [chart of accounts](/core/chart-of-accounts/) and [external subledgers](/core/external-subledgers/), which describes how a PMS can stay the folio system and post summaries to the ledger.

### Revenue timing and dimensions

- Recognise room revenue night by night as the stay happens. An advance stays a liability until then.
- Recognise gross room value where the hotel is the seller, with commission as expense. Where an OTA buys rooms and resells them, the hotel's sale is to the OTA at the agreed price (design choice; see edge cases).
- Dimensions: property, department, outlet, room type, market segment, booking source, event.

### Worked journals

Amounts are illustrations. Rates come from the parameters in the GST section. Intra-State supply is shown unless stated.

**J1. Night audit, property not specified premises.** Rooms ₹40,000 at the lower rate, restaurant ₹10,000 at the lower rate, laundry ₹1,000 at 18%.

| Account | Debit | Credit |
|---|---|---|
| Guest ledger | ₹53,680 | |
| Room revenue | | ₹40,000 |
| Food revenue | | ₹10,000 |
| Laundry revenue | | ₹1,000 |
| Output CGST | | ₹1,340 |
| Output SGST | | ₹1,340 |

**J2. Check-outs settled, one bill moved to a company.**

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹10,000 | |
| UPI clearing | ₹23,680 | |
| City ledger, company | ₹20,000 | |
| Guest ledger | | ₹53,680 |

**J3. Advance of ₹23,600 for a stay priced above the slab, so taxed at 18%.**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹23,600 | |
| Advance deposits | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |

**J4. That stay ends.** Three nights at ₹10,000; the balance is paid by card. The tax already paid on the advance is adjusted.

| Account | Debit | Credit |
|---|---|---|
| Advance deposits | ₹20,000 | |
| Output CGST | ₹1,800 | |
| Output SGST | ₹1,800 | |
| Card clearing | ₹11,800 | |
| Room revenue | | ₹30,000 |
| Output CGST | | ₹2,700 |
| Output SGST | | ₹2,700 |

**J5. No-show; one night of ₹4,000 is retained from an advance already taxed at the room rate** (`S-HTL-029`).

| Account | Debit | Credit |
|---|---|---|
| Advance deposits | ₹4,000 | |
| No-show revenue | | ₹4,000 |

**J6. Prepaid OTA stay, registered hotel.** Room value ₹20,000 at the lower rate. First the stay is posted.

| Account | Debit | Credit |
|---|---|---|
| OTA receivable | ₹21,000 | |
| Room revenue | | ₹20,000 |
| Output CGST | | ₹500 |
| Output SGST | | ₹500 |

Then the payout. Commission ₹3,000 plus GST ₹540 is a cost, because the credit is not available against the lower-rate room. Tax collected at source is 0.5% of ₹20,000 and income tax deducted is 0.1% of ₹20,000: where GST is shown separately and the tax is deducted at credit, the base leaves GST out (`S-LIT-006`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹17,340 | |
| OTA commission | ₹3,540 | |
| GST TCS receivable | ₹100 | |
| TDS receivable | ₹20 | |
| OTA receivable | | ₹21,000 |

**J7. Pay-at-hotel OTA stay.** The guest pays the hotel; the OTA invoices commission later.

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹5,250 | |
| Room revenue | | ₹5,000 |
| Output CGST | | ₹125 |
| Output SGST | | ₹125 |
| OTA commission | ₹885 | |
| OTA payable | | ₹885 |

The operator is treated as crediting the hotel with what the guest pays directly, so it may deduct 0.1% on that amount too, here ₹5 on ₹5,000 (`02-046`) and recover it through the commission statement. The hotel then posts Dr TDS receivable, Cr OTA payable for the amount shown.

**J8. Unregistered homestay sold through an OTA under section 9(5).** The OTA pays the GST. The homestay books ₹1,000 and no tax; no income tax is deducted if the small-participant exemption applies (`02-046`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹823 | |
| OTA commission | ₹177 | |
| Room revenue | | ₹1,000 |

**J9. Company conference with food at specified premises**, billed on credit. First the bill.

| Account | Debit | Credit |
|---|---|---|
| City ledger, company | ₹2,36,000 | |
| Banquet revenue | | ₹2,00,000 |
| Output CGST | | ₹18,000 |
| Output SGST | | ₹18,000 |

Then collection, with 2% deducted by the company as contract work (`02-038`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹2,32,000 | |
| TDS receivable | ₹4,000 | |
| City ledger, company | | ₹2,36,000 |

**J10. Travel agent commission at a property where the credit is allowed.** 2% is deducted once the yearly floor is crossed (`02-025`).

| Account | Debit | Credit |
|---|---|---|
| Travel agent commission | ₹10,000 | |
| Input CGST | ₹900 | |
| Input SGST | ₹900 | |
| TDS payable | | ₹200 |
| Travel agent payable | | ₹11,600 |

**J11. Foreign OTA commission, lower-rate rooms.** The hotel pays integrated tax under reverse charge (`S-HTL-039`); here it is a cost.

| Account | Debit | Credit |
|---|---|---|
| OTA commission | ₹11,800 | |
| OTA payable | | ₹10,000 |
| IGST under reverse charge payable | | ₹1,800 |

**J12. Management base fee of 3% on ₹10,00,000**, with 10% deducted (the deduction class depends on the contract).

| Account | Debit | Credit |
|---|---|---|
| Management fee | ₹30,000 | |
| Input CGST | ₹2,700 | |
| Input SGST | ₹2,700 | |
| TDS payable | | ₹3,000 |
| Operator payable | | ₹32,400 |

**J13. Renovation of rooms, capitalised.** The credit on construction is blocked (`S-HTL-027`).

| Account | Debit | Credit |
|---|---|---|
| Building | ₹5,90,000 | |
| Contractor payable | | ₹5,90,000 |

**J14. Overbooked guest placed in another hotel.** We pay ₹10,000 plus ₹1,800 tax and sell our night at ₹7,000. The same-line credit is limited to tax at 5% of what we paid, not of what we charged (`01-278`, `S-LGS-021`).

| Account | Debit | Credit |
|---|---|---|
| Cost of outsourced accommodation | ₹11,300 | |
| Input CGST | ₹250 | |
| Input SGST | ₹250 | |
| Other hotel payable | | ₹11,800 |

## GST

### Rate parameters

"Unit value" is the value of supply of one unit of accommodation per day or equivalent.

| Parameter | Value | From | Claim |
|---|---|---|---|
| `gst.hotel.slab_value` | ₹7,500 per unit per day | 1 April 2025 | `S-HTL-001` |
| `gst.hotel.rate_low` | 5% without input tax credit; no option | 22 September 2025 | `S-HTL-006`, `S-HTL-007` |
| `gst.hotel.rate_high` | 18% with input tax credit | 22 September 2025 | `S-HTL-008` |
| `gst.hotel.same_line_itc_cap` | Central tax up to 2.5% (5% in total) of the value of accommodation bought to supply accommodation | 1 November 2026 | `S-HTL-011`, `01-278` |
| `gst.hotel.specified_declaration_window` | 1 January to 31 March of the preceding year | 1 April 2025 | `S-HTL-002` |
| `gst.hotel.longstay_exempt_limit` | ₹20,000 per person per month | 15 July 2024 | `S-HTL-028` |
| `gst.hotel.longstay_exempt_days` | 90 continuous days | 15 July 2024 | `S-HTL-028` |
| `gst.restaurant.rate_specified` | 18% with credit | 22 September 2025 | `01-034` |
| `gst.restaurant.rate_other` | 5% without credit | 22 September 2025 | `01-034` |
| `gst.banquet.rate_specified` / `rate_other` | 18% / 5% | 22 September 2025 | `S-HTL-016` |
| `gst.hall_rent.rate` | 18% | | `S-HTL-017` |
| `gst.wellness.rate` | 5% without credit | 22 September 2025 | `S-HTL-014` |
| `gst.laundry.rate` | 18% | | `S-HTL-015` |
| `gst.tcs.eco_rate` | 0.5% in total | 10 July 2024 | `01-189`, `01-190` |
| `gst.registration.threshold` | ₹20 lakh; ₹10 lakh in Manipur, Mizoram, Nagaland and Tripura | | `S-HTL-021` |
| `it.pan.hotel_cash_limit` | Above ₹1 lakh | 1 April 2026 | `S-HTL-042` |
| `it.pan.hotel_any_mode_limit` | Above ₹2 lakh per transaction, any mode of payment | 1 April 2026 | `S-HTL-061` |
| `it.cash.receipt_limit` | ₹2 lakh | 1 April 2026 | `02-137` |
| `immigration.form3.hours` | 24 hours, arrival and departure | 1 September 2025 | `S-HTL-045`, `S-HTL-046` |
| `immigration.register.retention` | At least one year | 1 September 2025 | `S-HTL-044` |

### Room rate

The rate is tested on the value actually charged for each unit for each day. An extra-bed charge is part of that value (`S-HTL-009`). Two nights at different prices can therefore carry different rates on one folio.

A meal plan sold with the room is a composite supply: one bundle taxed as its main part. A West Bengal advance ruling held accommodation to be the main part, and tested ₹7,500 against the combined value even where food was shown separately (`S-HTL-012`, `S-HTL-013`). An advance ruling binds only that applicant; treat this as a setting with the stricter reading as default.

### Specified premises

| Route | Test or window | Claim |
|---|---|---|
| Automatic | Any unit supplied above ₹7,500 in the preceding financial year | `S-HTL-001`, `01-027` |
| Opt in | Declaration from 1 January to 31 March for the next year | `S-HTL-002` |
| New registration | Within fifteen days of the application acknowledgement | `S-HTL-003` |
| Opt out | Declaration in the same window; otherwise it continues | `S-HTL-004` |

Each premises is separate (`S-HTL-005`). The status changes the rate on restaurant service and on events with food at that premises. It does not change the room rate, which follows the unit value.

### Which charge gets which rate

| Charge | Non-specified premises | Specified premises |
|---|---|---|
| Room, unit value up to the slab | 5% | 5% (possible only in an opted-in property or one that crossed the slab on other units) |
| Room above the slab | 18% | 18% |
| Restaurant and room service | 5% | 18% |
| Event with hall and food | 5% | 18% |
| Hall only | 18% | 18% |
| Spa, salon, gym | 5% | 5% |
| Laundry billed separately | 18% | 18% |
| Liquor | Outside GST; state tax (`S-HTL-035`) | Same |
| Minibar and other goods sold in the room, billed separately | Each item's own goods rate by default; a setting can treat it as restaurant supply | Same |
| Airport transfer billed separately | The passenger transport rate the property has chosen, by default; included in the room price, it follows the room | Same |

### Input tax credit

- No credit is used against the lower room rate. Credit on shared inputs is reversed as if the lower-rate supply were exempt (`S-HTL-010`, `S-HTL-034`).
- Notification 06/2026 gives a limited exception from 1 November 2026: accommodation bought to supply accommodation, up to central tax of 2.5% (5% in total) of its value (`S-HTL-011`, `S-LGS-021`, `01-278`). Restaurant service outside specified premises has its own same-line exception (`01-279`).
- Construction of the building on own account is blocked, other than plant and machinery (`S-HTL-027`); the retrospective wording change is noted in `01-216`.
- The Council has recommended opening credit on outdoor catering and some other blocked items. It is not law until enacted.

### Place of supply

Lodging, and accommodation for a marriage or function, is supplied where the property is (`S-HTL-018`, `01-040`). The hotel charges central and State tax of its own State even to a company registered elsewhere. Services to the hotel such as commission from an Indian agent follow the general rule, the recipient's location (`01-039`). The special rule for intermediaries was omitted from 30 March 2026 (`S-HTL-038`, `01-287`), so commission billed by a foreign platform is treated as import of service under reverse charge (`S-HTL-039`).

### Advances, cancellations, no-shows

- An advance is taxable when received (`S-HTL-032`); issue a receipt voucher, and a refund voucher if nothing is supplied (`S-HTL-031`).
- A cancellation fee or a forfeited amount takes the rate of the booked service (`S-HTL-029`, `S-HTL-030`).
- A rate reduction after invoice needs a credit note within the time limit (`S-HTL-033`).

### Online travel agents

| Case | Who pays GST on the room | Tax collected at source | Claim |
|---|---|---|---|
| Hotel liable to register under section 22(1), OTA collects | Hotel | Yes, by the OTA | `S-HTL-023` |
| Hotel liable to register under section 22(1), pay at hotel | Hotel | No, the OTA does not collect | `S-HTL-023` |
| Accommodation supplier not liable to register under section 22(1), even if registered voluntarily, sold through OTA | OTA, under section 9(5) | No, for those supplies | `S-HTL-019`, `S-HTL-020`, `S-HTL-023` |

The registration threshold in the Act for services is aggregate turnover above ₹20 lakh, or ₹10 lakh in Manipur, Mizoram, Nagaland and Tripura (`S-HTL-021`). The section 9(5) entry turns on liability to register under section 22(1), not on holding a GSTIN, so a small supplier who registered voluntarily still falls under section 9(5) on the wording of the entry (`S-HTL-020`). Aggregate turnover covers all supplies under one PAN, so a homestay owner with other business can cross it. Compulsory registration for selling through a tax-collecting operator does not apply to section 9(5) supplies, and other service suppliers below the turnover limit are exempted from it by notification 65/2017 (`S-HTL-022`, `S-HTL-060`). A registered supplier reporting section 9(5) supplies uses GSTR-1 Table 14(b) (`S-HTL-036`).

### Composition

A small lodge with preceding-year turnover up to ₹50 lakh may opt for the service composition scheme under section 10(2A), with a total rate of 6% (`S-HTL-024`, `S-LGS-103`, `01-014`). It is closed to a supplier that sells through a tax-collecting operator, sells liquor or makes inter-State supplies (`S-HTL-024`, `S-HTL-025`). It charges no tax and takes no credit (`S-HTL-026`).

### Returns, invoices and e-invoice

Outward supplies go in GSTR-1 and GSTR-3B (`01-388`); eligible small taxpayers may use quarterly returns (`01-016`). E-invoicing applies to business-to-business invoices above the turnover boundary (`01-084`), so a corporate folio invoice needs the company GSTIN before check-out. Checking out without it is a check at level warn that shows the consequence. [decision SWEEP-SEC1-10] HSN or SAC digits depend on turnover (`01-029`).

## Income tax and other levies

The Income-tax Act, 2025 applies from 1 April 2026; old section numbers are in brackets.

| Matter | Rule | Claim |
|---|---|---|
| OTA deducts tax on the hotel's sales, section 393(1) (old 194-O) | 0.1% of the sale value, including direct payments by guests. GST shown separately is left out when tax is deducted at credit; the whole amount counts if it is deducted at an earlier payment. The hotel deducts nothing more on commission the operator nets off the same sale. Advertising bought separately has its own test. Small individual or HUF exemption | `02-046`, `S-LIT-006` |
| Commission to travel agents, section 393(1) (old 194H) | 2% above ₹20,000 a year | `02-025` |
| Contract work such as housekeeping or event contracts (old 194C) | 1% or 2% | `02-038` |
| Professional and technical fees (old 194J) | 2% or 10% | `02-040` |
| Rent paid, including property lease (old 194-I) | 10% for land or building above the monthly floor | `02-027` |
| Company taking rooms regularly | CBDT treated it as rent; a tariff-only rate contract is not. The 2002 circular continues under the 2025 Act so far as it is not inconsistent with it | `S-HTL-040`, `S-HTL-041`, `S-LIT-002` |
| Commission to a foreign platform or operator | The pack asks what is bought. Pure booking commission for work done abroad proposes no deduction; royalty or technical fees propose the non-resident row. The remittance form is prompted either way. Default setting, not settled law | `02-051` |
| Cash receipt of ₹2 lakh or more for one event, transaction or person a day, section 186 (old 269ST) | Not allowed | `02-137` |
| Cash expense above ₹10,000 a day to one person, section 36 (old 40A(3)) | Disallowed | `02-139` |
| PAN for cash bill payment above ₹1 lakh (Rules, 2026, rule 159) | Hotel records PAN or Form 97 | `S-HTL-042` |
| PAN for any other bill above ₹2 lakh per transaction, any mode (rule 159) | Hotel records PAN or Form 97 | `S-HTL-061`, `S-LIT-028` |
| Presumptive business income, section 58 (old 44AD) | Available within limits to eligible individuals, HUFs and firms | `02-126` |
| Tax audit, section 63 (old 44AB) | Turnover limits with a low-cash relaxation | `02-130` |
| Tax collected at source on liquor bought, section 394 (old 206C) | 2%; a bar sees it on purchases | `02-080`, `02-266` |

The old State List entry on luxury taxes was replaced by the 101st Amendment (`S-HTL-054`). State liquor taxes, excise fees, property tax and local body charges continue. No State tourism levy was confirmed; keep a local-levy rule slot.

## Licences, registers and regulators

| Licence or register | Authority | What the system keeps | Claim |
|---|---|---|---|
| GST registration and specified-premises declaration | GST department | Status by year, reference | `S-HTL-001`, `S-HTL-002` |
| FSSAI registration or licence | Food authority | Number, category, expiry, turnover band | `08-106`, `08-204`, `08-205`, `08-206`, `08-207`, `S-HTL-037` |
| Lodging house or Sarais registration, police licence | Police or local authority; varies | Number, validity, daily report where ordered | `S-HTL-048`, `S-HTL-052` |
| Guest register and foreign guest reporting | Registration Officer (immigration) | Register, Form III acknowledgement | `S-HTL-043`, `S-HTL-044`, `S-HTL-045`, `S-HTL-046`, `S-HTL-047` |
| Fire no-objection certificate | Fire service | Validity | `S-HTL-052` |
| Pollution control consent | State board | Validity, category | `S-HTL-051` |
| Liquor licence and stock registers | State excise | Licence, registers in state format | State rule pack |
| Music licences | Copyright societies | Licence and period | `S-HTL-049` |
| Star classification (voluntary) | Ministry of Tourism | Category, validity | `S-HTL-050` |
| Homestay registration | State tourism department | Number, category | State rule pack |
| Foreign currency exchange | RBI; franchise route being closed | Only if licensed; wind-down date | `S-HTL-053` |

## Branches, chains and franchises

Use the hotel patterns in [organisation patterns](/multi-entity/patterns/). Each property is a location with its own specified-premises status; a property in another State needs its own GSTIN (`01-006`).

| Arrangement | Whose revenue | Finance treatment |
|---|---|---|
| Owned and operated chain | The company | Property dimension; central purchasing; inter-GSTIN recharges as supplies |
| Franchise | The owner | Franchise and marketing fees as expense; brand systems feed statements |
| Management contract | The owner | Operator posts in the owner's books or files a package; base and incentive fees computed from agreed bases |
| Lease to operator | The operator | Rent to owner, fixed or revenue share |
| Central reservation or loyalty scheme | The property | Inter-company or operator clearing for points and collections |

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Night audit pack | Do folios, outlets and tenders agree for the business date? | Daily |
| Cashier and shift report | Does each drawer match its tenders? (`08-161`) | Each shift |
| Occupancy, average room rate, revenue per available room | How well are rooms sold? | Daily |
| Departmental profit (USALI schedules) | What does each department earn? | Monthly |
| Guest ledger and advance deposit ageing | What is open or held, and for how long? | Daily, weekly |
| City ledger ageing | Who owes what? | Weekly |
| OTA and agent reconciliation | Were payouts and commissions right? | Each cycle |
| Tax by rate and by unit value | Was each night rated correctly? | Monthly |
| Specified-premises watch | Will next year's status change? | Monthly; January to March |
| Input credit apportionment | What must be reversed? | Monthly, yearly |
| Foreign guest filing status | Is any Form III overdue? | Daily |
| Fee statement for owner | How was the operator's fee computed? | Monthly |

## Pain points and tools

| Pain point | Effect | Source |
|---|---|---|
| Night audit is a manual gate | Books wait for the date roll | `S-HTL-055`, `S-HTL-056` |
| Commission invoices arrive late and differ from bookings | Overpaid commission, wrong accruals | `S-HTL-058` |
| Agent credit is tracked outside accounts | Limits breached, late collection | `S-HTL-057` |
| Tenders are reported by shift in the PMS | Ledger must match them to bank | `08-161`, `08-162` |
| Rate changes by night | Wrong tax if the slab is set on the room type | `S-HTL-006`, `S-HTL-008` |

PMS products such as Hotelogix handle reservations, folios, night audit and agent ledgers. The platform does not need to replace them: it can take a daily summary with control totals, as described in [external subledgers](/core/external-subledgers/).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Hotel chart overlay and department dimensions | [core] · sector configuration | Accounts, dimensions | Day one |
| Room slab and specified-premises rules | [core] · India statutory pack | Rate references and defaults | Day one |
| PMS day-summary import and control totals | [core] · sector configuration | Import mapping, account bindings | Day one |
| Native folio for small lodges | [core] · sector configuration | Document template | Next |
| Advances, cancellations, no-shows | [core] · sector configuration | Account bindings | Day one |
| OTA and agent settlement matching | [core] · sector configuration | Matching tolerances | Day one |
| City ledger and credit control | [core] | Settings, reports | Day one |
| Banquet billing | [core] · sector configuration | Document template, tax references | Next |
| Guest register and Form III tracking | [core] · sector configuration | Register, reminders | Next |
| Departmental (USALI) reports | [core] · sector configuration | Report mapping | Next |
| Management and franchise fees | [core] · sector configuration | Calculation parameters | Later |
| State levy and liquor rules | [core] · State content | Parameters, registers | Later |

## Requirements

A check on this page is at level warn unless another level is stated; the entity may raise it. An override is recorded (who, when, what the check said and the reason) and shown on the exception list, as the [flexibility principle](/product/flexibility-principle/) requires.

### Property and stay

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-001 | Each property must carry state, GSTIN, business-date cut-off, FSSAI number and specified-premises status for each financial year. [India] | `S-HTL-001`, `S-HTL-005`, `S-HTL-037` |
| SEC-HTL-R-002 | A folio must hold one stay or event with every charge, payment, transfer and reversal, each with the business date, user and source outlet. | Design decision: the folio is the source document for tax and collection. |
| SEC-HTL-R-003 | The system must keep business date separate from posting time and must use the business date for revenue, tax period and reports, except where the tax law date differs, which it must show. | `S-HTL-056` |
| SEC-HTL-R-004 | Before night audit a folio line is voided, not removed: the void keeps the line, the user, the time and a reason, and shows in the night audit pack. A folio line must never be edited or deleted after night audit; a correction must be a dated reversal with a reason. Approval is an option the entity may set. [decision SWEEP-SEC1-8] | Design decision: locked days keep the trail. |
| SEC-HTL-R-005 | Splitting or moving charges between folios must keep the original line reference and tax. | Design decision: split bills are routine for company and guest shares. |
| SEC-HTL-R-006 | A paid-out must post to the folio as money advanced for the guest, not as hotel revenue. | Design decision: it is a recovery. |

### Rate and tax determination

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-007 | Each room night must be rated on the value of supply of that unit for that day, including extra-bed charges, against `gst.hotel.slab_value`. A value equal to the slab takes the lower rate. [India] | `S-HTL-001`, `S-HTL-006`, `S-HTL-009` |
| SEC-HTL-R-008 | For a unit night at or below the slab the system applies the lower rate. A person who overrides it to the higher rate with credit is warned that the law gives no such option, and gives a reason as for any [tax override](/core/tax-engine/). [India] [decision SWEEP-SEC1-24] | `S-HTL-006` |
| SEC-HTL-R-009 | A discount shown on the invoice must be reflected in the unit value before the slab test; a later discount must go through a credit note and retest. [India] | `S-HTL-033` |
| SEC-HTL-R-010 | Meal plan packages must be billed as one composite line with the room, rated on the combined value by default. A different setting is allowed; with no recorded tax opinion it is a check at level warn. [India] [decision SWEEP-SEC1-25] | `S-HTL-012`, `S-HTL-013` |
| SEC-HTL-R-011 | Packages that are not naturally bundled must be split into lines with their own rates, with the allocation basis stored. [India] | Design decision: allocation must be explainable. |
| SEC-HTL-R-012 | Each outlet charge must take the rate of its own supply class and the premises status on the business date. [India] | `S-HTL-014`, `S-HTL-015`, `S-HTL-016`, `S-HTL-017`, `01-034` |
| SEC-HTL-R-013 | Liquor lines must carry no GST and must post to state tax accounts under the state pack. [India] | `S-HTL-035` |
| SEC-HTL-R-014 | Place of supply for lodging and function accommodation is the property location; an out-of-State company GSTIN must not switch the invoice to integrated tax by itself. A person who sets integrated tax by hand is warned and gives a reason, as for any [tax override](/core/tax-engine/). [India] [decision SWEEP-SEC1-26] | `S-HTL-018`, `01-040` |
| SEC-HTL-R-015 | Invoice tax must be computed per line and rounded at invoice level to the configured method, with the rounding difference in its own account. | Design decision: a folio has many nights and outlets. |
| SEC-HTL-R-016 | Every rate and threshold must come from a dated rule-pack parameter, and a reprint must use the parameters of the original date. | `S-HTL-007`, `S-HTL-008` |

### Specified premises

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-017 | The system must compute the highest unit value supplied per premises in each financial year and show next year's automatic status. [India] | `S-HTL-001`, `01-027` |
| SEC-HTL-R-018 | It must store opt-in and opt-out declarations with filing date, acknowledgement and premises. An opt-in dated outside the window is a check at level warn that shows the law does not provide for it. [India] [decision SWEEP-SEC1-27] | `S-HTL-002`, `S-HTL-003`, `S-HTL-004`, `S-HTL-005` |
| SEC-HTL-R-019 | It must warn during `gst.hotel.specified_declaration_window` that a declaration window is open and state the current status. [India] | `S-HTL-002`, `S-HTL-004` |
| SEC-HTL-R-020 | A change of status takes effect from the start of a financial year, or from registration for a new applicant, and the system dates it so by default. Another effective date is a check at level warn that shows the law does not provide for it. [India] [decision SWEEP-SEC1-27] | `S-HTL-002`, `S-HTL-003` |

### Night audit and day-end posting

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-021 | Night audit must post one room charge per occupied or charged unit per business date and must not post it twice if rerun. | Design decision: safe reruns prevent duplicate revenue. |
| SEC-HTL-R-022 | Closing night audit while arrivals are undecided, check-outs are pending without extension, or outlet postings are not reconciled is a check at level warn and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason of [decision SWEEP-SEC1-28]. | `S-HTL-055` |
| SEC-HTL-R-023 | Closing must move the business date and lock the closed day. A later entry for that day is not refused: an actor with the right to post there posts on the date; for anyone else it posts in the first open period, linked to the intended date, with a note. [decision SWEEP-SEC1-29] | `S-HTL-056` |
| SEC-HTL-R-024 | The ledger posting must be a balanced summary by department, tax rate and tender, with control totals for guest ledger, city ledger and advances. | `08-161`, `08-162` |
| SEC-HTL-R-025 | [core] [EXT-02](/core/external-subledgers/#daily-sales-summary) keeps a file that misses its own control totals as evidence, warns and previews the difference. It is not posted until it is corrected, by a new version from the source or by a person's correction [decision OPUS-15]. A second summary for a source system and session already posted stays refused, naming the message already accepted, because it would count the same sales twice [decision SWEEP-R2-9]. Different sessions on one date are allowed. A new version under the same key is a correction and changes only the effects it covers. A missing account mapping does not reject the file: the line posts to the unassigned postings account with an exception. [decision SWEEP-SEC1-30] | Design decision: see [external subledgers](/core/external-subledgers/). |
| SEC-HTL-R-026 | The guest ledger control account must equal the sum of open folio balances after each close; a difference must raise an exception. | Design decision: control account proof. |
| SEC-HTL-R-063 | Night audit must list every room recorded as occupied, by the front desk or by housekeeping, that carries no room charge for the business date, and every complimentary, house-use or zero-rate night with the person who authorised it. Closing with an unexplained occupied room is a check at level warn and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason. The pack must also list voids, allowances and discounts given at check-out, by user. | `S-HTL-055`; Design decision: unbilled rooms and check-out allowances are the common front-desk leak |

### Advances, cancellations and no-shows

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-027 | Every advance must create a receipt voucher and a liability, and must compute tax on receipt at the rate expected for the booked supply. [India] | `S-HTL-031`, `S-HTL-032` |
| SEC-HTL-R-028 | On the final invoice the system must reverse the advance tax and charge tax on the full supply, without taxing twice. [India] | `S-HTL-032` |
| SEC-HTL-R-029 | A refund with no supply must create a refund voucher and reverse the advance tax within the allowed time. [India] | `S-HTL-031` |
| SEC-HTL-R-030 | A retained cancellation or no-show amount must be billed at the rate of the booked service and posted to a separate revenue head. [India] | `S-HTL-029`, `S-HTL-030` |
| SEC-HTL-R-031 | A rate change after invoice must raise a credit or debit note linked to the invoice. After the time limit a credit note is proposed with no tax adjustment; a person may add one with a reason, as for any [tax override](/core/tax-engine/), and is warned that the law does not allow it; the note still stands in the books. [India] [decision SWEEP-SEC1-7] | `S-HTL-033` |

### Online travel agents and travel agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-032 | Each booking source must record who is the seller, who collects, and the operator's GSTIN and country; settlement rules must follow these. | `S-HTL-019`, `S-HTL-023` |
| SEC-HTL-R-033 | For an accommodation supplier not liable to register under section 22(1), a section 9(5) booking must carry no output tax in the hotel's books, even if the supplier holds a voluntary registration; for a hotel liable under section 22(1) the hotel must charge the tax. [India] | `S-HTL-020`, `S-HTL-021` |
| SEC-HTL-R-034 | The system must warn when aggregate turnover approaches `gst.registration.threshold` for an unregistered property. [India] | `S-HTL-021` |
| SEC-HTL-R-035 | A payout must be matched line by line to stays, showing gross, commission, tax on commission, TCS, TDS and net; an unexplained difference must stay open. | `S-HTL-058` |
| SEC-HTL-R-036 | A commission invoice must be matched to the reservation and the stay, including no-shows and shortened stays. Paying one that is not matched is a check at level warn. [decision SWEEP-SEC1-31] Commission must be accrued on the stay date at the contract rate and trued up when the invoice arrives, so the month's cost does not wait for the invoice. | `S-HTL-058` |
| SEC-HTL-R-037 | TCS must post to a receivable reconciled with the operator's return data; it must be expected only where the operator collects the money. [India] | `S-HTL-023`, `01-189`, `01-190` |
| SEC-HTL-R-038 | TDS by the operator must be recorded on the parameter base, which defaults to the value without separately shown GST, and reconciled to the tax credit statement. [India] | `02-046`, `S-LIT-006` |
| SEC-HTL-R-039 | Commission from a foreign platform must create a reverse-charge liability, a self-invoice and, where allowed, credit. [India] | `S-HTL-038`, `S-HTL-039` |
| SEC-HTL-R-040 | Travel agent commission must be accrued on stay, not on booking, and must apply the deduction rule and yearly floor. [India] | `02-025` |

### City ledger and collections

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-041 | A transfer to city ledger above the company or agent account's credit limit is a check at level warn; the entity may raise it to ask for approval. [decision SWEEP-SEC1-32] With no active account, the balance posts to the walk-in customer account and an exception asks for the customer. [decision SWEEP-SEC1-33] | `S-HTL-057` |
| SEC-HTL-R-042 | The city ledger invoice must carry the folio reference, guest name, stay dates and purchase order where required. | Design decision: these are what a company needs to pay. |
| SEC-HTL-R-064 | Where a guest or company gives a GSTIN after the invoice is issued, the invoice is not edited. The system issues a credit note and a fresh invoice to the company, linked to the same folio, or records the amendment for GSTR-1 where the entity chooses that route. The supply is reported once, and the company is shown the period in which its credit will appear. Where e-invoicing applies, the new invoice is sent for a reference number. [India] | `S-HTL-033`, `01-084` |
| SEC-HTL-R-043 | A receipt short by a tax deduction must post the deducted amount to TDS receivable until it appears in the tax statement. [India] | `02-038`, `02-027` |
| SEC-HTL-R-044 | Cash receipts for one person in a day, one transaction or one event at or above `it.cash.receipt_limit` are a check at level warn that shows what the law requires. [India] [decision SWEEP-SEC1-11] | `02-137` |
| SEC-HTL-R-045 | Settling a cash bill payment above `it.pan.hotel_cash_limit` with no PAN or declaration is a check at level warn; the bill settles and an exception asks for it. [India] [decision SWEEP-SEC1-34] | `S-HTL-042` |
| SEC-HTL-R-062 | A bill above `it.pan.hotel_any_mode_limit` with no PAN or declaration, whatever the tender, including event and banquet bills, is the same check. [India] [decision SWEEP-SEC1-34] | `S-HTL-061` |

### Events and banquets

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-046 | An event booking must hold hall rent, food, other services, head count, advance schedule and cancellation terms. | Design decision: the contract drives billing. |
| SEC-HTL-R-047 | The system must rate hall with food as one composite supply by premises status, and hall alone at the hall rate. [India] | `S-HTL-016`, `S-HTL-017` |
| SEC-HTL-R-048 | Where the hotel supplies an outside caterer only the hall, the system does not post the caterer's sale as hotel revenue by itself. A user who does so is warned. [decision SWEEP-SEC1-35] | Design decision: seller decides revenue. |

### Input credit and costs

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-049 | Purchases must be tagged to rooms, outlets, common or capital use so credit can be apportioned between lower-rate rooms and taxable supplies. [India] | `S-HTL-010`, `S-HTL-034` |
| SEC-HTL-R-050 | Credit on construction of the building on own account is treated as blocked by default, with plant and machinery tagged separately. A person who claims it overrides the computed figure with a reason, after a warning. [India] [decision SWEEP-SEC1-36] | `S-HTL-027` |
| SEC-HTL-R-051 | Same-line credit is computed only for accommodation bought to resell as accommodation, capped at `gst.hotel.same_line_itc_cap`, from its effective date. A person who claims more overrides the figure with a reason, after a warning. The claim never exceeds the tax charged on that purchase, and the same tax is never claimed twice. [India] [decision SWEEP-SEC1-36] | `S-HTL-011`, `01-278` |

### Composition and long stay

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-052 | For a composition lodge the system must issue a bill of supply with no tax. A liquor sale, inter-State supply or sale through a tax-collecting operator is a check at level warn that shows the consequence for the scheme. [India] [decision SWEEP-SEC1-5] | `S-HTL-024`, `S-HTL-025`, `S-HTL-026` |
| SEC-HTL-R-053 | A long stay must be treated as exempt only when both the monthly value limit and the continuous-day condition are met; a broken stay must be re-tested. [India] | `S-HTL-028` |

### Guest register and licences

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-054 | Check-in must ask for identity and nationality; checking in without them is a check at level warn, with an exception. Access to identity data must be limited and logged. [decision SWEEP-SEC1-37] | Design decision: identity data is sensitive. |
| SEC-HTL-R-055 | A foreign guest must create a Form III task due within `immigration.form3.hours` of arrival and another for departure, with acknowledgement numbers and an overdue list. [India] | `S-HTL-043`, `S-HTL-045`, `S-HTL-046` |
| SEC-HTL-R-056 | Foreign guest records must be kept electronically for the period in `immigration.register.retention`. [India] | `S-HTL-044` |
| SEC-HTL-R-057 | Licences must be a register with number, authority, expiry and reminder, including police, fire, pollution, excise and music. | `S-HTL-048`, `S-HTL-049`, `S-HTL-051`, `S-HTL-052` |

### Franchise, management and reporting

| Id | Requirement | Basis |
|---|---|---|
| SEC-HTL-R-058 | Management and franchise fees must be computed from a stored base, rate and exclusions, with the workings printed for the owner. | Design decision: fee disputes turn on the base. |
| SEC-HTL-R-059 | Departmental revenue and cost must map to USALI schedules as a report view without changing statutory accounts. | `S-HTL-059`, `04-237`, `04-238`, `04-239` |
| SEC-HTL-R-060 | Every property report must be available by property and consolidated, with inter-property items eliminated on consolidation. | Design decision: chains need both. |
| SEC-HTL-R-061 | The system must report occupancy, average room rate and revenue per available room from room nights, stating whether complimentary and out-of-order rooms are counted. | Design decision: definitions differ between hotels. |

## Edge cases

| # | Case | Treatment |
|---|---|---|
| 1 | Unit value is exactly ₹7,500 | Lower rate. |
| 2 | Extra bed takes a ₹7,000 night to ₹8,000 | The whole unit value of ₹8,000 takes 18%: Dr Guest ledger ₹9,440, Cr Room revenue ₹8,000, CGST ₹720, SGST ₹720. |
| 3 | Same stay, ₹7,200 on one night and ₹9,000 on the next | Rate each night separately; print both. |
| 4 | Premises crosses the test in December | Status changes from the next financial year, not at once. |
| 5 | Company GSTIN is in another State | Propose the property's State tax on the lodging line and tell the company; integrated tax set by hand is warned and needs a reason [decision SWEEP-SEC1-26] |
| 6 | Advance received, guest cancels with full refund | Refund voucher; Dr Advance deposits ₹4,000, Dr CGST ₹100, Dr SGST ₹100, Cr Bank ₹4,200. |
| 7 | OTA charges commission on a no-show that paid one night | Match to the retained amount; hold the difference in dispute, no accrual above contract. |
| 8 | OTA virtual card settles less than booking minus commission | Keep the shortfall open against the booking: Dr OTA receivable stays; a write-off is at level ask for a reason, with approval as an option [decision SWEEP-SEC1-8] |
| 9 | OTA buys rooms and resells at its own price | Treat the hotel's sale as made to the operator; the guest's price is not posted as hotel revenue by itself, and a user who does so is warned. Confirm the contract first. [decision SWEEP-SEC1-35] |
| 10 | Unregistered homestay crosses the registration limit mid-year | From the liable date stop applying section 9(5) treatment by default, ask for the GSTIN and alert the owner; bookings are still recorded, with a warning and an exception until it is entered [decision SWEEP-SEC1-38] |
| 11 | Lodge on composition wants to list on a tax-collecting OTA | Warn that the scheme is closed to such a supplier; the channel can be added if the user goes on [decision SWEEP-SEC1-5] |
| 12 | Complimentary room for an agent or staff | Post a zero-value night to occupancy statistics; flag related-party cases for valuation review. |
| 13 | Day-use room charged for a few hours | Test the charge against the slab as "or equivalent"; no text says how to scale hours to a day, so with no recorded setting the charge as billed is tested without scaling and an exception asks for the setting [decision SWEEP-SEC1-39]. The pack also warns when a part-day charge is close to ₹7,500 |
| 14 | Guest pays ₹2,40,000 in cash for a wedding block | Warn at or above the cash limit and advise account-payee or electronic payment; the receipt is recorded if the user takes the cash [decision SWEEP-SEC1-11] |
| 15 | Night audit run twice for one date | Second run posts nothing and reports the earlier run. |
| 16 | PMS file arrives for a locked ledger period | Not refused. An actor with the right to post there posts on the date; for anyone else it posts in the first open period, linked to the intended date, with a note [decision SWEEP-SEC1-29] |
| 17 | Damage recovery from a guest | Post to a recovery head; the tax rule sets the treatment, and a change by hand is warned and needs a reason [decision SWEEP-SEC1-40] |
| 18 | Foreign guest departs before Form III was filed | Keep both tasks open and overdue; do not clear on check-out. |

## Not verified and open questions

- How the slab applies to a package whose room alone is within ₹7,500 but whose combined price is above it rests on one advance ruling, and the pack uses the combined price by default (needs adviser).
- No text says how to scale a day-use or hourly charge to "per day or equivalent", so the charge as billed is tested (needs adviser).
- The classification of minibar goods, other in-room sales and airport transfers depends on how each is sold, and the defaults can be changed (needs adviser).
- Whether tax must be deducted on commission or fees to a foreign platform or operator depends on what is bought and on the treaty (needs adviser).
- The fee levels and tax class of a management contract come from the signed agreement (needs adviser).
- Police, Sarais, homestay, excise and local levy rules are State or city parameters, and only examples were read (State-specific).
- Pollution consent and fire certificate conditions are State or city parameters taken from a secondary checklist (State-specific).

## Verification

Checked on 27 December 2026. Statutory claims re-opened: 50. Confirmed: 47. Corrected: 3. Unconfirmed: 0. Added: 2 (`S-HTL-060`, `S-HTL-061`).

Corrections that changed a figure or a treatment:

- `S-HTL-011`: same-line credit on accommodation is notified from 1 November 2026, capped at central tax of 2.5%; it is no longer only a Council recommendation.
- `S-HTL-020`: section 9(5) turns on liability to register under section 22(1), so a voluntary registration does not move the tax to the hotel.
- `S-HTL-022`: service suppliers below ₹20 lakh (₹10 lakh in special category States) selling through a tax-collecting operator are exempt from compulsory registration.

Reviewed on 28 December 2026: the official text of notification 06/2026-Central Tax (Rate) was read; J6 was recomputed with operator TDS on the value without GST. The slab test uses the value of supply actually charged, not a declared tariff, as the Council FAQ says. The extra bed, long-stay and section 9(5) accommodation entries, and the hall-only and banquet rates, still rest on secondary reproductions.

## Sources

### Primary

- [Notification 06/2026-Central Tax (Rate), official copy](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1010783/ENG)
- [Notification No. 05/2025-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2025-01/ctr05-2025.pdf)
- [FAQ on decisions of the 56th GST Council (GST Council)](https://gstcouncil.gov.in/sites/default/files/2025-09/faq_0.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau.pdf)
- [57th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- [West Bengal Authority for Advance Ruling, order 09/WBAAR/2025-26](https://comtax.wb.gov.in/GST/GST_Advance_Ruling/09WBAAR2025-26_20250822.pdf)
- [Consolidated rate notification 11/2017 (UTGST), GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_11.pdf)
- [Integrated GST Act, 2017 (Maharashtra GST copy)](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)
- [Central Goods and Services Tax Act, 2017 (consolidated copy, Maharashtra GST department)](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [CBIC Circular 178/10/2022-GST](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-178-08-2022-cgst.pdf)
- [GSTN advisory on GSTR-1 Tables 14 and 15](https://tutorial.gst.gov.in/downloads/news/updated_advisory_new_table1415_cr23892_sj_10.01.2024.pdf)
- [Ministry of Tourism hotel approval and star classification guidelines](https://nidhi.tourism.gov.in/uploads/gallery/1667476361.pdf)
- [RBI Master Direction on money changing activities](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11518)
- [FSSAI licensing regulations (compendium)](https://fssai.gov.in/docs/food-law/regulations/Comp_Licensing_Registration_Version_III_04_12_2026.pdf#page=3)
- [FSSAI order on revised turnover limits](https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1)
- [Income-tax Rules, 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [Immigration and Foreigners Rules, 2025 (Gazette copy, Tripura High Court site)](https://thc.nic.in/Central%20Governmental%20Rules/Immigration%20and%20Foreigners%20Rules,%202025..pdf)
- [Finance Bill, 2026](https://indiabudget.gov.in/doc/Finance_Bill.pdf)
- [Constitution (101st Amendment) Act, 2016](https://www.gstcouncil.gov.in/sites/default/files/2024-02/consti-amend-act.pdf)
- [Income-tax Act, 2025 (Gazette)](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)
- [Income-tax Act, 2025, as amended by the Finance Act, 2026](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)
- [Finance Act, 2026 (Gazette)](https://egazette.gov.in/WriteReadData/2026/271439.pdf)
- [CGST Rules, 2017, Part A](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 84/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-84-central-tax-english-2020.pdf)
- [Notification 78/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf)
- [CBIC FAQ on restaurant service at specified premises](https://gst.karnataka.gov.in/latestupdates/GSTFAQ28325.pdf)
- [Notification 10/2023-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)
- [Notification 52/2018-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-52-central-tax-english-new.pdf)
- [Notification 15/2024-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf)
- [Notification 06/2026-Integrated Tax (Rate) (Gazette)](https://egazette.gov.in/WriteReadData/2026/277456.pdf)
- [GST Council newsletter, March 2026](https://www.gstcouncil.gov.in/sites/default/files/2026-04/newsletter-march-2026.pdf)
- [GSTN user manual for GSTR-3B](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)

- [Finance Act, 2025 (India Code)](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)

### Product documentation

- [Hotelogix FAQ on night audit](https://www.hotelogix.com/faqs/is-night-audit-important)
- [Hotelogix on travel agent bookings](https://blog.hotelogix.com/travel-agent-bookings-made-easy-with-hotelogix-pms/)
- [Stayntouch guide to hotel payment reconciliation](https://www.stayntouch.com/articles/hotel-payment-reconciliation-workflow)
- [Hotelogix: reports for hotel businesses](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/)

### Secondary

- [Notification 06/2026-Central Tax (Rate), CA Alley copy](https://www.caalley.com/gst26/cgst-rate-notification-06.pdf)
- [Notification 15/2025-Central Tax (Rate), IIT Hyderabad copy](https://accounts.iith.ac.in/pdf/GST/15-2025-CTR-eng1758171762.pdf)
- [Notification 65/2017-Central Tax, ICAI copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2065_2017-CENTRAL%20TAX1727257480.pdf)
- [HNA and Co FAQ on GST 2.0 for hospitality](https://hnallp.com/assets/articles/d8cae-gst2.0_faqs_hospitlaityindustry_ss_rm_21.09.2025_final-1.pdf)
- [Notification 17/2017-Central Tax (Rate), reproduced by Studycafe](https://studycafe.in/to-notify-the-categories-of-services-the-tax-on-intra-state-supplies-of-which-shall-be-paid-by-the-electronic-commerce-operator-25429.html)
- [Notification 04/2024-Central Tax (Rate), reproduced by TaxGuru](https://taxguru.in/goods-and-service-tax/cbic-exempts-cgst-railway-accommodation-services.html)
- [FSSAI mandates licence number on bills (Food Safety Works)](https://foodsafetyworks.com/news/fssai-mandates-mentioning-of-license-registration-number-on-bills/)
- [Place of supply of intermediary services from 30 March 2026 (A2Z Taxcorp)](https://a2ztaxcorp.net/a-new-era-for-place-of-supply-of-intermediary-services-exports-vs-imports-of-services-w-e-f-march-30-2026/)
- [CBDT Circular 5/2002, reproduced by TaxGuru](https://taxguru.in/income-tax/circular-52002income-tax-dated-3072002.html)
- [Immigration and Foreigners Act, 2025 (gazette copy at PRS India)](https://prsindia.org/files/bills_acts/acts_parliament/2025/The_Immigration_and_Foreigners_Act,_2025.pdf)
- [Guwahati Sarais registration order (Pratidin Time report)](https://pratidintime.com/guwahati-news-breaking-latest/guwahatis-sarai-registration-mandate-what-to-follow-for-compliance)
- [Supreme Court on music in hotel rooms (Verdictum report)](https://www.verdictum.in/supreme-court/hotel-appolo-tours-private-limited-v-the-indian-performing-right-society-limited-2026-insc-1368-music-exploited-1628011)
- [Hotel licences and approvals checklist (The Hotel Adviser)](https://thehoteladviser.com/hospitality-insights/hotel-licences-approvals-india-checklist-2026)
- [AHLA release on USALI 12th revised edition](https://www.ahla.com/news/hftp-ahla-and-gfc-unveil-groundbreaking-12th-revised-edition-uniform-system-accounts-lodging)
- [HFTP presentation on USALI 12th revised edition](https://hftp.org/downloads/documents/usali/usali12_presentation.pdf)
