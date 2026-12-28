---
title: "Tax engine"
description: "A generic, rule-driven engine that determines and computes transaction taxes and withholdings, independent of any one law."
sidebar:
  order: 9
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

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

The exact calculation order, rounding and exception paths are in [Detailed rules](#detailed-rules).

## Facts the engine reads

| Fact | Source |
|---|---|
| Business date | Document |
| Supplier registration and kind | Selling establishment on sales, vendor and selected site on purchases [review S1-62] |
| Recipient registration, kind, state | Buying party on sales, receiving establishment on purchases. Resolve both endpoints independently for internal transfers [review S1-62] |
| Place of supply | Derived by pack rules from ship-to, bill-to, service type and location of performance; can be overridden with a reason |
| Classification code and tax class | Catalogue item or expense category |
| Document type and purpose | Sale, purchase, advance, return, transfer between own branches, import, export, capital goods, personal use |
| Value components | Price, discounts before and after supply, freight, packing, insurance |
| Cumulative totals | Covered credits and payments counted once per obligation for threshold-based withholding [review S1-66] |
| Salary tax facts | From payroll, for salary tax withholding: the pay projection, declarations, tax regime and periods remaining [decision PAY-4] |
| Declarations and certificates | Lower-deduction certificate, exemption declaration, letter of undertaking |

## Stored once, never recomputed

Tax lines are computed when the document is prepared, shown for review, and **stored on the document at posting**. Reports and returns read stored lines. A later rate change cannot alter an old invoice. Keep immutable submitted payloads and acknowledgements. Bridge filed lines to later book adjustments, unmatched evidence and pending amendments by registration, return period, source line and component. [review S1-64]

- While a document is a draft, the engine must recalculate it from its current facts. After posting, nothing may recalculate it. A tax class that has since been retired, and is already saved unchanged on a draft line, must not by itself block saving. Warn on inactive classes and mark unresolved unless manually determined. Enforce scope. [gap GL-B-009] [review S1-64]
- All stored figures of a document (line tax, totals, withholding and after-tax amounts) must come from one calculation pass and be saved together. If withholding changes a tax line, every figure that depends on it must be recomputed before saving. [gap GD-B-023]
- [review S1-64] Use a tax override permission, defaulting to people. Ask for a reason by default. Agents may propose a change within scope. The trace must keep the computed value, the override, the actor and the reason, and the override must be audited. [gap GD-B-020]

Every stored line keeps a **trace**. Synthetic local example with both supplier and place of supply in state 29. Show one component below and an equal state component in the second stored line. This fixture covers one room for one day priced above the rule pack's accommodation band limit (`in.gst.accommodation_price_band`) (`01-273`, `01-275`). [review S1-62]

~~~json
{
  "component": "IN.GST.CGST",
  "base": "8000.00",
  "rate": "0.09",
  "amount": "720.00",
  "treatment": "output_tax",
  "trace": [
    {"table": "in.gst.regime", "row": 4, "pack_version": "in-2026.12.1"},
    {"table": "in.gst.place_of_supply", "row": 11, "result": "state:29"},
    {"table": "in.gst.components", "row": 2, "because": "ordinary local supply in state 29"},
    {"table": "in.gst.rates", "key": {"tax_class": "accommodation", "price_band": "A"}, "valid_from": "2025-09-22"}
  ]
}
~~~

The trace is what an auditor, a user or an agent reads to answer "why this tax?".

[review S1-124] For domestic hotel lodging with both parties and property in India derive place from the property (`R-SGT-007`). For the illustrative 8,000 local supply the two 9% components total 1,440 (`R-SGT-006`). Store the price band and input conditions separately.

[review S1-124] Test the separate integrated tax example effective 1 November 2026 (`R-SGT-005`). For accommodation bought at 10,000 plus 1,800 tax and resupplied under the example's 5% entry, the same-line input cap is 500. If otherwise eligible debit input 500 and cost 11,300 against AP 11,800. Preserve the 1,300 restricted share and link it to the input and onward supply lines.

## Withholding uses the same engine

Withholding and collection at source are taxes determined on a different trigger.

| Aspect | Transaction tax | Withholding |
|---|---|---|
| Trigger | Supply (invoice, advance where the law says) | Pack event by category, including earlier of credit or payment, payment only or collection [review S1-65] |
| Base | Taxable value of the supply | By category. For covered resident services exclude separately stated GST. For covered goods exclude GST separately identified by agreement at seller credit. Use gross on earlier payment (`11-064`, `11-080` to `11-082`, `11-085`, `12-035`) |
| Threshold | Usually none per transaction | Per transaction and cumulative per party per year |
| Rate modifiers | Classification, price band | Payee type, tax-identifier status, lower-rate certificate |
| Posting role | Output tax, input credit | Tax withheld payable (when paying), tax withheld receivable (when the customer deducts) |

Because advance and invoice both trigger evaluation, the engine keeps a running **withholding ledger per party and category** so that tax already deducted on an advance is not deducted again on the bill.

[review S1-65] Preserve Act, tax year, applicable section and table item per trigger. For earlier-of cases a March 2026 credit paid in April stays under the 1961 Act. From 1 April 2026 use the Income-tax Act 2025 with applicable section 393 items for non-salary deductions and 394 for collection (`R-SIT-001`). Test the reverse sequence with an advance. Retain old references on revisions of earlier obligations. Apply the category's own base and timing exceptions.

[review S1-66] Lock the pack-defined aggregation key (deductor scope, payee tax identity across aliases, category and year) and shared certificate limits. Store prior base, eligible delta, threshold method (whole or excess), previous withholding and linked advance uses. Post only the incremental obligation with that movement. Rebuild affected later calculations in trigger order on backdating, undo or identity merge. Propose linked differences and filing corrections without rewriting history. Test two branches each below but jointly over a threshold.

A withholding amount may be fixed in functional currency (zero is a valid fixed amount). That figure, rounded to the currency precision, is authoritative for posting and returns. The document-currency amount stays as computed; it must not be reconverted or used to restate the fixed figure. [gap GL-A-061]

### Salary tax withholding

Salary tax withholding is a determination kind of its own. [decision PAY-4]

| Aspect | Salary tax withholding |
|---|---|
| Trigger | Project at payroll. Ordinary salary under section 392(1) triggers on actual payment `R-SIT-002` [decision PAY-4] [review S1-65] |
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

[review S1-71] Return an aged queue with source, amount at risk, due date, owner and correction preview. Include foreign card services without reverse-charge review or self-invoice evidence, credit statement gaps by year and section, expired certificates, unmatched shipping and invoice values, and pending eligibility. API and MCP use the same scoped filters and cursor.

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
| Custom basis registered by a pack | Rate × the registered base, unresolved if absent [review S1-67] |

[review S1-67] Mark unresolved a row that depends on an earlier row when it is the first row, when the reference is missing, zero or negative, or when it points to itself or a later row. Warn on and ignore a row reference on the net-value, per-unit and fixed bases. A fixed row carries no rate. Each running total is the previous total (the net for the first row) plus the signed row amount; where the component is [rounded per line](#rounding-level-and-functional-currency-amounts), it is rounded to the currency precision. [gap GL-A-055]

[review S1-67] For unresolved dependencies list all affected rows. Offer manual determination or the tax-undetermined path below. Preserve known components and stated gross. A known supplier charge awaiting classification goes to pending or unassigned with the source amount. Never infer exemption.

Every row must state what it changes. [gap GL-A-058]

| Effect | Party total | Item cost |
|---|---|---|
| Total | Yes | No |
| Cost only (for example, non-creditable or landed charges) | No | Yes |
| Total and cost | Yes | Yes |

On purchase documents a row may also be a deduction, which reverses its sign. A cost-only row is left out of the running total, but a later row may still be computed on its amount. Warn on a cost-only deduction, unless it mirrors such a row on the linked source document (order, receipt, bill or quotation). [gap GL-A-058] [review S1-67]

### Apportioning fixed charges

A fixed charge must be rounded to the currency precision and split over the lines it applies to, in proportion to their net value. Use cumulative rounded shares in stable source order. The last eligible line takes the remainder, so the shares add up to the charge exactly. [gap GL-A-056] [review S1-68]

- Lines to which the charge does not apply are left out of the denominator. If none applies retain the charge separately as unallocated with a warning. [review S1-68]
- If the eligible net values add up to zero, weight by absolute quantities, otherwise spread equally with a warning. Separate sales and returns before allocating. [review S1-68]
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
| Custom basis | None | For constant base and nonzero quantity use rate × base ÷ quantity. At zero quantity subtract the constant once per line [review S1-68] |

- [review S1-68] Keep unsigned row coefficients for amount references. Apply deduction signs only when accumulating totals and solving. Exclusive and not-applicable rows contribute nothing. A line-level rate override applies even when it is zero.
- [review S1-68] Round net at the selected rounding level. A zero divisor or nonlinear base without a verified solver is unresolved. [gap GL-A-054]
- [review S1-68] Mark unresolved an inclusive row that is a fixed amount or cost only. An inclusive row on an earlier row's amount needs that row inclusive. An inclusive row on a running total needs every row up to the referenced one inclusive. [gap GL-C-029]
- The gross amount the user entered wins. A residue between it and net plus taxes, less discounts, must be posted as an explicit rounding line within both tolerance and posting bound. The tolerance defaults to 5 units of the smallest tax precision (0.05 at two decimals). A larger residue is a check at level warn by default, not a refusal; an entity may raise or lower it, and going on is recorded and shown on the exception list. In all cases respect the posting bound. Above it use unassigned only by explicit choice with a reason, else keep the proposal for correction. It is never dropped. [decision SWEEP-R2-7] A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change the tolerance; the change is dated and audited. [gap GL-C-028] [decision CORE-7] [review S1-68]

### Discounts on the whole document

A discount must be marked as either a trade discount (test eligibility separately) or a cash discount (no automatic tax reduction). [gap GL-C-026] [review S1-69]

- A trade discount states its basis: net total or grand total. A percentage, when given, replaces any entered amount: percentage × the chosen total, rounded to the currency precision. With no basis stated, the net total is used. [decision SWEEP-R2-8]
- A discount larger than the grand total before discount (for a negative document, one below it) is a check at level warn by default, not a refusal. An entity may raise or lower it, and going on is recorded and shown on the exception list. Equality raises no warning. [decision SWEEP-R2-8]
- A cash discount on the grand total reduces only the amount payable. It is not spread over lines and tax does not change. [gap GL-C-026]

A trade discount must be spread over lines in proportion to line net, and tax then recalculated only on qualifying changes. [gap GL-C-025] [review S1-69]

- On the net-total basis, or when there are no tax rows, the denominator is the net total.
- On the grand-total basis, it is the grand total before discount less the fixed charges. Fixed charges are fixed-amount rows, per-unit rows and percentage rows computed on them. Cost-only amounts are not part of the total.
- Line net after discount = line net − discount × line net ÷ denominator. For proportional taxes use cumulative rounding. On a grand basis net reduction plus tax reduction equals the discount. For 100 plus 10 tax and gross discount 11, final net 90 plus 9 gives 99. For mixed bands or nonproportional taxes allocate the gross reduction first by variable gross and solve each inclusive amount, checking the forward total. [review S1-69]
- A discount with no basis uses the net total. [decision SWEEP-R2-8] Warn on zero denominator and offer explicit amounts or a separate commercial adjustment. [gap GL-C-025] [review S1-69]

### Rounding level and functional-currency amounts

The pack must declare for each tax component whether it is rounded per line or on the document total. Where the pack leaves it open, it is an entity setting that a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) may change, dated and audited. [gap GL-C-027] [decision CORE-7]

- Per line: round each line's tax and net to their currency precision.
- Per document: keep line values unrounded, and allocate cumulatively by group of lines with the same tax treatment. A line gets the rounded cumulative amount less what earlier lines received. Inclusive net amounts are allocated this way too. [gap GL-C-027]
- An exact half rounds away from zero, unless the rule pack names a statutory method or unit, which then takes precedence. The method is never taken from a programming library's default, and exact halves are tested. [gap GD-B-022] [gap GD-C-001]

Functional-currency totals must be derived in this order: [gap GL-C-033]

1. Round each charge row in document currency, convert it at the document rate and round again.
2. If the document carries any non-zero charge, even charges that cancel out, the functional grand total is the grand total converted and rounded.
3. Otherwise it is the functional net total.

Line tax detail must be held in functional currency by cumulative rounding. For each tax row, round the running document-currency tax, convert it and round again; a line's figure is the difference from the previous running value. Taxable value is held the same way. Line details must add up exactly to the document's tax for every component, in both currencies. Allocate by stable ordinal within registration, component, rate and treatment. On mismatch name the rows and retain the unresolved computation for repair. Never publish contradictory totals. Store any statutory valuation rate separately from book FX. [gap GL-A-057] [review S1-70]

### Selecting rates and rules

[review S1-63] Record supply, invoice, book receipt and bank credit dates by portion. Under CGST section 14, when supply and invoice or payment straddle a rate change, use the earlier invoice or receipt if both are on the opposite side from supply. If they straddle each other, take the event on the supply side. Use earlier book receipt or bank credit subject to the bank-credit proviso beyond four working days after change (`R-SGT-001`). Keep the chosen event and calendar in the trace.

[review S1-63] Test both sides of 22 September 2025 including an exception such as cigarettes (`R-SGT-002`). Include the heading 2202 classification amendment in 01/2026 Central Tax (Rate) to 09/2025 (`R-SGT-003`). Version classification, conditions and effective dates separately from publication. Test excluded, exempt, nil, zero-rated, reverse-charge and ordinary supplies as distinct outcomes.

- A rate is selected only by classification code or tax class, pack-derived tax point and the declared conditions. There is no fallback through item group trees. [gap GL-A-059] A line with no matching tax rate is not refused. [decision SWEEP-R2-6] [review S1-63]
  - A person may enter the tax treatment by hand, with a reason. [decision SWEEP-R2-6]
  - An unattended posting (API, agent or batch) posts the line with no tax, marks the document "tax undetermined" and raises an exception. [decision SWEEP-R2-6]
  - Before a document so marked is sent to a government system, the user is warned. [decision SWEEP-R2-6]
- A price band is tested on the line's final net rate per unit in functional currency, after line and document discounts. Evaluate each candidate against its own recomputed final net, including discounts. If no unique consistent result exists or quantity is zero, show candidates as unresolved. The pack row states whether each band bound is included; a tenant band includes both. A manual choice that is still valid is kept. An invalid one is replaced only with a visible notice. Use the original rate for a reversal of that supply. For a correction of the original tax rate show the revised treatment and post the difference. [gap GD-A-048] [review S1-70]
- `valid_from` and `valid_to` are both inclusive; a blank end is open. At publication warn on two rows with the same keys and priority that share any day, including a shared boundary day, a common start or full containment. [gap GD-C-020] [review S1-70]
- Every tax decision table must publish its hit policy. Where ranking applies, the row matching more conditions wins, then the higher priority; a remaining tie is unresolved. No match must give an **unresolved** result, never a silent fall-through. A document line with no matching tax rate is then handled as above, not refused. [decision SWEEP-R2-6] A winning row that points to a retired tax class is unresolved. A lower-ranked row is not used instead. [gap GD-A-047] The line then has no matching tax rate and is handled as above. [decision SWEEP-R2-6] [review S1-70]

## Boundaries

- The engine computes; it does not decide whether a party's registration is genuine or a credit is ultimately allowable in assessment. It records the facts and the rule applied.
- Models never compute tax. An agent may propose a classification code for an item or flag a likely wrong place of supply; the determination and arithmetic are always the engine's.

## Evidence by tax share

[core] TAX-03 to TAX-05 extend [J028, J037, J047 to J049, J055, J166 and J174](/core/posting-rule-catalogue/) and [claim movements](/core/posting-rule-catalogue/#refund-and-currency-variants). Keep legal mappings in [dated India tables](/compliance/gst/). These are regression fixtures for platforms, wholesale, imports, exports, contractors and service suppliers.

| [core] Trace | Expected result |
|---|---|
| Operator line | Save supplier, operator, registration, liable party, period, original disclosure and summary-only reference. For the [platform example](/sectors/deep-dives/ecommerce-and-d2c-sellers/) `D-ECM-009`, 1,000 already reported and repeated in 14(a) remains 1,000. A separate operator-liable 14(b) line routes to its mapped summary with no seller output. Test food delivery as well |
| Evidence before or after cash | Match observations many to many to deductions by deductor, tax identity, year of claim, type and head. Keep accepted, filed, credited and applied amounts separate. On 5 collected and accepted hold the asset at 5 through filing. Only confirmed cash credit clears it once (`D-ECM-010`). Replaying advice never repeats J055 or J166 |
| Credit lineage | Carry root assessment, each superseding revision, registration transfer pair, paid, eligible, held, released, used, reversed and restored units. Reassign by paired decrease and increase with evidence. Preserve balances under prior registrations as of each cut |
| Supplier note | IMS acceptance alone changes no journal. For a face credit of 50 with 30 availed and 10 of that already reversed, evaluate at most 20 of further availed reversal. Track unused and pending separately. Clear overlapping causes before restoration. Restore only the eligible reversed share and record utilisation separately |
| Claim run | Freeze registration, source and filing dates, item shares, turnover, eligibility, exclusions, formula version, ledger evidence and committed positions. Replay the saved cut exactly. Later amendments create a compared version. Bind actual debits, offsets, recredits and recoveries to the same head and remaining amount |
| Withholding election | Join annual declarations, ownership intervals, election version, covered payees and payments at trigger time. Late hire or subcontractor evidence lists affected historical payments and proposes deltas by filing. Leave filed history intact |

[core] Warn on ambiguous evidence, late declarations, mixed periods and unexplained credit. Ask for a reason on third-party exposure. Display the return consequence and preserve unresolved proof without implying confirmation.

[pack] Choose operator and assessment column maps, labels, review thresholds and evidence views. Classification, liability and credit remain with TAX-04.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| TAX-01 | Five-step engine driven entirely by pack-supplied decision tables and rate tables | P0 |
| TAX-02 | Multiple regimes on one document | P0 |
| TAX-03 | Effective-dated rates keyed by classification and conditions | P0 |
| TAX-04 | Tax lines stored at posting with determination trace | P0 |
| TAX-05 | Withholding with cumulative thresholds, certificates and advance-versus-bill tracking; salary tax withholding as its own determination kind [decision PAY-4] | P0 |
| TAX-06 | Determine, explain and what-if endpoints | P0 |
| TAX-07 | Place-of-supply override with reason check and audit [review S1-64] | P1 |
| TAX-08 | Tax-inclusive pricing with back-calculation and defined rounding | P0 |

## Open questions from review

[review S1-71] Which later central and State notifications, corrigenda, category-specific withholding circulars and transitional exceptions through 28 December 2026 change these fixtures? The official list of central GST notifications to December 2026 was read, and the changes that affect calculation are recorded with sources in the [GST page](/compliance/gst/#rules-settled-by-the-second-legal-review) [review L1-124]. State copies of each notification were not. The review verified selected boundaries, not a complete notification consolidation. For income tax, circulars under the 1961 Act continue where not inconsistent with the 2025 Act (`S-LIT-002`, `S-LIT-003`), and the [base rules](/compliance/withholding-tax/#whether-the-base-includes-gst) say which rows leave out GST. [review L2-001]
