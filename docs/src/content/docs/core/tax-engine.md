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

The exact calculation order, rounding and refusals are in [Detailed rules](#detailed-rules).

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
| Salary tax facts | From payroll, for salary tax withholding: the pay projection, declarations, tax regime and periods remaining [decision PAY-4] |
| Declarations and certificates | Lower-deduction certificate, exemption declaration, letter of undertaking |

## Stored once, never recomputed

Tax lines are computed when the document is prepared, shown for review, and **stored on the document at posting**. Reports and returns read stored lines. A later rate change cannot alter an old invoice, and a return always agrees with the books.

- While a document is a draft, the engine must recalculate it from its current facts. After posting, nothing may recalculate it. A tax class that has since been retired, and is already saved unchanged on a draft line, must not by itself block saving. A newly chosen or changed tax class must be active and belong to the entity or a pack. [gap GL-B-009]
- All stored figures of a document (line tax, totals, withholding and after-tax amounts) must come from one calculation pass and be saved together. If withholding changes a tax line, every figure that depends on it must be recomputed before saving. [gap GD-B-023]
- Only a person may override a computed tax figure, and only with a reason. The trace must keep the computed value, the override, the actor and the reason, and the override must be audited. [gap GD-B-020]

Every stored line keeps a **trace**. This example covers one room for one day priced above the rule pack's accommodation band limit (`in.gst.accommodation_price_band`) (`01-273`, `01-275`).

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

A withholding amount may be fixed in functional currency (zero is a valid fixed amount). That figure, rounded to the currency precision, is authoritative for posting and returns. The document-currency amount stays as computed; it must not be reconverted or used to restate the fixed figure. [gap GL-A-061]

### Salary tax withholding

Salary tax withholding is a determination kind of its own. [decision PAY-4]

| Aspect | Salary tax withholding |
|---|---|
| Trigger | Calculation of pay, in preview and at posting [decision PAY-4] |
| Facts | The salary tax facts that [payroll](/modules/payroll-and-hr/) passes [decision PAY-4] |
| Result | The amount to withhold and its trace, using the pack [decision PAY-4] |
| Posting role | Salary tax payable [decision PAY-4] |

A person may always enter or override the amount by hand, with a note, including where no verified pack covers it yet. The trace keeps what the [override rule](#stored-once-never-recomputed) requires, with the note as the reason. [decision PAY-2]

## Simulation and bulk re-evaluation

| Call | Purpose |
|---|---|
| `tax.determine(document_draft)` | Preview while editing; no side effects |
| `tax.explain(document_id)` | Return stored traces in readable form |
| `tax.what_if(document_set, pack_version or date)` | Recompute a set of documents under another pack version or date and show differences. Used before a statutory change takes effect and after a retrospective amendment |

## Detailed rules

### Charge rows and evaluation order

A document's taxes and charges are an ordered list of rows. The engine must evaluate them in that order, for each line. [gap GD-A-045]

| Basis of a row | Amount for one line |
|---|---|
| Percentage of net value | Rate × line net |
| Percentage of an earlier row's amount | Rate × that row's amount on the line, taken before any deduction sign or cost-only exclusion |
| Percentage of an earlier row's running total | Rate × the line's running total at that row (net plus signed rows up to it) |
| Rate per unit | Rate × line quantity |
| Fixed amount for the document | The line's share of the amount (see below) |
| Custom basis registered by a pack | Rate × the registered base, or × line net if none is registered |

The engine must refuse a row that depends on an earlier row when it is the first row, when the reference is missing, zero or negative, or when it points to itself or a later row. It must also refuse a row reference on the net-value, per-unit and fixed bases. A fixed row carries no rate. Each running total is the previous total (the net for the first row) plus the signed row amount; where the component is [rounded per line](#rounding-level-and-functional-currency-amounts), it is rounded to the currency precision. [gap GL-A-055]

Every row must state what it changes. [gap GL-A-058]

| Effect | Party total | Item cost |
|---|---|---|
| Total | Yes | No |
| Cost only (for example, non-creditable or landed charges) | No | Yes |
| Total and cost | Yes | Yes |

On purchase documents a row may also be a deduction, which reverses its sign. A cost-only row is left out of the running total, but a later row may still be computed on its amount. The engine must refuse a cost-only deduction, unless it mirrors such a row on the linked source document (order, receipt, bill or quotation). [gap GL-A-058]

### Apportioning fixed charges

A fixed charge must be rounded to the currency precision and split over the lines it applies to, in proportion to their net value. The last such line takes the remainder, so the shares add up to the charge exactly. [gap GL-A-056]

- Lines to which the charge does not apply are left out of the denominator. If no line applies, the last line takes the whole charge.
- If the eligible net values add up to zero, the last eligible line takes the whole charge.
- Other charges spread over lines, such as landed cost, must use the same remainder rule. They are weighted by line net, or by quantity when the net values add up to zero. [gap GD-C-004]

### Tax-inclusive back-calculation

For each line the engine must express every included row as a slope (a fraction of net) plus a fixed amount per unit, then solve: [gap GL-A-054]

`net = (inclusive line amount − sum of fixed amounts × quantity) ÷ (1 + sum of slopes)`

| Included row | Slope | Fixed amount per unit |
|---|---|---|
| Percentage of net | Rate | None |
| Percentage of an earlier row's amount | Rate × that row's slope | Rate × that row's fixed amount |
| Percentage of an earlier row's running total | Rate × (1 + slopes up to that row) | Rate × fixed amounts up to that row |
| Rate per unit | None | The rate |
| Custom basis | None | Rate × registered base ÷ quantity (1 if zero) |

- A deduction row negates both values. Exclusive and not-applicable rows contribute nothing. A line-level rate override applies even when it is zero.
- Net is rounded to the currency precision. The engine must refuse a line whose slopes add up to −1. [gap GL-A-054]
- The engine must refuse an inclusive row that is a fixed amount or cost only. An inclusive row on an earlier row's amount needs that row inclusive. An inclusive row on a running total needs every row up to the referenced one inclusive. [gap GL-C-029]
- The gross amount the user entered wins. A residue between it and net plus taxes, less discounts, must be posted as an explicit rounding line if its size is at most the tolerance. The tolerance defaults to 5 units of the smallest tax precision (0.05 at two decimals). A larger residue is a check at level warn by default, not a refusal; an entity may raise or lower it, and going on is recorded and shown on the exception list. It goes to the round-off line if it is within the round-off bound, else to the unassigned postings account (a holding account for amounts with no resolved account) with an exception. It is never dropped. [decision SWEEP-R2-7] A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change the tolerance; the change is dated and audited. [gap GL-C-028] [decision CORE-7]

### Discounts on the whole document

A discount must be marked as either a trade discount (reduces taxable value) or a cash discount (does not). [gap GL-C-026]

- A trade discount states its basis: net total or grand total. A percentage, when given, replaces any entered amount: percentage × the chosen total, rounded to the currency precision. With no basis stated, the net total is used. [decision SWEEP-R2-8]
- A discount larger than the grand total before discount (for a negative document, one below it) is a check at level warn by default, not a refusal. An entity may raise or lower it, and going on is recorded and shown on the exception list. Equality raises no warning. [decision SWEEP-R2-8]
- A cash discount on the grand total reduces only the amount payable. It is not spread over lines and tax does not change. [gap GL-C-026]

A trade discount must be spread over lines in proportion to line net, and tax then recalculated. [gap GL-C-025]

- On the net-total basis, or when there are no tax rows, the denominator is the net total.
- On the grand-total basis, it is the grand total before discount less the fixed charges. Fixed charges are fixed-amount rows, per-unit rows and percentage rows computed on them. Cost-only amounts are not part of the total.
- Line net after discount = line net − discount × line net ÷ denominator. Round cumulatively and add each residue to the current line, so the line shares equal the discount.
- A discount with no basis uses the net total. [decision SWEEP-R2-8] A discount with a zero denominator must be refused. [gap GL-C-025]

### Rounding level and functional-currency amounts

The pack must declare for each tax component whether it is rounded per line or on the document total. Where the pack leaves it open, it is an entity setting that a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change, dated and audited. [gap GL-C-027] [decision CORE-7]

- Per line: round each line's tax and net to their currency precision.
- Per document: keep line values unrounded, and allocate cumulatively by group of lines with the same tax treatment. A line gets the rounded cumulative amount less what earlier lines received. Inclusive net amounts are allocated this way too. [gap GL-C-027]
- An exact half rounds away from zero, unless the rule pack names a statutory method or unit, which then takes precedence. The method is never taken from a programming library's default, and exact halves are tested. [gap GD-B-022] [gap GD-C-001]

Functional-currency totals must be derived in this order: [gap GL-C-033]

1. Round each charge row in document currency, convert it at the document rate and round again.
2. If the document carries any non-zero charge, even charges that cancel out, the functional grand total is the grand total converted and rounded.
3. Otherwise it is the functional net total.

Line tax detail must be held in functional currency by cumulative rounding. For each tax row, round the running document-currency tax, convert it and round again; a line's figure is the difference from the previous running value. Taxable value is held the same way. Line details must add up exactly to the document's tax for every component, in both currencies. Posting must be refused, naming the rows, if they do not. [gap GL-A-057]

### Selecting rates and rules

- A rate is selected only by classification code or tax class, business date and the declared conditions. There is no fallback through item group trees. [gap GL-A-059] A line with no matching tax rate is not refused. [decision SWEEP-R2-6]
  - A person may enter the tax treatment by hand, with a reason. [decision SWEEP-R2-6]
  - An unattended posting (API, agent or batch) posts the line with no tax, marks the document "tax undetermined" and raises an exception. [decision SWEEP-R2-6]
  - Before a document so marked is sent to a government system, the user is warned. [decision SWEEP-R2-6]
- A price band is tested on the line's final net rate per unit in functional currency, after line and document discounts. The rate must be selected again when a discount moves that net rate, with one further calculation pass. The pack row states whether each band bound is included; a tenant band includes both. A manual choice that is still valid is kept. An invalid one is replaced only with a visible notice. A return or note against an invoice keeps the original line's rate. [gap GD-A-048]
- `valid_from` and `valid_to` are both inclusive; a blank end is open. Publication must refuse two rows with the same keys and priority that share any day, including a shared boundary day, a common start or full containment. [gap GD-C-020]
- Every tax decision table must publish its hit policy. Where ranking applies, the row matching more conditions wins, then the higher priority; a remaining tie is refused at publication. No match must give an **unresolved** result, never a silent fall-through. A document line with no matching tax rate is then handled as above, not refused. [decision SWEEP-R2-6] A winning row that points to a retired tax class is refused; a lower-ranked row is not used instead. [gap GD-A-047] The line then has no matching tax rate and is handled as above. [decision SWEEP-R2-6]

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
| TAX-05 | Withholding with cumulative thresholds, certificates and advance-versus-bill tracking; salary tax withholding as its own determination kind [decision PAY-4] | P0 |
| TAX-06 | Determine, explain and what-if endpoints | P0 |
| TAX-07 | Place-of-supply override with mandatory reason and audit | P1 |
| TAX-08 | Tax-inclusive pricing with back-calculation and defined rounding | P0 |
