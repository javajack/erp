---
title: "Tax engine"
description: "A generic, rule-driven engine that determines and computes transaction taxes and withholdings, independent of any one law."
sidebar:
  order: 9
---

The kernel knows nothing about GST, TDS or any other law. It knows that a **tax engine** can attach tax lines to a document. The engine in turn knows only how to evaluate rules; the rules and rates come from [country packs](/compliance/pack-architecture/). This separation is what allows a law to change, or a new country to be added, without touching the ledger.

## What the engine does

~~~mermaid
flowchart TD
  F[Document facts<br/>who, what, where, when, how much] --> D1[1. Regime selection<br/>which tax systems apply?]
  D1 --> D2[2. Determination<br/>which components, on which base?]
  D2 --> D3[3. Rate lookup<br/>by classification and date]
  D3 --> D4[4. Computation<br/>base, rounding, inclusive or exclusive]
  D4 --> D5[5. Treatment<br/>payable, creditable, blocked, reverse charge, withheld]
  D5 --> O[Tax lines + determination trace]
~~~

| Step | Input | Output | Stored as |
|---|---|---|---|
| Regime selection | Entity registrations on the date, document type, party | List of regimes in play (for India: GST; non-GST state levies; income-tax withholding; tax collected at source) | Decision table |
| Determination | Supplier and recipient registration kinds, locations, place of supply, item tax class, document purpose | Components (for example central, state, integrated, cess) and the taxable base for each | Decision tables |
| Rate lookup | Component, classification code or tax class, date, conditions (price band, pack size, customer type) | Rate or amount per unit | Effective-dated rate table |
| Computation | Base, rate, rounding rule, price-includes-tax flag | Amount per line and per document | Formula library |
| Treatment | Component, document direction, purpose of purchase, party kind | Role for posting: output tax, input credit, blocked credit, reverse-charge liability and credit, tax withheld, tax collected | Decision table |

## Facts the engine reads

| Fact | Source |
|---|---|
| Business date | Document |
| Supplier registration and kind | Entity and branch coverage on the date |
| Recipient registration, kind, state | Party master and the address chosen on the document |
| Place of supply | Derived by pack rules from ship-to, bill-to, service type and location of performance; can be overridden with a reason |
| Classification code and tax class | Catalogue item or expense category |
| Document type and purpose | Sale, purchase, advance, return, transfer between own branches, import, export, capital goods, personal use |
| Value components | Price, discounts before and after supply, freight, packing, insurance |
| Cumulative totals | Year-to-date payments to a party for threshold-based withholding |
| Declarations and certificates | Lower-deduction certificate, exemption declaration, letter of undertaking |

## Stored once, never recomputed

Tax lines are computed when the document is prepared, shown for review, and **stored on the document at posting**. Reports and returns read stored lines. A later rate change cannot alter an old invoice, and a return always agrees with the books.

Every stored line keeps a **trace**. This example covers one room for one day above ₹7,500 (`01-273`, `01-275`).

~~~json
{
  "component": "IN.GST.IGST",
  "base": 8000.00,
  "rate": 0.18,
  "amount": 1440.00,
  "treatment": "output_tax",
  "trace": [
    {"table": "in.gst.regime", "row": 4, "pack_version": "in-2026.12.1"},
    {"table": "in.gst.place_of_supply", "row": 11, "result": "state:29"},
    {"table": "in.gst.components", "row": 2, "because": "supplier state differs from place of supply"},
    {"table": "in.gst.rates", "key": {"tax_class": "accommodation", "price_band": "A"}, "valid_from": "2025-09-22"}
  ]
}
~~~

The trace is what an auditor, a user or an agent reads to answer "why this tax?".

## Withholding uses the same engine

Withholding and collection at source are taxes determined on a different trigger.

| Aspect | Transaction tax | Withholding |
|---|---|---|
| Trigger | Supply (invoice, advance where the law says) | Earlier of credit to the payee or payment, per the applicable law |
| Base | Taxable value of the supply | By category. For covered resident services exclude separately stated GST. For covered goods exclude GST separately identified by agreement at seller credit. Use gross on earlier payment (`11-064`, `11-080` to `11-082`, `11-085`, `12-035`) |
| Threshold | Usually none per transaction | Per transaction and cumulative per party per year |
| Rate modifiers | Classification, price band | Payee type, tax-identifier status, lower-rate certificate |
| Posting role | Output tax, input credit | Tax withheld payable (when paying), tax withheld receivable (when the customer deducts) |

Because advance and invoice both trigger evaluation, the engine keeps a running **withholding ledger per party and category** so that tax already deducted on an advance is not deducted again on the bill.

## Simulation and bulk re-evaluation

| Call | Purpose |
|---|---|
| `tax.determine(document_draft)` | Preview while editing; no side effects |
| `tax.explain(document_id)` | Return stored traces in readable form |
| `tax.what_if(document_set, pack_version or date)` | Recompute a set of documents under another pack version or date and show differences. Used before a statutory change takes effect and after a retrospective amendment |

## Boundaries

- The engine computes; it does not decide whether a party's registration is genuine or a credit is ultimately allowable in assessment. It records the facts and the rule applied.
- Models never compute tax. An agent may propose a classification code for an item or flag a likely wrong place of supply; the determination and arithmetic are always the engine's.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| TAX-01 | Five-step engine driven entirely by pack-supplied decision tables and rate tables | P0 |
| TAX-02 | Multiple regimes on one document | P0 |
| TAX-03 | Effective-dated rates keyed by classification and conditions | P0 |
| TAX-04 | Tax lines stored at posting with determination trace | P0 |
| TAX-05 | Withholding with cumulative thresholds, certificates and advance-versus-bill tracking | P0 |
| TAX-06 | Determine, explain and what-if endpoints | P0 |
| TAX-07 | Place-of-supply override with mandatory reason and audit | P1 |
| TAX-08 | Tax-inclusive pricing with back-calculation and defined rounding | P0 |
