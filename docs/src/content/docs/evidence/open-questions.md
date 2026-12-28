---
title: "Open questions: what is still unknown, and who can close it"
description: "The register of every question still open on the sector packs and deep dives after the review of 28 December 2026, grouped by who can answer it, with the state of the shared legal questions."
sidebar:
  order: 22
---

On 28 December 2026 every open question on the 35 sector packs and ten deep dives was worked through. This page lists what is left. None of it blocks the build: each open point is meant to have a stated default, held as a parameter or a check, so the user can always go on.

## Where it stands

| Step | Result |
|---|---|
| Items worked through on the packs and deep dives | 534 |
| Settled and applied to the page | 216 |
| Turned into a parameter, or removed as a note about method | 45 |
| Items still listed on the pages | 300 |

| Who can close it | Items | How |
|---|---|---|
| Needs an adviser | 104 | A chartered accountant or tax lawyer reads the text for the facts. One paid session per subject can close many of these. |
| Unsettled law | 40 | Authorities conflict or no clarification exists. The product applies a stated default, warns, and lets the user choose. |
| Needs live access | 77 | Only a real portal login, bank, marketplace export or device can answer it. Closed during the first pilots. |
| State-specific | 60 | Each State has its own rule. Closed State by State, starting with the pilot customers. |
| Needs user research | 19 | Only owners, accountants and counter staff can answer it. |

Counts on the pages can differ from the work log because compound items were split.

## The shared legal questions

The same legal question was often open on many pages, so 255 distinct questions were researched once and the answers applied everywhere. 136 were settled from primary text and 36 from secondary sources only; 46 need an adviser, 19 are unsettled law, and 18 depend on a portal, a State or a parameter. The answers with their sources are in `research/review/l1-answers.jsonl` (GST, customs, foreign exchange, State levies) and `l2-answers.jsonl` (income tax, payroll, company law, trusts, privacy).

**Read the answers with care.** Reviewers applying them found one wrong answer and three overstated ones, now corrected, and 18 whose cited claim did not fully support them. Those carry a `citation_check` note in the file.

## Needs an adviser

| Sector | Open point |
|---|---|
| [Agri-input dealers](/sectors/agri-input-dealers/) | Whether credit is reversed on a sample drawn by an inspector is not decided by any text, so a material amount is proposed for reversal |
| [Agri-input dealers](/sectors/agri-input-dealers/) | How a government subsidy paid to the dealer for equipment affects the tax value is confirmed case by case |
| [Agri-input dealers](/sectors/agri-input-dealers/) | Whether a tractor is a motor vehicle for collection at source rests on another Act's definition, so the default collects with a warning |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Who the seller is for the 0.1% purchase deduction when goods come through a commission agent, and whether the older market-yard relief from cash withdrawal tax still works, need confirming |
| [Automobile dealers and workshops](/sectors/automobile-dealers-and-workshops/) | What a particular cancellation charge pays for decides whether it is taxed, so the reason is recorded on each one |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | No GST notification or circular was found that updates the exemption entry naming sections 12AA and 12AB for a body registered under section 332 of the 2025 Act |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | Which return line carries each kind of exempt, non-GST and non-supply receipt is a default mapping that the accountant should confirm |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | Whether a chit subscription is a loan or deposit for the ₹20,000 cash limit has no ruling |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Whether composition suits a hospital pharmacy or canteen depends on the whole business, so it is never the default |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Whether a government scheme or a hospital paying a reference laboratory deducts tax, and at which rate, is not stated in any official text found, so the payer's deduction is recorded and laboratory bills default to professional fee with a warning |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Patient deposits are treated as advances and not as loans or specified sums, which no ruling was found to confirm |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | The place of supply of a taxable tele-consultation or home collection for an unregistered patient follows the recorded address with a warning |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | How a medical tourism or wellness bundle splits between exempt care and taxed travel or lodging is decided per package |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | Joint venture and consortium accounting for government contracts depends on the agreement, so the pack keeps a project dimension and share per member and leaves the method to the accountant. |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | The book value of development rights received and flats owed under an area-share JDA depends on the accounting framework, so C17 posts only the tax and a check at level warn asks for the value. |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | The value of construction service to an unregistered landowner is not stated in the valuation paragraph, so the default follows the rule for a registered one with a warning. |
| [Construction, contractors and real estate (deep dive)](/sectors/deep-dives/construction-and-real-estate/) | [pack] The book value of development rights and of flats owed to a landowner is set by the accountant; the tax side is in [C17 of the pack](/sectors/construction-and-real-estate/#c17-tax-on-the-landowners-flats-under-an-area-share-jda). |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Whether a farmer whose only income is exempt farm income counts as a seller exempt as a whole person, and who the seller is when produce comes through a commission agent, is not covered by any official text for the 0.1% purchase tax |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Whether a producer company's patronage bonus is a deductible expense or a share of profit, and how the member is taxed on it, is not stated in the Act |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | The GST character of an operator's payment for lost, damaged or kept goods has no official text on operator statements; the default is compensation for a lost unit and a sale where the operator keeps the goods, with a warning. |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | How a discount paid for by the operator enters the seller's taxable value has no official text on operator statements; the default keeps it in the value, with a warning. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [core] How an operator's payment for lost goods and an operator-funded discount are taxed has no official text; the pack holds a default with a warning for each. |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Whether a franchise agreement is a royalty, a joint supply or a fee share is classified agreement by agreement |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Whether the GST charity exemption, which names the old sections, covers a trust first registered under the 2025 Act is not stated in any circular, so it continues with a warning |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | Which conditions apply to a credit note issued from 1 November 2026 for an earlier supply is not stated in the amending law |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | Whether money a dealer or brand pays a financier to lower the customer's interest is exempt interest or a taxable service has no circular |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | Whether a dealer sells recharge and SIM cards as agent or as principal turns on each distributor agreement |
| [Exporters of goods](/sectors/exporters-of-goods/) | Whether the old realisation period continues for goods shipped before 1 October 2026 is an inference from the saving words, so the bank should confirm it |
| [Exporters of goods](/sectors/exporters-of-goods/) | The current customs exemption entry, time limit and benefit repayment for returned export goods depend on the case |
| [Exporters of goods](/sectors/exporters-of-goods/) | Whether commission to a particular non-resident agent is taxable in India turns on the agency agreement and where the work is done |
| [Exporters of goods](/sectors/exporters-of-goods/) | The refund route for tax paid under rule 96A after a late export or late receipt is not written in the rule |
| [Exporters of goods (deep dive)](/sectors/deep-dives/exporters-of-goods/) | The points left open on the [exporters pack](/sectors/exporters-of-goods/#not-verified-and-open-questions) also bind this build, chiefly the pre-October 2026 due dates, re-import relief and the entity's own hedge policy |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | Later amendments to the CPWD 2023 terms, the works procurement manual and State works codes were not read, so the signed contract's own clauses are entered as contract terms |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | The base for the cess and the security deposit differs by contract, so each is a contract parameter that defaults to the value before GST |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | When delayed payment interest that a buyer disputes becomes taxable income is left to the accountant |
| [Government contractors and suppliers (deep dive)](/sectors/deep-dives/government-contractors-and-suppliers/) | Signed tender exceptions, State royalty, cess and release clauses, objection clocks and the accounting for conditional rights, assignment and damages need a chartered accountant's review before rollout, along with the [pack's open points](/sectors/government-contractors-and-suppliers/#not-verified-and-open-questions) |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Whether a particular tinting, cutting or bending job makes a new product is judged on its facts |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | What evidence shows that a buyer reversed credit, or that tax was not passed on to an unregistered buyer, is not stated in any circular found |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Whether plywood, veneer or sawn wood counts as timber for collection at source turns on the product, and only items the user flags as timber are collected on |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | How the slab applies to a package whose room alone is within ₹7,500 but whose combined price is above it rests on one advance ruling, and the pack uses the combined price by default |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | No text says how to scale a day-use or hourly charge to "per day or equivalent", so the charge as billed is tested |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | The classification of minibar goods, other in-room sales and airport transfers depends on how each is sold, and the defaults can be changed |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | Whether tax must be deducted on commission or fees to a foreign platform or operator depends on what is bought and on the treaty |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | The fee levels and tax class of a management contract come from the signed agreement |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | Whether freight bought directly from a foreign carrier is an imported service in India under each type of contract is put to the accountant case by case |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | No official text was found that names the outward return line for high sea and bonded sales, so the line is a setting that defaults to outside the return |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | The transfer pricing effect of buying from a related foreign company, beyond the customs review described above, is decided outside the system |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | Import conditions attached to each duty exemption or scheme are entered from the authorisation, not assumed |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | The place of supply and credit eligibility of foreign carrier and agent services follow the accountant's recorded decision |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | Forward contract entries are proposed to the accountant and never posted on their own |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | Whether a POSP is an insurance agent for reverse charge was not answered by any official text found, so it is an explicit setting that marks documents undetermined and never stops them |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Whether the ₹10 lakh declaration test looks at the invoice or at each instalment is not stated in terms; the default tests the invoice value. |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Whether the nine-month realisation period shortens invoices open on 1 October 2026 is not stated; the default keeps the old period with an early reminder, to be confirmed with the bank. |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | How tax paid on an unrealised export is recovered when the money arrives has no named procedure; it stays as a claim under review with a prompt to apply for refund. |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Whether a cloud subscription from abroad is royalty, a technical fee or neither depends on the contract and treaty; the payment stays unresolved until a person records the decision. |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Whether secondment and employer-of-record charges from abroad are a taxable service depends on who the employer is; the default drafts reverse charge with a warning. |
| [Jewellery](/sectors/jewellery/) | Whether a gold coin above ₹10 lakh is a "collectible" for collection of tax at source has no official answer; coins sold by weight are outside by default with a warning. |
| [Jewellery](/sectors/jewellery/) | Whether a scheme bonus is a discount or a payment depends on the scheme terms; the default is a payment, which keeps GST on the full value. |
| [Jewellery](/sectors/jewellery/) | Whether cash scheme instalments are loans or deposits is not settled by any ruling found; the pack warns at ₹20,000 of total cash. |
| [Jewellery](/sectors/jewellery/) | Whether a firm's or proprietor's scheme falls within the unregulated deposit ban depends on its terms; the careful defaults above apply until a lawyer has reviewed them. |
| [Jewellery](/sectors/jewellery/) | When GST falls due on bullion delivered with the rate unfixed rests on a 2017 FAQ; the default is an invoice on delivery at a provisional value, adjusted by note. |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] The period and amount on which interest runs for a deemed supply are proposed to the accountant and approved by a person |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Whether a CNG dispenser falls in the 24-month class or the 12-month residual class is not stated, so the pack uses 12 months as a parameter |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | Whether a retailer must reverse credit when goods physically go back but the supplier settles only by a financial note is not covered by the circular, which speaks of discounts |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | Whether stock moved between two legal entities without a sale needs a wholesale licence is not stated in the rule that defines wholesale dealing |
| [Printing and packaging](/sectors/printing-and-packaging/) | Lamination, die cutting or binding done alone follows the default stated above, which no circular addresses directly |
| [Printing and packaging](/sectors/printing-and-packaging/) | Whether a press that prints no periodical owes any intimation under the Press Act is read as no from its words |
| [Printing and packaging](/sectors/printing-and-packaging/) | Whether composition is open to a printer with both goods and service billing is decided by the accountant |
| [Real-estate brokers and channel partners](/sectors/real-estate-brokers/) | Whether a share of forfeited token money that an agreement calls damages owed to the broker is outside GST has no direct authority |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | The GST treatment of voluntary tips is a reading carried from the [pack](/sectors/restaurants-and-food-service/#not-verified-and-open-questions) |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | How a bill settled with the shop's own loyalty points shows tax, and how points are accounted for outside Ind AS, has no specific official text; the default is an invoice discount borne by the shop. |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | How to split one price for a set of garments when the slab depends on the price of a piece is not stated; the pack asks for piece prices and warns without them. |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the rule on the date of the note and warns. |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | How much credit on stock and capital goods held on 22 September 2025 must be reversed when a service moved to 5% without credit is not worked out in any circular |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | A prepaid package of named services is taxed on receipt as an advance, and that it is not a voucher is a reading no circular confirms |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | Who supplies the customer in a stylist revenue share, and whether a chair is let or a support service given, depends on the contract; the rate is 18% either way |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | Whether a bounce charge on a failed card, UPI or bank mandate is outside GST like a cheque dishonour penalty is not stated in the circular, which names cheques only |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | A voluntary tip shown on the bill and passed on in full is kept out of the taxable value, a reading that no official text confirms |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Whether GST deduction reaches back to payments made before a running order crossed ₹2,50,000, and how contracts older than 1 November 2026 are treated, is not stated in any text found |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Whether an ordinary non-ferrous trader is a "collection agent" that must register is open on the wide definition |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | The GST classification and rate for a sale of EPR certificates has no circular behind it, and the default is 18% |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Keeping input credit on normal melting or segregation loss is a reading of the Act, not a circular |
| [Services and professional firms](/sectors/services-and-professional-firms/) | When a reimbursement may be left out of the deduction base rests on separate billing and proof of cost, which no 2025 Act text states for every case |
| [Services and professional firms](/sectors/services-and-professional-firms/) | Whether a payment for standard software or a cloud service to a foreign vendor is royalty depends on the treaty and the contract, so the vendor starts as unresolved and only warns |
| [Services and professional firms](/sectors/services-and-professional-firms/) | Whether architects have a client money rule beyond their engagement terms was not found, so the client money ledger is optional for them |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Whether challans for approval and job work must be counted in the return's table of documents issued was not confirmed from an official page; the default counts them by series. |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | How to split one price for a set of different garments when the slab depends on the price of a piece is not stated; the pack asks for piece prices and warns without them. |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Whether an item appears in the current list of goods barred from the inverted duty refund must be checked against the dated table before a claim is filed. |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the rule on the date of the note and warns. |
| [Textile and garment trade (deep dive)](/sectors/deep-dives/textile-and-garment-trade/) | How a set sold at one price is classified and split stays with the accountant; the pack asks for piece prices and warns without them. |
| [Textile and garment trade (deep dive)](/sectors/deep-dives/textile-and-garment-trade/) | How to correct a job work deemed supply after the goods come back, and what evidence of the buyer's credit reversal is enough, is decided by the accountant; the default keeps the tax and warns. |
| [Transport and logistics](/sectors/transport-and-logistics/) | Hire of passenger vehicles billed at 18% to a body corporate between 22 September 2025 and 31 October 2026 may still have been under reverse charge on the words of the entry, so such bills are listed for review |
| [Transport and logistics](/sectors/transport-and-logistics/) | Whether the carrier's detention, halting and loading charges always follow the freight's tax treatment rests on the composite supply rule and no circular |
| [Transport and logistics](/sectors/transport-and-logistics/) | Whether a forwarder's reimbursements can be left out of tax deduction depends on separate billing and proof, which is the default test |
| [Transport and logistics](/sectors/transport-and-logistics/) | Whether a particular overload or other penalty can be deducted depends on its nature, and the default is not deductible |
| [Transport and logistics (deep dive)](/sectors/deep-dives/transport-and-logistics/) | Tax timing, early hire obligations, service accrual and claim treatment should be validated against actual agreements, together with the [pack's open points](/sectors/transport-and-logistics/#not-verified-and-open-questions) |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Whether a tour operator may charge 18% and take full credit has no notification or circular behind it, so 5% without credit is the default |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Whether airline commission and system incentives are taxed separately from the rule 32(3) deemed value is disputed, so the treatment is a setting with a warning |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | No official rule was found for refunding TCS already deposited on a cancelled tour, so a person decides each case |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the rule on the date of the note and warns. |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | Whether the transporter's duty to raise a bill on the total load is in force is not clear, because the text exists but no commencement notification was found; the pack only warns. |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | How a supplier with both trading and manufacturing activity is treated has no official text; the default treats it as covered. |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [core] How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the note date and warns. |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [core] Whether a shortage may be recovered from an employee's wages depends on the wage law and the evidence, so recovery asks for a reason and nothing is deducted by itself. |

## Unsettled law

| Sector | Open point |
|---|---|
| [Agri-input dealers](/sectors/agri-input-dealers/) | The e-way rule names the replaced exempt list, so the 2025 list is used with a note |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Whether a reverse charge purchase forces registration on a person who makes only exempt supplies is not decided by the text of the Act or a binding ruling |
| [Automobile dealers and workshops](/sectors/automobile-dealers-and-workshops/) | Whether the base for tax collected at source includes GST is not settled, and the pack defaults to including it |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | How the 2019 aggregate chit limits read in a State where the 2001 amendment is not in force is not stated in either Act, so the limit is a State parameter |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | GST on chit default interest outside Kerala and Andhra Pradesh, and any appeal against those two rulings, which were read only in reports, is open |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | How a subscriber is taxed on a share of discount or a bidding loss differs between High Courts |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Whether a hospital with only exempt supplies must register just to pay reverse charge is argued both ways, so nothing is posted by default and the amount at stake is shown |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | Whether actual land value may replace the one-third deduction is before the Supreme Court; the default is one-third, and a stated land price shows both values with a warning. |
| [Construction, contractors and real estate (deep dive)](/sectors/deep-dives/construction-and-real-estate/) | [pack] Whether actual land value may replace the one-third deduction is before the Supreme Court; the default stays one-third with a warning. |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Whether the 2% cash withdrawal tax falls on the whole amount or on the excess over the limit is not settled between the 2025 Act and the department's guidance |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Whether by-products a miller keeps are part of the taxable value rests on contract terms and one High Court ruling read in a reproduction |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | Whether rule 40(2) or rule 44(6) fixes the credit reduction when capital goods are sold is not settled, since both stand |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | High Courts disagree on whether a works contractor may use the MSMED delayed payment remedy, and the Supreme Court has not decided |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Whether tax collected at source on timber is worked on the amount including GST is not settled, and the pack defaults to including it |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Whether a supplier registered only as a trader falls under the MSMED payment limit and its income-tax disallowance is not settled, and the pack leaves such suppliers out by default |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Whether only the excess over ₹7,500 is taxable, and whether utilities recovered at cost count, is contested; the default taxes the whole charge and follows the Board's flyer. |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Whether GST can be charged on supplies by an association to its own members is before the Supreme Court; the default applies the statute and records any other position. |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | Whether the 180-day payment condition reaches a foreign supplier of goods is not settled by the law or any circular, so nothing is reversed on its own |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | Whether surcharge and cess are added to a treaty rate is argued both ways, so the default adds neither to a treaty rate, adds both to a domestic rate, and warns |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | Whether tax is deducted on an authorised person's share of securities brokerage can be argued both ways, so nothing is expected and the broker's statement is posted as received |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Whether surcharge and cess are added to a treaty rate is disputed; the default adds none, with a warning. |
| [Jewellery](/sectors/jewellery/) | Whether tax collected at source is worked on the amount with or without GST is not decided; the default includes GST and the setting can be changed. |
| [Manpower, security and facility-service agencies](/sectors/manpower-security-and-facility-agencies/) | Whether an LLP security agency is a "body corporate" outside the reverse charge is not decided; the default is forward charge with a warning to both sides. |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Whether income-tax collection on scrap is worked with or without GST is not settled by the Act or any circular found, so `tcs.base` includes GST by default and warns, and J11 shows both figures |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Whether a trader who only resells scrap must collect tax is decided both ways by tribunals, so the default collects and warns |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Whether the payment limit and interest protect supplies made before the supplier registered is before a larger bench, so they only warn |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] The scrap collection base is not settled, so it includes GST by default and warns |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] Protection of supplies made before a small supplier registered is before a larger bench, so it only warns |
| [Printing and packaging](/sectors/printing-and-packaging/) | Whether a printed banner or sign is goods or a service is decided differently in different States, so the order stores the firm's choice and reason; the rate is 18% either way |
| [Printing and packaging](/sectors/printing-and-packaging/) | The e-way rule names the replaced exempt list, so the 2025 list is used with a note |
| [Printing and packaging](/sectors/printing-and-packaging/) | Whether tax on scrap sales is collected on the amount with or without GST is not settled, so the base is a parameter that includes GST by default and warns |
| [Printing and packaging](/sectors/printing-and-packaging/) | Whether an unregistered publisher of exempt books must register because of reverse charge is argued both ways, so nothing is posted by default and the amount at stake is shown |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | The industry appeals against the service charge ruling are pending, so the present ban is applied and may change |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | Whether tax collected at source on notified goods is worked on the price with or without GST is not decided; the default includes GST. |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Whether the TCS base for scrap includes GST is not settled, and the pack defaults to including it |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Whether a trader who did not generate the scrap must collect TCS is not settled, and the pack defaults to collecting |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Whether a supplier registered only as a trader falls within the late payment disallowance is not decided; the default leaves it out with a warning. |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Whether the TCS base on a tour package includes GST is not settled, and the pack defaults to including it |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | Whether a supplier registered only as a trader is outside the late payment rules is not decided; the default leaves it out with a warning. |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [core] Whether a supplier registered only as a trader is outside the late payment rules is not decided; the default leaves it out with a warning, and a supplier with any manufacturing or service activity is treated as covered. |

## Needs live access

| Sector | Open point |
|---|---|
| [Agri-input dealers](/sectors/agri-input-dealers/) | Whether the dealer's monthly insecticide return continues under the 2026 rules, its form, and dealer qualification and licence periods were not read in the gazette, so the registers stay on and the return is optional |
| [Agri-input dealers](/sectors/agri-input-dealers/) | Whether a national order clause bars tagging was not confirmed in an official text, so the check asks for a reason and does not name a national rule |
| [Agri-input dealers](/sectors/agri-input-dealers/) | The printed layouts of Forms M, N and O were not found in the copies read, so the memo and registers are templates the dealer can change |
| [Agri-input dealers](/sectors/agri-input-dealers/) | The seed return is called Form C in the clause and Form D on the form, so its title is a template field |
| [Agri-input dealers](/sectors/agri-input-dealers/) | The traceability portal's duties on dealers, and any new seed law, were not read in official text and are not enforced |
| [Agri-input dealers](/sectors/agri-input-dealers/) | The amount of neem-coating charges and whether the DAP price includes GST were not found, so the ceiling parameter must record what is added on top |
| [Agri-input dealers](/sectors/agri-input-dealers/) | Quantity limits and the offline procedure for the PoS device and farmer ID were not found, so the system refuses no sale on quantity |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Fertiliser subsidy claim steps beyond sale capture, and control order amendments after the State copy used, were not read in an official text |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | Whether the Ministry has moved the FC-4 date of 31 December 2026 can be seen only on the FCRA portal, and no extension was found on 28 December 2026 |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Radiation and pre-natal diagnostic registration details were not checked against the regulators' own current rules, so they only drive reminders |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | The IRDAI circular and the National Health Authority guidelines on claim times were not opened, so the hours and days are parameters |
| [Construction, contractors and real estate (deep dive)](/sectors/deep-dives/construction-and-real-estate/) | [pack] Current Powerplay prices, portal adapters, offline hardware and benchmark results have not been tried on a live account. |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | The yearly FSSAI fee for a State licence and its due date differ between published guides, so `fssai.annual_fee` is filled from the authority's portal |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | Operator fee schedules, settlement cycles, report columns and how each operator labels courier and delivery charges come from vendor guides, and each is a dated setting taken from the seller's own reports. |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | Legal Metrology declarations for online listings and packaging producer-responsibility rules were not checked in official text, so they are held as an information list by item. |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | The gazette text of the 2026 consumer e-commerce amendment was not opened; its date and fields are settings and rest on a law firm article. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [pack] Live merchant headers, account ids, fee tax, box divisors, reserve rules, dispute windows and waybill reuse need two redacted settlement cycles. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [core] The gazette text of the 2026 consumer e-commerce amendment was not opened, so its date and fields stay settings. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [module: trade] Split deliveries, quick-commerce ownership and shrinkage evidence must be tested on real samples, with portal, printer, scale and throughput runs. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [pack] Signed rates, connector rights, licences, export history and full UniReco and carrier quotes are to be checked in a trial. |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | The gazette text of the FCRA Amendment Rules, 2026 and the current FCRA sections were read only through professional notes, so dates and limits are parameters that show their source |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Whether the FC-4 date for 2025-26 is extended is checked on the portal on the day |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | Amendments to the battery and e-waste rules after 2022 were not read in the Gazette |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | The Gazette text, fee and interface of the IMEI check were not opened, so the fee is a parameter and the check asks for a reason |
| [Exporters of goods](/sectors/exporters-of-goods/) | No notification carrying RoDTEP or RoSCTL past 31 December 2026 was found on 28 December 2026, and current drawback and RoDTEP rates by tariff item must be loaded from the official schedules |
| [Exporters of goods](/sectors/exporters-of-goods/) | The live EDPMS and caution-list status of an exporter is known only to the bank, and the pack shows only what the bank reports |
| [Exporters of goods](/sectors/exporters-of-goods/) | The export credit tenor and interest terms after 30 June 2026, and the status of the RELIEF scheme, were not found in an official text, so the bank sanction supplies them |
| [Exporters of goods (deep dive)](/sectors/deep-dives/exporters-of-goods/) | The Statement 3 upload layout, proof of portal cancellation, each AD bank's file format and the right to fetch customs, DGFT or EDPMS status need a real account, and split currencies, old amendments and a negative scroll should be tested on redacted files |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | The current RBI bank rate is a dated parameter to be loaded from the RBI site, and no interest working is produced until it is loaded |
| [Government contractors and suppliers (deep dive)](/sectors/deep-dives/government-contractors-and-suppliers/) | Anonymised GeM, measurement, guarantee, advice, TReDS and portal samples, direct API rights, stable issuer references, device drivers and load limits still have to be obtained and tested |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Rates for headings not in the table, and the conditions of the 6% option for bricks and roofing tiles, must be loaded from the rate notifications before the item library is shipped |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | BIS quality control orders for hardware change often and their start dates were not read in official texts, so they are dated entries |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | The layouts of Form N and the audit memorandum were not obtained from an official source, so they are dated print templates. |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | The current text of section 15 of the Customs Act on the rate date could not be confirmed, because the official page shows another section, so the posted duty is always the one on the bill of entry |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | Which quality control orders cover which tariff lines, and the licensing steps for foreign makers, are held as an item flag that only warns |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | EPR duties of importers of electronic goods, batteries and tyres are reported by secondary sources to include registration as a producer, but the rule texts were not opened, so an item flag warns |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | Direct portal, lender and insurer API access is unconfirmed, so files and manual entry must work alone |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | The rule on selling agents handling a borrower's money was not read in an official text, so such a receipt asks for a reason and posts as money owed |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | The duties of selling agents under the RBI directions from 1 January 2027 were read only in summaries, so they are a checklist |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | The annual registration fee for brokers and corporate agents was read in a report of the 2026 amendment, so the formula is a dated parameter |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | Whether salesperson tagging will also apply to individual agents was not found, so it is on only for brokers and corporate agents |
| [Jewellery](/sectors/jewellery/) | The current list of hallmarking districts and the voluntary status of 9 carat come from reports and must be checked against the Gazette order and the bureau's site; both are dated data. |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Cost record and cost audit limits were read from an older study copy and no later change was found, so they are dated parameters |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | The plastic packaging producer rules and their invoice and registration fields were seen only in secondary sources, so they are an item flag that warns |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] A successor to the export incentive after 31 December 2026 was not found, so nothing accrues for a later let export order until one is loaded |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] The credit changes approved by Parliament on 28 December 2026 stay pending until the gazette is loaded |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Whether a retail petroleum licence runs for three years or ten is not settled by an official text, so the expiry printed on the licence is used |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | The licence period of an auto LPG dispensing station under the pressure vessel rules was not read in a current official text, so the printed expiry is used |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | The June 2026 fuel supply order and its withdrawal were read only in secondary reports, which differ on its first day |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Whether and from when the deferred UPI fuel fee will apply is not announced, so the parameter stays off |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | The Drugs Rules were read as amended to 1 July 2024, and later amendments other than pregabalin were read only in the trade press |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | The first day of the alcohol-preparation entry in Schedule H1, six months after 9 July 2026, is our computation and is held as a dated parameter until the Gazette text is read |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | The start date and amounts of the 2026 penalty changes in the drugs law were read only in trade reports that do not agree |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | The current Schedule X list and the NDPS rules for psychotropic substances at retail are loaded from official texts not yet read, and State narcotic permits from the State overlay |
| [Printing and packaging](/sectors/printing-and-packaging/) | The 5% rate on advertisement space in print media was not re-read in a current consolidated notification, so it is a dated parameter that the accountant confirms |
| [Printing and packaging](/sectors/printing-and-packaging/) | The 2026 plastic rules, including marking by barcode or QR code, were read only in summaries, so plastic checks only warn and targets come from the rule pack |
| [Printing and packaging](/sectors/printing-and-packaging/) | No final producer rules for paper, glass and metal packaging were found, so the draft targets are not loaded |
| [Printing and packaging](/sectors/printing-and-packaging/) | The start date of the new consequence for not delivering books was seen in listings only, and reports differ between April and June 2026, so the library task only reminds |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | Later amendments to the loose-sweet and calorie display rules were not read |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | Commercial API rights and contracted dispute windows were not confirmed and no live integration was tested, so files are the default route and dispute dates come from each contract |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | The period of the Petpooja price and an UrbanPiper quote were not confirmed |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | Scale verification periods and the packaged commodity rules come from published consolidations and need a check against the Gazette before reminders are switched on. |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | Whether a food licence issued before 1 April 2026 becomes perpetual without a step on the portal is not stated in the FAQ; the printed date is kept until the portal shows otherwise. |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | The date and rate of any UPI merchant fee are not fixed, so the fee rule stays off until a dated official notice is loaded. |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | NPCI limits, retry rules and return codes for bank-account mandates are held as parameters until the member circulars are read |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Return dates for 2025-26 under the plastic, battery and other waste rules were extended more than once according to secondary reports, so each date must be checked on the central portal |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | The 2026 plastic waste amendments and the non-ferrous conversion factors were not read in an official text and are loaded as dated values |
| [Services and professional firms](/sectors/services-and-professional-firms/) | How a bank records a deemed declaration against each invoice was found only in secondary reports, so the item closes on the receipt and the bank's record is matched later |
| [Services and professional firms](/sectors/services-and-professional-firms/) | Assent, gazette publication and start dates of the three GST amendment bills were not found on 28 December 2026, so the changes are held as pending |
| [Textile and garment trade (deep dive)](/sectors/deep-dives/textile-and-garment-trade/) | Mill, transporter and store file formats, device tests, and current plans and quotes for Vastralaya NG and Logic ERP have not been tried on live accounts. |
| [Transport and logistics](/sectors/transport-and-logistics/) | The official text of the Carriage by Road Rules, 2011 was not opened, so Form 8, Form 5 and the liability cap are editable templates and parameters |
| [Transport and logistics](/sectors/transport-and-logistics/) | How the e-way bill portal responds at exactly 50 km has to be tested on the portal |
| [Transport and logistics](/sectors/transport-and-logistics/) | FASTag statement layouts differ by issuer and no published specification was found, so each issuer has its own file map |
| [Transport and logistics (deep dive)](/sectors/deep-dives/transport-and-logistics/) | Provider files, issuer dispute and partial refund ids, weighbridge units, device coverage, marketplace terms, driver languages, offline retention and throughput have to be tested with actual fleets |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | The BSP remittance cycle for India is not published openly, so the cycle and dates are loaded from the agent's own BSP calendar |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [pack] Two real distributor system files, a credit note spanning principals, route slips and signed exit terms are still needed to test number reuse, shelf-life bands, takeover rights and claim clocks. |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [pack] Current licence quotes, BUSY subscription length, Marg desktop needs, regional printouts and launch availability are to be checked in a purchasing trial. |

## State-specific

| Sector | Open point |
|---|---|
| [Agri-input dealers](/sectors/agri-input-dealers/) | Limits on tagging in States other than Maharashtra are loaded per State, and the pack never makes one product conditional on another |
| [Agri-input dealers](/sectors/agri-input-dealers/) | State seed laws are loaded per State |
| [Agri-input dealers](/sectors/agri-input-dealers/) | Money-lending caps, storage licences and movement controls are State parameters |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Market fee, cess and commission rates are loaded by State, market and commodity; Haryana supplies only the form and due-date example |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Spice and cotton registrations and State cold-storage licences are entered from the licence itself |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Limits on interest and registration of commission agents under State moneylending laws are State parameters |
| [Automobile dealers and workshops](/sectors/automobile-dealers-and-workshops/) | State road tax, registration fee, temporary registration, hypothecation entry and RTO forms after 2022 are State parameters, and the central rules copy used is older |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | Trust, endowment and temple administration laws outside the Gujarat example are held as State parameters and were not read |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | Audit forms and dates under State society and trust laws are held as State parameters and were not read |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | The Kerala discount and security limits stay State parameters, because the commencement list read does not name Kerala and no later notification was found |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | Amendments to the Kerala chit rules after 2012 were not found, so forms and fees are State parameters |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Claim times and deductions under State health schemes are parameters per scheme |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Clinical establishment laws, their registration validity and fees are loaded per State and shown as not loaded where missing |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | The base for the 70% project account, its account structure, and the State forms, interest rate and quarterly formats are held in the State overlay, and until a State is loaded the default and warning in SEC-CON-R-033 apply. |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | Building cess exemptions and the State collection procedure differ, so the 1% is a dated value and the deduction on the client's bill is accepted as shown. |
| [Construction, contractors and real estate (deep dive)](/sectors/deep-dives/construction-and-real-estate/) | [pack] Project registration limits, the project-account deposit base and the certificate formula come from the State overlay; SEC-CON-R-033 gives the default and warning until a State is loaded. |
| [Construction, contractors and real estate (deep dive)](/sectors/deep-dives/construction-and-real-estate/) | [pack] Building cess collection and exemptions differ by State; the client's deduction is accepted as shown and matched to the site liability. |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | The Punjab driage allowance is a dated parameter of the season's policy |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Custom milling policy was read for Punjab only, and other States' policies and flour and dal milling contracts are entered as contract parameters |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Milling charge rates and the current fortified rice instructions are entered per season and State |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Market fee and rural development fee percentages are loaded by State, market and commodity, and none is shown as loaded until entered |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | FSSAI product standards, pollution consents, factory licensing and State metrology fees are tasks in the State overlay |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Audit, reserves and bonus rules of State co-operative societies follow each State's Act and are loaded as parameters |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | E-way bill limits within a State are dated State settings, with ₹50,000 for an unloaded State, and State conditions for enrolment are held the same way. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [core] Movement limits within a State are dated State settings. |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Coaching centre rules, school fee-regulation laws and coaching advertising rules are entered per state |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Board affiliation norms and charity commissioner returns are entered per state and board |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | State metrology enforcement on packaged appliances beyond the central packer declarations comes from the State overlay |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | A tender or a State policy may still give works contractors or traders an exemption from earnest money, and the pack accepts it when the user records the clause |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | Registration, returns and assessment for the construction worker cess follow each State welfare board's practice, and the pack posts the deduction the department's bill shows |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Quoting only in square feet, and State enforcement of standard units, vary in practice, so the pack prints the standard unit and warns |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | State e-way bill limits other than Delhi's, and State timber, shop, explosives and solvent licences, are State parameters |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | Police, Sarais, homestay, excise and local levy rules are State or city parameters, and only examples were read |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | Pollution consent and fire certificate conditions are State or city parameters taken from a secondary checklist |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | The date the 2026 Maharashtra rules came into force, given as 30 June 2026 by one secondary source, and how they sit with registered bye-laws, need the Gazette and the registrar; the date is a State setting that the adviser confirms. |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Whether the transfer premium limits of the 2012 manual are still current is a dated State setting, and a higher premium only warns. |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Laws for apartment owners' associations, resident associations and clubs, including liquor licences and excise, are loaded by State, and a State with no pack uses the entity's own settings. |
| [Jewellery](/sectors/jewellery/) | Which States besides Kerala and Andhra Pradesh require a gold e-way bill within the State is held as a dated State setting with value and source. |
| [Manpower, security and facility-service agencies](/sectors/manpower-security-and-facility-agencies/) | State rules under the four labour codes are held as one dated row per State and code with a Gazette link, and a State without a link stays marked unverified . |
| [Manpower, security and facility-service agencies](/sectors/manpower-security-and-facility-agencies/) | Minimum wage rates by State, area and category come from dated State notifications in the [core] rule packs, and a missing rate raises a warning without stopping the pay run. |
| [Manpower, security and facility-service agencies](/sectors/manpower-security-and-facility-agencies/) | Professional tax and labour welfare fund rates and due dates are dated State parameters that the accountant confirms before use. |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Factory headcount limits, licence numbering, registers and returns are state entries, since a state law may set a different number |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Professional tax, market fee, electricity duty and pollution consent rates are state entries |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | State VAT invoice fields, return forms, due dates and VAT on CNG are loaded for each State and shown as not loaded until then |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | Shops and establishments rules, professional tax and State excise on medicinal preparations are loaded from the State overlay |
| [Printing and packaging](/sectors/printing-and-packaging/) | E-way limits for movement within each State are a dated State table |
| [Printing and packaging](/sectors/printing-and-packaging/) | Pollution consent, shops registration, hoarding charges and fire licences are State and city entries, shown as not loaded where missing |
| [Real-estate brokers and channel partners](/sectors/real-estate-brokers/) | Agent duties, half-yearly reports and advertisement formats under the real estate rules of States other than Maharashtra are State parameters |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | State liquor taxes and bar registers are loaded State by State |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | State e-way bill limits, shop registration, trade licence and professional tax are dated State settings, and a State without a loaded text shows as not loaded. |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | Licences for salons, spas and gyms, police or municipal rules and music licences are loaded from the State overlay |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Weighbridge enforcement practice, State e-way bill limits other than Delhi's and State levies are State parameters |
| [Services and professional firms](/sectors/services-and-professional-firms/) | Professional tax, shop-and-establishment and labour code rules are state entries |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | E-way bill limits within a State and textile exemptions, including any change to Gujarat's 2018 notification, are dated State settings, and an unloaded State uses ₹50,000. |
| [Textile and garment trade (deep dive)](/sectors/deep-dives/textile-and-garment-trade/) | Movement exemptions for textiles within a State are dated State settings. |
| [Transport and logistics](/sectors/transport-and-logistics/) | State road tax, permit and passenger tax rules are State parameters with no values asserted here |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Tour operator recognition and State tourism registration are held as optional State parameters |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | E-way bill limits and van movement rules within a State are dated State settings; Delhi is loaded as an example at ₹1 lakh , and an unloaded State uses ₹50,000. |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | Mandi fee, licence, market committee forms and who pays reverse charge on specific produce are loaded by State, market and commodity, and a missing row raises a warning. |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [core] Movement limits within a State and mandi fees are dated State settings. |

## Needs user research

| Sector | Open point |
|---|---|
| [Construction, contractors and real estate (deep dive)](/sectors/deep-dives/construction-and-real-estate/) | [pack] Switching effort, site leakage rates, language needs and how far app reviews represent contractors need interviews on real sites. |
| [E-commerce and direct-to-consumer sellers (deep dive)](/sectors/deep-dives/ecommerce-and-d2c-sellers/) | [pack] How often these problems occur and what they cost need interviews with sellers. |
| [Exporters of goods (deep dive)](/sectors/deep-dives/exporters-of-goods/) | Willingness to switch, how common pooled credits are, staff language and monthly load have no reliable public evidence |
| [Government contractors and suppliers (deep dive)](/sectors/deep-dives/government-contractors-and-suppliers/) | How often these problems occur, what migration costs, paid Powerplay quotes and willingness to switch have no local interviews or usable first-hand accounts behind them, and the app reviews found concern construction generally |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | Broker evidence formats, deposit statements, courier processing and AD closure codes are to be checked with a live firm |
| [Importers and traders of imported goods (deep dive)](/sectors/deep-dives/importers-and-import-traders/) | Whether competitor plans show sold-unit adjustments after a lock is untested, and pilot language, volumes, latency and migration cost are estimates |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Reporting by software technology park and special economic zone units is not built in; a unit records its own due dates as tasks until its needs are studied. |
| [Jewellery](/sectors/jewellery/) | Purity of old gold and allowed karigar loss are trade settings with no statutory figure, entered by each shop. |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] Loss examples that mix units, and dates for direct sends with missing evidence, are to be rechecked with a practising return filer |
| [Manufacturing and job work (deep dive)](/sectors/deep-dives/manufacturing-and-job-work/) | [pack] How often these problems occur, current Tally parity, hosting cost, lender format, device protocol, real load and shop-floor language were not tested |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Loss norms specific to ethanol blends were not found, so the variation limit in `fuel.variation.limit` applies to every blend until the oil company gives a figure |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | Consented sample files with order numbers, ad changes, pause times, fee invoices, net-negative weeks, operator acknowledgements and tax credits are still to be collected from outlets |
| [Restaurants and food service (deep dive)](/sectors/deep-dives/restaurants-and-food-service/) | Languages, outage length, printer recovery and processing targets are to be tested in an outlet trial |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Customary dhara (discount by days) and adat percentages have no reliable source and are typed in by each firm. |
| [Textile and garment trade (deep dive)](/sectors/deep-dives/textile-and-garment-trade/) | Broker contract terms, clawback bases, order of collection and statement wording need checking with a wholesaler, because one app review and one factory account do not show common practice. |
| [Textile and garment trade (deep dive)](/sectors/deep-dives/textile-and-garment-trade/) | Seasonal peaks, migration effort, language understanding and offline recovery are to be measured in a pilot. |
| [Transport and logistics (deep dive)](/sectors/deep-dives/transport-and-logistics/) | Typical POD delay, current BlackBuck, WheelsEye and fleetx quotes, real switching costs and willingness to pay have no reliable public evidence |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [pack] How common these problems are, and measured times and losses, need field interviews with distributors. |
| [Wholesale trade and distribution (deep dive)](/sectors/deep-dives/wholesale-and-distribution/) | [module: trade] Whether an operator needs navigation or carrier dispatch is to be asked in interviews; the session described here only reconciles existing work. |

## Limits

- The core, compliance, workflow and report pages keep their own short "Open questions from review" sections; they are not repeated here.
- The defaults behind these points were set by AI reviewers. No chartered accountant or lawyer has confirmed them.
- This page was generated from the pages on 28 December 2026. When a point is closed, change it on its own page first.
