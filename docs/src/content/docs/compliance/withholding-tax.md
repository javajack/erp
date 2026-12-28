---
title: "Withholding and collection pack"
description: "Tax deducted and collected at source under the Income-tax Act 2025 and its predecessor: the decision model, the ledgers, the statements and the cut-over between the two Acts."
sidebar:
  order: 3
---

[core] Statutory content and evidence. [pack] Sector profiles supply field mappings, labels and report templates.

Withholding is the area users most often get wrong: which category a payment falls in, whether a threshold has been crossed, which rate applies, and how to fix a statement afterwards. Classification confusion and correction of defaults both rank high in the [pain-point research](/evidence/pain-points/).

For the dated tables of categories, rates and thresholds see [direct tax and company law rules](/evidence/direct-tax-and-company-law/).

## Two Acts at once

From 1 April 2026 the Income-tax Act 2025 applies, with payments to residents, payments to non-residents and payments to any person organised as numbered rows of tables in one section, collection at source in another, and a new set of form numbers. Events before that date stay under the 1961 Act.

| Rule | Model |
|---|---|
| Which Act | Chosen by the **withholding event**, not the payment date alone: for earlier-of rows, March credit followed by April payment stays under the old Act. Salary follows payment. Test credits to suspense too. Save actual credit, payment and any deemed event separately (`R-CMP-005`) [review S4-16] |
| Concept codes | `wht.contract_payment`, `wht.professional_fee`, `wht.rent.land_building` and so on are stable; the [legal reference map](/adaptability/rule-packs/#stable-concepts-changing-labels) gives the section and row for a date |
| Old periods | Statements, corrections and certificates for periods before the cut-over keep the historical form family and rules. Save the original schema for replay [review S4-18] |
| Interest and fees on old defaults | Old provisions with the substitutions the transition rules specify |

## Decision model

Evaluate each candidate row's timing first. Its selected event must lie in its own effective interval. Resolve defaults under `02-020`, `02-051` and `02-311`. Ambiguity across regimes goes to review. The diagram shows the trace, including this final consistency check. [review S4-16]

~~~mermaid
flowchart TD
  A[Candidate events under both regimes] --> B[Payer status<br/>is this payer liable for this category?]
  B --> C[Payee: resident or non-resident,<br/>entity type, tax-identity status]
  C --> D[Nature of payment<br/>concept code from category of expense or line]
  D --> E[Exemptions and declarations<br/>lower-rate certificate, exempt payee, declaration on file]
  E --> F[Threshold test<br/>single amount, yearly aggregate, or excess-over rule]
  F --> G[Base<br/>with or without indirect tax, whole or excess]
  G --> H[Rate<br/>dated row, higher rate without valid tax identity]
  H --> I[Confirm timing and regime<br/>row exceptions before defaults]
  I --> J[Withholding line + trace;<br/>year-to-date fact updated]
~~~

| Complexity | Handling |
|---|---|
| Thresholds differ in kind | Per-transaction, per-year aggregate, "exceeds" versus "at least", and rules that tax only the excess over a limit. Each row declares its own test; there is no universal comparison |
| Crossing mid-year | When an aggregate threshold is crossed, the rule states whether tax applies to the whole year-to-date amount or only going forward; the engine computes catch-up deduction on the crossing transaction |
| Overlapping categories | Apply each overlap rule. For covered tours, collection is excluded if the buyer is liable to deduct and has deducted (`02-083`) |
| Lower or nil deduction certificates | Stored with validity dates, rate and amount limit (`02-109`, `02-112`, `02-289`); consume the covered base once at the deduction event, including a nil-rate event [review S4-17] |
| Invalid or missing tax identity | Check PAN at the deduction event, including earlier credit. Apply higher rates subject to exceptions (`02-020`, `02-113`, `02-114`) |
| Non-residents | Treaty rate needs residency evidence on file: the residence certificate and Form No. 41 (`S-LIT-025`) [review L2-019]. Without it the domestic rate is the default, and applying the treaty rate is a check at level warn that shows the consequence; gross-up when the contract is net of tax [decision SWEEP-CMP-14] |
| Goods purchases and specified sales | Qualifying buyers withhold on excess purchases. General seller collection ended from April 2025. Test specified §394 sales separately (`02-043`, `02-147`, `02-263`) |
| Partners | Remuneration, interest and similar credits to partners have their own row and threshold |
| Property and rent | Tests on consideration or stamp value; payer-type variations |
| Advances | Evaluate payment under the applicable row, including exceptions. Only the unconsumed part of the bill can trigger a further deduction. Link each advance allocation [review S4-16] |

Where inputs conflict or a rule cannot be decided, the result is **unresolved** and routed to a person. The engine never guesses a category. The document is not held: a person may set the category by hand with a reason, and an unattended posting posts the line with no withholding, marks it unresolved and raises an exception [decision SWEEP-CMP-15].

An advance must pass the same threshold test as a bill, using the party's history. It must not be withheld merely because it is an advance. [gap GD-B-014]
## Ledgers and lifecycle

~~~mermaid
flowchart LR
  A[Deducted<br/>payable per registration,<br/>category, month] --> B[Deposited<br/>challan with reference]
  B --> C[Reported<br/>applicable statement line<br/>linked to challan]
  C --> D[Certified<br/>certificate issued to payee]
  D --> E[Reconciled<br/>appears in payee's tax-credit statement]
~~~

| Object | Content |
|---|---|
| Withholding ledger | One line per deduction: party, concept code, legal reference in force, base, rate, amount, event date, source document |
| Challan | Payment with its reference; allocated to deductions; unallocated balance visible |
| Statement | Built from ledger lines and challan allocation for the reporting identity and applicable period or event, in the form version of that period; checked with the official utility's rules before export. A failed rule is a check at level warn, and the user is told before the file is sent [decision SWEEP-CMP-16] [review S4-18] |
| Certificates | Form 131 generation on TRACES requires the quarterly statement to be filed (`12-014`, `02-102`); issue tracked per party |
| Corrections | Preserve the original, chain accepted revisions and show the delta. Choose the correction utility by supported period and submission date. If unknown, warn and offer a manual packet [review S4-18]. A correction may be delivered within two years from the end of the tax year in which the statement was due, old Act statements included (`S-LIT-014`) [review L2-028] |
| Defaults | Short deduction, late deposit and late filing computed with interest and fee by rule, so the cost of fixing later is visible now |

For a supplier balance of ₹1,000 with ₹100 due as withholding at credit, debit expense ₹1,000 and credit supplier ₹900 and withholding payable ₹100. At deposit debit the payable and credit bank ₹100. Allocate the confirmed challan to lines without a second bank posting. Split principal, interest and fees. Retain unused amounts and surface wrong identity, period or head. Match corrections by original allocation and reverse only the affected part. [review S4-90]

### Form routing

[review S4-18] Under the 2026 Rules test §393(1) rows 2(i), 3(i), 6(ii) and 8(vi) for the combined Form 141 route first. Create a single obligation for deposit and statement. The exchange alternative has its own Form 142 path. For quarterly reporting map ordinary salary and specified bank cases to 138, §394(1) to 143, and test the precise deductee and provision combinations for 144 before residual 140. Keep an explicit unresolved route. Reconcile each allocation to one reporting route and one [calendar](/compliance/calendar/) task per duty (`R-CMP-003`, `R-CMP-004`, `02-092`, `02-093`).

## The receivable side

Tax deducted **by customers** is an asset to be claimed.

| Step | Model |
|---|---|
| At receipt | Allocate by advice and invoice. For ₹1,000 due with ₹900 received and ₹80 identified TDS, debit bank ₹900 and TDS receivable ₹80, credit customer ₹980. Leave ₹20 open. A tax amount already booked at credit is matched once. Unknown shortfalls default to open dues [review S4-19] |
| Evidence | Certificate from the customer attached when received |
| Reconciliation | Match statement and certificates to allocations by deductor, payee, year, section and amount. Support many invoices per payment and partial credits. Age missing, duplicate and wrong-year credits daily. A match supplies evidence without booking a second asset [review S4-19] |
| Chasing | The collections agent asks customers for missing certificates and flags amounts deducted but not appearing in the statement |
| Year-end | Unmatched balance aged and reviewed before the return |

Track income tax collected from us separately from tax deducted by a platform, GST deductions, GST collections, fees, retention and disputes. Reconcile the gross-to-bank bridge before chasing the customer. Draft reminders by default. Sending needs an explicit grant. [review S4-19]

## Collection at source by the business

Where the business collects, test the specified transaction, collector and buyer classes, declarations and overlap relief. Under §394(1) use the earlier account debit or receipt, including a covered advance (`R-CMP-006`, `02-078`, `02-079`, `02-085`). Debit the customer or cash for the collection and credit TCS payable, separate from revenue. Carry the advance collection into the invoice once. Reconcile deposits, statement and certificate to those same lines. [review S4-20]

### Test the 2025 Act rows

[review S4-81] Use valid PANs and ordinary rates. For §393(1) row 8(ii), test prior business turnover exactly ₹10 crore and just above. For a qualifying buyer with ₹49 lakh of eligible purchases, a further ₹3 lakh yields ₹2 lakh of excess at 0.1%, or ₹200. Exclude transactions deductible or collectible under another provision from this row (`R-CMP-044`, `02-043`).

Test §394 row 4 scrap and row 8 overseas tour packages separately. On ₹1 lakh of covered base at 2% expect ₹2,000 collected. Test tour overlap where the buyer was liable and actually deducted. Expect no tour collection (`R-CMP-045`, `02-083`). Keep GST classifications separate from income-tax definitions.

## Other direct-tax support

| Area | Model | Priority |
|---|---|---|
| Advance tax | Instalment schedule from an estimate; reminders; challan booking | P1 |
| Tax depreciation | Parallel depreciation area by block with the tax rules, beside the book area ([fixed assets](/workflows/fixed-assets/)) | P1 |
| Presumptive schemes | Eligibility facts and history | P2 |
| Tax audit data | Reports the auditor's form needs: cash payments above limits, payments to related parties, cash loan acceptances and repayments flagged for separate limit and mode checks (`02-138`, `02-324`), withholding compliance, small-supplier payments beyond time | P1 |
| Cash transaction limits | Statutory receipt and payment limits are checks at level warn with the consequence shown; the entity may raise them [decision SWEEP-CMP-17] | P1 |
| Deduction disallowed for late payment to small suppliers | Use the [supplier working](/compliance/company-law-and-entities/#payments-to-micro-and-small-suppliers), including deadlines after year-end, actual payments and prior disallowances released (`R-CMP-008`) [review S4-21] | P0 |
| Statement of specified financial transactions | Data extract where the entity is a reporting person | P2 |

## Detailed rules

### Category and base per line

The category of a line is taken in this order: the category set on the line, then the item or expense category's, then the party's. Finding a category must not overwrite one already on the line. A person may switch withholding off for a line. This is a check at level ask for a reason that shows the consequence; the entity may raise it. Who did it, when and the reason are recorded and shown on the exception list, as for every override of a check [decision SWEEP-CMP-18]. The base is each line's net amount, or net plus indirect tax where the provision says so, rounded and summed by category. [gap GD-A-054]

### Whether the base includes GST

The 2025 Act does not mention GST in these rows. Circulars under the 1961 Act continue where they are not inconsistent with it (`S-LIT-002`, `S-LIT-003`). The circular texts were read in reproductions. [review L2-001]

| Row | Default base | Basis |
|---|---|---|
| Contracts, fees, rent, commission and royalty to residents | Without GST shown separately | `S-LIT-004` [review L2-002] |
| Purchases of goods at 0.1% | Without GST at credit. The whole amount on an advance | `S-LIT-005` [review L2-003] |
| E-commerce operator at 0.1% | Without GST at credit. The whole amount when payment comes first | `S-LIT-006` [review L2-004] |
| Property at 1% | Without GST shown separately, with club, parking, utility and maintenance charges included | Application of the general circular, not a ruling on this row [review L2-005] |
| Collection on scrap, vehicles, tours and other §394 rows | Amount payable by the buyer, GST included, held as `tcs.base` | Unsettled. The words favour including GST (`S-LIT-007`) and practice is split. Warn, and let the entity choose the other base [review L2-006] |

### Rows with special timing or base

- Cash withdrawal: the base is unsettled. The 2025 text taxes the entire amount once the limit is exceeded (`S-LIT-009`), the old law taxed the excess (`S-LIT-010`), and banks are reported to differ. The bank deducts, so book the amount it actually deducted and match its certificate. An estimate shows both figures. [review L2-013]
- Retention: credit to any account counts as credit to the payee (`S-LIT-012`). Deduct on the full bill at credit and deduct nothing on release. [review L2-016]
- Partners: the row names sums paid or credited, including to the capital account (`S-LIT-011`). Deduct at the earlier of the two by default. The general clause of the same table speaks of payment, so show a warning and let the firm record another position. [review L2-018]
- Manpower supplied to work under the payer's supervision or control is work at contractor rates from 1 April 2026 (`S-LIT-052`). [review L2-031]
- No valid PAN: the higher of the row rate, rates in force and 20%, or 5% for goods purchases and e-commerce (`S-LIT-013`). [review L2-027]

### Threshold tests

Each dated pack row must state the operator for each limit: "above" or "at or above". A blank limit means that test does not exist. Apply the stated comparator even to zero. Treat a return as a linked adjustment. Declare the aggregation unit, reset period, combination of tests, exclusions and rounding stage. [review S4-22] [gap GD-C-018]

| Provision shape | Test, in order |
|---|---|
| Single-transaction limit only | Compare the current amount with the single limit |
| Tax only on the excess | For an unchanged row compute the positive excess of cumulative qualifying base over the limit less the previous positive excess. Restore allowance on a return only where the row permits |
| Single and aggregate | Test each independently against current amount and cumulative qualifying amount respectively. Combine by the row's stated logic. Neither a prior single deduction nor a nil certificate decides cumulative crossing |
| Catch-up | Recalculate tax due on applicable slices at their dated rates, less net tax already recognised. A negative difference proposes a linked review and correction. Show a shortfall beyond available consideration separately |

Test a synthetic rule with single above ₹30 or aggregate above ₹100 and whole-base catch-up. At ₹40 then ₹10 only the first passes. At another ₹25 then ₹25 the total equals ₹100. A further ₹1 brings the covered total to ₹101 and the additional base to ₹61. With an excess-only rule above ₹100 the additional base is ₹1.

### Back-dated documents

Order qualifying events by statutory date, evidenced sequence then stable event ID. At each event use only that prefix. Replay through later affected events from the last unchanged checkpoint. A rate change alone does not reset the window. Show changed rows and one linked net correction proposal per affected obligation. Leave posted deductions and filed statements intact. [gap GD-C-025] [review S4-23]

Use the [shared commit protocol](/compliance/pack-architecture/#commands-and-jobs). Serialize the statutory payer, payee, concept and window across branches and TANs unless a row scopes it differently. Lock certificate, advance, challan and aggregate keys in stable order, including first use. Commit their deltas together. For long replays compare the stream revision before applying proposals. Test two simultaneous ₹10 slices at ₹90 against an excess-only limit of ₹100. One ₹10 excess survives retries.

### Matching base and deduction

These are matching labels only. Calculate defaults by comparing statutory tax due with actual deduction and remittance. An unmatched advance alone proves no excess. [review S4-90]

The withholding ledger is append-only. Each record links the document that bore the taxable amount and the document that withheld the tax; at least one of the two must be the posting document. [gap GD-A-052]

| Status | Meaning |
|---|---|
| Under-withheld | Taxable amount with no deduction yet |
| Over-withheld | Deduction with no taxable document yet, such as an advance |
| Settled | Both links matched |
| Cancelled | Reversed with its source document |

- Prefer explicit advance or bill links. Default to oldest compatible open slice in the same statutory scope, party and category, then stable ID. Alternative allocations show their effect. [review S4-24]
- Allocate the lesser open base first. Allocate its cumulative rounded share of original tax, less shares already matched, with the last part taking the remainder. Bound both by open amounts. Zero or rounded-zero tax still consumes base and certificate capacity. A tax-only row without base stays unresolved. Never infer base by dividing rounded tax.
- A request to adjust more than is open is a check at level warn, naming the row and the unmatched amount. Only the open amount is matched, so no tax is matched twice; the rest stays unmatched. [decision SWEEP-CMP-19]
- Cancelling a document must reopen the other side's matched balance by new records: the other document returns to under-withheld or over-withheld. Earlier records are never edited or deleted. [gap GD-A-052]

### Lower and nil deduction certificates

- Both validity dates are inclusive. A certificate that does not fall inside one tax year is a check at level warn; the entity may raise it. A single day is allowed. [decision SWEEP-CMP-20]
- The rate is zero or more and below 100 per cent. The amount limit must be above zero, even for a zero rate. These stay because a value outside them is not valid input. [decision SWEEP-CMP-21] A certificate whose figures fail these tests is kept as a draft with its evidence for review and is not applied. The line then shows the ordinary calculation and a person may decide it by hand with a reason; an unattended posting treats it as unresolved. No certificate capacity is invented. [review S4-25]
- A certificate that shares any day with another for the same deductor, payee (by tax identity) and category is a check at level warn. [decision SWEEP-CMP-22]
- Once a posted deduction refers to a certificate, its deductor, payee, tax identity, category, rate and dates are frozen. The limit may change, as a new dated and audited version. A used certificate cannot be deleted. These stay because posted deductions rest on these values and posted history is corrected by a new entry; a wrong certificate is corrected by recording a new one. [decision SWEEP-CMP-23]
- Unused capacity = limit less taxable amounts already covered by the certificate. With none left, the normal rate applies. An amount above the capacity is split: the covered part at the certificate rate, the rest at the normal rate. [gap GD-A-053]
- Certificate capacity must stay under concurrency control, so two documents cannot use the same capacity. This stays because the same capacity is never counted twice. [decision SWEEP-CMP-24]
- Where more than one certificate applies to a document, a person picks one. An unattended posting, including one on imported data, treats the result as **unresolved** [decision SWEEP-CMP-22]. [gap GD-B-015]

## Worked scenarios

| Rule family | Scenarios |
|---|---|
| Resident services, goods purchases and rent | [P02](/workflows/purchase-scenarios/#p02-service-bills-and-resident-withholding), [P19](/workflows/purchase-scenarios/#p19-goods-withholding-and-seller-collection), [P21](/workflows/purchase-scenarios/#p21-business-and-individual-rent) |
| Advances, thresholds, certificates, deposit and corrections | [P15](/workflows/purchase-scenarios/#p15-supplier-advances), [P20](/workflows/purchase-scenarios/#p20-withholding-mechanics-and-corrections), [P37](/workflows/purchase-scenarios/#p37-payment-runs-netting-and-failure) |
| Non-resident remittances and foreign currency | [P07](/workflows/purchase-scenarios/#p07-imported-services-and-non-resident-remittances), [P33](/workflows/purchase-scenarios/#p33-foreign-currency-supplier-bills) |
| Customer and marketplace deductions | [S22](/workflows/sales-scenarios/#s22-customer-deducts-income-tax), [S25](/workflows/sales-scenarios/#s25-marketplace-sales-and-settlements) |
| Seller collection and buyer credit | [S24](/workflows/sales-scenarios/#s24-seller-collects-income-tax), [P19](/workflows/purchase-scenarios/#p19-goods-withholding-and-seller-collection) |
| Returns and changes to earlier deductions | [P14](/workflows/purchase-scenarios/#p14-purchase-returns-and-supplier-notes), [P20](/workflows/purchase-scenarios/#p20-withholding-mechanics-and-corrections) |
| Cash limits and small-supplier payment deadlines | [S33](/workflows/sales-scenarios/#s33-cash-cheque-digital-and-unallocated-receipts), [P23](/workflows/purchase-scenarios/#p23-petty-cash-purchases), [P18](/workflows/purchase-scenarios/#p18-micro-and-small-enterprise-bills) |

## Evidence

- Act chosen at the withholding event; March credit paid in April; salary by payment: 02-003 to 02-008, 02-357 to 02-362.
- Resolve residency, payer status, nature, exceptions and overlaps before a rate; unequal threshold tests: 02-020 to 02-028, 02-043, 02-048, 02-265.
- Timing defaults and exceptions in 02-020, 02-051 and 02-311.
- New quarterly deadlines and forms; legacy timetable retained for old periods: 02-095, 02-297.
- Cash-withdrawal base, partner timing and correction windows are settled above. Rates for each treaty stay under [verify before build](/roadmap/verify-before-build/). [review L2-013]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| WHT-01 | Stable concept codes with dated legal reference map across both Acts | P0 |
| WHT-02 | Regime selection by withholding event | P0 |
| WHT-03 | Decision model with payer status, payee status, nature, exemptions, threshold kind, base, rate and timing | P0 |
| WHT-04 | Year-to-date facts per party and category with catch-up on crossing | P0 |
| WHT-05 | Lower-deduction certificates with consumed limits | P1 |
| WHT-06 | Evaluate PAN status and applicable exceptions at the deduction or collection event, including earlier credit. Retain dated evidence and raise late status changes for review [review S4-17] | P0 |
| WHT-07 | Withholding ledger, challan allocation, statements in period-correct form versions, certificates | P0 |
| WHT-08 | Corrections as linked versions with original period rules and a separately versioned submission format | P1 [review S4-18] |
| WHT-09 | Receivable-side tracking and reconciliation with the tax-credit statement | P0 |
| WHT-10 | Collection at source on sales where the entity is a collector | P1 |
| WHT-11 | Non-resident payments with treaty evidence and gross-up | P2 |
| WHT-12 | Interest and fee estimates on defaults | P1 |
| WHT-13 | "Unresolved" outcome routed to review | P0 |

## Open questions from review

[review S4-26] [review L2-029] Which utility versions does the live portal accept for corrections of old statements? This needs portal access. The base for collection under §394 stays unsettled until the tax board or a court speaks. The cash-withdrawal, partner, treaty evidence and correction window questions asked here earlier are answered above.
