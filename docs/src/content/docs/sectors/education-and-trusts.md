---
title: "Education, coaching and charitable trusts"
description: "What the platform must do for schools, colleges, coaching and skill centres, edtech and charitable or religious trusts in India."
sidebar:
  order: 11
---

[pack] SEC-EDU requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade]. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, a fund dimension, fee templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Registered NPO | A registered non-profit organisation under section 332 of the Income-tax Act, 2025 (earlier registration under section 12AB) |
| Approval for donors | Approval under section 354 so donors can deduct under section 133 (earlier section 80G) |
| Application | Money actually spent on the objects, which counts towards the 85% test |
| Accumulation | Income set aside for a stated purpose and period |
| Corpus | Capital the donor directs to be kept permanently |
| Restricted fund | Money usable only for the purpose the giver stated |
| FCRA | Foreign Contribution (Regulation) Act: rules for money from foreign sources |

## Who this covers

Size, structure and visit columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| School or college | Trust, society or section 8 company | Accounts office | Monthly or quarterly |
| Coaching or test-preparation institute | Proprietor, firm or company | Owner or front desk | Monthly |
| Skill and training centre | Company or society, often grant funded | Accounts and programme staff | Monthly |
| Edtech | Company | Finance team | Continuous |
| Charitable trust or NGO | Trust, society or section 8 company | Accountant, often part time | Quarterly and at year end |
| Religious trust | Public trust, temple or similar committee | Manager or treasurer | Periodic |
| Franchised coaching centre | Franchisee business paying royalty | Owner | Monthly |

## How money moves

~~~mermaid
flowchart TD
  A["Admission and fee plan"] --> B["Demand or invoice"]
  B --> C["Collection: cash, bank, UPI, gateway"]
  C --> D["Receipt"]
  D --> E["Fee income by period"]
  F["Donations and grants"] --> G["Fund: corpus, restricted or general"]
  G --> H["Application and accumulation"]
  E --> H
  H --> I["Income and expenditure account and returns"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Fee demand and collection | Fee structure, receipt | Monthly or per term | Front office |
| Concession or scholarship | Sanction order | Per case | Management |
| Withdrawal and refund | Application, refund voucher | Per case | Accounts |
| Donation received | Receipt, donor details | Daily | Accounts |
| Grant received and utilised | Sanction letter, utilisation certificate | Per project | Programme and accounts |
| Salary, faculty fees, rent | Payroll, invoices | Monthly | Accounts |
| Royalty to franchisor | Invoice | Monthly or quarterly | Accounts |
| Statements and returns | Ledgers | Annually | Accountant |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Entity | Constitution, registrations with numbers and validity (NPO, donor approval, FCRA, recognition, coaching registration) | Printing and renewal |
| Institution profile | Level (school, higher education, vocational, coaching) | Decides GST treatment |
| Student | Id, course, batch, guardian, fee plan, category | Fees and concessions |
| Fee head | Nature, taxability, refundable or not, fund | Posting |
| Donor or grantor | Name, address, identity number, foreign or domestic | Statements and FCRA |
| Fund | Type (corpus, restricted, designated, general), purpose, donor direction, investment | Fund accounting |
| Project | Grant terms, budget, period | Utilisation |

### Documents and what they must print

| Document | When | Points |
|---|---|---|
| Fee receipt | Every collection | Coaching centres must give receipts (`S-EDU-009`) |
| Tax invoice | Taxable supply | Core GST fields (`01-062`, `01-064`) |
| Bill of supply | Exempt supply | `01-065`, `01-066` |
| Receipt and refund vouchers | Taxable advance and its refund | `01-066`, `01-067` |
| Prospectus | Coaching | Fees, exit and refund terms (`S-EDU-009`) |
| Donation receipt | Each donation | Donor identity, amount, mode, fund direction, approval number (design) |
| Donor certificate, Form 114 | Approved bodies | `S-EDU-029`, `S-EDU-046` |

## Accounting treatment

### Chart-of-accounts overlay

Start from the education and trust overlays in the [chart of accounts library](/core/chart-of-accounts/).

| Account to enable or add | Core group | Note |
|---|---|---|
| Student fee receivable | Current assets | By student |
| Fee received in advance | Current liabilities | Released by period |
| Caution money and security deposits | Current liabilities | Refundable in full where UGC applies (`S-EDU-014`) |
| Tuition, coaching, hostel, transport fee income | Revenue | Split by taxability |
| Fee concession, scholarship | Contra revenue or expense | By policy |
| Corpus fund | Equity or funds | With matching investments |
| Restricted funds, designated funds, general fund | Equity or funds | Per fund |
| Corpus and FCRA investments, FCRA bank accounts | Assets | Kept separate |
| Accumulation earmark | Memorandum or designated fund | With year and purpose |
| Royalty, faculty fees, study material | Expenses | |

The ICAI guide shows the income and expenditure account with unrestricted, restricted and total columns (`S-EDU-040`) and uses it in place of a profit and loss account (`S-EDU-041`). The receipts and payments account is a cash summary taken from the cash and bank books.

**Two meanings of corpus.** The ICAI guide speaks of non-reducible funds from founders (`S-EDU-042`). Tax law needs a specific written direction of the donor and separate permitted investment (`S-EDU-022`). The pack must hold both flags.

### Revenue timing and dimensions

Recognise fee income over the period of teaching; hold advances as a liability. GST on a taxable advance for services arises when received, independently of income recognition (design follows the advance-voucher rules, `01-066`). Dimensions: institution, branch, course, batch, fund, project, donor.

### Worked journals

Figures are illustrations; rates are parameters. Same-state supply.

**1. School term fee of ₹30,000 demanded (exempt)**

| Account | Debit | Credit |
|---|---|---|
| Student fee receivable | ₹30,000 | |
| Fee received in advance | | ₹30,000 |

The liability is fee billed for a period not yet taught, whether or not it has been received. An entity may instead raise each instalment in the books only when it falls due.

**2. One of three months taught**

| Account | Debit | Credit |
|---|---|---|
| Fee received in advance | ₹10,000 | |
| Tuition fee income | | ₹10,000 |

**3. Scholarship of ₹5,000 sanctioned against the demand, unearned part**

| Account | Debit | Credit |
|---|---|---|
| Fee received in advance | ₹5,000 | |
| Student fee receivable | | ₹5,000 |

**4. Coaching fee ₹50,000 plus GST received in advance**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹59,000 | |
| Fee received in advance | | ₹50,000 |
| Output CGST | | ₹4,500 |
| Output SGST | | ₹4,500 |

**5. Student leaves; ₹30,000 of untaught fee refunded with its tax**

| Account | Debit | Credit |
|---|---|---|
| Fee received in advance | ₹30,000 | |
| Output CGST | ₹2,700 | |
| Output SGST | ₹2,700 | |
| Bank | | ₹35,400 |

The tax adjustment is taken only within the credit-note time limit (`01-070`).

**6. Corpus donation of ₹5,00,000 with written direction, then invested**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹5,00,000 | |
| Corpus fund | | ₹5,00,000 |

| Account | Debit | Credit |
|---|---|---|
| Corpus investments | ₹5,00,000 | |
| Bank | | ₹5,00,000 |

**7. Restricted grant ₹2,00,000 received, ₹80,000 spent**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹2,00,000 | |
| Restricted fund | | ₹2,00,000 |

| Account | Debit | Credit |
|---|---|---|
| Programme expense | ₹80,000 | |
| Bank | | ₹80,000 |

| Account | Debit | Credit |
|---|---|---|
| Restricted fund | ₹80,000 | |
| Restricted grant income | | ₹80,000 |

**8. General donation of ₹10,000 by UPI**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹10,000 | |
| Donation income | | ₹10,000 |

**9. Anonymous collection box cash ₹3,00,000 in a charitable school trust**

Recorded as income; any taxable excess is computed at year end.

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹3,00,000 | |
| Anonymous donations | | ₹3,00,000 |

**10. Year-end tax on anonymous excess**

Assume it is the only anonymous and total donation is ₹10,00,000. Exempt portion is the higher of ₹1,00,000 and 5% (₹50,000); excess ₹2,00,000 at 30%. Surcharge and cess are excluded here.

| Account | Debit | Credit |
|---|---|---|
| Income-tax expense | ₹60,000 | |
| Income-tax payable | | ₹60,000 |

**11. Accumulation of ₹4,00,000 for a building, shown as a designated fund**

| Account | Debit | Credit |
|---|---|---|
| General fund | ₹4,00,000 | |
| Accumulation fund, building | | ₹4,00,000 |

**12. Foreign contribution ₹10,00,000 received in the SBI FCRA account and moved to a utilisation account**

| Account | Debit | Credit |
|---|---|---|
| FCRA account, SBI New Delhi | ₹10,00,000 | |
| Foreign contribution restricted fund | | ₹10,00,000 |

| Account | Debit | Credit |
|---|---|---|
| FCRA utilisation account | ₹10,00,000 | |
| FCRA account, SBI New Delhi | | ₹10,00,000 |

**13. Franchise royalty ₹1,00,000 plus GST; income tax deducted at 10%**

| Account | Debit | Credit |
|---|---|---|
| Royalty expense | ₹1,00,000 | |
| Input CGST | ₹9,000 | |
| Input SGST | ₹9,000 | |
| Royalty payable | | ₹1,08,000 |
| TDS payable | | ₹10,000 |

**14. Caution deposit ₹5,000 collected**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹5,000 | |
| Caution money deposits | | ₹5,000 |

## GST

### Who and what is exempt

| Supply | Treatment | Basis |
|---|---|---|
| Services by an educational institution to its students, faculty and staff | Exempt | `S-EDU-002` |
| What counts as an institution | Pre-school to higher secondary; curriculum for a recognised qualification; approved vocational course | `S-EDU-001` |
| Private coaching | Taxable at 18% unless another exemption applies | `S-EDU-006`, `S-EDU-007` |
| Arts or culture coaching by an individual; sports coaching by a charitable entity registered under section 12AA or 12AB | Exempt | `S-EDU-055` |
| Entrance examination conducted by an educational institution for an entrance fee | Exempt | `S-EDU-056` |
| School board affiliation | Taxable, except central or state board affiliation of government schools | `S-EDU-057` |
| Charitable activities (as defined) by an entity registered under section 12AA or 12AB | Exempt. The notification still names the old sections. A registration under the 2025 Act (section 332) is read as covered (`S-LIT-020`, `S-LIT-048`), but no GST circular says so, so a trust first registered under section 332 sees a warning | `S-EDU-051` |
| Transport, catering, security and cleaning bought by an institution | Exempt only for school-level institutions | `S-EDU-003` |
| Hostel run by an institution within the definition for its own students | Exempt as a service to its students (entry 66), with no limit of value or stay. The same legal entity must run the institution and the hostel | `S-LGS-055`, `S-EDU-002` |
| Other hostel or accommodation up to ₹20,000 per person per month for at least 90 continuous days | Exempt (entry 12A). This entry is for a separate trust, a coaching centre, an outside operator, or occupants who are not the institution's students | `S-EDU-004`, `S-LGS-056` |
| Renting of precincts of a public religious place, owned or managed by a registered charitable or religious trust | Exempt below the room, hall and shop limits | `S-EDU-005` |
| University affiliation of colleges | Taxable at 18% | `S-EDU-008` |
| Skill and training | Exempt only for the listed approved bodies and their approved courses (entry 69). From 16 January 2025 a training partner approved by the National Skill Development Corporation is again covered. Ask for the approval document and its course list | `S-LGS-088` |
| Royalty for brand or system | Licensing shown at 18%; classify each agreement | `01-276` |
| Commercial letting of halls, rooms and shops | 18%, apart from the religious precinct limits above | `S-LGS-017` |
| Sponsorship received | 18%. Charged by the organisation where it is a body corporate; otherwise the sponsor pays under reverse charge | `S-LGS-016` |

Parameters: `gst.edu.hostel.limit`, `gst.edu.hostel.days`, `gst.rate`, `gst.religious.rent.limits`.

### Registration and other points

- A body that makes only exempt supplies need not register. Once it makes any taxable supply, the threshold (`01-003`) is tested on aggregate turnover, which includes the exempt fees (`01-002`). So a school with large exempt fees and a small taxable sale, such as uniforms or hall rent, can be liable to register.
- An institution making both exempt and taxable supplies apportions input credit (`01-228`, `01-229`).
- Exempt supplies use a bill of supply (`01-065`).
- Sale of books, uniforms and stationery is a supply of goods at its own rate; do not treat it as part of exempt tuition without review (design).
- A grant or donation with no service in return is not a supply; a sponsorship with promotion in return is (common practice, not sourced).
- The notifications of September 2025 and October 2026 did not change the education or charity entries (`S-LGS-089`).
- E-invoicing applies to covered business-to-business supplies (`01-084`).
- GSTR-1 and GSTR-3B report taxable and exempt turnover separately.

## Income tax and other levies

### Registered non-profit regime

| Rule | Content | Basis |
|---|---|---|
| Who may register | Public trust, society, section 8 company, university and others | `S-EDU-015` |
| Regular income | Activity and investment income, voluntary contributions, permitted commercial gains | `S-EDU-016` |
| 85% test | Nil taxable regular income if 85% applied or accumulated | `S-EDU-017` |
| Application | Paid basis; 85% of a donation to another registered body | `S-EDU-018` |
| Corpus and loans | Reinvestment or repayment within five years counts | `S-EDU-019` |
| Accumulation | Up to five years, statement by return due date | `S-EDU-020` |
| Deemed application | Shortfall below 85% may be elected as applied, with a later year to spend it | `S-EDU-047` |
| Not application | Corpus donations to others, depreciation on assets already claimed; cash and non-deduction disallowances apply | `S-EDU-048` |
| Registration validity | Three tax years before activities start, otherwise five; ten on renewal for small bodies (₹5 crore test) | `S-EDU-049` |
| Passing accumulated money to another NPO | Not application | `S-EDU-021` |
| Anonymous donations | Taxable above higher of ₹1,00,000 or 5%, except religious carve-outs; 30%. The taxed part is specified income, left out of the donations that must be applied, and listed apart in Form 112 | `S-EDU-023`, `S-EDU-024`, `S-LIT-021`, `S-LIT-022` |
| Commercial activity | Incidental with separate books; general public utility capped at 20% of receipts | `S-EDU-025`, `S-EDU-026` |
| Failure of books, audit or return | Regime lost for the year; limited expenditure allowed | `S-EDU-033` |
| Conversion or ineligible merger | Tax on accreted income | `S-EDU-044` |

### Forms and dates

| Item | Point | Basis |
|---|---|---|
| Audit report, Form 112 | Required where income before the exemption exceeds the taxable limit; due one month before the return due date (30 September where the return is due 31 October) | `S-EDU-027`, `S-EDU-028` |
| Accumulation statement, Form 109 | By return due date | `S-EDU-046` |
| Donation statement, Form 113, and certificate, Form 114 | By 31 May after the tax year | `S-EDU-029` |
| Donor deduction | Needs the reported information; cash above ₹2,000 does not qualify | `S-EDU-030`, `S-EDU-031` |
| Approval for donors | Accounts, religious spend within 5%, statement and certificate; time limited | `S-EDU-032`, `S-EDU-045` |

### Tax deducted by the organisation

Contractor payments follow `02-038`; professional, technical and royalty payments `02-040`; salaries follow payroll. Cash receipts of ₹2 lakh or more must be non-cash (`02-137`).

## Licences, registers and regulators

| Item | Effect on software | Basis |
|---|---|---|
| Coaching centre registration (where the state has adopted the model) | Number on receipts and prospectus, renewal reminder, audited accounts | `S-EDU-012` |
| Coaching refunds | Pro rata within 10 days, including hostel and mess | `S-EDU-010` |
| Coaching fee lock | No increase during an enrolled course | `S-EDU-011` |
| Coaching material | Prospectus, notes and material carry no separate fee | `S-EDU-052` |
| UGC refund policy | Full refund up to 30 September and, less at most ₹1,000, up to 31 October; slab refunds only for admission schedules running later; 15-day payment; caution money in full. The policy continues for 2026-27 until revised | `S-EDU-043`, `S-EDU-058`, `S-EDU-014`, `S-EDU-013` |
| UGC advance fees | Only for the current semester or year | `S-EDU-053` |
| FCRA account and limits | SBI New Delhi account, no onward transfer, 20% administrative cap | `S-EDU-034`, `S-EDU-035` |
| FCRA scope | Registered purposes and States or union territories; use only in India for the purpose received | `S-EDU-054` |
| FCRA return | FC-4 within nine months (31 December), nil return included; detailed activity report. For 2025-26 the date is 31 December 2026 and no extension was found; check the portal on the day | `S-EDU-036`, `S-EDU-037`, `S-NGO-056` |
| Who is a foreign source | Citizenship decides, not residence or currency. A gift by an Indian citizen abroad from personal savings through a bank is not foreign contribution; one from a foreign citizen or an OCI holder is. Keep a passport copy or declaration | `S-LIT-055` |
| FCRA renewal and instalments | ₹10 lakh use in two years; FC-6F within one year of the 22 June 2026 Rules, so by 21 June 2027 (raise the task early); 75% utilisation before next instalment | `S-EDU-038`, `S-EDU-037`, `S-LIT-056`, `S-LIT-057` |
| Books | Registered NPO: six years from the end of the tax year, longer if reopened; companies eight years | `S-LIT-023`, `S-EDU-027`, `S-EDU-050`, `02-152` |

State fee-regulation laws, board affiliation rules and state charity commissioner returns are state-pack data and were not verified.

## Branches, chains and franchises

Each school or centre is a branch with its own receipts series, fee plans and fund balances. A trust running several institutions consolidates them in one books of the trust. A franchisee coaching centre is a separate entity: its fees are its income and royalty is its expense. A franchisor bills royalty from fee reports. See [organisation patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Fee collection and dues by student | Who has not paid? | Daily |
| Concessions and scholarships | What was waived and by whom? | Monthly |
| Refund register with due dates | What must be refunded by when? | Weekly |
| Fund statement | Opening, received, used, closing per fund | Monthly |
| 85% application tracker | Will we meet the test? | Quarterly |
| Accumulation register | Which years expire? | Quarterly |
| Donor register and Form 113 extract | What goes in the statement? | Annual |
| FCRA ledger and administrative ratio | Are we inside the cap? | Monthly |
| Income and expenditure, receipts and payments, balance sheet | Annual statements | Annual |
| Taxable and exempt turnover split | Registration and credit | Monthly |

## Pain points and tools in use today

Context only. Fee software, spreadsheets for donor lists and a separate accounting package are the usual mix, and fund balances are often rebuilt at year end (common practice, not sourced).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Fee structures, plans, demands | [core] · sector configuration | Field definitions, document template | Day one |
| Receipts, concessions, refunds | [core] · sector configuration | Document template, account bindings | Day one |
| Fund dimension and statements | [core] · sector configuration | Chart overlay, report | Day one |
| Donor receipts and donation statement | [core] · India statutory pack | Register, export | Day one |
| GST taxability by fee head | [core] · India statutory pack | Rule-pack parameters | Day one |
| Application and accumulation tracker | [core] · India statutory pack | Register, report | Next |
| FCRA ledger | [core] · India statutory pack | Register, report | Next |
| Grant utilisation | [core] · sector configuration | Report | Next |
| Royalty billing for franchisors | [core] [module: trade] · sector configuration | Account bindings | Later |
| Student system and gateway feeds | [core] | File map | Next |

Feeds follow the [external sub-ledger contract](/core/external-subledgers/).

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Entity and tax profile

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-001 [India] | Each entity must record its constitution and each registration with number, validity and status | `S-EDU-015`, `S-EDU-045` |
| SEC-EDU-R-002 [India] | The system must warn before expiry of NPO registration, donor approval, FCRA and coaching registrations | `S-EDU-045`, `S-EDU-049`, `S-EDU-012` |
| SEC-EDU-R-003 [India] | GST taxability must be set per fee head from the institution level, the service (including arts, sports and entrance-examination exemptions) and a dated rule pack, never from the entity type alone | `S-EDU-001`, `S-EDU-055`, `S-EDU-056` |
| SEC-EDU-R-004 [India] | Purchased transport, catering, security and cleaning must take the exemption only for school-level institutions | `S-EDU-003` |
| SEC-EDU-R-005 [India] | A hostel fee charged by an institution within the definition to its own students, by the same legal entity, must default to exempt with no limit or stay test. Any other hostel must test both the dated monthly limit and the continuous minimum stay, and warn if either fails. From 28 December 2026 this replaces the recorded tax position used before | `S-LGS-055`, `S-EDU-002`, `S-EDU-004`, `S-LGS-056` |
| SEC-EDU-R-006 [India] | Religious-precinct rent must be tested for the owner's registration and against the dated limits per unit; charitable-activity exemption must be set per service, not per entity | `S-EDU-005`, `S-EDU-051` |

### Fees, concessions and refunds

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-007 | A fee plan must define heads, instalments, due dates, late charges and refundability | Design decision: fee operations |
| SEC-EDU-R-008 [India] | Each collection must produce a numbered receipt, unique within its series and year | `S-EDU-009` |
| SEC-EDU-R-009 [India] | Exempt fees must be on a bill of supply or receipt and taxable fees on a tax invoice | `01-065` |
| SEC-EDU-R-010 [India] | A taxable advance must raise a receipt voucher and its tax on receipt | `01-066` |
| SEC-EDU-R-011 | Unearned fees must stay a liability and release by the teaching period | Design decision: income follows service |
| SEC-EDU-R-012 | A concession must record a reason and must not alter the original demand. It is a check at level ask for a reason; approval by a named approver is an option the entity may set [decision SWEEP-SEC2-18] | Design decision: audit |
| SEC-EDU-R-013 [India] | A coaching course fee is held for an enrolled student, and prospectus, notes and course material are not billed separately by default; raising the fee or billing these is a check at level warn [decision SWEEP-SEC2-19] | `S-EDU-011`, `S-EDU-052` |
| SEC-EDU-R-014 [India] | A coaching withdrawal must compute the pro rata refund, including hostel and mess, and show the due date from parameter `edu.coaching.refund.days` | `S-EDU-010` |
| SEC-EDU-R-015 [India] | A higher-education refund must first apply the session's dated full-refund and processing-fee cut-offs, use the slabs against the notified last date of admission only for schedules running beyond them, set the due date from `edu.ugc.refund.days`, and check at level warn any advance fee beyond the current semester or year [decision SWEEP-SEC2-20] | `S-EDU-043`, `S-EDU-014`, `S-EDU-053` |
| SEC-EDU-R-016 [India] | Refund slabs must not be applied to caution money and security deposit; reducing either by a slab by hand is a check at level ask for a reason by default. The screen states in plain words that this is money held for the student and that caution money is returned in full. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop [decision SWEEP-SEC2-21] | `S-EDU-014` |
| SEC-EDU-R-017 [India] | A taxable refund must use a refund voucher or credit note. Tax is not reversed by default after the time limit; choosing to reverse it is a check at level warn that shows the limit [decision SWEEP-SEC2-22] | `01-067`, `01-070` |
| SEC-EDU-R-018 [India] | A cash receipt reaching the dated cash limit is a check at level warn that shows the consequence in law [decision SWEEP-SEC2-1] | `02-137` |
| SEC-EDU-R-051 | Each day's fee collection must be summarised by fee head, tender and collector and tied to cash deposited and to bank or gateway credits; a difference stays open against the collector. A cancelled receipt keeps its number, reason and user, is reversed and never removed, and appears on a daily list beside the concessions given that day. Where fees are collected in separate fee software, its day total is taken as a feed with control totals and is not posted twice | `S-EDU-009`; Design decision: fee cash is the main leak, and fee software is often separate from the books |
| SEC-EDU-R-052 | A bank or gateway credit that cannot be tied to a student must post to a holding account for fees received and not identified, with an exception, and move to the student when identified. Until then it is not income and clears no due. A reference per student, such as a virtual account number or a payment link, must be supported so that most credits identify themselves | Design decision: parents pay by transfer with no reference |

### Funds and donations

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-019 | Every receipt and payment of a trust must carry a fund. A missing fund takes the entity’s default, else is left blank, with an exception; it never stops the entry [decision SWEEP-SEC2-15] | `S-EDU-039` |
| SEC-EDU-R-020 | A payment from a restricted fund outside its purpose or beyond its balance is a check at level ask for a reason; approval is an option the entity may set [decision SWEEP-SEC2-23] | `S-EDU-039` |
| SEC-EDU-R-021 [India] | A corpus donation must hold the donor’s direction and the investment that backs it. The receipt is recorded at once; a missing direction or investment raises an exception until it is added [decision SWEEP-SEC2-62] | `S-EDU-022` |
| SEC-EDU-R-022 | The system must report corpus funds against corpus investments and show any shortfall | `S-EDU-022` |
| SEC-EDU-R-023 [India] | A donation receipt must hold donor name and address, identity number, amount, mode, date and direction. A receipt with no name and address is marked anonymous. One with a name and address but no identity number is not anonymous: it is a check at level warn, and it is listed as not yet reportable for the donor's deduction until the number is added | `S-EDU-023`, `S-EDU-031` |
| SEC-EDU-R-024 [India] | Anonymous donations must be totalled and the taxable excess estimated with the dated limits and exceptions | `S-EDU-023`, `S-EDU-024` |
| SEC-EDU-R-025 [India] | Donations in cash above the dated limit must be flagged as not deductible for the donor | `S-EDU-030` |
| SEC-EDU-R-026 [India] | The donation statement and certificates must be generated from receipts and reconcile to the ledger total | `S-EDU-029`, `S-EDU-031` |
| SEC-EDU-R-027 [India] | A correction after filing must be a new version with the change listed | `S-EDU-032` |
| SEC-EDU-R-028 | Gifts in kind must be recorded with a valuation basis and not as money donations | `S-EDU-030` |

### Application, accumulation and statements

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-029 [India] | Application must count amounts paid in the year, not accrued, exclude disallowed items, and record any deemed-application election with the year by which it must be spent | `S-EDU-018`, `S-EDU-047`, `S-EDU-048` |
| SEC-EDU-R-030 [India] | Donations to other registered bodies must count at the dated share | `S-EDU-018` |
| SEC-EDU-R-031 [India] | Payments from corpus or borrowings must be tagged and counted only on reinvestment or repayment within the window | `S-EDU-019` |
| SEC-EDU-R-032 [India] | Each accumulation must hold year, purpose, amount, expiry and filing reference, and warn before expiry | `S-EDU-020` |
| SEC-EDU-R-033 [India] | A donation out of accumulated income must be excluded from application and flagged | `S-EDU-021` |
| SEC-EDU-R-034 [India] | Commercial activity must have separate books or dimension, and general public utility bodies must see the receipts share against the cap | `S-EDU-025`, `S-EDU-026` |
| SEC-EDU-R-035 | The system must produce income and expenditure, receipts and payments and balance sheet with fund columns | `S-EDU-040`, `S-EDU-041` |
| SEC-EDU-R-036 [India] | Audit and filing dates must be dated parameters that show their source, with the audit report date derived from the return due date | `S-EDU-028` |
| SEC-EDU-R-053 | A grant project must hold the grantor's budget by line and period. Each payment from the restricted fund carries a budget line; spending beyond a line is a check at level ask for a reason. The system must produce a utilisation statement by budget line showing receipts, spend, balance and shared costs allocated on a stated basis, with every figure drilling to vouchers | `S-EDU-039`; Design decision: grantors release the next instalment against this statement |

### Foreign contribution

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-037 [India] | A foreign receipt is expected in the designated FCRA account of a registered or permitted entity. Recording one in another account, or for an entity without registration or prior permission, is a check at level ask for a reason by default, with an FCRA exception. The screen states in plain words that foreign contribution is received only in the FCRA account of a permitted entity. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-24] | `S-EDU-034`, `S-LIT-055` |
| SEC-EDU-R-038 [India] | Posting domestic money to FCRA accounts is a check at level ask for a reason by default. The screen states that these accounts are for foreign contribution and that domestic money in them muddles the return. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-24] | Design decision: keeps the return clean; follows `S-EDU-034` |
| SEC-EDU-R-039 [India] | A transfer of foreign contribution to another organisation is a check at level ask for a reason by default. The screen states in plain words that the law forbids the transfer. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-24] | `S-EDU-034` |
| SEC-EDU-R-040 [India] | Administrative expense must be measured against the dated cap with early warning | `S-EDU-035` |
| SEC-EDU-R-041 [India] | The annual return data must be produced even where receipts are nil, with activity details | `S-EDU-036`, `S-EDU-037` |
| SEC-EDU-R-042 [India] | Prior-permission instalments must show the utilisation percentage of the previous one; each foreign receipt and payment must carry a registered purpose and State, and a payment outside them is a check at level ask for a reason by default. The screen states that foreign contribution is used only in India for the purposes for which it was received. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-24] | `S-EDU-037`, `S-EDU-054` |

### Controls and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-043 | Student and donor personal data must be visible only by role | Design decision: privacy |
| SEC-EDU-R-044 | Agents may draft demands, reminders and statements but must not waive fees, move funds between types or file | Design decision: control |
| SEC-EDU-R-045 | Every statement figure must drill to receipts and payments | Design decision: audit |
| SEC-EDU-R-046 | Changing a fund’s type or purpose is a check at level ask for a reason and keeps history; approval is an option the entity may set [decision SWEEP-SEC2-25] | Design decision: donor direction must not be overwritten |

### Books, documents and tax deducted

| Id | Requirement | Basis |
|---|---|---|
| SEC-EDU-R-047 [India] | Input credit must be apportioned between exempt and taxable activity under the dated method | `01-228`, `01-229` |
| SEC-EDU-R-048 [India] | Payments to contractors, professionals and franchisors must apply dated rates and thresholds and record the deduction | `02-038`, `02-040` |
| SEC-EDU-R-049 [India] | Books and vouchers must be retained for the longest dated period that applies to the entity | `S-EDU-027`, `S-EDU-050`, `02-152` |
| SEC-EDU-R-050 [India] | On a conversion or merger event the system must list assets and liabilities for the exit-tax working, not compute it silently | `S-EDU-044` |

## Edge cases and scenarios

The entity may raise any check named below. Overrides are recorded as described under Requirements.

| # | Situation | Treatment |
|---|---|---|
| 1 | Donor gives by cheque with no written direction but says "for building" on phone | Not corpus until written; the user holds it as restricted or general with a reason, and treating it as corpus before then is a check at level warn [decision SWEEP-SEC2-26] |
| 2 | Cheque for fee bounces | Reverse the receipt, reopen the demand, levy charge per plan |
| 3 | Student leaves after GST credit-note time limit | Refund the money; by default no tax adjustment (`01-070`), and choosing one is a check at level warn [decision SWEEP-SEC2-22] |
| 4 | Sibling concession applied after payment | Post as credit against next instalment, or refund with a reason (approval if the entity asks for it) [decision SWEEP-SEC2-7] |
| 5 | Grant money spent on another project | Ask for a reason (approval if the entity asks for it) and show as due to the restricted fund [decision SWEEP-SEC2-23] |
| 6 | Accumulation year expires unused | Show as specified income exposure for the accountant |
| 7 | Anonymous cash in a religious trust | Apply the religious exception per profile; do not tax blindly (`S-EDU-023`) |
| 8 | Foreign donor pays to the general account | Record the receipt; posting it to the general fund is a check at level ask for a reason by default, and the screen states that foreign contribution is received only in the FCRA account. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Raise an FCRA exception [decision SWEEP-SEC2-24] |
| 9 | Coaching run inside a school for outsiders | Treat as taxable coaching, not exempt school service (`S-EDU-006`) |
| 10 | Hostel stay of 45 days at ₹8,000 a month | Exempt if the institution houses its own student (`S-LGS-055`). For any other occupant or operator it fails the minimum stay, so entry 12A does not apply (`S-EDU-004`) |
| 11 | Donor asks for certificate after statement filed with wrong number | File a correction and reissue (`S-EDU-032`) |
| 12 | Trust sells goods regularly to the public | Separate books; test incidental condition and cap (`S-EDU-025`, `S-EDU-026`) |
| 13 | Payment made on 31 March by cheque cleared in April | Record the date rule chosen by the accountant; flag for application review |
| 14 | FC-4 pending on 31 December with no receipts | Prepare the nil return (`S-EDU-036`) |

## Not verified and open questions

- The gazette text of the FCRA Amendment Rules, 2026 and the current FCRA sections were read only through professional notes, so dates and limits are parameters that show their source (needs live access).
- Whether the FC-4 date for 2025-26 is extended is checked on the portal on the day (needs live access).
- Coaching centre rules, school fee-regulation laws and coaching advertising rules are entered per state (State-specific).
- Board affiliation norms and charity commissioner returns are entered per state and board (State-specific).
- Whether a franchise agreement is a royalty, a joint supply or a fee share is classified agreement by agreement (needs adviser).
- Whether the GST charity exemption, which names the old sections, covers a trust first registered under the 2025 Act is not stated in any circular, so it continues with a warning (needs adviser).

## Verification

Checked on 27 December 2026. 42 statutory claims were re-opened: 40 confirmed, 2 corrected, 0 unconfirmed. Eleven claims were added (`S-EDU-047` to `S-EDU-057`).

Corrections that changed a figure:

- `S-EDU-043`: higher-education refunds are full up to 30 September and, less at most ₹1,000, up to 31 October; the 100/90/80/50/0 slabs apply only to later admission schedules.
- `S-EDU-028`: the Form 112 date is settled at one month before the return due date.

Further check on 28 December 2026:

- A hostel run by an institution for its own students is exempt without the ₹20,000 and ninety-day limits (`S-LGS-055`).
- The skill entry was updated from 16 January 2025 (`S-LGS-088`).
- The refund dates for 2026-27 were read in a State university order that cites the UGC letter (`S-EDU-058`).
- The retention and audit-form rules were read in the notified Income-tax Rules, 2026 (`S-LIT-022`, `S-LIT-023`); other rule references here come from third-party reproductions.
- The FCRA (Amendment) Bill, 2026 is before a Joint Committee and is not law (`S-NGO-063`). It is on the watch list only.

## Sources

### Primary

- [UGC letter of 27 October 2025 with the fee refund policies](https://www.ugc.gov.in/pdfnews/1857727_Fee-Refund-Policy-2025-26.pdf)
- Sources behind reused claim ids are in the research claim files.

### Secondary

- [Income-tax Act, 2025, ICAI publication copy](https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf)
- [Notification 12/2017-Central Tax (Rate), annotated by ICAI](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2012_2017-CENTRAL%20TAX%20(RATE)1727950717.pdf)
- [ICAI Handbook on Exempted Supplies](https://d23z1tp9il9etb.cloudfront.net/download/pdf25/Handbook-on-Exempted-Supplies-under-GST-Final-30-4-25%20with-cover.pdf)
- [ICAI Technical Guide on NPO accounting](https://www.saoicmai.in/elibrary/technical-guide-on-accounting.pdf)
- [Coaching centre guidelines, 2024](http://www.vshiksha.com/%68ome/sites/default/files/2024-01/Guideliens_Coaching_Centres_en.pdf)
- [Rule 187](https://taxcode.in/rule-187-of-income-tax-rules-2026/), [Rule 188](https://taxcode.in/rule-188-of-income-tax-rules-2026/) and [Rule 190](https://taxcode.in/rule-190-of-income-tax-rules-2026-furnishing-of-statement-of-particulars-in-respect-of-donation-and-certificate-to-donor-under-section-3541/), Income-tax Rules, 2026
- [FCRA Amendment Rules, 2026 alert](https://www.vaishlaw.com/wp-content/uploads/2026/07/Vaish-Alert-FCRA-Amendment-Rules-2026-Final.pdf)
- [FCRA 2020 amendment summary](https://abcaus.in/fcra/fcra-amendment-bill-2020-salient-features-key-amendments.html), [FC-4 article](https://www.caclubindia.com/articles/form-fc4-fcra-annual-return-44870.asp), [FCRA Rules 2026](https://taxguru.in/corporate-law/fcra-amendment-rules-2026-key-amendments-compliance-requirements.html)
- [NPO manual under the 2025 Act](https://taxguru.in/income-tax/concise-manual-non-profit-organizations-income-tax-act-2025.html), [Form 112 article](https://taxguru.in/income-tax/income-tax-form-112-npo-audit-report-section-348.html)

### Product documentation and vendor

- [GST on coaching classes](https://gstinvoices.in/blog/gst-on-coaching-classes)
- [Notification 11/2017, annotated by ICAI](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2011_2017-CENTRAL%20TAX%20(RATE)1724408331.pdf)
