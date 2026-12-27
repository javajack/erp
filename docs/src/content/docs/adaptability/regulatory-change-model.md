---
title: "Regulatory change model"
description: "A taxonomy of how Indian tax and company law has actually changed, and the mechanism that absorbs each kind of change without a software release."
sidebar:
  order: 1
---

Rules change often, at short notice, and sometimes backwards in time. The platform's answer is to classify changes by **what they do to software**, and to give every class a mechanism that is already built.

## What history shows

The research traced dated changes across GST, direct tax and company law, and payroll and labour law. Three transitions are worth holding in mind because each stresses a different part of a system.

| Transition | What happened | What it stresses |
|---|---|---|
| E-invoicing threshold | The turnover threshold fell in five steps from ₹500 crore (1 October 2020) to ₹5 crore (1 August 2023), tested on a PAN basis against any preceding year since 2017-18. A separate 30-day reporting limit applies from 1 April 2025 at a different threshold | Thresholds as dated data; a derived fact (turnover history) that is distinct from the rule; two rules with different scopes that are easy to conflate |
| GST rate restructuring, September 2025 | FAQ on 3 September, rate notification on 17 September, IRIS rate master on 21 September and general start on 22 September (`10-165`, `10-180`, `10-032`, `10-166`); some goods were excluded from the general start; time-of-supply rules decide which rate applies when supply, invoice and payment straddle the date | Future-dated rate tables; date-selection rules; exceptions to a headline; products shipped support between the same day and several weeks later |
| Income-tax Act 2025 | From 1 April 2026 a new Act with new section numbers, "tax year" in place of previous year and assessment year, and renumbered forms. Events before the cut-over stay under the old Act even when settled after it | Legal references as labels, not keys; two regimes live at once; old-period corrections on old schemas |

Evidence: claims 10-078 to 10-085, 10-029, 10-030, 10-165 to 10-169, 10-180, 10-299, 10-022 to 10-026, 02-003 to 02-008. Change histories with counts by type are in [History of regulatory change](/evidence/regulatory-change-history/).

## Taxonomy

~~~mermaid
flowchart LR
  C[A change in law or portal] --> Q{What does it alter?}
  Q -->|a number| D[Data]
  Q -->|who or what it applies to| R[Rule]
  Q -->|a field or file layout| S[Schema]
  Q -->|steps people must take| W[Workflow]
  Q -->|how systems talk| I[Integration]
  Q -->|a return or statement layout| P[Report]
  Q -->|several at once| X[Compound]
  Q -->|a new tax or Act| N[Regime]
  Q -->|it is withdrawn or deferred| Z[Withdrawal]
~~~

| Class | Typical examples | Mechanism | Shipped as | Needs code? |
|---|---|---|---|---|
| **Data** | A rate, threshold, ceiling, due date, wage limit, interest rate | A new row in an effective-dated reference table | Pack data | No |
| **Rule** | Who must e-invoice; which supplies are under reverse charge; credit restrictions; exemption for a class | A new version of a decision table, with scoped predicates and exceptions | Pack rules | No |
| **Schema** | A document number growing from 12 to 14 digits; a new mandatory field; a new enum value | Versioned document and payload schemas; identifiers stored as text; both widths accepted during transition | Pack schema | Rarely |
| **Workflow** | Mandatory second-factor on a portal; accept or reject actions on supplier invoices; a new approval step | Pack-defined state machines and task templates; a pause for human action where the portal demands it | Pack workflow | No |
| **Integration** | A portal API version; a new authentication handshake; payload encryption | Versioned connector adapters with contract tests against the sandbox; no silent downgrade | Connector release | Adapter only |
| **Report** | A return table split in two; new columns in a statement; a renumbered form | Declarative return schema mapping stored facts to form fields, by form version | Pack report | No |
| **Compound** | A new document sub-type that needs an enum, a payload change, validations and a posting rule together | A coordinated pack release whose parts activate together | Pack bundle | Sometimes |
| **Regime** | A new tax; an Act replaced wholesale | A new pack or a new major pack version running beside the old one; stable concept codes with a dated legal reference map | New pack | Engine only if a new primitive is needed |
| **Withdrawal** | A planned change put on hold; a provision omitted | A supersession record; enforcement switched off while captured data and history stay | Pack flag | No |

Real instances for each class, from the evidence: a new 40% rate row (data, 10-032); relaxation of validation errors for one HSN line from a date (rule, 10-187); e-way bill number moving to 14 digits (schema, 10-276); portal multi-factor sign-in (workflow, 10-031); replacement of e-way bill authentication with full-payload encryption (integration, 10-217); new columns in GSTR-7 (report, 10-314, 10-382); reverse-charge self-invoice types with their own codes and validations (compound, 10-033 to 10-036); the July 2026 hold on mandatory ship-to GSTIN (withdrawal, 10-278).

### How often each class occurs

The [regulatory change history](/evidence/regulatory-change-history/) classifies 455 dated changes found in the research across GST, direct tax and company law, payroll, and platform interfaces.

| Class | Count | Share |
|---|---|---|
| Rule or condition | 115 | 25% |
| Rate or threshold value | 111 | 24% |
| Workflow or process step | 92 | 20% |
| Document or return schema | 51 | 11% |
| Withdrawal, deferral or reversal | 33 | 7% |
| Report format | 20 | 4% |
| Whole regime | 20 | 4% |
| Integration or API | 13 | 3% |

Three design consequences follow. First, about half of all changes are a value or a condition, which is exactly what decision tables and reference data absorb without code. Second, one change in fourteen is a withdrawal or deferral, so every scheduled rule must be cancellable and every activation reversible. Third, notice is short: the six e-invoicing threshold steps gave between 24 and 83 days, and the September 2025 rate restructuring took effect 19 days after the Council announced it. Classification is a judgment made during the research, and recent years are better documented than early ones.

## Design rules that follow

1. **Every number that law can change is data.** No rate, threshold or date appears in code or in a posting rule; rules refer to named reference values.
2. **Dates are chosen by rule, not assumed.** Which date governs (supply, invoice, payment, credit, receipt) is itself a rule with a trace. A user override of that date is at level ask for a reason; approval is an option the entity may set. [decision SWEEP-CMP-12] Every override of a check is recorded and shown on the exception list.
3. **Two time axes.** Each rule row has the period it applies to and the period during which it was the known rule. See [rule packs](/adaptability/rule-packs/#two-time-axes-for-rules).
4. **Facts are separate from rules.** "Aggregate turnover in any year since 2017-18" is a maintained fact with its own history; the threshold it is compared with is data; the comparison is a rule.
5. **Stable concept codes.** Sections, form numbers and notification numbers are labels attached by date.
6. **Announcement is not law.** Recommendation, notified text, clarification, technical enforcement and withdrawal are distinct statuses of a source. Only notified text activates a rule; the rest create watch items.
7. **Portals move separately from law.** A portal may enforce later, earlier or differently. Connector behaviour is versioned on its own dates.
8. **Old periods stay on old rules and old schemas.** A correction to a 2025 statement in 2027 uses the 2025 form.
9. **Incomplete facts stop automation.** If a rule cannot be decided (missing classification, conflicting evidence, two rows matching), the result is "needs review", never a default. The document is not held: it posts with the undecided item marked and an exception raised, and a person may decide it by hand with a reason [decision SWEEP-CMP-15].
10. **Nothing submitted is edited.** A correction is a new, linked submission.

## Readiness measures

The platform tracks four separate clocks for every change, because competitors' release notes show that a dated help article proves little about when customers were actually ready.

| Clock | From | To |
|---|---|---|
| Interpretation | Official publication | Reviewed pack draft |
| Release | Reviewed draft | Pack available to tenants |
| Activation | Pack available | Tenant running it (automatic for data and rules) |
| Acceptance | Activation | First document accepted by the government system under the new rule |

Target: data and rule changes interpreted and released before their effective date whenever the notification precedes it; same day otherwise.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| REG-01 | Change taxonomy applied to every pack change, recorded on the change note | P0 |
| REG-02 | All rates, thresholds, ceilings and due dates as named effective-dated reference values | P0 |
| REG-03 | Date-selection rules with trace; overrides ask for a reason, and approval is optional [decision SWEEP-CMP-12] | P0 |
| REG-04 | Maintained derived facts (turnover history, year-to-date payments) with their own history | P0 |
| REG-05 | Source status model: recommended, notified, clarified, enforced, withdrawn | P1 |
| REG-06 | Old-period corrections on the schema and rules of that period | P0 |
| REG-07 | "Needs review" outcome when a rule cannot be decided | P0 |
| REG-08 | Four readiness clocks measured and published per change | P2 |
