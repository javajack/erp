---
title: "Chit funds and nidhi companies"
description: "What the platform must do for registered chit fund foremen and Nidhi companies in India, with Kerala's chit rules as the worked example."
sidebar:
  order: 23
---

[pack] SEC-CHT requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, statement layouts, document templates, parameter references, registers and reports for two member-based money businesses. It does not change the kernel. The law is stated as at 27 December 2026. The chit state rules used as the worked example are Kerala's. Points that could not be confirmed are under [Not verified and open questions](#not-verified-and-open-questions).

| Term | Meaning |
|---|---|
| Chit | An arrangement where subscribers pay instalments and, at each instalment, one gets the pooled amount less a discount |
| Foreman | The person or company that runs the chit |
| Gross chit amount | All subscriptions for one instalment before any discount |
| Share of discount | A subscriber's share of the discount (earlier called dividend) |
| Net chit amount | Gross chit amount less discount (earlier called prize amount) |
| Prized subscriber | One who has already won an instalment |
| Nidhi | A company that takes deposits from, and lends to, its own members only |
| NOF | Net owned funds |
| TDS | Tax deducted at source |

The 2019 amendment renamed dividend and prize amount (`S-CHT-016`).

## Who this covers

The size and visit columns are common practice, not sourced.

| Sub-type | Structure | Who keeps books | Accountant visits |
|---|---|---|---|
| Chit company | Company with branches | Branch staff and accounts team | Continuous; yearly audit |
| Chit firm or individual foreman | Firm or proprietor | Clerk | Monthly |
| Nidhi company | Public company with members | Branch staff and accounts team | Monthly; yearly audit |

A Nidhi may not carry on chit business (`S-CHT-076`).

## How money moves

~~~mermaid
flowchart TD
  M["Chit subscribers"] -->|instalments| B["Approved bank account per chit rules"]
  B --> A["Draw or auction"]
  A --> P["Net chit amount to prized subscriber"]
  A --> S["Share of discount credited to subscribers"]
  A --> F["Foreman commission plus GST"]
  N["Nidhi members"] -->|deposits| D["Nidhi funds"]
  D --> L["Loans to members"]
  D --> T["Unencumbered term deposits"]
  L -->|repayment with interest| D
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Instalment demand and receipt | Demand list, receipt | Each instalment | Cashier or collector |
| Draw | Minutes | Each instalment (`S-CHT-011`, `S-CHT-012`, `S-CHT-086`) | Foreman |
| Payment of net chit amount | Voucher, security papers | Each instalment | Accounts |
| Default, removal, substitution | Notice, register entry | As it arises (`S-CHT-023`, `S-CHT-024`) | Foreman |
| Deposit received or repaid | Application, deposit receipt | Daily | Teller |
| Loan disbursed or recovered | Loan agreement, jewel appraisal | Daily | Loan officer |
| Interest accrual and TDS | Deposit ledger | Monthly or quarterly | Accounts |
| Returns | NDH forms, chit filings | Half-yearly and yearly | Company secretary, accountant |

## Masters and documents

| Master | Fields beyond the core | Basis |
|---|---|---|
| Chit group | Sanction, registration, commencement certificate, gross chit amount, tickets, instalments, maximum discount, commission rate, draw date and place, approved bank, security, State | `S-CHT-001`, `S-CHT-005`, `S-CHT-013`, `S-CHT-074` |
| Ticket | Subscriber, fraction, nominee, transfer history, prized status, security | `S-CHT-021`, `S-CHT-026` |
| Member (Nidhi) | Identity and address proof, shares held, introducer, nominee | `S-CHT-066`, `S-CHT-087`, `S-CHT-089` |
| Deposit account | Type, term, rate, TDS declaration | `S-CHT-045` |
| Loan account | Security type, value, loan-to-value, due date, asset class | `S-CHT-053`, `S-CHT-054`, `S-CHT-059` |

| Document | Points to print or keep |
|---|---|
| Chit agreement | Subscribers, instalments, discount ceiling, split of discount, draw date and place, bank (`S-CHT-001`) |
| Pass book (Kerala) | Registered number, subscriber, ticket, each instalment's subscription, discount and commission (`S-CHT-032`) |
| Receipt | Every subscription receipt (Kerala Form XVI, `S-CHT-028`) |
| Minutes | Instalment number, discount, winner, attendees (`S-CHT-011`, `S-CHT-012`) |
| Commission invoice | GSTIN, tax split (`01-064`) |
| Nidhi deposit application | The stated particulars, including that deposits are not insured (`S-CHT-065`) |

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Note |
|---|---|---|
| Chit subscriber receivable | Current assets | By group and ticket |
| Chit group control | Other current liabilities | One per group; reaches nil each instalment |
| Net chit amount payable; share of discount payable | Other current liabilities | |
| Future subscriptions held back | Other current liabilities | Backed by approved bank deposit (`S-CHT-019`) |
| Defaulter's contribution held | Other current liabilities | `S-CHT-025` |
| Chit bank accounts, security deposits with Registrar | Bank; restricted assets | |
| Foreman commission; default interest | Revenue | Separate accounts |
| Reserve fund (chit company) | Reserves | `S-CHT-007` |
| Member deposits: fixed, recurring, savings | Deposits (liability) | |
| Interest accrued on deposits; interest expense | Liability; finance cost | |
| Loans: gold, property, deposits and securities | Loans and advances | By asset class |
| Unencumbered term deposits | Investments, restricted | `S-CHT-050` |
| Provision for loans | Contra asset | |

Stock is not involved. Pledged gold is held for the member: record weight, purity and value in a memorandum register, never as stock of the company. Dimensions: group, ticket, branch, scheme, State.

### Revenue timing

Design decision: foreman commission is recognised at each draw. Nidhi interest is recognised on accrual, but on non-performing loans only when received, with earlier unrealised income reversed (`S-CHT-078`).

### Worked journals: chit

A group of 20 tickets, ₹10,000 an instalment, gross chit amount ₹2,00,000. Discount ₹40,000 (20%), commission 5% of gross (₹10,000), share of discount ₹30,000. The agreement in this example charges GST on commission to the winner.

**1. Instalment falls due**

| Account | Debit | Credit |
|---|---|---|
| Chit subscriber receivable | ₹2,00,000 | |
| Chit group control | | ₹2,00,000 |

**2. Collections into the approved bank**

| Account | Debit | Credit |
|---|---|---|
| Chit bank | ₹1,90,000 | |
| Chit subscriber receivable | | ₹1,90,000 |

**3. Draw**

| Account | Debit | Credit |
|---|---|---|
| Chit group control | ₹2,00,000 | |
| Net chit amount payable | | ₹1,58,200 |
| Foreman commission | | ₹10,000 |
| Output CGST | | ₹900 |
| Output SGST | | ₹900 |
| Share of discount payable | | ₹30,000 |

**4. Share of discount (₹1,500 a ticket) set against the next demand**

| Account | Debit | Credit |
|---|---|---|
| Share of discount payable | ₹30,000 | |
| Chit subscriber receivable | | ₹30,000 |

**5. Winner accepts deduction of five remaining instalments**

| Account | Debit | Credit |
|---|---|---|
| Net chit amount payable | ₹1,58,200 | |
| Future subscriptions held back | | ₹50,000 |
| Chit bank | | ₹1,08,200 |

**6. The held amount is deposited in the approved bank**

| Account | Debit | Credit |
|---|---|---|
| Approved bank deposit, future subscriptions | ₹50,000 | |
| Chit bank | | ₹50,000 |

**7. Instead, net chit amount unpaid at the next instalment date**

| Account | Debit | Credit |
|---|---|---|
| Unpaid net chit amount bank account | ₹1,58,200 | |
| Chit bank | | ₹1,58,200 |

**8. Default interest charged to a subscriber**

| Account | Debit | Credit |
|---|---|---|
| Chit subscriber receivable | ₹100 | |
| Default interest income | | ₹100 |

**9. Substitute pays ₹40,000 of arrears; it is set aside for the removed subscriber**

| Account | Debit | Credit |
|---|---|---|
| Chit bank | ₹40,000 | |
| Defaulter's contribution held | | ₹40,000 |
| Defaulter's separate bank account | ₹40,000 | |
| Chit bank | | ₹40,000 |

Any deduction the agreement allows from the defaulter is taken to income before this transfer.

**10. Chit company moves 10% of a ₹5,00,000 profit to reserve**

| Account | Debit | Credit |
|---|---|---|
| Surplus in profit and loss | ₹50,000 | |
| Reserve fund | | ₹50,000 |

### Worked journals: Nidhi

**11. Recurring deposit instalment**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹5,000 | |
| Member recurring deposits | | ₹5,000 |

**12. Interest accrued on fixed deposits**

| Account | Debit | Credit |
|---|---|---|
| Interest on deposits | ₹36,000 | |
| Interest accrued on deposits | | ₹36,000 |

**13. Interest paid, TDS at 10%**

| Account | Debit | Credit |
|---|---|---|
| Interest accrued on deposits | ₹36,000 | |
| TDS payable | | ₹3,600 |
| Bank | | ₹32,400 |

**14. Gold loan against jewellery valued ₹1,00,000**

| Account | Debit | Credit |
|---|---|---|
| Gold loans | ₹80,000 | |
| Bank | | ₹80,000 |

**15. Loan repaid with interest by account transfer**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹89,600 | |
| Gold loans | | ₹80,000 |
| Interest income | | ₹9,600 |

**16. Sub-standard mortgage loan of ₹3,00,000, provision at 10%**

| Account | Debit | Credit |
|---|---|---|
| Provision expense | ₹30,000 | |
| Provision for loans | | ₹30,000 |

**17. Unrealised interest reversed on a non-performing loan**

| Account | Debit | Credit |
|---|---|---|
| Interest income | ₹6,000 | |
| Interest receivable | | ₹6,000 |

**18. Money moved to unencumbered term deposit**

| Account | Debit | Credit |
|---|---|---|
| Unencumbered term deposits | ₹2,00,000 | |
| Bank | | ₹2,00,000 |

## GST

| Supply | Treatment | Basis |
|---|---|---|
| Foreman's commission | Taxable; residual financial-services entry, 9% CGST and 9% SGST | `S-CHT-033`, `S-CHT-034` |
| Subscriptions, net chit amount, share of discount | Not the foreman's consideration; no tax on these flows. Design decision from the taxing of commission only | `S-CHT-036` |
| Default interest and penalty | Held exempt as interest by the Kerala High Court (2024, interest) and the Andhra Pradesh High Court (2025, interest and penalty); no ruling elsewhere and no circular on chits was found. The parameter defaults to exempt in every State and marks the line as unsettled outside those two; a circular on loan instalments points the same way | `S-CHT-036`, `S-CHT-085`, `S-LGS-093` |
| Nidhi loan interest | Exempt | `S-CHT-035` |
| Other Nidhi charges (locker rent, appraisal or processing fees) | Treat as taxable unless the accountant records an exemption | Design decision |

Registration applies above ₹20 lakh aggregate turnover, or ₹10 lakh in Manipur, Mizoram, Nagaland and Tripura (`S-CHT-071`); exempt interest counts in aggregate turnover (`S-CHT-084`), so a Nidhi with a small locker income can cross it. The rate is the parameter gst.rate by service and date; the service code is a classification choice for the accountant. For unregistered subscribers the place of supply is the address on record (`S-CHT-083`). Common input credit must be apportioned where exempt interest and taxable charges coexist. The 6% scheme limit for services is in `01-013`; a scheme supplier cannot charge tax to subscribers (`01-015`). Commission invoices to individuals go into GSTR-1 as consumer supplies and the tax into GSTR-3B.

## Income tax and other levies

| Point | Rule | Basis |
|---|---|---|
| TDS on Nidhi deposit interest | Section 393(1), old 194A: above ₹10,000 a year from a payer that is not a bank, co-operative bank or post office | `02-037`, `02-249` |
| Rate | 10% for resident ordinary interest. No exemption for Nidhi interest was found | `02-023` |
| Declarations | Form 121 replaces 15G and 15H | `02-105`, `02-285` |
| Without PAN | Higher rate | `02-113` |
| Deposit and statement | Seven days after month end (March by 30 April); quarterly Form 140; certificate Form 131 | `02-096`, `02-090`, `02-095`, `02-100` |
| Cash loans and deposits of ₹20,000 or more | Not accepted or repaid in cash (sections 185 and 188) | `02-138` |
| Receipt of ₹2 lakh or more in cash from a person | Barred (section 186) | `02-137` |
| Audit | Turnover limits as for other businesses | `02-130` |

A subscriber's own tax: High Courts differ on whether a share of discount is income and whether a bidder's discount is a deductible loss, so this is unsettled. The member statement shows both figures for the year and gives no tax treatment; where the subscriber's own books are kept here for a business, the default is taxable income and deductible discount, marked for the adviser.

Professional tax and local licences are not specific to these businesses.

## Licences, registers and regulators

### Chit

| Stage | Requirement | Basis |
|---|---|---|
| Before the chit | State sanction and registration; security; agreement | `S-CHT-074`, `S-CHT-013`, `S-CHT-001` |
| Start | Certificate of commencement | `S-CHT-005` |
| Capital | Company: paid-up at least ₹1 lakh; aggregate chits up to ten times NOF; other limits ₹3 lakh and ₹18 lakh | `S-CHT-006`, `S-CHT-008`, `S-CHT-009` |
| Limits | Duration five years (ten with permission); commission up to 7% of gross chit amount | `S-CHT-002`, `S-CHT-015` |
| Discount | 30% as enacted; 40% where the 2001 amendment is in force | `S-CHT-003`, `S-CHT-004` |
| Security | As amended in 2001: 50% cash and 50% bank guarantee, or securities under section 20 | `S-CHT-014` |
| Use of funds | Restricted | `S-CHT-010` |
| Each draw | Two subscribers present, in person or by recorded video; certified minutes within 21 days; video attendees sign within two days | `S-CHT-011`, `S-CHT-012`, `S-CHT-086`, `S-CHT-092` |
| Records | Registers, balance sheet, eight-year retention | `S-CHT-021`, `S-CHT-022`, `S-CHT-027` |
| Reserve Bank and company deposits | A chit company is exempt from Reserve Bank registration, liquid asset and reserve fund sections, and chit subscriptions are outside the company deposit rules | `S-CHT-094`, `S-CHT-093` |

The 2019 amendment applies from 1 January 2020 (`S-CHT-018`). It also gives a lien on a subscriber's credit balance in other chits (`S-CHT-017`). The 2001 commencement list does not name Kerala, so discount and security limits must be State parameters until the accountant confirms the position (`S-CHT-004`).

**Kerala worked example**

| Item | Rule | Basis |
|---|---|---|
| Books | Subscriber register, ledger, day book, duplicate receipt book, notice and voucher files, securities file | `S-CHT-028` |
| Reinstatement interest | 12% a year | `S-CHT-029` |
| Balance sheet | File within three months | `S-CHT-030` |
| Each chit group | Statement in Form XXVIII within two months of termination; yearly if longer than a year | `S-CHT-031` |
| Pass book | Before the first draw | `S-CHT-032` |

### Nidhi

| Requirement | Figure | Basis |
|---|---|---|
| Public company, paid-up equity | ₹10 lakh | `S-CHT-037` |
| NOF | ₹20 lakh; computed from the last audited balance sheet | `S-CHT-038`, `S-CHT-039` |
| Declaration | NDH-4 within 120 days with 200 members and ₹20 lakh NOF; failure bars deposits and loans | `S-CHT-040`, `S-CHT-041` |
| Members only; no brokerage | | `S-CHT-042`, `S-CHT-043` |
| Shares per deposit holder | Ten shares or ₹100; savings and recurring holders one ₹10 share | `S-CHT-087` |
| Membership | No minors; no transfer of more than 50% of holding while a loan or deposit subsists | `S-CHT-089`, `S-CHT-088` |
| Branch permission | Regional Director permission beyond three in a district or outside it; Registrar told within 30 days | `S-CHT-090` |
| Deposits to NOF | Not above 20 times | `S-CHT-044` |
| Unencumbered deposits | 10% of deposits at the second preceding month end | `S-CHT-050` |
| Dividend | Not above 25% | `S-CHT-056` |
| Half-yearly return | NDH-3 within 30 days | `S-CHT-061` |
| Early-years return | NDH-1 within 90 days | `S-CHT-062` |
| Extensions, branches, withdrawals | NDH-2 | `S-CHT-075` |
| Auditor certificate | Yearly | `S-CHT-063` |
| Forms | Web forms on MCA V3 | `S-CHT-067` |

Deposit and loan terms:

| Matter | Rule | Basis |
|---|---|---|
| Fixed; recurring terms | 6 to 60 months; 12 to 60 months | `S-CHT-045` |
| Savings | Interest only up to ₹1 lakh; at most 2% above nationalised banks' savings rate | `S-CHT-046` |
| Fixed and recurring rates | Not above RBI ceiling for NBFC public deposits, 12.5% a year on 28 December 2026 | `S-CHT-047`, `S-LIT-061` |
| Early repayment | None in 3 months; no interest up to 6 months; otherwise 2% less, except on death | `S-CHT-048`, `S-CHT-049` |
| Per-member loan cap | ₹2 lakh to ₹15 lakh by deposit size; half without three years of profit; none after an earlier default | `S-CHT-051`, `S-CHT-052`, `S-CHT-091` |
| Gold loans | One year; 80% loan-to-value; three-month recovery or renewal | `S-CHT-053`, `S-CHT-059`, `S-CHT-060` |
| Property loans | 50% of value; seven years; half the loan book unless registered mortgage | `S-CHT-054` |
| Loan rate | Highest deposit rate plus 7.5% at most, reducing balance | `S-CHT-055` |
| Non-performing; provisions | 12 months; 0%, 10%, 25%, 100% on mortgage loans | `S-CHT-057`, `S-CHT-058` |

The full loan slab is in rule 15(2) of the source for `S-CHT-051`: below ₹2 crore of deposits ₹2 lakh; then ₹7.5 lakh below ₹20 crore; ₹12 lakh below ₹50 crore; ₹15 lakh above.

**Unregulated deposits.** A sanctioned chit and a declared Nidhi's deposits are regulated schemes; other deposit schemes are banned (`S-CHT-069`, `S-CHT-070`).

## Branches, chains and franchises

A chit foreman with a place of business in another State keeps that State's records there (`S-CHT-021`) and needs Registrar approval to open a new place of business (`S-CHT-082`). A Nidhi may not open branches outside its State, and only after three profitable years (`S-CHT-064`). Franchise arrangements do not fit either business; agents who collect are staff or collectors of the company. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Group statement of receipts, payments, assets and liabilities | Is each chit whole | Monthly; at statutory dates |
| Defaulter and arrears by ticket | Who owes what | Weekly |
| Draw register and unpaid net chit amounts | What must still be paid | Each draw |
| Fund use and security register | Is chit money used only as allowed | Monthly |
| NOF, deposit multiple and liquid deposit ratio | Are Nidhi limits met | Daily or monthly |
| Loan book by security and age; provisions | What is at risk | Monthly |
| Maturity ladder | Can deposits be repaid | Monthly |
| TDS on interest | What to deduct and deposit | Monthly |
| Filing calendar | What is due | Weekly |

## Pain points and tools in use today

Context only.

- Chit products sold today automate the draw and post to ledgers (`S-CHT-072`, a vendor's claim).
- Nidhi products list deposit, loan, interest and NDH export modules (`S-CHT-073`, a vendor's claim).
- MCA reported in September 2026 that many companies acting as Nidhis were not compliant (`S-CHT-068`), so limit checks before each transaction matter.
- Added in audit as the reviewer's judgement, not researched: daily and monthly collections are taken in cash by collectors, and receipts not handed in are the commonest loss; prized subscribers who stop paying are the foreman's main credit risk; and a Nidhi's pledged gold packets are seldom counted against the loan register. SEC-CHT-R-046 and SEC-CHT-R-047 answer the first and third.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Chit and Nidhi accounts | [core] · sector configuration | Chart overlay | Day one |
| Group, ticket, member, deposit and loan masters | [core] · sector configuration | Field definitions, balance view | Day one |
| Confirmed draw and distribution of discount | [core] [Pool allocation](/workflows/loans-and-capital/#pooled-entitlements) · sector configuration | Account bindings | Day one |
| State parameters | [core] · State content, sector configuration | Rule-pack parameter | Day one |
| Limit checks (NOF, caps, ratios) | [core] · India statutory pack, sector configuration | Account bindings | Day one |
| Interest accrual, TDS | [core] · India statutory pack, sector configuration | Account bindings | Day one |
| GST on commission and charges | [core] · India statutory pack | Account bindings | Day one |
| Registers, pass book, receipts, minutes | [core] · sector configuration | Document template, register | Day one |
| NDH and Registrar returns | [core] · State content, sector configuration | Report | Next |
| Collection app and bank feeds | [core] · sector configuration | File map | Next |
| Default and limit-watch agent | [core] | Job template | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

Every rate, limit and period below is read from rule-pack parameters with effective date, and for chits by State. Money is kept to paise; tax payable is rounded to the nearest rupee, 50 paise upward (`11-014`, `11-015`). Where a share of discount does not divide exactly among tickets, the remainder goes by the agreement, or stays in the group control until it does.

### Chit groups

| Id | Requirement | Basis |
|---|---|---|
| SEC-CHT-R-001 | [India] A draw before sanction, registration, security and commencement certificate are recorded is a check at level ask for a reason by default. The screen states in plain words what the law requires before a draw. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. No registration or certificate number is made up. [decision SWEEP-SEC5-1] | `S-CHT-074`, `S-CHT-013`, `S-CHT-005` |
| SEC-CHT-R-002 | [India] Group set-up with a duration, commission rate or discount ceiling above the State parameter is a check at level warn that shows the legal limit. [decision SWEEP-SEC5-2] | `S-CHT-002`, `S-CHT-015`, `S-CHT-003` |
| SEC-CHT-R-003 | [India] The aggregate chit amount must be checked against the foreman-type limit before a new group starts. Going above it is a check at level warn. [decision SWEEP-SEC5-2] | `S-CHT-008`, `S-CHT-009` |
| SEC-CHT-R-004 | [India] A bid above the group's discount ceiling is a check at level warn. Tied maximum bids are decided by lot and the lot is recorded; closing a tie with no recorded lot is a check at level warn. [decision SWEEP-SEC5-2] [decision SWEEP-SEC5-3] | `S-CHT-001`; Design decision: section 6(4) procedure |
| SEC-CHT-R-005 | Each draw must post gross amount, discount, commission, tax and share of discount, and the group control must reach nil. | Design decision: integrity |
| SEC-CHT-R-006 | [India] Minutes must record attendees, winner, discount and unpaid amounts, with a filing task due after chit.minutes_filing_days; video attendance must be recorded, with a signature task after chit.video_minutes_sign_days. | `S-CHT-011`, `S-CHT-012`, `S-CHT-086` |
| SEC-CHT-R-007 | [India] Payment to a prized subscriber before security is recorded or future subscriptions are deducted is a check at level ask for a reason by default. The screen states in plain words that the law expects security to be recorded, or future subscriptions deducted, before the prize is paid. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-4] | `S-CHT-019`, `S-CHT-026` |
| SEC-CHT-R-008 | [India] Amounts deducted or unpaid must be tracked to the designated bank account. Releasing them for a use that is not permitted is a check at level ask for a reason by default. The screen states in plain words that this is money held for subscribers and that the law does not permit that use. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-5] | `S-CHT-019`, `S-CHT-020` |
| SEC-CHT-R-009 | [India] A chit money transfer outside the permitted uses is a check at level ask for a reason by default. The screen states in plain words that this is subscribers' money and shows what the law forbids. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-5] | `S-CHT-010` |
| SEC-CHT-R-010 | [India] Removal must record notice date, reinstatement window, interest and Registrar filing date. | `S-CHT-023`, `S-CHT-024`, `S-CHT-029` |
| SEC-CHT-R-011 | [India] Substitution must move the earlier contribution to a held account owed to the removed subscriber; the law has it paid only to that subscriber. Paying it to anyone else is a check at level ask for a reason by default. The screen states in plain words that this money is owed to the removed subscriber and that the law has it paid only to that subscriber. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-6] | `S-CHT-025` |
| SEC-CHT-R-012 | A consolidated claim on a prized defaulter expects a recorded written demand. Raising the claim without one is a check at level warn. [decision SWEEP-SEC5-7] | `S-CHT-026` |
| SEC-CHT-R-013 | [India] Kerala packs must produce Forms XIII to XVI registers, the pass book and the group statement. | `S-CHT-028`, `S-CHT-031`, `S-CHT-032` |
| SEC-CHT-R-014 | [India] Balance sheet and group statement due dates must be scheduled. | `S-CHT-030`, `S-CHT-031` |
| SEC-CHT-R-015 | [India] A company's dividend before the reserve transfer is posted is a check at level warn. So is reserve use with no recorded approval. [decision SWEEP-SEC5-8] | `S-CHT-007` |
| SEC-CHT-R-016 | [India] Records of a terminated chit must not be purged before chit.record_retention_years. [decision SWEEP-SEC5-9] | `S-CHT-027` |

### Nidhi members and deposits

| Id | Requirement | Basis |
|---|---|---|
| SEC-CHT-R-017 | [India] A deposit or loan for a non-member, body corporate or trust is a check at level warn that shows what the law forbids. [decision SWEEP-SEC5-10] | `S-CHT-042`, `S-CHT-077` |
| SEC-CHT-R-018 | [India] A member's identity and address proof is expected before the first deposit. A deposit without it is a check at level warn and stays on the exception list until the proof is recorded. [decision SWEEP-SEC5-10] | `S-CHT-066` |
| SEC-CHT-R-019 | [India] No current account product is offered by default. Creating one is a check at level warn that shows what the law forbids. [decision SWEEP-SEC5-11] | `S-CHT-042` |
| SEC-CHT-R-020 | [India] A deposit that would take total deposits above the NOF multiple is a check at level ask for a reason by default. The screen states in plain words that the deposit would take total deposits above the multiple of net owned funds that the law allows. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-12] | `S-CHT-044`, `S-CHT-039` |
| SEC-CHT-R-021 | [India] Where NDH-4 failure or rejection is recorded, every deposit and loan is a check at level ask for a reason by default. The screen states in plain words the bar in law on deposits and loans. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-12] | `S-CHT-041` |
| SEC-CHT-R-022 | [India] Term, rate and savings limits are checked at account opening, at level ask for a reason by default. The screen states in plain words which limit the account is outside and what that limit is. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-12] | `S-CHT-045`, `S-CHT-046`, `S-CHT-047` |
| SEC-CHT-R-023 | [India] Premature closure must compute the reduced or nil interest, with the death exception. | `S-CHT-048`, `S-CHT-049` |
| SEC-CHT-R-024 | [India] The application form print must carry the required statements. | `S-CHT-065` |
| SEC-CHT-R-025 | [India] A brokerage or incentive payment for deposits or loans is a check at level warn that shows what the law forbids. [decision SWEEP-SEC5-13] | `S-CHT-043` |

### Nidhi loans and prudence

| Id | Requirement | Basis |
|---|---|---|
| SEC-CHT-R-026 | [India] A loan above the per-member slab, or the reduced slab after unprofitable years, or to a member who defaulted on an earlier loan, is a check at level ask for a reason by default. The screen states in plain words that the loan is made from members' deposits and shows the limit it is outside. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-14] | `S-CHT-051`, `S-CHT-052`, `S-CHT-091` |
| SEC-CHT-R-027 | [India] A loan expects an allowed security with its value recorded. A missing security, or a tenor or value ratio outside the limit, is a check at level ask for a reason by default. The screen states in plain words that the loan is made from members' deposits and shows the limit it is outside. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-14] | `S-CHT-053`, `S-CHT-054`, `S-CHT-059` |
| SEC-CHT-R-028 | [India] The share of non-mortgage property loans in the loan book must be checked before approval, at level warn. [decision SWEEP-SEC5-14] | `S-CHT-054` |
| SEC-CHT-R-029 | [India] The loan rate defaults to reducing balance, within the ceiling, one rate per loan class. A rate above the ceiling or another basis is a check at level warn. [decision SWEEP-SEC5-14] | `S-CHT-055` |
| SEC-CHT-R-030 | [India] Loans must be classified by age and provisions proposed by class. | `S-CHT-057`, `S-CHT-058` |
| SEC-CHT-R-031 | [India] Interest must stop accruing to income on non-performing loans and unrealised income must be reversed. | `S-CHT-078` |
| SEC-CHT-R-032 | [India] A gold loan past nidhi.gold_loan_recovery_months from due date must be flagged for provision unless renewed or sold. | `S-CHT-060` |
| SEC-CHT-R-033 | [India] The unencumbered deposit requirement must be computed monthly, and a shortfall shown as a warning before new lending. [decision SWEEP-SEC5-14] | `S-CHT-050` |
| SEC-CHT-R-034 | [India] A dividend above the ceiling is a check at level warn. [decision SWEEP-SEC5-15] | `S-CHT-056` |
| SEC-CHT-R-035 | [India] A branch outside the State, or before nidhi.branch_profit_years of profit, is a check at level warn. A branch above nidhi.branches_without_permission or outside the district expects a recorded Regional Director permission, with a warning if there is none, and raises a Registrar intimation task. [decision SWEEP-SEC5-15] | `S-CHT-064`, `S-CHT-090` |
| SEC-CHT-R-044 | [India] A deposit from a member who does not yet hold the shareholding in nidhi.min_shares_by_deposit_type is a check at level warn. [decision SWEEP-SEC5-10] | `S-CHT-087` |
| SEC-CHT-R-045 | [India] Admitting a minor as a member is a check at level warn (a guardian member may deposit in the minor's name). So is a share transfer above nidhi.share_transfer_limit while a loan or deposit subsists. [decision SWEEP-SEC5-10] | `S-CHT-089`, `S-CHT-088` |

### Collection and pledged gold

Added in audit as the reviewer's judgement; not researched.

| Id | Requirement | Basis |
|---|---|---|
| SEC-CHT-R-046 | Money collected outside the office by a collector or agent must be receipted from the system at the time, with a receipt number the system issues, the subscriber or member, the ticket or account, the amount and the mode. The payer is sent the receipt (message or print). Each collector has a cash-in-hand balance made up of receipts not yet handed in. Hand-in to the cashier or bank is recorded against those receipts, and a balance not handed in by the end of the next working day (a setting) is an exception shown to the branch manager. A receipt is never edited; a wrong one is cancelled by a reversing entry with a reason, and cancelled receipts are listed per collector. The pass book or statement shown to the member is built from these receipts, so a member can check it. | Design decision: collectors' cash is where subscribers' and depositors' money is lost |
| SEC-CHT-R-047 | [India] Pledged gold must be recorded per loan as a sealed packet with number, items, gross and net weight, purity, appraiser and value, and where it is kept. A packet register must be verifiable against a physical count, with missing or unmatched packets as exceptions. When pledged gold is sold after default, the sale must record the notice to the member and its date, the buyer and the proceeds, and post the proceeds against principal, interest and recorded costs in that order. Any surplus is a liability to the member and is not income; taking a surplus to income is a check at level ask for a reason by default, and the screen states that the surplus belongs to the member. A shortfall stays as a receivable until written off by a new entry. | Design decision: the gold and any sale surplus belong to the member; `S-CHT-060` |

### Tax, cash and filings

| Id | Requirement | Basis |
|---|---|---|
| SEC-CHT-R-036 | [India] GST must be charged on foreman commission at the dated rate, with a tax invoice or receipt per draw. | `S-CHT-034`, `01-064` |
| SEC-CHT-R-037 | [India] Default interest GST must come from the dated, State-wise rule-pack parameter gst.chit_default_interest, with its authority recorded. The default is exempt; for a State with no ruling the entry shows at level inform that the point is unsettled, and the entity may set it to taxable. | `S-CHT-036`, `S-CHT-085` |
| SEC-CHT-R-038 | [India] Exempt interest must be kept separate from taxable charges for turnover and credit. | `S-CHT-035` |
| SEC-CHT-R-039 | [India] TDS must be computed per depositor per year above the threshold, with declarations honoured. | `02-037`, `02-285` |
| SEC-CHT-R-040 | [India] A cash deposit, loan or repayment at or above the limit is a check at level warn that shows the consequence in law; so is a cash receipt at or above cash.receipt_limit. The entry saves if the user goes on. [decision SWEEP-SEC5-16] Whether a chit subscription is a loan or deposit for the first limit is not settled, so cumulative cash subscriptions of one subscriber reaching ₹20,000 are a check at level warn that says so and suggests a banking mode. | `02-138`, `02-137` |
| SEC-CHT-R-041 | [India] NDH-1, NDH-3 and NDH-4 data must be produced from the ledgers, with certification left to the professional. | `S-CHT-061`, `S-CHT-062`, `S-CHT-067` |
| SEC-CHT-R-042 | [India] In this pack, setting up a product that takes deposits outside a sanctioned chit or a declared Nidhi is a check at level ask for a reason by default. The screen states in plain words that a deposit scheme that is not a regulated scheme is banned by law and that the money is the depositors'. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Other regulated schemes exist in the law (for example deposits of co-operative societies and company deposits under the Companies Act); this pack does not model them. | `S-CHT-069`, `S-CHT-070` |
| SEC-CHT-R-043 | A change to a posted draw or interest run must be made by reversal and re-posting, with reason. | Design decision: audit trail |

## Edge cases and scenarios

1. **No two subscribers present.** Warn when the draw is closed, showing what the law requires; record the failure and any Registrar direction. [decision SWEEP-SEC5-3]
2. **Two equal maximum bids.** Decide by lot and record it; post journal 3 once.
3. **Winner never collects.** Journal 7; after two months the foreman may hold another draw for that instalment (`S-CHT-080`).
4. **Winner is the foreman at instalment one.** Allowed unless the agreement says otherwise (`S-CHT-079`); post no share of discount for that instalment.
5. **Prized subscriber stops paying.** Keep the receivable; the claim for all future instalments expects a written demand; claiming without one warns. [decision SWEEP-SEC5-7]
6. **Removed subscriber pays within seven days of notice.** Reverse the removal; post interest as journal 8.
7. **Defaulter never substituted.** Pay contributions within fifteen days of termination, less agreed deductions (`S-CHT-081`).
8. **Kerala group under the 30% or 40% question.** A bid above the configured value warns and shows the source of the value. [decision SWEEP-SEC5-2]
9. **NOF falls after audit and deposits exceed 20 times.** New and renewed deposits are a check at level ask for a reason by default; the screen states in plain words that the deposit is above the limit, and shows the limit. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Keep existing ones. [decision SWEEP-SEC5-12]
10. **Savings balance of ₹1,40,000.** Accrue interest on ₹1,00,000 only.
11. **Depositor crosses ₹10,000 interest in March.** Deduct on the year's total, adjusting earlier periods (`02-340`).
12. **Gold loan repaid in cash of ₹25,000.** Warn, showing the law; account transfer is the lawful way. If the user goes on, the receipt saves. [decision SWEEP-SEC5-16]
13. **Gold price falls so that the ratio exceeds 80% at renewal.** The ratio is the legal ceiling at renewal `S-CHT-059`; renewing above it before the excess is repaid is a check at level ask for a reason that shows the ceiling (SEC-CHT-R-027). [decision SWEEP-SEC5-14]
14. **Depositor dies before maturity.** Repay the nominee with interest at the rate for the period run, without the 2% cut.
15. **Unencumbered deposit broken to repay depositors.** Expects a recorded approval in NDH-2; breaking it without one is a check at level ask for a reason by default. The screen states in plain words that no approval is recorded for breaking the unencumbered deposit. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Flag until restored. [decision SWEEP-SEC5-17]

## Not verified and open questions

- The Kerala discount and security limits stay State parameters, because the commencement list read does not name Kerala and no later notification was found (State-specific).
- How the 2019 aggregate chit limits read in a State where the 2001 amendment is not in force is not stated in either Act, so the limit is a State parameter (unsettled law).
- Amendments to the Kerala chit rules after 2012 were not found, so forms and fees are State parameters (State-specific).
- GST on chit default interest outside Kerala and Andhra Pradesh, and any appeal against those two rulings, which were read only in reports, is open (unsettled law).
- How a subscriber is taxed on a share of discount or a bidding loss differs between High Courts (unsettled law).
- Whether a chit subscription is a loan or deposit for the ₹20,000 cash limit has no ruling (needs adviser).

## Verification

Checked on 27 December 2026. 81 statutory claims were re-opened: 80 confirmed, 1 corrected, 0 unconfirmed. The Act was read in government and High Court copies that predate the 2019 amendment, which was read separately, and the Nidhi Rules in Gazette copies of 2014 and 2022 held on third-party hosts. The 2019, 2020, 2023 and 2024 Nidhi amendments were seen in secondary copies, and searches found none after July 2024.

- Default interest and penalty: the Andhra Pradesh judgment holds them exempt as interest, not merely outside commission (`S-CHT-036`).

Added: the Kerala High Court ruling on default interest (`S-CHT-085`), video attendance at draws (`S-CHT-086`), Nidhi shareholding, membership, branch permission and defaulter rules (`S-CHT-087` to `S-CHT-091`).

## Sources

### Primary

- [Chit Funds Act, 1982, government copy](https://py.gov.in/sites/default/files/revenuechitfundact1982.pdf)
- [Chit Funds Act, 1982, High Court copy](https://www.thc.nic.in/Central%20Governmental%20Acts/Chit%20Funds%20Act,%201982.pdf)
- [Nidhi Rules, 2014, Gazette text](https://ca2013.com/wp-content/uploads/2016/08/Nidhi-Rules-2014-dated-31032014.pdf)
- [Nidhi (Amendment) Rules, 2022, Gazette text](https://d136nkzuw2elkh.cloudfront.net/uploads/ckeditor/attachments/296/NidhiAmendmentRules_19042022.pdf)
- [Chit Funds (Amendment) Act, 2019](https://nlcbharat.org/wp-content/uploads/2024/02/35-Chit-Funds-Amendment-Act-2019.pdf)
- [Kerala Chit Funds Rules, 2012](https://www.keralaregistration.gov.in/fileUploads/Kerala%20Chit%20Funds%20Rules%202012.pdf)
- [Notification 3/2022-Central Tax (Rate)](https://cbic-gst.gov.in/pdf/central-tax-rate/03_2022-ctr-eng.pdf)
- [Notification 12/2017-Central Tax (Rate)](https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification12-CGST.pdf)
- [CGST Act, 2017](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf)

### Product documentation

- [Vinrova chit software](https://www.vinrova.com/chit-fund-software)
- [Vazhai chit software](https://vazh.ai/products)
- [Nidhi software guide](https://nexaex.in/blog/nidhi-company-software-tamil-nadu)

### Secondary

- [Chit Funds Act on Indian Kanoon](https://indiankanoon.org/doc/194827648/)
- [2019 amendment, annotated](https://www.legitquest.com/act/chit-funds-amendment-act-2019/70EE)
- [Notification 11/2017, consolidated](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2011_2017-CENTRAL%20TAX%20(RATE)1724408331.pdf)
- [Andhra Pradesh High Court report](https://taxo.online/latest-news/15-12-2025-interest-and-penalty-recovered-by-a-chit-fund-foreman-on-account-of-default-in-payment-of-instalments-are-not-exigible-to-gst-andhra-pradesh-high-court/)
- [Nidhi Rules, 2014, consolidated](https://ibclaw.in/nidhi-rules-2014/)
- [Kerala High Court on chit default interest, report](https://taxguru.in/goods-and-service-tax/interest-received-foreman-chit-defaulting-subscriptions-leviable-gst-kerala-hc.html)
- [Nidhi (Amendment) Rules, 2023, copy](https://taxguru.in/company-law/nidhi-amendment-rules-2023.html)
- [IGST Act, 2017, copy](https://d23z1tp9il9etb.cloudfront.net/download/pdf24/23.%20IGST%20Act.pdf)
- [Nidhi web forms](https://www.taxmann.com/post/blog/analysis-mcas-recent-amendment-notifications-revamping-forms-for-v3-portal/)
- [MCA advisory report](https://taxguru.in/company-law/mca-cautions-public-against-high-return-promises-non-compliant-nidhi-companies.html)
- [Unregulated Deposit Schemes Act, 2019](https://ibclaw.in/wp-content/uploads/2019/07/The-Banning-of-Unregulated-Deposit-Schemes-Act-2019.pdf)
