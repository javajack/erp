---
title: "Clinics, hospitals and diagnostics"
description: "What an accounts system needs for clinics, nursing homes, hospitals, diagnostic centres and dental or eye chains in India."
sidebar:
  order: 4
---

[pack] SEC-HLT requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: inventory], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

## Who this covers

A clinical establishment, for GST, is a hospital, nursing home, clinic, sanatorium or other institution offering diagnosis or treatment, including a diagnostic or investigative unit `S-HLT-001`. TPA means third party administrator, who processes claims for insurers. OPD is out-patient, IPD is in-patient.

| Sub-type | Typical size and structure | Who keeps the books | Accountant involvement |
| --- | --- | --- | --- |
| Single-doctor clinic | Proprietor, one or two assistants | Doctor or receptionist | CA at return and tax time (common practice, not sourced) |
| Polyclinic | Several doctors, own or revenue-share | Front desk plus part-time accountant | Monthly (common practice, not sourced) |
| Nursing home and small hospital | 10 to 100 beds, often a firm, company or trust | In-house accounts and billing desk | Monthly and at year end (common practice, not sourced) |
| Diagnostic lab and imaging centre | Main lab with collection points | Billing staff and accountant | Monthly |
| Dental and eye care chain | Many small branches, consumables and devices | Central accounts | Continuous |
| Trust-run hospital | Trust, society or section 8 company | Accounts office | Audit, donation and trust compliance |

## How money moves

~~~mermaid
flowchart TD
  A[Registration] --> B[Deposit or payment]
  B --> C[Orders and issues]
  C --> D[Discharge or visit bill]
  D --> E[Patient pays]
  D --> F[Insurer or TPA claim]
  D --> G[Government scheme claim]
  F --> H[Settlement and disallowance]
  G --> H
  H --> I[Month end: payouts, reversal, returns]
~~~

| Finance event | Source document | How often | Who |
| --- | --- | --- | --- |
| OPD consultation or test | Bill of supply or receipt | All day | Front desk |
| Admission deposit | Deposit receipt | Daily | Billing desk |
| Interim and final in-patient bill | Bill | Daily | Billing desk |
| Pharmacy sale | Tax invoice | All day | Pharmacy |
| Claim submission and settlement | Claim set, payment advice | Daily to weekly | TPA desk |
| Consultant payout | Share statement | Monthly | Accounts |
| Reference lab charges | Lab's bill | Monthly | Accounts |
| GST reversal, returns, TDS | Working papers | Monthly | Accountant |

## Masters and documents

| Master | Fields beyond the core |
| --- | --- |
| Patient | Hospital number, age, guardian, PAN or Form 97 where needed, payer links, consents |
| Episode | Type, admission and discharge time, bed, room category, treating doctor, payer, pre-authorisation number |
| Service and tariff | Code, department, GST treatment, rate by payer and room class, effective dates |
| Package | Inclusions, exclusions, payer, validity |
| Payer | Insurer, TPA or scheme, TAN, tariff, document list, turnaround parameter |
| Doctor | Relationship type, registration number, PAN, share rules |
| Item | Drug or consumable or implant, HSN, rate, batch and expiry, schedule flags |
| Room | Category, ICU flag, charge per day |

| Document | Must print |
| --- | --- |
| Bill of supply | Supplier and recipient details, serial, date, classification, description, value and signature `01-066` |
| Tax invoice (pharmacy, taxable room) | The rule 46 particulars, including GSTIN and serial up to 16 characters `01-062` |
| Receipt or refund voucher | For advances against taxable supplies `01-065` |
| Discharge bill | Admission number, dates, room class, package and exclusions (design choice) |
| Claim | Pre-authorisation number, approved amounts, discharge summary (design choice) |
| Rate board | Charges for each service and facility, local language and English `S-HLT-016` `S-HLT-018` |

The Union Health Ministry asked States on 12 October 2026 to ensure that rates are prominently displayed `S-HLT-018`.

## Accounting treatment

### Chart of accounts overlay

The overlay adds ledgers under the core groups in /core/chart-of-accounts/. It uses the existing roles for insurer claims billed, pharmacy stock and medical equipment.

| Core group | Sector ledgers |
| --- | --- |
| Income | Out-patient, in-patient, diagnostics, procedures, scheme income (all exempt); room income (taxable); pharmacy sales; canteen and other sales |
| Direct cost | Cost of medicines sold, consumables used, implants, outsourced tests, consultant fees |
| Current assets | Insurer and TPA claims billed, scheme claims billed, patient receivable, medical stock, pharmacy stock, TDS receivable |
| Current liabilities | Patient deposits, consultant payable, TDS payable, output GST, reverse charge payable |
| Expenses | Claim disallowances, scheme deductions, input credit reversed |
| Fixed assets | Medical equipment, furniture, vehicles (ambulance) |
| Funds (trust) | Corpus, restricted funds, donations |

### Stock valuation and revenue timing

Medicines and consumables are valued at cost by batch (design choice: the core weighted average or first-in first-out policy applies). Revenue is recognised when the service is done: per day for bed charges, per procedure, and on discharge for packages. Unbilled services at month end go to accrued income (design choice). Deposits stay in liability until billed. Claims are booked at the approved or package amount and adjusted on settlement.

### Dimensions

Branch, department, doctor, payer, episode and package. Trusts add fund.

### Worked journals

Amounts are illustrations. Rates are the current values of rule-pack parameters.

**J1. Admission deposit of ₹50,000 received**

| Account | Debit | Credit |
| --- | --- | --- |
| Bank | ₹50,000 |  |
| Patient deposits (liability) |  | ₹50,000 |

No income and no tax line. A deposit receipt prints with the admission number. Cash is checked against the limit when the receipt is saved `02-137`; at or over it the system warns, shows the consequence and lets the user save. [decision SWEEP-SEC2-1]

This entry is for a deposit against exempt care, or where the use is not yet known. If the deposit is clearly for a taxable service, such as a cosmetic procedure or a room above the limit, tax falls due on receipt because a service is taxed at the earlier of invoice and payment `S-LGS-104`. The system then issues a receipt voucher and posts output tax out of the amount received.

**J2. Discharge bill of ₹1,80,000: insurer approves ₹1,60,000, deposit covers ₹20,000**

| Account | Debit | Credit |
| --- | --- | --- |
| Patient deposits (liability) | ₹20,000 |  |
| Insurer and TPA claims billed | ₹1,60,000 |  |
| Healthcare income: in-patient (exempt) |  | ₹1,80,000 |

The whole bill is one exempt healthcare supply, including medicines, food and doctors' share `S-HLT-003` `S-HLT-005` `S-HLT-006`. The unused ₹30,000 of the deposit stays in liability until refunded (J3).

**J3. Unused deposit refunded**

| Account | Debit | Credit |
| --- | --- | --- |
| Patient deposits (liability) | ₹30,000 |  |
| Bank |  | ₹30,000 |

Refund goes to the depositor by the original mode where possible. A refund voucher prints against the receipt.

**J4. TPA settles: ₹1,52,000 allowed of ₹1,60,000, tax deducted 10%**

| Account | Debit | Credit |
| --- | --- | --- |
| Bank | ₹1,36,800 |  |
| TDS receivable | ₹15,200 |  |
| Patient receivable | ₹3,000 |  |
| Claim disallowances written off | ₹5,000 |  |
| Insurer and TPA claims billed |  | ₹1,60,000 |

TPAs deduct tax as professional fees `S-HLT-023`; the 10% is the current value of the professional-fee rate parameter `02-040`. The hospital splits the ₹8,000 shortfall into patient-payable (₹3,000) and written off (₹5,000), each with a reason code.

**J5. Private room at ₹8,000 a day for three days, billed to patient**

| Account | Debit | Credit |
| --- | --- | --- |
| Patient receivable | ₹25,200 |  |
| Room income (taxable) |  | ₹24,000 |
| Output CGST 2.5% |  | ₹600 |
| Output SGST 2.5% |  | ₹600 |

The room is above the ₹5,000 limit, so the whole room charge is taxed at 5% with no input credit `S-HLT-007` `S-HLT-008`. The rest of the package stays exempt. A tax invoice (or invoice-cum-bill of supply) shows both.

**J6. Walk-in out-patient pharmacy sale of ₹2,100 including 5% GST, cost ₹1,500**

| Account | Debit | Credit |
| --- | --- | --- |
| Cash | ₹2,100 |  |
| Pharmacy sales (taxable) |  | ₹2,000 |
| Output CGST 2.5% |  | ₹50 |
| Output SGST 2.5% |  | ₹50 |
| Cost of medicines sold | ₹1,500 |  |
| Pharmacy stock |  | ₹1,500 |

Out-patient and take-home medicine is a supply of goods `S-HLT-009` `S-HLT-010`; 5% is the general medicine rate from 22 September 2025 `S-HLT-037`. The rate comes from the item, not from this journal.

**J7. Consumables of ₹6,000 issued to a ward for an admitted patient**

| Account | Debit | Credit |
| --- | --- | --- |
| Medical consumables used (in-patient cost) | ₹6,000 |  |
| Medical stock |  | ₹6,000 |

No separate tax invoice for consumables inside a package. The issue is still posted to the patient's episode for costing.

**J8. Visiting consultant's share of ₹7,500 on a ₹10,000 fee billed by the hospital**

| Account | Debit | Credit |
| --- | --- | --- |
| Consultant professional fees | ₹7,500 |  |
| Consultant payable |  | ₹6,750 |
| TDS payable: professional fees |  | ₹750 |

The hospital's ₹10,000 is exempt income including the share `S-HLT-005`. Deduction shown assumes the ₹50,000 yearly threshold is already crossed `02-040`.

**J9. Test sent to a reference laboratory, billed to us at ₹700**

| Account | Debit | Credit |
| --- | --- | --- |
| Outsourced test charges | ₹700 |  |
| Trade payables: reference laboratory |  | ₹700 |

The patient bill (say ₹1,200) sits in diagnostic income. No GST applies where the outsourced test is itself healthcare. Income tax is deducted once the yearly threshold is crossed: the default is professional fee, with a warning because contracts vary (see Not verified).

**J10. PM-JAY package of ₹40,000 claimed on discharge**

| Account | Debit | Credit |
| --- | --- | --- |
| Government scheme claims billed | ₹40,000 |  |
| Healthcare income: scheme (exempt) |  | ₹40,000 |

Income is recorded at the approved package rate on discharge, not on payment. The claim carries the pre-authorisation number.

**J11. Scheme pays ₹36,000 and deducts ₹4,000 on audit**

| Account | Debit | Credit |
| --- | --- | --- |
| Bank | ₹36,000 |  |
| Scheme deductions written off | ₹4,000 |  |
| Government scheme claims billed |  | ₹40,000 |

A deduction under appeal stays in a disputed bucket instead of being written off. Any tax deducted in the payment advice is posted to TDS receivable.

**J12. Monthly rule 42 reversal: common credit ₹18,000, exempt turnover 90%**

| Account | Debit | Credit |
| --- | --- | --- |
| Input tax credit reversed (expense) | ₹16,200 |  |
| Input CGST |  | ₹8,100 |
| Input SGST |  | ₹8,100 |

Simplified illustration of D1 = E/F x C2 with no non-business use `01-228` `01-229` `S-HLT-031`. The year-end true-up is a further entry.

**J13. Advocate fee ₹20,000 under reverse charge at a registered hospital that uses it only for exempt healthcare**

| Account | Debit | Credit |
| --- | --- | --- |
| Legal and professional charges | ₹23,600 |  |
| Payable to advocate |  | ₹20,000 |
| RCM CGST payable |  | ₹1,800 |
| RCM SGST payable |  | ₹1,800 |

The tax is paid in cash and becomes cost because no taxable supply uses the service `S-HLT-011`. The 18% is a rate parameter. The journal assumes the hospital holds a GST registration (for its pharmacy or taxable rooms, say). For an unregistered hospital with only exempt supplies the point is unsettled: by default no reverse charge is posted, and the amount at stake is shown (see Reverse charge below).

## GST

### What is exempt and what is not

| Supply | Treatment | Basis |
| --- | --- | --- |
| Healthcare by a clinical establishment, medical practitioner or para-medics | Exempt | `S-HLT-003` |
| Consultants and senior doctors hired by hospitals, employee or not | Exempt | `S-HLT-004` |
| Full patient charge including hospital's retained share | Exempt | `S-HLT-005` |
| Food to in-patients on medical advice | Part of exempt healthcare | `S-HLT-006` |
| Food to out-patients, attendants, visitors | Taxable | `S-HLT-006` |
| Non-ICU room above ₹5,000 a day | 5% without input credit | `S-HLT-007` `S-HLT-008` |
| Hair transplant, cosmetic or plastic surgery (not restorative) | Outside the healthcare definition, so taxed at 18%. Ask whether the procedure restores the body after defect, injury or trauma before exempting it | `S-HLT-002` `S-LGS-113` |
| Out-patient, walk-in and take-home medicine | Taxable supply of goods | `S-HLT-009` `S-HLT-010` |
| Canteen food to doctors and staff from the hospital's own canteen | May be taxable even if free; not taxed where it is a perquisite under the employment contract | `S-HLT-029` `S-HLT-041` |

The health care definition includes diagnosis, treatment, care and patient transport `S-HLT-002`. Medicines, implants and consumables used in in-patient treatment are treated as part of the composite healthcare supply in advance rulings and professional guidance `S-HLT-009` `S-HLT-010`; an advance ruling binds only its applicant.

### Rate parameters

| Rule-pack parameter | Current value | Claim |
| --- | --- | --- |
| Room-charge threshold per day | ₹5,000 | `S-HLT-007` |
| Taxable room rate, no credit | 5% total | `S-HLT-008` |
| General medicine rate (from 22 Sep 2025) | 5%, some drugs nil | `S-HLT-037` |
| Medical apparatus and devices purchase rate | 5% for many items | `S-HLT-038` |
| Cosmetic service, not restorative | 18% | `S-LGS-113` |
| Canteen or restaurant food | 5%, no credit except input service in the same line of business from 1 November 2026 | `S-LGS-021` |

The exemption entries for health care read the same after the notifications of September 2025 and October 2026 `S-LGS-089`. A franchise fee received is an ordinary taxable service at 18% (parameter).

### Registration and composition

A person supplying only exempt or non-taxable goods or services is not liable to register `S-HLT-030`. Once there is pharmacy, taxable room or cosmetic turnover, the ordinary thresholds and compulsory-registration rules apply `01-003`. Composition is not the default. A supplier outside the ordinary scheme may pay 6% only if turnover is at most ₹50 lakh and it makes no inter-State supply and no supply through an operator that collects tax `S-LGS-103`. The system offers it only when these are met, and the accountant confirms it.

### Reverse charge

For a registered hospital, exempt status does not remove reverse charge. Advocate, director, specified transport and other notified services are tested; the tax is paid in cash and credit is tested separately `S-HLT-011`.

For an unregistered hospital with only exempt supplies the law points two ways. One section says such a person need not register `S-LGS-025` `S-HLT-030`. Another requires registration of anyone who must pay reverse charge, but overrides only the turnover section `S-LGS-026`. Rulings differ. Default: post no reverse charge, show the amount at stake for the year, warn that registration may be required, ask for the adviser's decision once and store it.

### Input tax credit

- Credit for exclusively exempt use is not available; credit for common use is apportioned `S-HLT-031`.
- Inputs and input services follow rule 42, with yearly true-up `01-228` `01-229`. Common capital goods follow rule 43 over five years `01-230`.
- Section 17(5) blocks items such as food, catering, health services, and life and health insurance, subject to stated exceptions `01-215`.
- Where the hospital outsources canteen food, the caterer charges tax and the hospital gets no credit `S-HLT-029`.

The 57th GST Council (8 October 2026) recommended removing some section 17(5) blocks. Parliament approved the bill on 28 December 2026 with a proposed start of 1 April 2027; assent was not found `S-LGS-058`. [core] The tax engine keeps the current list and holds the change as a dated pending entry.

### Special documents, place of supply and returns

- Exempt sales use a bill of supply; advances on taxable supplies use a receipt voucher `01-065`.
- Health services are placed where they are performed; other services to an unregistered person follow the address on record `S-LGS-114`. Exempt care uses the clinic's State. For a taxable tele-service to an unregistered patient the system records the address and warns (see Not verified).
- Health care stays exempt when an employer pays for its staff. Lodging, travel or wellness sold with it is taxed on its own terms.
- GSTR-1 nil and exempt supplies go to Table 8 and map to GSTR-3B 3.1(c) `01-388`. Reversals under rules 38, 42, 43 and section 17(5) go to 4(B)(1) `01-154`.

## Income tax and other levies

| Item | Rule | Claim |
| --- | --- | --- |
| Professional fees (consultants) | 10% above ₹50,000 a year; old section 194J, now section 393(1) | `02-040` |
| Contract work (housekeeping, security) | 1% individual or HUF, 2% others; ₹30,000 single, ₹1 lakh yearly; old 194C | `02-038` |
| Salaried doctors and staff | Salary deduction under section 392 (old 192) | `02-017` |
| TPA settlements received | Tax deducted as professional fees under old section 194J | `S-HLT-023` |
| Benefits and perquisites received or given | 10% above ₹20,000; old 194R | `02-045` |
| Presumptive scheme for doctors | Receipts up to ₹50 lakh, or ₹75 lakh if cash is at most 5%; 50% deemed income | `02-128` |
| Audit for profession | Gross receipts above ₹50 lakh | `02-131` |
| Cash receipt limit | ₹2 lakh or more per person per day, transaction or event must not be in cash (old 269ST) | `02-137` `11-093` |
| Cash expense | Non-qualifying payments above ₹10,000 per payee per day disallowed | `02-139` |
| Loans and deposits in cash | Test at ₹20,000; old 269SS and 269T | `02-138` `11-094` `11-095` |
| PAN quoting | Above ₹2 lakh per transaction for goods or services | `S-HLT-012` |

Medicine is a listed profession for books `02-278`. The books rule lists a daily case register in Form 25 and stock of medicines, drugs and consumables for medical professionals `02-319` `02-317`.

### Trust-run hospitals

Under the Income-tax Act, 2025, registered non-profit organisations are covered by sections 332 to 355, and at least 85% of regular income is to be applied or accumulated `S-HLT-026` `S-HLT-046`. A donation to another registered organisation counts as application at 85% of the amount `S-HLT-046`. Anonymous donations above ₹1 lakh or 5% of total donations, whichever is higher, are taxed at 30% `S-HLT-027` `S-LIT-021`. The taxed part is left out of the donations that must be applied and is listed apart in the audit report, Form 112 `S-LIT-022`. An existing registration under the old Act carries over `S-LIT-020`. GST exemption for healthcare does not depend on the hospital being charitable `S-HLT-003`.

### State and local levies

Trade licence, professional tax and similar levies vary by State and municipality. [core] Rule packs carry them as State parameters (not verified).

## Licences, registers and regulators

| Licence or register | Detail | Claim |
| --- | --- | --- |
| Clinical establishment registration | The 2010 Act is adopted by 12 States and seven Union territories; others have their own law | `S-HLT-036` |
| Rate display and electronic records | Required under the Central rules where they apply | `S-HLT-016` `S-HLT-017` |
| Drug sale licence | A doctor supplying own patients without an open shop is exempt from sale licensing under Schedule K, with purchase records; a pharmacy selling to others needs a licence | `S-HLT-032` |
| PNDT registration, records, monthly report | Records two years; report by 5th of next month | `S-HLT-019` `S-HLT-020` |
| AERB (X-ray, CT) | Units registered on e-LORA; licences typically five years | `S-HLT-035` |
| Bio-medical waste | Records five years; annual report by 30 June | `S-HLT-021` `S-HLT-022` |
| Essential narcotic drugs | Form 3E and 3H, two years; Form 3-I by 31 March | `S-HLT-033` |
| In-patient medical records | Three years | `S-HLT-013` |
| GST books | 72 months from annual return due date | `S-HLT-039` |
| Company books (if a company) | Eight financial years | `02-152` |

Children's health data: the parental-consent exemption for clinical establishments is limited to health services needed to protect the child, and applies from 13 May 2027 `S-HLT-034`.

Referral commission: a physician may not give or take gifts or commission for referring patients or specimens, or split fees `S-HLT-014` `S-HLT-015`. The regulation cited is of 2002; the National Medical Commission regulations of 2023 are in abeyance, so it continues to apply `S-HLT-040`.

## Branches, chains and franchises

See /multi-entity/patterns/. Each branch has its own tariffs, licences, cash counters and stock. Registration is to be assessed State by State. Collection centres and franchise labs need a clear rule on who bills the patient, because that decides the exempt supply and the share payable. A franchise royalty or management fee is taxed at 18% by default (`01-276`); the accountant classifies each agreement.

## Reports

| Report | Question it answers | How often |
| --- | --- | --- |
| Daily collection by counter and mode | Does cash tie to receipts? | Daily |
| Unsettled deposits | Whom do we owe a refund or a bill? | Daily |
| Claim ageing by payer | Which claims are late against turnaround? | Weekly |
| Disallowance by reason and department | What should we fix? | Monthly |
| Doctor share statement | What is payable and why? | Monthly |
| Department margin | Which departments earn? | Monthly |
| Exempt versus taxable turnover and reversal working | Is credit correct? | Monthly |
| TDS receivable against tax statement | Is any credit missing? | Quarterly |
| Outsourced tests not billed | Are we paying for unbilled work? | Monthly |
| Licence expiry | What lapses soon? | Monthly |
| Fund and application statement (trust) | Has 85% been applied? | Quarterly and yearly |

## Pain points and tools in use today

- Claim turnaround is defined (one hour and three hours for cashless decisions; 15 and 30 days for PM-JAY payment) but has to be tracked by the hospital `S-HLT-025` `S-HLT-024`.
- Practo Ray offers a payment report that links receipts to invoices and lists unsettled advances `08-087` `08-088`.
- Bahmni, open-source hospital software, uses Odoo for billing and accounting with billing heads and batch choice at billing `08-102` `08-103` `08-104`.
- Indian vendors market cashless claim exchange through NHCX `S-HLT-028`.
- Common practice, not sourced: many small clinics run billing in one tool and keep books separately in Tally.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
| --- | --- | --- | --- |
| Ledger, GST engine, TDS, vouchers | [core] | Standard settings | Day one |
| Patient, episode, tariff and package masters | [core] · sector configuration | Master fields | Day one |
| Deposit and refund posting | [core] · sector configuration | Account bindings | Day one |
| Exempt and taxable rules, room threshold | [core] · India statutory pack, sector configuration | Rule references | Day one |
| Rule 42 and 43 working | [core] · India statutory pack, sector configuration | Report | Day one |
| Claims and settlement | [core] [Settlement matching](/core/external-subledgers/#settlement-matching) · sector configuration | Register and Review template | Day one |
| Pharmacy and consumables stock | [module: inventory] | Configuration | Day one |
| Consultant share and TDS | [core] [module: payroll and HR] · sector configuration | Account bindings and report | Next |
| Outsourced test matching | [core] · sector configuration | Report | Next |
| Licence register and alerts | [core] · sector configuration | Register | Next |
| Trust fund tagging | [core] | Dimension and report | Next |
| NHCX and clinical system integration | [core] · sector configuration | File map | Later |
| Agent skill to chase claims and explain disallowances | [core] · sector configuration | Job template | Later |

Clinical records themselves (orders, notes, results) belong to a clinical system; [core] the [feed inbox](/core/external-subledgers/) receives billable events from it, and the document service raises the bills [decision OPUS-17].

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Registration and patient master

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-001 | The system must hold one patient record per person across visits and branches of the same legal entity, with a unique hospital number that is never reused. | Design decision: episode, dues and records hang on it |
| SEC-HLT-R-002 | Each visit or admission must be an episode with type (out-patient, in-patient, day-care, emergency, diagnostic, pharmacy walk-in), and every charge line should carry the episode id. A line without one is accepted and raised as an exception until an episode is set. [decision SWEEP-SEC2-51] | Design decision: the tax treatment differs by episode type |
| SEC-HLT-R-003 | Each episode must record the payer (self, insurer through TPA, insurer direct, government scheme, corporate, trust charity) and a change of payer must keep the earlier value in history. | Design decision: receivables and tariffs follow the payer |
| SEC-HLT-R-004 | [India] For a single transaction above the PAN threshold parameter (currently ₹2,00,000) the system must check at level warn that PAN or a Form 97 declaration is captured, showing what the law expects. The receipt can close without it and stays on the exception list until it is captured. [decision SWEEP-SEC2-2] | `S-HLT-012` |
| SEC-HLT-R-005 | For a child patient the system must record the parent or guardian and keep non-health uses of the child’s data behind a separate consent. | `S-HLT-034` and Design decision: the narrow exemption should not be stretched |

### Tariffs, packages and billing

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-006 | Tariffs must be versioned by effective date, payer and room category, and a bill must use the version in force on the service date. | Design decision: rates change and old bills must reprint unchanged |
| SEC-HLT-R-007 | A package must list what it includes and excludes, and the bill must show excluded items as separate lines. | Design decision: disputes with payers turn on inclusions |
| SEC-HLT-R-008 | [India] Every service item must carry a GST treatment (exempt healthcare, taxable room, taxable service, goods), taken from a rule pack by default. A user with the permission may change it on a bill; the change is a check at level warn that shows the effect on tax and returns. [decision SWEEP-SEC2-3] | `S-HLT-003` `S-HLT-007` |
| SEC-HLT-R-009 | [India] The system must treat hair transplant or cosmetic or plastic surgery as taxable by default. Marking it exempt without a recorded restorative or reconstructive ground (congenital defect, developmental abnormality, injury or trauma) is a check at level warn. [decision SWEEP-SEC2-4] | `S-HLT-002` |
| SEC-HLT-R-010 | [India] When a non-ICU room’s charge per day exceeds the room threshold parameter (currently ₹5,000), the system must tax the whole room charge for that day at the room rate parameter and take no input credit on that supply by default; claiming it is a check at level warn. ICU, CCU, ICCU and NICU are excluded. [decision SWEEP-SEC2-5] | `S-HLT-007` `S-HLT-008` |
| SEC-HLT-R-011 | [India] A bill with only exempt lines must print as a bill of supply; a bill with taxable lines must show tax for those lines and, where mixed, print as an invoice-cum-bill of supply. | `01-065` `01-066` |
| SEC-HLT-R-012 | The bill must round each tax head to the nearest paisa and the payable total to the nearest rupee, showing the round-off as its own line. | Design decision: round-off must be visible and posted |
| SEC-HLT-R-013 | A final bill must be immutable; corrections must be by credit or debit note that refers to it. | Design decision: audit trail |
| SEC-HLT-R-057 | Before a discharge or visit bill is made final the system must list every order, test, procedure and stock issue on the episode that is neither on the bill nor covered by the package. Finalising with items on the list is a check at level warn; each item left off is recorded with user and reason and shown on a daily report of unbilled services by department. | Design decision: services done and never billed are the largest quiet loss in a hospital |
| SEC-HLT-R-014 | The published rate list must be printable in the local language and English from the same tariff master that bills. | `S-HLT-016` `S-HLT-018` |

### Deposits, receipts and cash

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-015 | Deposits must post to a liability per patient episode and reach income through a bill. Moving a deposit to income any other way is a check at level ask for a reason by default. The screen states in plain words that the deposit is the patient’s money until it is billed. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-61] | Design decision: unearned money is not revenue |
| SEC-HLT-R-016 | The system must list unsettled deposits by age, and a discharged episode with a balance must appear on the list the same day. | Design decision: refunds are otherwise forgotten |
| SEC-HLT-R-017 | [India] The system must check at level warn a cash receipt that takes receipts from one person in a day, on a single transaction, or for one admission or event to the cash limit parameter (currently ₹2,00,000 or more), counting all counters and branches of the entity. The warning shows the consequence in law. [decision SWEEP-SEC2-1] | `02-137` |
| SEC-HLT-R-018 | [India] A cash deposit or refund at or above the cash loan and deposit limit parameter (currently ₹20,000) is a check at level warn. It posts as a patient deposit or its refund, and an exception asks the accountant to classify it. [decision SWEEP-SEC2-6] | `02-138` and Design decision: a patient deposit is treated as an advance for care, neither a loan nor a specified sum; the accountant confirms |
| SEC-HLT-R-019 | A refund must refer to the original receipt and print a voucher. Above an entity-set amount it is a check at level ask for a reason; approval by a second user is an option the entity may set. [decision SWEEP-SEC2-7] | Design decision: refunds are a common leak |
| SEC-HLT-R-020 | Daily cash, card and UPI collections must be reconciled per counter and shift. Closing the day before that is a check at level warn and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason of [decision SWEEP-SEC2-8]. | Design decision: standard cash control |
| SEC-HLT-R-056 | A discount or concession on a bill, and a credit note or cancellation of a bill against which money was already received, is a check at level warn by default, with room for a reason code and the name of the person who authorised it, and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason. Approval by a second user above an entity-set amount or percentage is an option the entity may set. A daily report must list discounts, cancellations, credit notes and refunds by user, counter and authoriser, next to the cash collected by that user. | Design decision: a bill discounted or cancelled after cash is taken is the usual way counter cash is stolen |

### Insurance, TPA and scheme claims

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-021 | A claim is tracked through pre-authorisation, enhancement, final approval, submission, query, approval, payment and appeal states with a date on each. Skipping a state or taking one out of order is a check at level warn. [decision SWEEP-SEC2-9] | Design decision: ageing needs dated states |
| SEC-HLT-R-022 | The system must time each cashless request and discharge approval and show those past the one-hour and three-hour parameters. | `S-HLT-025` |
| SEC-HLT-R-023 | On discharge the approved amount must move to the payer’s receivable and only the patient-payable part to the patient. | Design decision: two debtors, two follow-ups |
| SEC-HLT-R-024 | A settlement must be posted line by line against claims, splitting paid, tax deducted, patient-recoverable, written off and disputed. Closing it with an unexplained amount is a check at level ask for a reason; that amount posts to the unassigned postings account with an exception. [decision SWEEP-SEC2-10] | Design decision: lump-sum posting hides disallowances |
| SEC-HLT-R-025 | [India] Tax deducted by a TPA or insurer must post to a TDS receivable with the deductor’s TAN and be matched with the annual tax statement. | `S-HLT-023` and Design decision: credit is lost if unmatched |
| SEC-HLT-R-026 | Each disallowance must carry a reason code and the department responsible. | Design decision: recurring reasons are fixable |
| SEC-HLT-R-027 | Scheme claims must age against a turnaround parameter (currently 15 days in-State and 30 days for portability under AB PM-JAY), configurable per State scheme. | `S-HLT-024` |
| SEC-HLT-R-028 | A claim document set (bill, discharge summary, investigations, approvals) must be assembled from the episode and keep what was sent. | Design decision: queries refer to the submitted version |
| SEC-HLT-R-029 | The system should exchange claims through NHCX where the payer supports it, and must keep a manual route. | `S-HLT-028` and Design decision: payer readiness varies |

### Doctors, referrals and outsourced work

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-030 | A doctor master must record whether the person is an employee, a retained professional or a visiting consultant, with PAN and share terms by service and effective date. | Design decision: salary and professional fee are taxed differently |
| SEC-HLT-R-031 | Consultant shares must be computed from billed or collected amounts as the agreement says, with a statement per doctor that reverses when a bill is credited. Where the agreement says the doctor shares in payer disallowances, the statement must also reduce the share by the disallowed part of that bill when the settlement is posted, and show the claim it came from. | `S-HLT-005` and Design decision: payout disputes need line evidence |
| SEC-HLT-R-032 | [India] Tax deduction on professional fees must use the rate and yearly threshold parameters (currently 10% and ₹50,000) with a PAN-wise running total, and salaried doctors must go through payroll. | `02-040` `02-017` |
| SEC-HLT-R-033 | [India] A payout set up as a commission for referring a patient or specimen, or made to a payee flagged as a referrer only, is a check at level ask for a reason by default. The screen states in plain words what the conduct regulation forbids. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-11] | `S-HLT-014` `S-HLT-015` |
| SEC-HLT-R-034 | Outsourced tests must link the sent sample, the reference lab’s charge and the patient bill, and list charges with no matching patient bill. | Design decision: prevents paying for tests never billed |

### Pharmacy, consumables and stock

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-035 | The pharmacy must sell by batch and expiry. Selling an expired batch is a check at level ask for a reason by default. The screen states in plain words what the law forbids. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. Returning expired or recalled stock to the supplier, or writing it off, is the normal route and is not checked. [decision SWEEP-SEC2-12] | `S-HLT-045` |
| SEC-HLT-R-036 | Issues to in-patients must post to the episode and follow the package rule; walk-in and take-home sales must be taxed as goods at the item rate. | `S-HLT-009` `S-HLT-037` |
| SEC-HLT-R-037 | A return from a ward or patient must reverse stock to the same batch and reverse the charge by credit note. | Design decision: stock and bill must stay together |
| SEC-HLT-R-038 | [India] A hospital holding essential narcotic drugs must keep patient-wise and daily accounts and prompt the annual return by the due-date parameter (currently 31 March). | `S-HLT-033` |
| SEC-HLT-R-039 | Implants and high-value consumables must record serial or lot against the patient. An issue without it is accepted, marked "not recorded" and raised as an exception until completed. [decision SWEEP-SEC2-27] | Design decision: recall tracing and claim proof |
| SEC-HLT-R-054 | [India] A coronary stent must bill as its own line showing its cost, brand, manufacturer or importer and batch, even inside a package bill. | `S-HLT-042` |
| SEC-HLT-R-055 | [India] Price-controlled implants and drugs used or sold by the hospital must be checked against the dated ceiling or margin-capped price in the rule pack. Billing above it is a check at level ask for a reason by default. The screen shows the excess and states in plain words that the price is above the dated ceiling or margin-capped price. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-13] | `S-HLT-043` `S-HLT-044` |

### GST credit and returns

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-040 | Every purchase line must be tagged as for exempt, taxable or common use when booked. A line with no tag is taken as common use and an exception asks for the tag. [decision SWEEP-SEC2-14] | `S-HLT-031` |
| SEC-HLT-R-041 | [India] The system must compute the monthly rule 42 and rule 43 reversal from tagged purchases and turnover, with a yearly true-up and a working paper the CA can read line by line. | `01-228` `01-229` `01-230` |
| SEC-HLT-R-042 | [India] The system must treat credit on the items listed in section 17(5) as not available by default. Taking it without a recorded exception is a check at level warn. [decision SWEEP-SEC2-5] | `01-215` |
| SEC-HLT-R-043 | [India] Exempt healthcare turnover must flow to the nil, exempt and non-GST table of GSTR-1 and to GSTR-3B 3.1(c); reversals to 4(B). | `01-388` `01-154` |
| SEC-HLT-R-044 | [India] Reverse charge purchases must raise a self-invoice and payment voucher where required and pay the tax in cash. For an unregistered entity with only exempt supplies no reverse charge is posted by default; the system shows the year's amount at stake, warns, and stores the adviser's decision. | `S-HLT-011` `01-058` `01-059` `S-LGS-025` `S-LGS-026` |

### Licences, registers and records

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-045 | A licence register must hold each registration with number, authority, premises, validity and renewal alert (clinical establishment, drug sale, PNDT, radiation, bio-medical waste, narcotics). | `S-HLT-035` and Design decision: a lapsed licence puts the service at risk, so the alert is a check at level warn and never stops billing |
| SEC-HLT-R-046 | Retention must be set per record class, keeping the longest applicable period from the retention parameters (currently: medical records three years, PNDT two years, bio-medical waste five years, GST 72 months from the annual return due date). | `S-HLT-013` `S-HLT-020` `S-HLT-021` `S-HLT-039` for the periods; Design decision: longest period wins and legal holds extend it |
| SEC-HLT-R-047 | Imaging centres doing pre-natal procedures must produce the monthly PNDT report by the due-day parameter (currently the 5th of the next month) and must not record or print the sex of a foetus. | `S-HLT-019` and Design decision: sex determination is unlawful; the field must not exist |
| SEC-HLT-R-048 | [India] A medical professional keeping books under rule 46 must be able to print the daily case register (Form 25) and stock of medicines. | `02-319` |
| SEC-HLT-R-049 | Access to clinical data from finance screens must be limited by role to what billing and claims need. By default a finance role sees the episode, bill lines, payer, approved amounts and the list of claim documents, and does not see clinical notes or results. Opening a claim document is recorded with user and time. | `S-HLT-034` and Design decision: least access for health data |

### Branches and trusts

| Id | Requirement | Basis |
| --- | --- | --- |
| SEC-HLT-R-050 | Every document and ledger line must carry branch and department, with tariffs and licences held per branch. A missing department takes the entity’s default, else is left blank, with an exception. [decision SWEEP-SEC2-15] | Design decision: see /multi-entity/patterns/ |
| SEC-HLT-R-051 | A trust or society hospital must tag each receipt as fee, restricted grant, corpus or general donation, and each spend with the fund it uses. A missing tag takes the entity’s default, else is left blank, with an exception; it never stops the entry. [decision SWEEP-SEC2-15] | `S-HLT-026` and Design decision: application of income must be provable |
| SEC-HLT-R-052 | [India] Donations without donor identity must be totalled and tested against the anonymous donation limit parameter. | `S-HLT-027` |
| SEC-HLT-R-053 | Free and concessional treatment must be recorded at tariff with the concession shown, not left unbilled. | Design decision: trustees and regulators ask for the value of charity |

## Edge cases and scenarios

The entity may raise any check named below. Overrides are recorded as described under Requirements.

1. **Room at ₹5,000 exactly.** Not above the limit, so exempt; test is "exceeding" `S-HLT-007`.
2. **ICU at ₹20,000 a day.** Exempt; ICU is excluded from the proviso `S-HLT-007`.
3. **Room rate changes mid-stay.** Test each day's charge separately; tax only days above the limit. Confirm the per-day reading with the CA.
4. **Room charge hidden inside a package.** Where the room category exceeds the limit and the package has no room component value, the system warns and raises an exception asking for the value; the bill goes through (design choice; treatment of bundled room rent is not verified). [decision SWEEP-SEC2-16]
5. **Cosmetic procedure after an accident.** Restorative ground recorded, exempt; without it, taxable `S-HLT-002`.
6. **Attendant's meal on the patient's bill.** Separate taxable line `S-HLT-006`.
7. **Discharge medicines given to take home.** Taxed as goods at the item rate, as a separate line `S-HLT-009`.
8. **Patient pays ₹2,50,000 in cash at discharge.** Warn and ask for bank, UPI or card `02-137`; if the user goes on, the cash is recorded. Two receipts for the same admission are counted together and get the same warning. [decision SWEEP-SEC2-1]
9. **Insurer approves less than estimate.** Move the gap to patient receivable or write-off with reason; if the deposit exceeds the patient share, refund (J3).
10. **TDS shows in the tax statement but no settlement posted.** Hold as unmatched credit and query the TPA.
11. **Claim rejected after discharge on appeal.** Move to disputed; a write-off is a check at level ask for a reason, with approval an option the entity may set: Dr Claim disallowances written off ₹12,000, Cr Insurer and TPA claims billed ₹12,000. [decision SWEEP-SEC2-17]
12. **Bill cancelled after the month is filed.** Issue a credit note; reverse consultant share and stock.
13. **Referrer asks for a percentage.** A payout is a check at level ask for a reason by default, and the screen states that the regulation forbids it `S-HLT-014`. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-11]
14. **Exempt-only clinic starts a pharmacy.** Re-test registration, start tagging purchases and compute reversal from the start date `S-HLT-030` `S-HLT-031`.
15. **Anonymous cash in a donation box of a trust hospital.** Record by collection date and count; test the annual total against the limit `S-HLT-027`.
16. **Old stock of expired medicines.** Any sale is a check at level ask for a reason by default, and the screen states that the law forbids selling expired stock. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC2-12] Dispose as bio-medical waste with a record `S-HLT-021`; review input credit reversal with the CA.

## Not verified and open questions

- Whether a hospital with only exempt supplies must register just to pay reverse charge is argued both ways, so nothing is posted by default and the amount at stake is shown (unsettled law).
- Whether composition suits a hospital pharmacy or canteen depends on the whole business, so it is never the default (needs adviser).
- Whether a government scheme or a hospital paying a reference laboratory deducts tax, and at which rate, is not stated in any official text found, so the payer's deduction is recorded and laboratory bills default to professional fee with a warning (needs adviser).
- Patient deposits are treated as advances and not as loans or specified sums, which no ruling was found to confirm (needs adviser).
- Radiation and pre-natal diagnostic registration details were not checked against the regulators' own current rules, so they only drive reminders (needs live access).
- The IRDAI circular and the National Health Authority guidelines on claim times were not opened, so the hours and days are parameters (needs live access).
- Claim times and deductions under State health schemes are parameters per scheme (State-specific).
- Clinical establishment laws, their registration validity and fees are loaded per State and shown as not loaded where missing (State-specific).
- The place of supply of a taxable tele-consultation or home collection for an unregistered patient follows the recorded address with a warning (needs adviser).
- How a medical tourism or wellness bundle splits between exempt care and taxed travel or lodging is decided per package (needs adviser).

## Verification

Checked on 27 December 2026 by a second reviewer. 37 statutory claims were re-opened: 36 confirmed, 1 corrected, 0 unconfirmed. Six claims were added (`S-HLT-040` to `S-HLT-045`). Many confirmations rest on secondary sources, as marked in the claims file.

Corrections and repairs:

- Staff food from the hospital's own canteen (`S-HLT-029`): perquisites under the employment contract are not subject to GST (`S-HLT-041`).
- The GST record-retention rows cited the medical apparatus rate claim; they now cite `S-HLT-039`.
- The expired-batch requirement cited the doctor dispensing exemption; it now cites `S-HLT-045`.
- Added: separate stent billing, knee implant ceiling prices to 15 January 2027, and the anticancer margin cap as it applies to hospitals.
- The 2002 conduct regulations still apply because the 2023 regulations are in abeyance (`S-HLT-040`).

Further check on 28 December 2026: the 2025 and 2026 GST exemption notifications do not change the health care entries (`S-LGS-089`). The room proviso was read from a hosted copy of notification 4/2022. No circular amending circular 32/06/2018 was found. The trust rules were read in the Income-tax Act, 2025 (`S-HLT-046`).

## Sources

### Primary

- [Notification 3/2022-Central Tax (Rate)](https://cbic-gst.gov.in/pdf/central-tax-rate/03_2022-ctr-eng.pdf)
- [CBIC Circular 32/06/2018-GST](https://cbic-gst.gov.in/pdf/circularno-32-cgst.pdf)
- [Income-tax Rules, 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [Indian Medical Council (Professional Conduct, Etiquette and Ethics) Regulations, 2002](https://bombayhighcourt.gov.in/bhc/libweb/legislation/reglc/IndianMedicalCouncilRegul2002.pdf)
- [Central Goods and Services Tax Act, 2017 (Maharashtra GST copy)](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [The Drugs Rules, 1945 (CDSCO compilation as amended to 1 July 2024)](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules%201945_2024%2009.09.2024.pdf)
- [Narcotic Drugs and Psychotropic Substances Rules, 1985 (CBN copy)](https://cbn.gov.in/pdf/ndpsrules1985.pdf)
- [Recommendations of the 56th GST Council (press release)](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)

### Product documentation

- [Cliniqwise hospital billing software](https://cliniqwise.com/features/hospital-billing-software)
- Practo Ray and Bahmni pages recorded in the existing research claims.

### Secondary

- [Notification 4/2022-Central Tax (Rate), gazette copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/04_04_2022_cgst_rl_rate.pdf)
- [ICAI GST Sectoral Guide on Healthcare and Pharmaceuticals](https://a2ztaxcorp.net/wp-content/uploads/2026/12/ICAI-GST-Sectoral-Guide-on-Healthcare-and-Pharmaceuticals.pdf)
- [Clinical Establishments (Central Government) Rules, 2012](https://www.legitquest.com/act/clinical-establishments-central-government-rules-2012/9037)
- [Centre asks states to ensure hospitals display service rates](https://thesouthfirst.com/health/how-much-will-your-treatment-cost-centre-asks-states-to-ensure-hospitals-display-service-rates/)
- [Handbook on PC and PNDT Act and Rules (NHSRC)](https://qps.nhsrcindia.org/sites/default/files/2022-01/Handbook%20on%20PC_PNDT%20Act%20_%20Rules%20with%20Amendments.pdf)
- [Bio-Medical Waste Management Rules, 2016 (copy)](https://www.iwma.in/BMW%20Rules,%202016.pdf)
- [CBDT circular on section 194J and TPAs](https://itatonline.org/info/cbdt-circular-on-s-194j-and-third-party-administrators-tpas/)
- [Measures taken under AB-PMJAY, a review](https://medicalbuyer.co.in/measures-taken-under-ab-pmjay-a-review/)
- [IRDAI 2024 health master circular turnaround times](https://www.oquilia.com/news/health-insurance-cashless-tat-3-hour-discharge-2024)
- [RNPO framework under the Income-tax Act, 2025](https://www.sspartners.in/services/taxation/ita-2025-rnpo-framework-charitable-trusts)
- [DPDP Rules 2025, Fourth Schedule](https://www.infofacility.com/laws/dpdp-rules-2025/fourth-schedule)
- [AERB licence for X-ray and CT](https://www.pioma.in/post/aerb-licence-for-x-ray-and-ct-in-india-process-renewals-compliance)
- [Maharashtra Clinical Establishments Bill, 2026 (PRS)](https://prsindia.org/bills/states/the-maharashtra-clinical-establishments-registration-and-regulation-bill-2026)
