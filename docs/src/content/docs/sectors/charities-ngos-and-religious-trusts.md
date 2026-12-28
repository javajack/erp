---
title: "Charities, NGOs and religious trusts"
description: "Sector pack for public charitable trusts, societies, section 8 companies and religious trusts and temples: funds, donors, grants, foreign contribution, exemption and audit."
sidebar:
  order: 34
---

[pack] SEC-NGO requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: assets and projects]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the sector pack for non-profit bodies and religious trusts. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 28 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. Schools, colleges and coaching are covered by the [education and trusts pack](/sectors/education-and-trusts/).

Terms used on this page:

| Term | Meaning |
|---|---|
| Registered NPO | A body registered under section 332 of the Income-tax Act, 2025 to claim the non-profit tax treatment (earlier sections 12A, 12AB and 10(23C)) |
| Donor approval | Approval under section 354 (earlier section 80G(5)) that lets a donor claim a deduction |
| Regular income | Activity income, property and investment income, voluntary contributions and permitted commercial gains `S-NGO-006` |
| Application | Spending on the objects that counts towards the 85% test |
| Accumulation | Income set apart for a stated purpose and period, by a filed statement |
| Corpus donation | A donation the donor directs to form part of the permanent capital |
| Restricted fund | Money whose use the giver has limited `S-NGO-068` |
| Foreign contribution (FC) | Money, articles or securities from a foreign source, including income earned on them `S-NGO-049` |
| FCRA | Foreign Contribution (Regulation) Act, 2010 |
| Utilisation certificate (UC) | A statement to the funder of how a grant was used |
| Hundi | A sealed offering box whose givers are usually not known |
| CSR | Corporate social responsibility spending by companies |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Small public charitable trust | One office, a few trustees | Part-time accountant or a trustee | Quarterly | Donations, receipts, simple programmes |
| Society running programmes | Head office and field offices | In-house accountant | Monthly | Project and grant reporting |
| Section 8 company | Company form with a board | In-house accountant and company secretary | Monthly | Company law filings in addition |
| FCRA-registered organisation | Any of the above | In-house accountant and auditor | Monthly | Separate foreign funds, cap, annual return |
| CSR implementing agency | Any of the above | In-house finance head | Monthly | Project budgets, certificates to companies |
| Temple or religious trust | One shrine or a group, counters and hundi | Trust office staff | Monthly; daily counting | Cash, offerings in kind, rooms and halls |
| Religious and charitable trust | Shrine with hospital, school or food service | Trust office | Monthly | Mixed tax treatment by activity |

## How money moves

~~~mermaid
flowchart TD
  D["Donor, grantor or devotee"] --> R["Receipt, counter slip or hundi count"]
  R --> F["Fund and purpose tagged"]
  F --> B["Deposit to the right bank account"]
  B --> S["Spend on programme or administration"]
  S --> A["Application and fund balance updated"]
  A --> M["Month end: grant and FC reports"]
  A --> Y["Year end: donor statement, audit, return"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Donation received | Receipt, gateway report, cheque | Daily | Cashier or fundraiser |
| Hundi or box opened | Count sheet signed by the counting team | Daily to weekly | Counting team |
| Offering in kind (gold, silver, grain) | Acknowledgement and valuation slip | Daily | Trust office |
| Service booked (seva, room, hall) | Booking slip, invoice or bill of supply | Daily | Counter |
| Grant instalment | Sanction letter, agreement, bank credit | Per schedule | Programme and finance |
| Programme expense | Bill, muster, voucher | Daily | Field staff |
| Utilisation certificate | Ledger by grant, audited where needed | Per agreement or yearly | Finance head and auditor |
| Donation statement and donor certificates | Donor register | Yearly | Accountant |
| Audit report and return | Books | Yearly | Auditor and accountant |
| FC annual return | FC books and bank statement | Yearly | Accountant and chartered accountant |

## Masters and documents

### Masters

| Master | Fields beyond the core | Why |
|---|---|---|
| Entity profile | Legal form; objects class (wholly religious, wholly charitable, both); registration number, period and type (provisional or regular); donor approval number and period; FCRA registration, purposes, States and expiry; CSR registration number; Darpan ID; state trust registration | Drives tax treatment, printing and due dates |
| Donor (party) | Name, address, PAN or other identity, relationship to the trust, foreign source flag, founder or trustee flag, communication consent | Anonymous test, related person test, donor statement, FC test |
| Fund | Type (corpus, restricted, designated, general, accumulated), purpose, donor or grantor, conditions, start and end, refund rule | Fund accounting |
| Grant | Funder, agreement, budget lines, instalments, allowable heads, overhead limit, reporting calendar, bank account, UC format | Funder reporting |
| Project and activity | Object head, location, beneficiary group | Application evidence |
| Bank account | Kind: domestic, FCRA receiving, FCRA utilisation, unspent grant | Keeps foreign money apart |
| Expense head | Administrative or programme under the FCRA list; application eligible or not | Cap and 85% test |
| Premises | Religious precinct flag, room, hall or shop, daily or monthly charge | GST test |
| Item in kind | Metal, purity, weight, valuation basis, custody location | Vault and stock register |

### Documents

| Document | Direction | Must show | Basis |
|---|---|---|---|
| Donation receipt | Issued | Serial, date, donor name and address, amount, mode, purpose, corpus direction if any, registration and approval numbers, FC flag | `S-NGO-011`, `S-NGO-012`, `S-NGO-027` |
| Donor certificate, Form 114 | Issued | Donation amount per donor; issued by 31 May after the year | `S-NGO-039` |
| Donation statement, Form 113 | Filed | Donor-wise particulars for the year | `S-NGO-039` |
| Corpus direction letter | Received | Donor's specific direction | `S-NGO-012` |
| Grant agreement | Received | Purpose, budget, period, refund and reporting terms | Design decision: the source of restrictions |
| Utilisation certificate | Issued | For a central grant, the GFR 12-A contents | `S-NGO-066` |
| Bill of supply or tax invoice | Issued | Fields under the GST rules for exempt or taxable supplies | `01-066` |
| Hundi count sheet | Internal | Box, date, denominations, counters, witnesses, bank deposit reference | Common practice, not sourced |
| FC-4 annual return pack | Filed | Audited statements, chartered accountant certificate, bank statement, activity report | `S-NGO-056`, `S-NGO-057`, `S-NGO-062` |
| Audit report, Form 112 | Filed | Auditor's report | `S-NGO-038` |

## Accounting treatment

### Chart-of-accounts overlay

The core gives a trust, society or section 8 company corpus, general, designated and restricted funds. The pack adds these.

| Account | Core group | Use |
|---|---|---|
| Corpus fund, by direction | Equity or fund | Corpus donations; never mixed with general money |
| Renovation corpus (notified place) | Equity or fund | Optional treatment for repair donations |
| Restricted funds, one role with a fund dimension | Equity or fund | Donor restricted balances |
| Designated funds | Equity or fund | Set aside by the trustees |
| Accumulated income fund, by year and purpose | Equity or fund | Accumulation statements |
| Foreign contribution fund | Equity or fund | FC balances, shown apart |
| Grants received in advance | Current liability | Conditional grants not yet earned |
| Grants refundable | Current liability | Unspent amounts to be returned |
| Deferred grant for assets | Liability | Asset grants released with depreciation `S-NGO-069` |
| Donation income: general, anonymous, corpus transfer | Income | Separate roles for tax tests |
| Donations in kind | Income | With the asset or expense |
| Offerings, seva and pooja receipts | Income | Religious activity |
| Room, hall and shop income | Income | Split by GST treatment |
| Grant income released, FC and domestic | Income | Matched to spend |
| Programme expense by object | Expense | Application evidence |
| Administrative expense | Expense | Fund cap and funder limit |
| Gold, silver and valuables held | Asset | With a weight ledger; the form held decides whether it is a permitted investment mode `S-NGO-072` |
| Investments, by fund and permitted mode | Asset | Corpus, accumulated, other |
| Hundi cash awaiting count or deposit | Asset | Clearing account |

### Recognition, funds and dimensions

- The income and expenditure account replaces the profit and loss account and, in the accountants' guide, shows unrestricted, restricted and total columns `S-NGO-070`.
- A grant for running expenses is disclosed with the matching spend; a grant for a depreciable asset is recommended as deferred income `S-NGO-069`.
- A grant with a refund condition is held as a liability and released as the money is spent. A restricted donation with no repayment duty is income of its restricted fund. Both treatments are offered and the entity chooses per grant. Design decision: the legal terms of agreements differ.
- A donation in kind is recorded at fair value on the day received, with the valuer and basis. Common practice, not sourced. The accountants' guide records a non-monetary grant received free at nominal value, so the entity chooses the basis.
- Dimensions: fund, grant, project, object head, branch or centre, funding source (domestic or foreign). A fund balance report must work from these, not from separate ledgers for each donor.

The tax computation is a separate statement, not the books. It starts from regular income `S-NGO-006`, removes corpus donations, takes application on paid basis `S-NGO-014`, adds deemed application and accumulation, counts no rupee twice (spending from corpus, loans, accumulations or amounts already counted is left out), leaves taxable anonymous donations out of the donations that must be applied, as audit report Form 112 does `S-LIT-022`, and applies the 85% test `S-NGO-007` and the 15% deemed accumulation `S-NGO-019`.

### Worked entries

Amounts are illustrations.

**1. General donation by UPI, donor identified, ₹5,000**

| Account | Debit | Credit |
|---|---|---|
| Bank: domestic | ₹5,000 | |
| Donation income: general | | ₹5,000 |

**2. Corpus donation with written direction, ₹10,00,000, then invested**

| Account | Debit | Credit |
|---|---|---|
| Bank: domestic | ₹10,00,000 | |
| Corpus fund | | ₹10,00,000 |
| Investments: corpus, permitted mode | ₹10,00,000 | |
| Bank: domestic | | ₹10,00,000 |

**3. Hundi opened and counted, ₹3,40,000, givers not known, then banked**

| Account | Debit | Credit |
|---|---|---|
| Hundi cash awaiting deposit | ₹3,40,000 | |
| Donation income: anonymous | | ₹3,40,000 |
| Bank: domestic | ₹3,40,000 | |
| Hundi cash awaiting deposit | | ₹3,40,000 |

**4. Conditional domestic grant instalment ₹12,00,000, then ₹3,00,000 spent**

| Account | Debit | Credit |
|---|---|---|
| Bank: grant account | ₹12,00,000 | |
| Grants received in advance | | ₹12,00,000 |
| Programme expense | ₹3,00,000 | |
| Bank: grant account | | ₹3,00,000 |
| Grants received in advance | ₹3,00,000 | |
| Grant income released | | ₹3,00,000 |

**5. Works contractor bill ₹2,00,000, tax deducted at 2% on a contractor that is not an individual or HUF** `02-038`

| Account | Debit | Credit |
|---|---|---|
| Programme expense | ₹2,00,000 | |
| Contractor payable | | ₹2,00,000 |
| Contractor payable | ₹2,00,000 | |
| Tax deducted payable | | ₹4,000 |
| Bank: domestic | | ₹1,96,000 |

**6. Foreign contribution ₹25,00,000 received, ₹10,00,000 moved to the utilisation account, ₹1,20,000 of office rent paid**

| Account | Debit | Credit |
|---|---|---|
| Bank: FCRA receiving account | ₹25,00,000 | |
| Foreign contribution fund | | ₹25,00,000 |
| Bank: FCRA utilisation account | ₹10,00,000 | |
| Bank: FCRA receiving account | | ₹10,00,000 |
| Administrative expense (FC) | ₹1,20,000 | |
| Bank: FCRA utilisation account | | ₹1,20,000 |
| Foreign contribution fund | ₹1,20,000 | |
| Grant income released: FC | | ₹1,20,000 |

The last two lines release the fund for the amount spent, so the income and expenditure account shows the expense and its funding together in the restricted column and the fund balance equals the unspent contribution.

Interest on the FC deposit is also foreign contribution `S-NGO-049`: debit the FCRA bank, credit FC interest income.

**7. Community hall let for a day at ₹15,000, above the exemption limit** `S-NGO-043`. A letting outside the exemption falls in the residual letting entry at 18%, held as a dated parameter.

| Account | Debit | Credit |
|---|---|---|
| Bank: domestic | ₹17,700 | |
| Hall income: taxable | | ₹15,000 |
| Output CGST | | ₹1,350 |
| Output SGST | | ₹1,350 |

**8. Dharamshala room ₹800 a day for two days, below the limit, exempt** `S-NGO-043`

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹1,600 | |
| Room income: exempt | | ₹1,600 |

**9. Offering of a gold ornament valued at ₹72,000**

| Account | Debit | Credit |
|---|---|---|
| Gold held (weight ledger updated) | ₹72,000 | |
| Donations in kind | | ₹72,000 |

**10. Grant closes with ₹40,000 unspent and refundable, then repaid**

| Account | Debit | Credit |
|---|---|---|
| Grants received in advance | ₹40,000 | |
| Grants refundable | | ₹40,000 |
| Grants refundable | ₹40,000 | |
| Bank: grant account | | ₹40,000 |

**11. Year end: trustees file a statement to accumulate ₹6,00,000 for a new wing**

| Account | Debit | Credit |
|---|---|---|
| General fund | ₹6,00,000 | |
| Accumulated income fund: new wing | | ₹6,00,000 |

**12. Asset grant ₹5,00,000 for equipment, then one year of depreciation ₹1,00,000**

| Account | Debit | Credit |
|---|---|---|
| Bank: grant account | ₹5,00,000 | |
| Deferred grant for assets | | ₹5,00,000 |
| Equipment | ₹5,00,000 | |
| Bank: grant account | | ₹5,00,000 |
| Depreciation | ₹1,00,000 | |
| Accumulated depreciation | | ₹1,00,000 |
| Deferred grant for assets | ₹1,00,000 | |
| Grant income released | | ₹1,00,000 |

## GST

| Topic | Position | Parameter | Basis |
|---|---|---|---|
| Charitable activities by a 12AA or 12AB registered entity | Exempt. The entry still names the 1961 Act sections. The pack continues the exemption for a body registered under section 332 because a reference to a repealed provision is normally read as one to its replacement `S-LIT-048`, and warns that no GST notification or circular confirms it. This is a default, not settled law | `gst.exemption.charitable` | `S-NGO-041`, `S-LIT-020` |
| What counts as charitable for this exemption | A narrower list than the income-tax definition: listed public health care, religion, spirituality or yoga, education for listed groups, environment | `gst.charitable_activities` | `S-NGO-042`, `S-NGO-005` |
| Religious ceremony | Exempt | `gst.exemption.religious` | `S-NGO-043` |
| Renting religious precincts | Exempt below: for a religious place meant for the general public and owned or managed by a registered or notified body: rooms under ₹1,000 a day, halls and open areas under ₹10,000 a day, shops under ₹10,000 a month | `gst.religious_rent_limits` | `S-NGO-043`, `S-NGO-044` |
| Letting outside that exemption | Halls and shops at 18%. Rooms up to ₹7,500 a day at 5% without input credit | `gst.rate` | `S-LGS-017` for rooms; the 18% is the residual letting entry |
| Old age home | Exempt, when run by a registered entity or a government, up to ₹25,000 a month all inclusive, residents aged 60 or more | `gst.old_age_home_limit` | `S-NGO-045` |
| Donation with no return service | Not a supply when acknowledgement is gratitude and not advertising | none | `S-NGO-046` |
| Sponsorship or advertising for a donor | A supply for consideration where the donor's business is publicised. Taxed at 18%. From 16 January 2025 a body corporate supplier charges the tax itself; another supplier's sponsorship to a body corporate or partnership firm stays under reverse charge | `gst.rate` | `S-NGO-046`, `S-LGS-016` |
| Prasadam and listed puja items | Exempt goods | `gst.rate` by HSN | `S-NGO-047` |
| Other sales (books, souvenirs, canteen, goods) | Rate by classification | `gst.rate` by HSN and date | Design decision: the rate comes from the schedule |
| Registration | A person supplying only exempt goods or services is relieved | `gst.registration_threshold` | `01-408` |

Points that software must handle:

- Exempt and non-taxable receipts need a bill of supply where the supplier is registered `01-065`, `01-066`.
- A trust with both exempt and taxable supplies must keep them apart, so that input-credit reversal can be worked out in the [tax engine](/core/posting-engine/). Credit on goods given away free and on several other blocked heads is restricted `01-217`.
- Reverse charge applies to the trust as to other recipients where a notified supply is bought; the categories are parameters of the tax engine.
- Effect on returns: exempt and non-GST outward supplies are reported apart from taxable ones in GSTR-1 and GSTR-3B; donations that are not supplies are left out. The default mapping is exempt receipts to GSTR-3B line 3.1(c) and non-GST receipts to 3.1(e) `01-388`; the trust's accountant can change it.
- E-invoice and e-way bill follow the general turnover and value rules; no charity-specific provision was found.

## Income tax and other levies

### Registration and renewal

| Point | Rule | Basis |
|---|---|---|
| Who may apply | Public trust, society, section 8 company and listed others | `S-NGO-001` |
| Condition | Charitable or public religious purpose; property held under irrevocable trust for public benefit | `S-NGO-002` |
| Period | Three tax years provisional (not commenced, never registered); five otherwise; ten on specified applications where total income did not exceed ₹5 crore in each of two preceding years | `S-NGO-003`, `S-NGO-004` |
| Renewal | At least six months before expiry; a provisional holder that has started activities applies within six months of starting | `S-NGO-003` |
| Missed renewal | Additional tax on accreted income unless delay is condoned | `S-NGO-025` |
| Donor approval | Three years provisional or five; charitable purpose, not for one religious community or caste; religious spending within 5% of total income | `S-NGO-027`, `S-NGO-028` |

### The yearly computation

- Regular income includes voluntary contributions but not corpus donations `S-NGO-006`, `S-NGO-012`.
- At least 85% must be applied or accumulated; otherwise the shortfall below 85% is taxable `S-NGO-007`.
- Application counts when paid. Spending above ₹10,000 a day to one person (₹35,000 for goods carriage) other than by a specified banking or online mode is disallowed, subject to prescribed exceptions; so is 30% of a sum to a resident where tax was not deducted or not paid by the return due date, until the year it is paid `S-NGO-014`.
- A donation to another registered NPO counts at 85%; a corpus donation to one does not count `S-NGO-015`.
- Money spent from corpus or a loan counts only when put back or repaid, within five years from the end of the year it was spent; spending from accumulated or deemed accumulated income does not count again `S-NGO-016`.
- Accumulation up to five years needs a statement in Form 109 by the return due date `S-NGO-018`, `S-NGO-076`; a change of purpose is asked for in Form 110. Deemed application needs an option by the same date. Income not yet received is applied in the year of receipt or the next; any other shortfall in the very next year `S-NGO-017`. If not applied in time it is specified income `S-NGO-010`.
- Specified income is taxed at 30% `S-NGO-008`, including anonymous donations above the higher of ₹1,00,000 or 5% of total donations `S-LIT-021`, with exceptions for religious bodies `S-NGO-009`, `S-NGO-011`, benefit to related persons, misused accumulation and unapplied deemed application `S-NGO-010`, `S-NGO-026`.
- Investments and assets must be in permitted modes. Jewellery, furniture and notified articles given to the body may be kept; another asset not in a permitted form (for example bullion or grain still held) is specified income at market value if still held one year after the end of the year acquired `S-NGO-072`.
- Commercial activity needs to be incidental with separate books; a general public utility body is limited to 20% of total receipts `S-NGO-020`, `S-NGO-021`.
- Books, audit and a return are required once total income before the exemption passes the non-taxable maximum `S-NGO-022`.
- Failing books, audit or return, or a general public utility body breaking its commercial limit, changes the computation to regular income less limited current expenditure `S-NGO-023`. Specified violations can cancel registration `S-NGO-024`.

### Donors

- A donor gets 50% of a donation to an approved institution within 10% of adjusted gross total income `S-NGO-029`, only for money, and not for cash above ₹2,000 `S-NGO-030`.
- The claim rests on the information the institution files `S-NGO-031`.
- An individual under the default new regime gets no such deduction `S-NGO-032`. Receipts must not promise a saving.

### Cash limits

Receipt of ₹2,00,000 or more from a person in a day, a transaction or an event, other than by account payee cheque or draft, bank electronic clearing or a prescribed electronic mode, is prohibited, and the penalty can equal the sum `S-NGO-033`, `S-NGO-034`.

### Tax deducted at source

The trust is a deductor on its own payments. Trusts and societies fall in the designated payer class `02-022`. Contract work is deducted at 1% for individual or HUF contractors and 2% for others, above ₹30,000 a time or ₹1,00,000 in total `02-038`, `03-221`. Rent, professional fees and salary are deducted under their own entries; take rates and limits from `tds.table`.

### State levies

State laws on public trusts and religious endowments differ. For example, a Gujarat public trust files audited accounts yearly and needs the Charity Commissioner's previous sanction to sell, exchange or gift immovable property, or to lease agricultural land for over ten years or other land or buildings for over three years `S-NGO-071`. The pack holds these as state parameters; only the Gujarat example was checked, from a secondary source.

## Licences, registers and regulators

| Item | What the software does | Basis |
|---|---|---|
| Section 332 registration and section 354 approval | Stores numbers and periods, prints them, raises renewal tasks | `S-NGO-003`, `S-NGO-028` |
| FCRA registration or prior permission | Stores number, purposes, States, expiry; certificate lasts five years and is renewed within six months before expiry | `S-NGO-048`, `S-NGO-050`, `S-NGO-059` |
| CSR registration (Form CSR-1) | Stores the number for funder documents, with the other eligibility facts of an implementing agency | `S-NGO-064`, `S-NGO-075` |
| Darpan ID | Stores it; reported as needed for central grants | `S-NGO-067` |
| Books for the income-tax law | Cash book, ledger, journal, bills, and the listed records; kept six years | `S-NGO-040` |
| FC books and investment register | Separate; certified bank statement with the return; six years | `S-NGO-057`, `S-NGO-058` |
| Audit report Form 112 | Due one month before the return due date (30 September where the return is due 31 October) | `S-NGO-038`, `S-NGO-037` |
| Return of income | 31 October for audit cases | `S-NGO-037` |
| Form 113 and Form 114 | By 31 May after the year; late filing costs ₹200 a day (not above the amount concerned) and may draw ₹10,000 to ₹1,00,000 penalty | `S-NGO-039`, `S-NGO-035`, `S-NGO-036` |
| FC-4 | Within nine months of the year end; nil return too, without certificate or statements if nothing was received or used | `S-NGO-056` |
| Form FC-6F | Existing FCRA holders, within one year of 22 June 2026; plan for 21 June 2027 with an earlier warning. The Rules do not state what happens if it is missed | `S-NGO-059`, `S-LIT-056` |
| Company law filings | For a section 8 company, as for other companies | Design decision: covered by the core company pack |

### Foreign contribution rules that change the software

- Money arrives only in the FCRA account at the specified State Bank of India branch in New Delhi; other FCRA accounts may be used for spending, and no other money goes into any of them `S-NGO-051`.
- Whether a gift is foreign contribution turns on the giver's citizenship, not on residence or currency. A gift from an Indian citizen abroad, out of personal savings through a bank, is not; one from a foreign citizen or an Overseas Citizen of India is, even in rupees in India `S-LIT-055`.
- It cannot be passed on to another person `S-NGO-052`.
- Administrative expenses are limited to 20% of the contribution received in the year unless approved `S-NGO-053`, with the listed heads and exclusions `S-NGO-054`.
- It is used for the purpose received, not for speculation `S-NGO-055`, and only for activities in India `S-NGO-074`.
- Shares and mutual funds count as speculative for foreign contribution, even where the income-tax law permits mutual fund units; debt-based secure investments do not `S-NGO-073`.
- Registration is now purpose and State specific `S-NGO-059`; a holder must have used at least ₹10 lakh in two years to show reasonable activity `S-NGO-060`, `S-LIT-057`; later instalments under prior permission need 75% use of the earlier one and a field inquiry `S-NGO-061`.
- A further amendment Bill is before a Joint Parliamentary Committee `S-NGO-063`. It is not law and [core] the rule pack must not apply it.

### CSR grants

An implementing agency must itself be eligible: registration under old section 12A, or exemption under old section 10(23C)(iv) to (via), in either case with donor approval, plus Form CSR-1 and, unless set up by the company or a government, three years of similar work `S-NGO-075`. The rule still names the 1961 Act, so the pack reads registration under section 332 as the successor `S-LIT-048`. A company's CSR money comes with duties on the company that shape what it asks of the recipient: the finance head certifies use `S-NGO-064`, overheads are capped at 5% of the company's CSR spend `S-NGO-065`, surplus goes back or to a Schedule VII fund `S-NGO-065`, and unspent ongoing-project money moves to a special account on fixed dates `02-346`. Companies in scope are tested on net worth, turnover or net profit `02-345`.

## Branches, chains and franchises

One registered body with several centres is one entity with branches: one set of funds, one return and one FCRA registration, with a cost centre per centre. A separate trust or society is a separate entity, even with common trustees. Payments between them are donations, which count at 85% and never as corpus `S-NGO-015`, and FC cannot move between persons `S-NGO-052`. Related-person rules apply to dealings with trustees and their concerns `S-NGO-026`. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Fund statement | Opening, received, spent and balance for each fund | Monthly |
| Cash that may be spent freely | Unrestricted cash after restricted, corpus and grant money | Weekly |
| Grant budget against spend | Is each line within budget and period? | Monthly |
| Application tracker | Where does the 85% test stand now? | Monthly from October |
| Accumulation ageing | Which accumulated amounts near the five-year end? | Quarterly |
| Anonymous donation meter | Where is the anonymous total against the limit? | Monthly |
| FC administrative ratio | Administrative share of this year's receipts | Monthly |
| Donor statement readiness | Which donors lack identity details? | Monthly |
| Utilisation certificate | Funder's format with audit trail | Per agreement |
| Income and expenditure, balance sheet, receipts and payments | Statutory and funder view | Yearly and on demand |
| Valuables register | Weight, location and custody of gold and silver | Daily for temples |
| Related-person payments | Any benefit to founders, trustees or relatives | Quarterly |

## Pain points and tools in use today

The research notes an illustrative need: tell the trustees what cash can be spent freely, with donor file, bank statement and utilisation schedule `08-178`. Common practice, not sourced: many small trusts keep receipts in books or spreadsheets and prepare certificates at year end. A competitor comparison is a later exercise.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Fund and grant dimensions | [core] | chart overlay, field definitions | Day one |
| Donation receipts and donor register | [core] · sector configuration | document template, register | Day one |
| Hundi count and cash custody | [core] · sector configuration | register, account bindings | Day one |
| Bill of supply, taxable bookings, religious rent test | [core] · India statutory pack, sector configuration | rule-pack parameter | Day one |
| FCRA account separation and FC books | [core] · India statutory pack, sector configuration | chart overlay, account bindings, report | Day one |
| Income-tax application and accumulation computation | [core] · India statutory pack, sector configuration | report, rule-pack parameter | Day one |
| Form 113 and 114 data | [core] · India statutory pack, sector configuration | report, file map | Next |
| Grant budgets and utilisation certificates | [module: assets and projects] · sector configuration | report, document template | Next |
| Valuables weight ledger | [module: inventory] · sector configuration | register | Next |
| Seva and room booking | [module: trade] · sector configuration | document template | Next |
| Online donation gateway feed | [core] | File map | Next |
| State trust and endowment filings | [core] · State content, sector configuration | rule-pack parameter | Later |
| Compliance calendar agent | [core] | Job template | Next |

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). Each check has a level; the default is warn unless stated, and the entity may raise it. Where a check protects a donor's money or a person outside the body, the default is ask for a reason. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/).

### Entity set-up and registrations

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-001 | The entity profile must record legal form, objects class (wholly religious, wholly charitable or both) and each registration with number, start, end and type. [India] | `S-NGO-001`, `S-NGO-002`, `S-NGO-009` |
| SEC-NGO-R-002 | A renewal task must be due no later than `npo.renewal_lead` (six months) before expiry of registration and of donor approval; for a provisional holder that has started activities it is due within `npo.commencement_window` (six months) of starting, if earlier. Reminders come before the due date. [India] | `S-NGO-003`, `S-NGO-028` |
| SEC-NGO-R-003 | A transaction that relies on an expired or missing registration must still post, with an exception. Printing an approval number on a receipt dated outside its period is a check at level ask for a reason. [India] | `S-NGO-030`, `S-NGO-031` |
| SEC-NGO-R-004 | A missing objects class must not stop a receipt; the tax computation must show the affected amounts as unclassified until it is set. | Design decision: rule F6 |

### Donations and donors

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-005 | Each donation must carry amount, date, mode, fund, donor or anonymous flag, and source (domestic or foreign). | `S-NGO-006`, `S-NGO-011`, `S-NGO-049` |
| SEC-NGO-R-006 | A donation without both name and address of the giver must be marked anonymous. The user may complete the details later, which reverses the flag with history. [India] | `S-NGO-011` |
| SEC-NGO-R-007 | A receipt number must be unique in its series; two receipts never share one number, and one gateway payment is never posted twice (firm rule 5). | Design decision: an event is counted once |
| SEC-NGO-R-008 | A corpus flag must ask for the donor's written direction. Without it the check is at level ask for a reason and states that the sum may be treated as ordinary income. A corpus donation not invested in a permitted mode kept for the corpus must be shown as not meeting the corpus test. [India] | `S-NGO-012` |
| SEC-NGO-R-009 | A receipt by cash or any mode outside `cash.receipt_modes` (account payee instrument, bank clearing, prescribed electronic) that takes a person's total to `cash.receipt_limit` (₹2,00,000) in a day, a transaction or an event must raise a check at level ask for a reason that states the penalty can equal the sum. [India] | `S-NGO-033`, `S-NGO-034` |
| SEC-NGO-R-010 | Where cash on a donation exceeds `donation.cash_deduction_limit` (₹2,000), the receipt and certificate data must mark it as not deductible for the donor, and the user is told at entry (level inform). [India] | `S-NGO-030` |
| SEC-NGO-R-011 | A donation in kind must be recorded with description, quantity or weight, valuation basis and valuer, and must be marked as not deductible for the donor. [India] | `S-NGO-030` |
| SEC-NGO-R-012 | Receipts must print the approval and registration numbers and periods, and must not state that the donor will save tax. [India] | `S-NGO-031`, `S-NGO-032` |
| SEC-NGO-R-013 | The anonymous total must be shown against the higher of `npo.anonymous_floor` and `npo.anonymous_share`, with the exclusions that follow from the objects class and any direction to an institution. It is a report and an inform check, never a limit on receiving. [India] | `S-NGO-009` |
| SEC-NGO-R-014 | Hundi counting must record box, date, denominations, at least two counters and the deposit reference; a count entered by one person is a check at level ask for a reason, and the screen states that offerings are to be counted by at least two people. | Design decision: protects offerings (rule F10) |
| SEC-NGO-R-015 | The difference between a count sheet and the bank credit must stay in a clearing account until explained; it must not be netted against income silently. | Design decision: traceability |
| SEC-NGO-R-016 | Refund or return of a donation must post as a new entry that reduces the same fund and the donor statement data (firm rule 2). | `S-NGO-039` |

### Funds and grants

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-017 | Every income and expense line must carry a fund; a line with none posts to the general fund with an exception. | `S-NGO-068`, `S-NGO-070` |
| SEC-NGO-R-018 | Spending charged to a restricted fund outside its purpose or period, or beyond its balance, must raise a check at level ask for a reason. | Design decision: protects the donor's money (rule F10) |
| SEC-NGO-R-019 | Corpus and investment of corpus must be tracked together; corpus money used for other spending must raise a check at level ask for a reason and start a reinstatement record dated `npo.reinstatement_period` from the end of the tax year of the spending. [India] | `S-NGO-012`, `S-NGO-016` |
| SEC-NGO-R-020 | A grant must hold budget lines, instalments, allowed heads, overhead limit and refund terms; spend beyond a line or limit is a check at level warn. | Design decision: funder terms vary |
| SEC-NGO-R-021 | A grant's accounting method (liability released on spend, or restricted income) must be chosen per grant; a change posts an adjustment entry. | `S-NGO-069` |
| SEC-NGO-R-022 | An asset grant must be released with depreciation where the deferred method is chosen. | `S-NGO-069` |
| SEC-NGO-R-023 | At grant closure the unspent balance must move to refundable or to carry forward by an explicit entry. | Design decision: no silent release |
| SEC-NGO-R-059 | One expense line must be able to be split across grants and funds by amount or percentage, and a shared cost (salary, rent, vehicle) must be able to follow a dated allocation rule with its basis (time sheet, headcount, area). The parts of a line always total the line. A voucher is reported to funders for no more than its amount in total: a utilisation certificate or funder report that would take the sum claimed on one voucher across all funders above the voucher amount is not produced until the split is corrected, because that would count one expense twice (firm rule 5). Each funder report shows the allocated share and the basis. | Design decision: shared costs are the main cause of the same bill being shown to two funders |
| SEC-NGO-R-060 | An advance to staff, a field office or an implementing partner for programme work must be held per person and grant as an advance, aged, and settled against bills. It is not programme expense, grant spend or application until settled. A utilisation certificate or the application report for a period with unsettled advances charged to that grant or year must list them (level inform), and treating an unsettled advance as spend is a check at level ask for a reason. | `S-NGO-014`; Design decision: advances booked as spend overstate utilisation and application |

### Utilisation certificates and funder reports

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-024 | A utilisation certificate must be produced from posted entries, showing opening balance, interest, receipts, spend by head and closing balance, with drill-down to vouchers. | `S-NGO-066` |
| SEC-NGO-R-025 | For a central government grant the GFR 12-A layout must be available, including the interest returned column. [India] | `S-NGO-066` |
| SEC-NGO-R-026 | A certificate issued and later affected by a correction must be flagged as stale and re-issued with a new number. | Design decision: posted history is corrected by new entries |
| SEC-NGO-R-027 | CSR grant reports must show project, spend by head, administrative overhead, surplus and unspent amount. [India] | `S-NGO-064`, `S-NGO-065`, `02-346` |

### Foreign contribution

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-028 | Bank accounts must be typed; a domestic receipt into an FCRA account, or a foreign receipt into a domestic account, must post as recorded by the bank and raise a check at level ask for a reason that states the breach. [India] | `S-NGO-051` |
| SEC-NGO-R-029 | A transfer from an FCRA account to another person or entity must raise a check at level ask for a reason that states that the law prohibits it. [India] | `S-NGO-052` |
| SEC-NGO-R-030 | Interest and other income from FC must be booked to the FC fund. [India] | `S-NGO-049` |
| SEC-NGO-R-031 | Expense heads must be classed as administrative or not under `fcra.admin_heads`; the ratio to the year's receipts must be shown against `fcra.admin_cap` (20%), with a check at level warn when projected above it, stating that going above needs prior approval of the Central Government. [India] | `S-NGO-053`, `S-NGO-054` |
| SEC-NGO-R-032 | A spend of foreign contribution outside India, outside the registered purposes or States or the purpose received, or an investment classed as speculative (shares, mutual funds), must raise a check at level ask for a reason that states the breach. [India] | `S-NGO-055`, `S-NGO-059`, `S-NGO-073`, `S-NGO-074` |
| SEC-NGO-R-033 | The FC-4 pack must give receipts, utilisation, donor details including ultimate donors, assets, investments and the reconciliation to bank statements; a nil pack must be producible. [India] | `S-NGO-056`, `S-NGO-057`, `S-NGO-062` |
| SEC-NGO-R-034 | For prior permission, instalment use must be computed against `fcra.instalment_use` (75%), and the next instalment shown as not released until the government releases it after inquiry. [India] | `S-NGO-061` |
| SEC-NGO-R-035 | FCRA tasks must include FC-4, renewal, FC-6F and the reasonable activity test against `fcra.min_utilisation`. [India] | `S-NGO-050`, `S-NGO-056`, `S-NGO-059`, `S-NGO-060` |
| SEC-NGO-R-036 | Assets bought with FC must be tagged so that the asset register lists them apart. [India] | `S-NGO-049` |

### Income tax

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-037 | The computation must be a report from tagged entries: regular income, corpus exclusion, application paid, deemed application, accumulation, 15% deemed accumulation and specified income, with rates from parameters. [India] | `S-NGO-006`, `S-NGO-007`, `S-NGO-008`, `S-NGO-019` |
| SEC-NGO-R-038 | Unpaid expense must be excluded from application until paid. [India] | `S-NGO-014` |
| SEC-NGO-R-039 | Payments to a person in a day above `expense.cash_limit` by any mode other than a specified banking or online mode must raise a check at level warn and be excluded from application in the report, unless a prescribed exception is recorded. [India] | `S-NGO-014` |
| SEC-NGO-R-040 | Tax not deducted, or not paid by the return due date, on a payment to a resident must reduce application by `npo.tds_disallowance` of the sum, and restore that share once, in the year the tax is paid. [India] | `S-NGO-014` |
| SEC-NGO-R-041 | A donation paid to another registered NPO must count at `npo.interorg_application` (85%), and a corpus donation to one at nil. [India] | `S-NGO-015` |
| SEC-NGO-R-042 | Each accumulation must keep amount, year, purpose, period, filing reference, investment and use; use for another purpose, lapse or payment to another registered body must show in specified income. [India] | `S-NGO-010`, `S-NGO-018` |
| SEC-NGO-R-043 | Depreciation on an asset whose cost was counted as application must be excluded from application. [India] | `S-NGO-016` |
| SEC-NGO-R-044 | A payment or benefit to a related person must be tagged and reported; it is a check at level ask for a reason by default, which the entity may raise to ask for approval, stating that an unreasonable benefit is specified income. Where approval is set, the related person or the user who raised the payment cannot be its only approver. [India] | `S-NGO-026`, `S-NGO-010` |
| SEC-NGO-R-045 | Commercial activity must be a separate segment with its own books view; for a public utility body receipts must be shown against `npo.gpu_commercial_cap`, with the check stating the tax effect of a breach. [India] | `S-NGO-020`, `S-NGO-021`, `S-NGO-023` |
| SEC-NGO-R-046 | Deadlines for Form 112, the return, Form 113, Form 114 and the accumulation and deemed application filings must be calendar tasks from parameters. [India] | `S-NGO-017`, `S-NGO-018`, `S-NGO-037`, `S-NGO-038`, `S-NGO-039` |
| SEC-NGO-R-047 | Form 113 data must aggregate donations of the same kind per donor for the year and split joint donations by stated share, else equally. [India] | `S-NGO-039` |
| SEC-NGO-R-048 | A filing is marked filed only with the acknowledgement from the portal (firm rule 4). [India] | Design decision: an outside answer is not invented |
| SEC-NGO-R-056 | In the computation each rupee counts once: spending funded from corpus, loans, accumulated or deemed accumulated income, specified income or an earlier deemed application is not application again; a reinstatement or repayment counts only up to the amount spent and not yet counted; one amount is not taxed both as specified income and within taxable regular income. Each exclusion shows its link to the earlier amount. [India] | `S-NGO-016`, `S-NGO-017`; firm rule 5 |
| SEC-NGO-R-057 | Each item received in kind and each asset bought must record its investment-mode class; an asset outside permitted modes must raise a task before `npo.conversion_window` ends, stating that its market value becomes specified income. [India] | `S-NGO-072` |
| SEC-NGO-R-058 | A CSR grant acceptance must test the recorded implementing-agency eligibility and raise a check at level ask for a reason where a fact is missing. [India] | `S-NGO-075` |

### GST and bookings

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-049 | A room, hall or shop booking on religious precincts must apply the exemption only where the place is meant for the general public, the owner or manager is a qualifying registered or notified body and the charge is within `gst.religious_rent_limits`; the tax engine decides each line. [India] | `S-NGO-043` |
| SEC-NGO-R-050 | The exemption for charitable activities must apply only where the entity holds the 12AA or 12AB registration (or its successor as the rule pack maps it) and the supply is mapped to a listed activity; otherwise the normal rate applies with an exception for review. A body first registered under section 332 gets the exemption with a warning that the notification text is unchanged. [India] | `S-NGO-041`, `S-NGO-042`, `S-LIT-048` |
| SEC-NGO-R-051 | A receipt flagged as sponsorship or advertising must be treated as a supply for review; a name acknowledgement must not. [India] | `S-NGO-046` |
| SEC-NGO-R-052 | Prasadam and listed puja items must take the exempt class from the rule pack. [India] | `S-NGO-047` |

### Valuables, audit and access

| Id | Requirement | Basis |
|---|---|---|
| SEC-NGO-R-053 | Gold, silver and other valuables must have a weight and custody ledger reconciled to the accounts; a count difference posts as an adjustment at level ask for a reason, with approval by a second person where the entity sets it. | Design decision: trust property |
| SEC-NGO-R-054 | Books and documents must be retained for at least `npo.retention_years` (six) from the end of the tax year, longer where a case is reopened. [India] | `S-NGO-040`, `S-LIT-023` |
| SEC-NGO-R-055 | The entity must be able to set, as separation of duties, that the person who counts or receives cash does not approve the reconciliation. | Design decision: access rights stay firm |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | A foreign passport holder gives cash at the hundi | The giver is unknown: book as anonymous domestic. If identified as a foreign source, move to FC review; the check is ask for a reason. Do not guess the source. |
| 2 | A non-resident Indian donates from an overseas account | Ask for citizenship and keep a passport copy or declaration. An Indian citizen's gift from personal savings through a bank is domestic; one from a foreign citizen or Overseas Citizen of India is FC `S-LIT-055`. Until the answer is recorded the item waits in the holding place with an exception. |
| 3 | Domestic donor's cheque is deposited into the FCRA account by mistake | Record what the bank shows: Dr FCRA bank, Cr holding place. Transfer out: Dr domestic bank, Cr FCRA bank. Then recognise the gift once: Dr holding place, Cr donation income. Check at ask for a reason throughout. |
| 4 | A donor asks to change a general gift to corpus after year end | A direction must accompany the gift. A later letter is recorded; reclassification is a new entry with check ask for a reason, and filed statements are corrected. |
| 5 | A hundi holds foreign currency notes | Log currency and count, value at the bank's rate on deposit. The FC position is flagged for review; posting does not wait. |
| 6 | A donation of ₹2,50,000 in cash for one wedding ceremony | Ask for a reason, showing the section 186 penalty; the receipt prints if the user goes on; the exception list shows it. |
| 7 | Cheque dishonoured after the Form 114 was issued | Reverse by new entry, correct the donor statement and re-issue the certificate. |
| 8 | A grant is received in March, spent in April | It stays a liability; for the tax computation a grant that is a voluntary contribution may count as income of the year received (confirm with the auditor), so deemed application or accumulation may be needed `S-NGO-017`. |
| 9 | FC administrative share reaches 23% in February | Warn with the figure; spending still posts. Trustees may seek approval. |
| 10 | Renovation gift for a notified temple, part spent on salaries | If renovation corpus treatment was chosen, warn that the condition is breached and show the specified income effect `S-NGO-013`, `S-NGO-010`. |
| 11 | Hall let at ₹9,000 a day, plus separate catering and decoration | The hall line is tested against the limit; other supplies are separate lines at their own rates. Whether they form one composite supply is a review item. |
| 12 | Registration renewal missed | Keep posting; show the accreted tax risk and condonation route; stop printing expired numbers unless the user goes on with a reason `S-NGO-025`. |
| 13 | Building bought from accumulation, later depreciation claimed | Depreciation stays in the books, but not in application `S-NGO-016`. |
| 14 | A trustee's firm supplies materials | Tag as related person, attach comparison, warn or ask for approval `S-NGO-026`. |
| 15 | Trust sends FC money to a partner NGO to run a project | Ask for a reason with the legal bar shown `S-NGO-052`. A payment to a vendor for services is not a transfer, but is flagged for review. |
| 16 | A temple sells packaged sweets by post under its own brand | Do not assume the prasadam exemption; mark for classification review `S-NGO-047`. |
| 17 | Gold offering is melted at a refinery | Move from valuables to bullion in transit, then record recovered weight; loss posts as a melting loss with approval. |

## Not verified and open questions

- No GST notification or circular was found that updates the exemption entry naming sections 12AA and 12AB for a body registered under section 332 of the 2025 Act (needs adviser).
- Which return line carries each kind of exempt, non-GST and non-supply receipt is a default mapping that the accountant should confirm (needs adviser).
- Whether the Ministry has moved the FC-4 date of 31 December 2026 can be seen only on the FCRA portal, and no extension was found on 28 December 2026 (needs live access).
- Trust, endowment and temple administration laws outside the Gujarat example are held as State parameters and were not read (State-specific).
- Audit forms and dates under State society and trust laws are held as State parameters and were not read (State-specific).

## Verification

Independently checked on 27 December 2026. All 71 claims were re-opened: 58 confirmed, 13 corrected, 0 unconfirmed. Four claims were added (`S-NGO-072` to `S-NGO-075`). Many confirmations rest on third-party copies of official texts.

Corrections that change a figure, period or condition:

- `S-NGO-003`, `S-NGO-028`: a provisional holder that has started activities applies within six months of starting.
- `S-NGO-016`: the five years run from the end of the year the money was spent.
- `S-NGO-017`: two different periods for applying deemed application.
- `S-NGO-014`: the limit applies to all modes outside specified banking or online; unpaid tax also disallows 30%.
- `S-NGO-010`, `S-NGO-023`, `S-NGO-027`: missing heads of specified income, breach case and approval conditions.
- `S-NGO-043`: the religious rent exemption also needs a public religious place and a qualifying owner or manager.
- `S-NGO-048`, `S-NGO-056`, `S-NGO-061`: registration wording, nil-return enclosures and a field inquiry before instalments.
- `S-NGO-071`: Gujarat lease sanction applies only beyond ten or three years.

Also fixed on the page: an incomplete entry in edge case 3, and requirement `SEC-NGO-R-056` to stop double counting.

Reviewed on 28 December 2026: one claim added (`S-NGO-076`) after opening the notified Income-tax Rules, 2026. Source quality to keep in mind: the 2025 Act was read in a hosted copy; the FCRA Amendment Rules, 2026 in professional notes, not the gazette; the FCRA Rules in a compilation to September 2019, and secondary reports say the quarterly website disclosure ended in July 2022, so the pack has no such task; the 2010 FCRA Act with its 2020 amendment, not a consolidated text; the CSR rules through a secondary site, using the version in force from September 2022. The CSR-recipient, investment and renovation points rest on compiled copies.

## Sources

Primary:

- [Income-tax Rules, 2026, as notified on 20 March 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [Ministry FAQ on foreign contribution, reproduced](https://taxguru.in/corporate-law/frequently-asked-questions-faqs-fcra.html)
- [Foreign Contribution (Regulation) Act, 2010](https://bombayhighcourt.gov.in/bhc/libweb/legislation/actc/2010.42.pdf)
- [Foreign Contribution (Regulation) Amendment Act, 2020 (gazette copy)](https://prsindia.org/files/bills_acts/acts_parliament/2020/Foreign%20Contribution%20(Regulation)%20Amendment%20Act,%202020.pdf)
- [CBIC Circular 116/35/2019-GST](https://cbic-gst.gov.in/pdf/circular-cgst-116.pdf)
- [Notification 10/2025-Central Tax (Rate), copy](https://cdn.taxo.online/wp-content/uploads/2025/09/NN-10-2025_CT_R.pdf)

Secondary (including third-party copies of official texts):

- [Income-tax Act, 2025](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [Rule 187](https://taxcode.in/rule-187-of-income-tax-rules-2026/), [Rule 188](https://taxcode.in/rule-188-of-income-tax-rules-2026/), [Rule 190](https://taxcode.in/rule-190-of-income-tax-rules-2026-furnishing-of-statement-of-particulars-in-respect-of-donation-and-certificate-to-donor-under-section-3541/)
- [Notification 12/2017-CT(R), consolidated](https://gstindiapathway.com/admin/uploads/1253698413S-11-N-12-2017-CT%20(Rate).pdf)
- [Vaish Associates on FCRA Rules 2026](https://www.vaishlaw.com/wp-content/uploads/2026/07/Vaish-Alert-FCRA-Amendment-Rules-2026-Final.pdf), [Public Trusts Act, Gujarat (copy)](https://www.legitquest.com/act/bombay-public-trust-act-1950/48B6), [FCRR 2011 compiled](https://www.developaid.org/wp-content/uploads/2020/09/FCRR-2011-as-amended-16-Sep-2019.pdf), [CNK on FCRA Rules 2026](https://cnkindia.com/wp-content/uploads/2026/06/CNK-Newsflash-FCRA-Amendment-Rules-2026.pdf), [CAP on 2020 changes](https://capindia.in/foreign-contribution-regulation-amendment-rules-2020-further-tightens-the-bolts/), [PRS on the 2026 Bill](https://prsindia.org/billtrack/the-foreign-contribution-regulation-amendment-bill-2026)
- [CSR Rule 4](https://ca2013.com/rule-4-companies-corporate-social-responsibility-rules-2014/), [Rule 7](https://ca2013.com/rule-7-companies-corporate-social-responsibility-rules-2014/)
- [Form GFR 12-A](https://phd.ccras.org.in/static/10.%20Annexure-X%2C%20UC%20(GFR%2012-A).pdf), [NGO Darpan guide](https://sociostory.org/knowledge/ngo-darpan), [ICAI NPO guide](https://www.saoicmai.in/elibrary/technical-guide-on-accounting.pdf)