---
title: "Housing societies, resident associations and clubs"
description: "What the platform must do for co-operative housing societies, apartment and resident welfare associations, members' clubs and trade associations in India, with Maharashtra as the worked State."
sidebar:
  order: 20
---

[pack] SEC-SOC requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: point of sale]. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. State law differs widely. Maharashtra co-operative housing societies are the worked example; no rule of that State applies elsewhere unless a State pack says so. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Society | A co-operative housing society registered under a State Act |
| RWA | Resident welfare or apartment owners' association |
| Member bill | The periodic demand on a flat or member |
| Sinking fund | Money set aside for major reconstruction or heavy repairs |
| Non-occupancy charge | An extra charge on a flat that the member does not occupy personally |
| Mutuality | The income-tax principle that members cannot make a taxable profit from themselves |
| Fund accounting | Keeping each fund's money, investments and use separately |

## Who this covers

The size and staffing columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant and auditor |
|---|---|---|---|
| Co-operative housing society | Tens to hundreds of flats; elected committee | Secretary, part-time accountant or manager | Monthly or quarterly; statutory audit yearly |
| Apartment owners' association or RWA | Registered under a State apartment or societies law | Treasurer or facility firm | Quarterly |
| Township federation | Several societies sharing amenities | Accounts staff | Continuous |
| Members' club | Subscriptions, restaurant, bar, rooms, sports | Accounts department | Continuous |
| Trade or professional association | Subscriptions, events, services to members | Office manager | Quarterly |

## How money moves

~~~mermaid
flowchart TD
  B["General body approves budget and rates"] --> M[Member bills]
  M --> R["Receipts: bank, UPI, cheque"]
  M --> A["Arrears and interest"]
  R --> E["Expenses: security, lift, water, power, repairs"]
  R --> F["Funds: sinking, repair, reserve"]
  F --> I[Investments]
  E --> C["Year end: accounts, audit, general body"]
  I --> C
  A --> C
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Member billing | Bill run from rate schedule | Monthly or quarterly | Secretary, accountant |
| Collection | Receipt, bank feed | Daily | Office |
| Arrears interest | Interest working | Each bill run | System |
| Vendor bills and payments | Invoice, voucher, cheque or transfer | Monthly | Committee-authorised signatory |
| Tax deducted and paid | Challan | Monthly | Accountant |
| Transfer of flat | Application, general body approval, receipts | As needed | Secretary |
| Investment and maturity | Deposit receipt | As needed | Treasurer |
| Year-end accounts and audit | Ledgers, statements | Yearly | Secretary, auditor |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Organisation | Type (co-operative, apartment association, company, trust, society), State, registration number, financial year, construction cost certificate | Rule pack and fund minimums |
| Unit | Building, wing, number, carpet area, built-up area, construction cost, number and size of water inlets, lift available, use (residential, commercial), occupied by owner or other | Apportionment |
| Member | Name, unit, share certificate, joint holders, nominee, class (member, associate, nominal, tenant), date of admission, ownership history | Registers and billing |
| Charge head | Basis (equal, carpet area, inlets, fixed, percentage of another head), fund or income account, counts towards the GST limit, pass-through flag | Bill and tax |
| Parking slot | Slot, type, allotted unit | Parking charge |
| Fund | Purpose, investment accounts, approval needed to use | Fund accounting |
| Club member | Category, subscription cycle, deposit, credit limit, dependants | Club billing |

### Documents and what must print

| Document | When | Must show |
|---|---|---|
| Maintenance bill | Each cycle | Unit, member, period, each head with basis, arrears, interest, due date |
| Receipt | Each collection | Serial, date, unit, amount, mode, heads or bill adjusted |
| Tax invoice | Taxable association or club supply | Core GST fields, per unit |
| Bill of supply | Exempt supply by a registered association (`01-065`) | Core fields, no tax |
| Statement of account | On request and at year end | Opening, bills, receipts, interest, closing |
| Share certificate and transfer letter | Admission and transfer | As the State forms require |
| No-dues or no-objection letter | Transfer or loan | Balance at date |

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Use |
|---|---|---|
| Member receivables (by unit) | Current assets | Control account with unit sub-ledger |
| Member advances | Current liabilities | Paid ahead |
| Share capital | Capital | Member shares |
| Reserve fund | Reserves and funds | Entrance and transfer receipts, profit appropriation |
| Sinking fund, repair and maintenance fund, major repair fund, election fund | Reserves and funds | One account each |
| Fund investments | Investments | Tagged to a fund |
| Property tax, water, education fund payable | Current liabilities | Collected to pay onward |
| Service charges, water recovery, parking, non-occupancy, interest on arrears | Income | Separate heads |
| Bank interest, co-operative investment interest, non-member income | Income | Tagged for income tax |
| Security, housekeeping, lift, common power, repairs, audit fees | Expenses | By building where needed |

Societies under the Maharashtra model bye-laws prepare a receipts and payments statement, an income and expenditure statement and a balance sheet (`S-SOC-025`). Receipts and payments is cash-based; income and expenditure is on accrual. Both come from the same ledger. Dimensions are building, unit, fund and activity.

### Fund treatment

[core] The posting engine credits fund contributions straight to the fund account, not to income. Use of a fund asks for a resolution reference, and going on without it is a check at level ask for a reason by default [decision SWEEP-SEC1-41]; the spend is charged to income and expenditure and an equal transfer is taken from the fund. For that check the screen states in plain words that the fund is restricted and that no resolution is recorded for this use. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. This is a design decision. Whether a given auditor prefers routing contributions through income must be settled per society.

### Worked journals

Figures are examples. The flat in journal 1 has a certified construction cost of ₹24,00,000, so the minimum yearly sinking fund is ₹6,000 (`S-SOC-014`) and repair fund ₹18,000 (`S-SOC-015`).

**1. One flat's monthly bill, exempt from GST**

| Account | Debit | Credit |
|---|---:|---:|
| Member receivable | 5,510.00 | |
| Service charge income | | 2,000.00 |
| Water recovery | | 400.00 |
| Sinking fund | | 500.00 |
| Repair and maintenance fund | | 1,500.00 |
| Property tax payable | | 800.00 |
| Parking income | | 300.00 |
| Education fund payable | | 10.00 |

**2. Non-occupancy charge at 10% of service charges**

| Account | Debit | Credit |
|---|---:|---:|
| Member receivable | 200.00 | |
| Non-occupancy income | | 200.00 |

**3. Simple interest at 12% on ₹5,510 overdue for two months**

| Account | Debit | Credit |
|---|---:|---:|
| Member receivable | 110.20 | |
| Interest on arrears | | 110.20 |

**4. Flat billed ₹9,000 by a registered association above the turnover limit**

| Account | Debit | Credit |
|---|---:|---:|
| Member receivable | 10,620.00 | |
| Maintenance income | | 9,000.00 |
| Output CGST | | 810.00 |
| Output SGST | | 810.00 |

Tax is on the whole ₹9,000 in the Board's view (`S-SOC-003`).

**5. Receipt, then property tax paid**

| Event and account | Debit | Credit |
|---|---:|---:|
| Receipt: Bank | 5,510.00 | |
| Receipt: Member receivable | | 5,510.00 |
| Payment: Property tax payable | 800.00 | |
| Payment: Bank | | 800.00 |

**6. Transfer of a flat: premium ₹25,000, transfer fee ₹500, entrance fee ₹100**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | 25,600.00 | |
| Reserve fund | | 25,600.00 |

The amounts follow `S-SOC-023` and the credit to reserve fund `S-SOC-019`.

**7. Security agency (a company) bill ₹60,000 plus 18%; 2% deducted on the amount without GST, which the bill shows separately (`S-LIT-004`); society not registered**

| Account | Debit | Credit |
|---|---:|---:|
| Security expense | 70,800.00 | |
| Security agency | | 69,600.00 |
| Tax deducted at source payable | | 1,200.00 |

**8. Bank deposit interest ₹40,000 with ₹4,000 deducted**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | 36,000.00 | |
| TDS receivable | 4,000.00 | |
| Interest on bank deposits | | 40,000.00 |

**9. Sinking fund money invested**

| Account | Debit | Credit |
|---|---:|---:|
| Sinking fund investment | 1,00,000.00 | |
| Bank | | 1,00,000.00 |

**10. Heavy repair of ₹80,000 met from the sinking fund**

| Event and account | Debit | Credit |
|---|---:|---:|
| Spend: Major repairs expense | 80,000.00 | |
| Spend: Bank | | 80,000.00 |
| Transfer: Sinking fund | 80,000.00 | |
| Transfer: Transfer from fund (income and expenditure) | | 80,000.00 |

**11. Club bills a non-member ₹10,000 plus 18%**

| Account | Debit | Credit |
|---|---:|---:|
| Customer | 11,800.00 | |
| Non-member income | | 10,000.00 |
| Output CGST | | 900.00 |
| Output SGST | | 900.00 |

The 18% is an example rate; a club's restaurant, room or liquor supply takes its own rate.

**12. Flat owner pays ₹20,000 in advance**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | 20,000.00 | |
| Member advances | | 20,000.00 |

## GST

### The deeming rule and its contested status

- The Act treats activities between an association and its members, for consideration, as supply between two separate persons, from 1 July 2017 (`S-SOC-007`).
- The Kerala High Court held this unconstitutional for club supplies; the Supreme Court has issued notice on the Union's petition (`S-SOC-008`).
- On 23 December 2026 the GST Appellate Tribunal at Mumbai held that a demand on a housing society could not be sustained on that provision. It also excluded electricity and water recovered at cost, and held in the alternative that only the excess over the limit is taxable (`S-SOC-009`).

[core] The tax engine must not decide this. It applies the statute by default and offers a recorded position per registration, with the tax computed either way for disclosure. Setting it with no adviser approval on record is at level ask for a reason. [decision SWEEP-SEC1-42]

### Exemption, limit and registration

| Test | Parameter and value | Claim |
|---|---|---|
| Exempt contribution per member per month | gst.rwa_member_limit = ₹7,500 | `S-SOC-001` |
| Registration turnover | ₹20 lakh, ₹10 lakh in special category States | `S-SOC-041` |
| Tax arises | Only when both the monthly charge exceeds the limit and aggregate turnover exceeds the threshold | `S-SOC-002` |
| Amount taxed when the limit is crossed | The whole charge by default, in the Board's view (Circular 109/2019), which binds officers and not courts. Tax on the excess alone is a recorded adviser option with a check at level warn | `S-SOC-003`, `S-LGS-079` |
| Two flats, one owner | Limit per flat | `S-SOC-004` |
| Rate on taxable maintenance | 18% | `S-SOC-003` |

**What counts towards the limit.** A CBIC flyer leaves out property tax, electricity charges and other statutory levies collected for the authority. It treats sinking fund, repair fund, parking, non-occupancy and late-payment interest as charges that attract GST, and so too power or water that the society itself generates or provides (`S-SOC-047`). A flyer explains the law but is not itself law. The Tribunal left out electricity and water recovered at cost (`S-SOC-009`), so the head for utilities follows the flyer by default and may be changed on a recorded adviser position.

A single judge of the Madras High Court held that only the excess is taxable; a Division Bench stayed it (`S-SOC-006`).

The exemption in entry 77 also covers contributions for a trade union and for activities that are themselves exempt (`S-SOC-001`). It does not cover clubs generally.

### Credit, pass-through and returns

- A taxpaying association may take credit on capital goods, goods and input services used for taxable supplies (`S-SOC-005`). Where it also has exempt flats, apportion the common credit under the core rules.
- A government charge collected and paid for a member is left out of value only if the pure agent conditions are met (`S-SOC-040`).
- Exempt member charges go to GSTR-1 Table 8 and GSTR-3B 3.1(c); taxable ones to 3.1(a) (`01-388`).
- E-invoicing applies to business-to-business supplies above ₹5 crore turnover (`07-130`).
- A registered association pays GST under reverse charge on security personnel hired from a supplier that is not a body corporate (`S-SOC-048`).
- Where an unregistered society lets commercial space to a registered tenant, such as a telecom company, the tenant pays the GST under reverse charge unless it is a composition taxpayer (`01-073`, `01-269`).

## Income tax and other levies

| Receipt | Treatment |
|---|---|
| Transfer charges and non-occupancy charges from members | Covered by mutuality (`S-SOC-034`) |
| Interest on bank deposits of a club | Not covered by mutuality, even from a member bank (`S-SOC-032`) |
| Income from non-members through the club's assets | Taxable (`S-SOC-033`) |
| Trade or professional association: specific services to members | Business income under section 26(2) (`S-SOC-038`) |
| Trade association: member receipts short of common-interest spending | Deduction under section 50, capped at 50% of total income (`S-SOC-039`) |

For co-operative societies:

- A society not in the listed activities deducts up to ₹50,000 of business profits, ₹1,00,000 for a consumers' society (section 149, old 80P) (`S-SOC-035`).
- Interest and dividends from another co-operative society are deductible in full (`S-SOC-036`).
- A society may opt for 22% under section 203, giving up most deductions including section 149. Dividends from another co-operative society remain deductible to the extent it distributes them to its members one month before the return due date (`S-SOC-037`).
- A society that has not opted for section 203 pays 10% up to ₹10,000, 20% on the next ₹10,000 and 30% above ₹20,000, before surcharge and cess (`S-SOC-049`).
- Returns for audited persons are ordinarily due on 31 October (`02-135`).

An association that is not a co-operative society is taxed as an association of persons. The default slabs are nil up to ₹4 lakh, then 5%, 10%, 15%, 20% and 25% for each further ₹4 lakh, and 30% above ₹24 lakh (`S-SOC-050`). Where the members' shares in the income are indeterminate or unknown, the maximum marginal rate applies instead (`S-SOC-051`), so the profile records whether shares are known, and an unanswered profile raises a check at level warn. Contributions from members stay outside tax only under the judgments cited above; no text in the 2025 Act says so for housing societies in terms.

Tax the society must deduct, on the amount without GST where the bill shows GST separately (`S-LIT-004`, `S-LIT-002`):

| Payment | Provision | Current value |
|---|---|---|
| Contractors, security, housekeeping | section 393(1), Table 6(i) (old 194C) | 1% individual or HUF contractor, 2% others; ₹30,000 single, ₹1 lakh total (`02-038`) |
| Professional fees | Table 6(iii) (old 194J) | 10% above ₹50,000 (`02-040`) |
| Commission | Table 1(ii) (old 194H) | 2% above ₹20,000 (`02-025`) |
| Rent | Table 2(ii) (old 194I) | 2% plant, 10% building, ₹50,000 a month (`02-027`) |

Cash of ₹2,00,000 or more from a person in a day, for a transaction or occasion, must not be received (`02-137`). Property tax is a local levy collected from members and paid onward.

## Licences, registers and regulators

This section is for Maharashtra co-operative housing societies unless stated.

### The 2026 amendment rules

The Maharashtra Co-operative Societies (Amendment) Rules, 2026 were notified on 18 June 2026 and published on 22 June 2026 (`S-SOC-020`). The text was read from a copy.

| Head | Rule-pack parameter and value | Claim |
|---|---|---|
| Service charges | Equal per flat | `S-SOC-010` |
| Water | By number and size of inlets | `S-SOC-011` |
| Lift | Equal per flat in buildings with a lift | `S-SOC-012` |
| Insurance | By carpet area | `S-SOC-013` |
| Property tax | Local authority figure; common area by carpet area | `S-SOC-044` |
| Parking | General body rate | `S-SOC-045` |
| Major repair fund | By carpet area | `S-SOC-046` |
| Sinking fund | At least 0.25% a year of construction cost | `S-SOC-014` |
| Repair and maintenance fund | At least 0.75% a year of construction cost | `S-SOC-015` |
| Arrears interest | At most 12% a year, simple | `S-SOC-016` |
| Non-occupancy | 10% of service charges | `S-SOC-017` |
| Education and training fund | ₹10 per member per month | `S-SOC-018` |
| Entrance and transfer receipts | Reserve fund | `S-SOC-019` |

The 2014 model bye-laws allow 21% interest (`S-SOC-021`). A society's registered bye-laws may still say so. [core] The [overdue interest rule](/core/open-items/) reads the cap from the dated State rule pack and applies the lower cap by default from the commencement date the adviser confirms, and a higher rate is a check at level warn. [decision SWEEP-SEC1-43]

### Transfer premium

- The general body fixes it within government limits; no donation may be added (`S-SOC-022`).
- The 2012 manual gives ₹25,000 in municipal corporation and development authority areas, ₹20,000, ₹15,000 and ₹10,000 for A, B and C class municipalities, and ₹5,000 in gram panchayat areas (`S-SOC-023`).
- No premium on a deceased member's transfer, mutual exchange between members or transfer within the family (`S-SOC-024`).

### Books, deadlines and audit

| Duty | Rule | Claim |
|---|---|---|
| Books | I register, J list, cash book, general and personal ledgers, sinking fund, investment and nomination registers, audit rectification register in Form O, minutes and others | `S-SOC-028` |
| Final accounts | Within 45 days of year end | `S-SOC-025` |
| Audit | Completed within four months of year end, under the Act; the 14 August date in the 2012 manual is not used | `S-SOC-031` |
| General body meeting | By 30 September | `S-SOC-027` |
| Annual returns to Registrar | By 30 September | `S-SOC-026` |
| Petty cash | Excess over ₹5,000 banked within three days | `S-SOC-029` |
| Payments above ₹1,500 | Crossed account payee cheque under the model bye-laws | `S-SOC-030` |
| Profit appropriation | 25% of business net profit to reserve fund | `S-SOC-043` |
| GST records | 72 months from annual return due date | `S-SOC-042` |

## Branches, chains and franchises

There is no franchise here. The multi-unit cases are these. See [organisation patterns](/multi-entity/patterns/).

| Arrangement | Money terms |
|---|---|
| Several wings, one society | One ledger; building dimension; wing-specific costs such as lifts |
| Federation of societies | The federation bills each society; each society bills its members |
| Facility management firm serving many associations | Separate company file per association; money never pooled |
| Club with affiliated clubs | Reciprocal usage billed between clubs and recharged to members |

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Unit-wise outstanding with ageing and interest | Who owes what | Monthly |
| Member ledger | What was billed and paid for a flat | On request |
| Collection against demand | Is recovery on track | Monthly |
| Fund statement with investments | Is each fund backed by money | Quarterly, yearly |
| Budget against actual | Are we within the approved budget | Quarterly |
| Receipts and payments | Where cash came and went | Yearly |
| Income and expenditure and balance sheet | Surplus and position | Yearly |
| GST limit watch by flat and turnover | Has tax liability started | Monthly |
| Mutual and non-mutual income split | What is taxable | Yearly |
| Defaulter list and notices | Recovery action | Monthly |
| General body pack | All of the above with auditor's report and rectification | Yearly |

## Pain points and tools in use today

The gaps targeted here are apportionment by several bases in one bill, fund backing, rule changes such as the 2026 Maharashtra interest cap, and a contested GST position. This is common practice, not sourced. Society management products were not reviewed for this page.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledger, open items, banking, close, reports | [core] | Standard settings | Day one |
| Accounts and funds overlay | [core] · sector configuration | Chart overlay | Day one |
| Unit, member and charge-head masters | [core] · sector configuration | Field definitions | Day one |
| Bill run and interest | [core] · sector configuration | Account bindings | Day one |
| Bill, receipt, statement | [core] · sector configuration | Document template | Day one |
| State rates and caps | [core] · State content, sector configuration | Rule-pack parameter | Day one |
| GST limit and turnover watch | [core] · India statutory pack, sector configuration | Rule references, report | Day one |
| I, J, nomination and fund registers | [core] · sector configuration | Register | Next |
| Annual statements and general body pack | [core] · sector configuration | Report | Next |
| UPI and virtual account collection | [core] · sector configuration | File map | Next |
| Club point of sale and rooms | [module: point of sale] | Standard settings | Next |
| Recovery follow-up agent | [core] · sector configuration | Job template | Later |

## Requirements

A check on this page is at level warn unless another level is stated; the entity may raise it. An override is recorded (who, when, what the check said and the reason) and shown on the exception list, as the [flexibility principle](/product/flexibility-principle/) requires.

### Masters and billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-SOC-R-001 | [core] The organisation registry must keep organisation type and State, and load only that State's rule pack. | Design decision: co-operative law is State law |
| SEC-SOC-R-002 [India] | Each charge head must have one stated basis. A unit missing the data for it does not stop the bill run: the other units are billed, that unit's bill is kept as a draft and an exception asks for the data. [decision SWEEP-SEC1-44] | `S-SOC-010`, `S-SOC-011`, `S-SOC-013` |
| SEC-SOC-R-003 [India] | For Maharashtra societies, service charges must default to equal per flat. | `S-SOC-010` |
| SEC-SOC-R-004 [India] | Sinking and repair contributions must be checked against the minimum percentages of certified construction cost. A lower rate is a check at level warn. [decision SWEEP-SEC1-45] | `S-SOC-014`, `S-SOC-015` |
| SEC-SOC-R-005 [India] | Non-occupancy charge must be computed as the parameter percentage of service charges only, and billed only while the unit is marked not owner-occupied. | `S-SOC-017` |
| SEC-SOC-R-006 | Rates must carry an effective date and ask for the general body resolution reference; saving a rate without it is a check at level ask for a reason by default. The screen states in plain words that no general body resolution is recorded for the rate. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Past bills must not change. [decision SWEEP-SEC1-41] | Design decision: auditability |
| SEC-SOC-R-007 | A bill run must show a preview with totals by head before posting, and must be idempotent for a unit and period. | Design decision: prevents double billing |
| SEC-SOC-R-008 | Head amounts must be rounded to the rupee per unit, with the rounding difference posted to a stated account. | Design decision: member bills are paid in rupees |
| SEC-SOC-R-009 | Change of ownership mid-period must split or assign the bill by a chosen rule and keep both members' ledgers. | Design decision: dues follow the record |

### Collection and arrears

| Id | Requirement | Basis |
|---|---|---|
| SEC-SOC-R-010 [India] | Arrears interest is computed as simple, on overdue principal only, at no more than the parameter cap. A higher rate or another basis is a check at level warn that shows the legal limit. [decision SWEEP-SEC1-43] | `S-SOC-016` |
| SEC-SOC-R-011 | Receipts are adjusted by default in the order the society's rule states (design default: interest, then oldest principal). A user may allocate otherwise, after a check at level warn. [decision SWEEP-SEC1-46] | Design decision: order must be explicit and visible |
| SEC-SOC-R-012 | Every receipt must print and carry a serial that cannot be reused. A receipt issued in error is reversed with a reason and keeps its number; it is never deleted. The system must list reversed receipts and, for each person who collects cash or cheques, the amount collected against the amount banked, with its age. | `S-SOC-028` |
| SEC-SOC-R-013 | Advances must be held as a liability and applied to later bills. | Design decision: not income until billed |
| SEC-SOC-R-014 | Write-off or waiver of dues asks for a general body resolution reference; going on without it is a check at level ask for a reason by default. The screen states in plain words that this is members' money and that no general body resolution is recorded for the write-off or waiver. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC1-41] | Design decision: members' money |
| SEC-SOC-R-045 | A bank credit that cannot be tied to a unit must post to an unallocated member receipts liability, not to income and not to a guessed unit, with an exception. Each unit may hold a virtual account number or payment reference so that a credit carries its unit. The system must propose the unit from the reference, the payer name and earlier payments from the same payer account, and a person confirms. When the credit is allocated, the receipt takes the date the money reached the bank, and arrears interest is worked out to that date. A receipt entered by hand and a bank line for the same payment are linked as one receipt and never counted twice. | Design decision: members pay by bank transfer without quoting the flat, which is the main cause of late receipts and wrong interest; common practice, not sourced |
| SEC-SOC-R-046 | The system must keep a recovery record per defaulting unit: the stages the organisation has set (reminder, committee notice, final demand, reference for recovery under the State law), the date each was sent and by what means, and the reply. Each notice prints the statement of account with the interest working bill by bill at the rate and basis in force for each period. The State rule pack names the statutory form and waiting period for each stage where the State law has one; where it has none, the stages are the entity's own. Skipping a stage is a check at level warn. | Design decision: a recovery case fails when the society cannot show its notices and a correct interest working; common practice, not sourced. The statutory stages for any State were not researched |
| SEC-SOC-R-015 [India] | Cash receipts at or above parameter it.cash_receipt.limit per person per day, transaction or occasion are a check at level warn that shows what the law requires. [decision SWEEP-SEC1-11] | `02-137` |

### GST

| Id | Requirement | Basis |
|---|---|---|
| SEC-SOC-R-016 [India] | The monthly contribution per unit must be computed over heads flagged as counting, and compared with the limit parameter. | `S-SOC-001`, `S-SOC-004` |
| SEC-SOC-R-017 [India] | Quarterly bills must be tested on a monthly equivalent. | `S-SOC-001`; design decision on conversion |
| SEC-SOC-R-018 [India] | Where the limit is crossed and the association is registrable, tax must apply to the whole counting amount unless a recorded position says otherwise. | `S-SOC-002`, `S-SOC-003` |
| SEC-SOC-R-019 [India] | Aggregate turnover must be tracked including exempt supplies, with a warning before the threshold. | `S-SOC-041`; design decision on warning |
| SEC-SOC-R-020 [India] | The position on the deeming rule must be a dated setting that records who set it and why, never a silent default change. It is set at level ask for a reason; an approver and document are recorded where given, and approval is an option the entity may set. [decision SWEEP-SEC1-42] | `S-SOC-007`, `S-SOC-008`, `S-SOC-009` |
| SEC-SOC-R-021 [India] | A pass-through head must be left out of value only when marked pure agent with the authority on record and billed at cost. | `S-SOC-040` |
| SEC-SOC-R-022 [India] | Exempt, taxable and pass-through amounts must flow to the right return tables. | `01-388` |
| SEC-SOC-R-023 [India] | Input credit must be apportioned between taxable and exempt units each period. | `S-SOC-005`; core apportionment |

### Funds, transfers and accounts

| Id | Requirement | Basis |
|---|---|---|
| SEC-SOC-R-024 | Each fund must have its own ledger and show the investments held against it, and the fund statement must show any amount by which a fund's balance exceeds the investments and earmarked bank balance held for it. Interest earned on a fund's investments is added to that fund by default, through income and expenditure and an appropriation; the entity may instead keep it as general income. | `S-SOC-028` |
| SEC-SOC-R-025 | Using a fund asks for a resolution reference; going on without it is a check at level ask for a reason by default. The screen states in plain words that the fund is restricted and that no resolution is recorded for this use. [decision SWEEP-SEC1-41] Using more than the fund's balance is also a check at level ask for a reason by default. The screen states in plain words that the amount is more than the restricted fund holds. [decision SWEEP-SEC1-47] For both checks, the reason, the user and the time are recorded and shown on the exception list, and the entity may raise either to ask for approval or stop. | Design decision: funds are restricted |
| SEC-SOC-R-026 [India] | Entrance fees, transfer fees and premium must post to the reserve fund. | `S-SOC-019` |
| SEC-SOC-R-027 [India] | A transfer premium above the parameter for the local-body class, or an added donation head on a transfer, is a check at level warn that shows the limit. [decision SWEEP-SEC1-48] | `S-SOC-022`, `S-SOC-023` |
| SEC-SOC-R-028 [India] | Premium is zero by default for family, death and mutual-exchange transfers; charging one is a check at level warn. [decision SWEEP-SEC1-48] | `S-SOC-024` |
| SEC-SOC-R-029 | Completing a transfer with unpaid dues is at level ask for a reason; approval is an option the entity may set. [decision SWEEP-SEC1-8] | Design decision: dues recovery |
| SEC-SOC-R-030 [India] | The pack must produce receipts and payments, income and expenditure, balance sheet and the debtor, creditor and investment schedules. | `S-SOC-025` |
| SEC-SOC-R-031 [India] | Year close must appropriate the reserve share of business profit by parameter. | `S-SOC-043` |
| SEC-SOC-R-032 [India] | [core] The compliance calendar must remind of the accounts, audit, meeting and return dates. | `S-SOC-025`, `S-SOC-031`, `S-SOC-027`, `S-SOC-026` |
| SEC-SOC-R-033 [India] | The I register and J list must be produced from the member master with history. | `S-SOC-028` |
| SEC-SOC-R-034 | A payment must need the authorised signatories set for its amount. This stays because it is an access right the entity sets. [decision SWEEP-SEC1-50] | Design decision: committee control |
| SEC-SOC-R-035 [India] | Cash in hand above the limit must be flagged with the date by which to bank it. | `S-SOC-029` |

### Income tax and clubs

| Id | Requirement | Basis |
|---|---|---|
| SEC-SOC-R-036 [India] | Each income account should be tagged mutual, non-mutual or specific service. With an untagged account the tax report is still produced, at level ask for a reason; untagged amounts show on their own line and raise an exception. [decision SWEEP-SEC1-49] | `S-SOC-032`, `S-SOC-033`, `S-SOC-038` |
| SEC-SOC-R-037 [India] | Deductions under section 149 and the option under section 203 must be computed separately; under the option only the deductions the rule pack allows, such as distributed inter-co-operative dividend, may be taken. The rate table follows the registered form: co-operative society or association of persons. | `S-SOC-035`, `S-SOC-037`, `S-SOC-049`, `S-SOC-050`, `S-SOC-051` |
| SEC-SOC-R-038 [India] | Vendor deduction must use cumulative thresholds per payee and tax year, and by default leave out GST shown separately on the bill. | `02-038`, `02-040`, `S-LIT-004` |
| SEC-SOC-R-039 | Club billing must separate member and non-member sales at the point of sale. | `S-SOC-033` |
| SEC-SOC-R-040 | A member's deposit must be a liability, refundable on the recorded terms. | Design decision: not income |
| SEC-SOC-R-041 | A member must be able to see only their own unit's ledger and documents. | Design decision: privacy between members |
| SEC-SOC-R-042 | The reports listed above must trace to vouchers and be locked once adopted by the general body. A later entry for that year is not refused: an actor with the right to post there posts on the date; for anyone else it posts in the first open period, linked to the intended date, with a note. [decision SWEEP-SEC1-29] | Design decision: audit trail |

### Limit heads and reverse charge

| Id | Requirement | Basis |
|---|---|---|
| SEC-SOC-R-043 [India] | Each charge head must take its default for counting towards the exemption limit from the rule pack: statutory levies collected for an authority excluded; fund, parking, non-occupancy, late interest and self-provided utility charges included. A change with no recorded adviser position is at level ask for a reason. [decision SWEEP-SEC1-42] | `S-SOC-047`, `S-SOC-009` |
| SEC-SOC-R-044 [India] | A registered association must raise reverse charge on security personnel hired from a supplier that is not a body corporate, and none where the supplier is a body corporate. | `S-SOC-048` |

## Edge cases and scenarios

Rows that turn on the GST limit show the default, which is the Board's view. The point is contested in court.

| Situation | Correct treatment |
|---|---|
| 1. One flat pays ₹7,400, another ₹9,000, turnover above threshold | By default only the second is taxable, on the full ₹9,000 (`S-SOC-003`, `S-LGS-079`). An adviser position may tax only the excess of ₹1,500, with a check at level warn |
| 2. Same owner has two flats at ₹5,000 each | Each is tested alone; both exempt (`S-SOC-004`) |
| 3. Turnover ₹15 lakh, one flat pays ₹10,000 | No tax (`S-SOC-002`) |
| 4. A one-off major repair levy takes a month above the limit | Flag for adviser; do not spread it silently |
| 5. Society's bye-laws say 21% interest after the 2026 rules | Warn above the cap from the confirmed commencement date (`S-SOC-016`, `S-SOC-021`) [decision SWEEP-SEC1-43] |
| 6. Interest already billed at 21% after that date | Credit the excess on the member ledger with a reason |
| 7. Member disputes a bill and pays part | Allocate by the stated order; keep the dispute note; interest continues on the unpaid principal |
| 8. Flat passes to a son on the member's death | No premium (`S-SOC-024`); nomination register updated |
| 9. Buyer offers a voluntary donation on transfer | Warn that no donation may be added to the premium (`S-SOC-022`) [decision SWEEP-SEC1-48] |
| 10. Flat let out mid-month | Apply non-occupancy from the date rule the general body set; keep the leave and licence reference |
| 11. Club earns bank interest from a bank that is a member | Taxable (`S-SOC-032`) |
| 12. Society earns rent from a telecom tower | Tag as non-mutual income for tax review; it counts towards turnover. If the society is unregistered and the tenant registered, the tenant pays GST under reverse charge (`01-073`, `01-269`) |
| 13. Sinking fund balance lower than the repair bill | The excess transfer is a check at level ask for a reason by default; the screen states in plain words that the repair bill is more than the sinking fund holds. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Offer a special levy or another fund by resolution [decision SWEEP-SEC1-47] |
| 14. Adviser adopts the Kerala position, then a higher court reverses | Both computations are on record; raise the supplementary tax invoice or payment per advice |
| 15. Audit finds an unbilled period | Post a dated supplementary bill; do not edit the closed year |

## Not verified and open questions

- The date the 2026 Maharashtra rules came into force, given as 30 June 2026 by one secondary source, and how they sit with registered bye-laws, need the Gazette and the registrar; the date is a State setting that the adviser confirms. (State-specific)
- Whether only the excess over ₹7,500 is taxable, and whether utilities recovered at cost count, is contested; the default taxes the whole charge and follows the Board's flyer. (unsettled law)
- Whether GST can be charged on supplies by an association to its own members is before the Supreme Court; the default applies the statute and records any other position. (unsettled law)
- Whether the transfer premium limits of the 2012 manual are still current is a dated State setting, and a higher premium only warns. (State-specific)
- Laws for apartment owners' associations, resident associations and clubs, including liquor licences and excise, are loaded by State, and a State with no pack uses the entity's own settings. (State-specific)
- The layouts of Form N and the audit memorandum were not obtained from an official source, so they are dated print templates. (needs live access)
## Verification

Checked on 27 December 2026. 46 statutory claims were re-opened at source: 44 confirmed, 2 corrected, 0 unconfirmed. Two claims were added (`S-SOC-047`, `S-SOC-048`).

- `S-SOC-023`: transfer premium has a fifth class, ₹5,000 in gram panchayat areas.
- `S-SOC-037`: under the 22% option, distributed inter-co-operative dividend stays deductible from 1 April 2026.
- `S-SOC-047` (new): property tax and statutory electricity are left out of the ₹7,500 limit, while fund, parking, non-occupancy and interest charges count.

On 28 December 2026 the open points were taken up again. The income-tax slabs were read in the Finance Act, 2026 and the Income-tax Act, 2025. The rule that GST shown separately is left out of the base for deduction rests on a reproduction of CBDT Circular 23/2017. The Maharashtra rules were read from a copy, not the Gazette. No decision of the Supreme Court on the Kerala ruling was found.

## Sources

### Primary

- [CBIC flyer on GST for housing societies](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/GST_ON_Co-operative_housing_Societies0509.pdf)
- [Reverse charge notification 13/2017, consolidated](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)

- [Maharashtra model bye-laws](https://sahakarayukta.maharashtra.gov.in/site/upload/documents/Model%20Bye%20Laws%20of%20Coop%20Housing%20Society%20New%20Flatowner%20Type%20(2-9-14).pdf)
- [Maharashtra Housing Manual, 2012](https://sahakarayukta.maharashtra.gov.in/SITE/PDF/Manuals/Housing%20Manual%202012%20English.pdf)
- [Circular 109/28/2019-GST](https://cbic-gst.gov.in/pdf/circular-cgst-109n.pdf)
- [Consolidated exemption notification 12/2017 (UT)](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_12.pdf)
- [CGST Act, 2017](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)

### Secondary

- [Maharashtra Amendment Rules 2026, copy](https://taxguru.in/corporate-law/maharashtra-co-operative-societies-amendment-rules-2026.html)
- [Note on the 2026 rules](https://ksandk.com/real-estate/maharashtra-co-operative-societies-amendment-rules-2026/)
- [MCS Act section 81](https://indiankanoon.org/doc/82878697/)
- [Supreme Court notice in the Kerala club case](https://www.livelaw.in/top-stories/supreme-court-issues-notice-to-ima-on-unions-plea-against-hc-judgment-quashing-provision-to-levy-gst-on-supplies-by-clubs-to-members-298805)
- [GSTAT Mumbai order report](https://taxguru.in/goods-and-service-tax/housing-society-member-contributions-not-taxable-mutuality-gstat-mumbai.html)
- [Madras High Court stay report](https://www.barandbench.com/news/litigation/madras-high-court-gst-exemption-for-rwa-contributions)
- [Secunderabad Club v CIT](https://www.livelaw.in/pdf_upload/660-secunderabad-club-v-cit-17-aug-2023-489293.pdf)
- [ITO v Venkatesh Premises](https://itatonline.org/archives/ito-vs-venkatesh-premises-co-op-society-ltd-supreme-court-principles-of-mutuality-receipts-by-housing-co%C2%AD-operative-societies-such-as-non%C2%AD-occupancy-charges-transfer-charges-common-amenit/)
- [Income-tax Act, 2025, copy](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
