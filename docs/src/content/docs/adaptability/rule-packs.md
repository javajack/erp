---
title: "Rule packs"
description: "How compliance and accounting rules are packaged, versioned, tested and delivered as data, so that a change in law is a content release and not a software release."
sidebar:
  order: 2
---

[core] Rule infrastructure and jurisdiction content. [pack] Industry settings use published extension points.

[core] A **rule pack** versions jurisdiction content, posting rules, tests and forms. [pack] A [sector pack](/sectors/) selects published parameters, account roles, names, formats and reports. It cannot supply a new calculation or posting path. The order below resolves data within the [three layers](/product/layer-map/).

## What a pack contains

| Artefact | What it is | Example (India pack) |
|---|---|---|
| Reference data | Effective-dated tables | Tax rates by classification; state codes; withholding rates and thresholds; statutory wage ceilings; due dates; holiday calendars |
| Decision tables | Conditions to outcomes | Which tax components apply; credit eligibility; reverse charge applicability; e-invoice applicability; which approval applies where the entity has set approval, the default being to ask for a reason; approvals that separate duties, such as for a payment, a bank detail change or a claim that pays the person who raised it, are access rights that this default does not lower [decision SWEEP-CMP-12] |
| Formulas | Named computations | Interest on late payment; depreciation methods; rounding conventions |
| Posting rules | Event to journal templates | Tax lines, withholding lines, statutory payroll liabilities |
| Document definitions | Types, mandatory fields, statutory sub-states, number-series constraints | Tax invoice, bill of supply, self-invoice, receipt voucher |
| Validations | Checks with messages and severities | Registration number checksum; classification code length by turnover |
| Return and report schemas | Mapping from stored facts to form fields | Each statutory return, by version of the form |
| Workflows | State machines and task templates | Supplier-invoice acceptance cycle; return filing steps; compliance calendar tasks |
| Connectors | Adapters to government and partner systems, by API version | Invoice registration, movement documents, return upload, verification services |
| Legal reference map | Internal concept to the legal provision in force by date | Withholding category to section or table entry, under the old and new Acts |
| Templates | Chart of accounts, settings, print layouts | Entity-type and industry starting points |
| Test cases | Golden inputs and expected outputs | An invoice on each side of a rate change |
| Change notes | Human- and agent-readable description of each version | "From this date, rate for these classes changes from X to Y" |

## Layering

~~~mermaid
flowchart TB
  Base[Base pack<br/>country-neutral accounting] --> IN[Country pack: India]
  IN --> ST[State content<br/>where states differ]
  IN --> IND[Industry settings at published extension points]
  IND --> TEN[Tenant overrides<br/>at declared extension points]
  ST --> TEN
~~~

A tenant never edits pack content. It overrides at **extension points** the pack declares (for example, "additional validation on purchase bills", "extra posting lines for sales", "custom approval rows"). Overrides live in the tenant's own layer, so pack updates apply cleanly and conflicts are detectable.

At each extension point declare keys, type, scope, merge mode, effective interval, default and permitted writers. Resolve base then country, applicable state and industry rows, then tenant. Sibling value collisions need an explicit resolver or a visible unresolved result. Keep statutory results beside the elected treatment. For conflicting business checks use the more permissive level and record the conflict. Apply the [shared checks](/compliance/pack-architecture/#shared-checks) to tenant formulas too. [review S4-61]

## Two time axes for rules

Law changes prospectively, retrospectively, and sometimes after the fact (an extension notified after the original due date). Every rule row therefore carries two kinds of time:

| Axis | Field | Question it answers |
|---|---|---|
| Effective time | `valid_from`, `valid_to` | For a transaction dated D, which rule applies? |
| Knowledge time | `recorded_at`, `superseded_at` | Which version had the system recorded at instant K? [review S4-62] |

Use inclusive starts and exclusive ends with open-ended nulls. Convert inclusive statutory end dates once. Resolve legal days in the jurisdiction's timezone and store recording instants in UTC with an ordered tie-breaker. Keep source `published_at` separate. Append supersessions, splitting only the affected effective interval. Apply both axes to facts, mappings and elections too.

Record tenant activations. Bind each decision to immutable bundle and dependency digests, engine version, fact revisions, selected dates, settings, rounding and overrides. Replay as posted from those inputs. Re-evaluation as known later is a separate diff. Test an April-effective rule published in June, recorded in July and adopted in August. July's historical result must survive August activation.

This makes three behaviours possible:

1. **Future-dated changes** are loaded when notified and take effect by themselves on the date. Users see a notice in advance with the documents and settings it will touch.
2. **Retrospective changes** insert a new version for past dates. The platform lists the posted documents that would compute differently, with amounts, and proposes the corrections. Nothing changes silently.
3. **Reproducibility**: any old document can be recomputed "as the rules were known then" for audit, and "as they are known now" for remediation.

## Stable concepts, changing labels

Legal references are labels, never keys. Each concept has a permanent internal code; the legal reference map supplies the label for a date.

| Internal code | Until a date | From the next date |
|---|---|---|
| `wht.contract_payment` | Section number under the earlier Act | Section and table entry under the replacing Act |
| `gst.rate_class.standard` | Rate that applied before a restructuring | Rate after it |
| `form.wht.quarterly.non_salary` | Old form number | New form number |

For pure renumbering add labels selected by legal event date. For a changed trigger, base, exemption, form or transition provision version the corresponding rules too. A split or merger keeps predecessor links and explicit predicates, with ambiguous mappings sent to review. Preserve original labels on historical copies. [review S4-63]

## The rules engine

One engine evaluates all decision tables. Here PAN turnover must exceed the threshold held as `in.gst.einvoice_threshold` in any preceding financial year from 2017–18. Covered exports pass the buyer test (`01-076`, `01-084`, `R-CMP-033`, `R-CMP-034`, `R-CMP-035`). This historical example covers outward documents only. Derive exclusions by issuer and registration and coverage by dated document kind. Route recipient documents to the [GST rules](/compliance/gst/) separately. [review S4-64]

~~~yaml
table: in.gst.einvoice_applicability
version: 7
valid_from: 2023-08-01
published_at: 2023-05-10
inputs:
  - registration.kind
  - entity.pan_max_preceding_fy_turnover_from_2017_18
  - document.type
  - party.kind
  - supply.is_export
  - issuer.exempt_class
  - document.covered_outward_kind
hit_policy: first
rows:
  - when: { issuer.exempt_class: true }
    then: { applicable: false, reason: exempt_class }
  - when: { document.covered_outward_kind: false }
    then: { applicable: false, reason: document_type }
  - when: { supply.is_export: false, party.kind: [consumer, unregistered] }
    then: { applicable: false, reason: b2c }
  - when: { entity.pan_max_preceding_fy_turnover_from_2017_18: "> threshold(in.gst.einvoice_threshold)" }
    then: { applicable: true }
  - otherwise: { applicable: false, reason: threshold_not_exceeded }
legal_ref: in.gst.notification.einvoice
tests: [einv_threshold_boundary, einv_b2c, einv_exempt_bank, unknown_turnover, excluded_kind, export]
~~~

| Property | Reason |
|---|---|
| Tables, not code | Reviewable by a tax professional; diffable; safe to hot-load |
| Declared inputs | The engine knows which facts a rule reads, so it can find the documents a change affects |
| Derived facts | Reusable computed inputs (aggregate turnover, year-to-date payments to a party, days outstanding) defined once |
| Hit policy | First match, unique match or collect, stated per table |
| Thresholds as reference data | The number lives in a dated table so a threshold change is a data row |
| Trace | Every evaluation returns the row that fired; stored with the document |
| No side effects | Rules decide; documents and engines act |

Where a table is not expressive enough, a pack may include a **formula** in a restricted expression language (arithmetic, dates, lookups, no loops or I/O). Anything beyond that is a platform feature, released as software.

### Deterministic evaluation

[review S4-65] Use true, false and unknown. Missing input that could change the answer yields needs review, including before an otherwise row. Order first-match rows by priority and stable ID. Flag tied conflicting priorities. Unique expects one hit. Collect uses a named reducer and deduplicated row IDs. Trace rejected predicates and missing facts within the caller's grants. Use decimal units, explicit scale, tie rule and rounding stage. Zero divisors, overflows and cycles give unresolved results with manual or holding paths. Never use a non-positive FX rate.

Compile dependencies once per digest. Index consumers by fact, scope, concept and date range. Recompute affected partitions from a consistent ledger watermark with stable cursors. Include newly qualifying records and previous non-matches. Catch up later events before applying results. A unique source, old result and target revision identify one adjustment proposal. Revalidate before posting and apply only the outstanding delta.

## Release pipeline

~~~mermaid
flowchart LR
  W[Watch official sources] --> D[Draft change:<br/>impact note + pack diff + tests]
  D --> R[Review by compliance expert]
  R --> T[Run pack test suite and<br/>sampled tenant golden cases]
  T --> S[Staged release:<br/>sandbox tenants, then all]
  S --> N[Notify tenants:<br/>what changes for you]
  N --> A[Auto-activate on effective date]
  A --> M[Monitor: rejects from portals,<br/>support signals, rollback if needed]
~~~

| Stage | Detail |
|---|---|
| Watch | Gazette, tax-department circulars and notifications, portal advisories, API release notes. An agent monitors, classifies by the [change taxonomy](/adaptability/regulatory-change-model/) and opens a draft |
| Draft | Structured: what changed, effective date, affected artefacts, proposed rows, new tests. Ambiguities are listed as open questions, never guessed |
| Review | A qualified person approves. No pack content ships on model output alone |
| Test | Pack tests, time-boundary tests, and replay against anonymised real documents to measure blast radius |
| Stage | Version pinned per tenant; sandbox first |
| Notify | Per-tenant impact: "37 items change rate; 4 recurring invoices will compute differently; your price-inclusive items will change margin" |
| Activate | By effective date by default, subject to tenant policy and separate source status [review S4-66] |
| Monitor | Compare rejects and calculation differences by version. Roll back the active pointer separately from remediation [review S4-66] |

Bind expert review to a signed manifest listing component digests, dependencies, schema readers, engine minimum and connector capabilities. Verify publisher authority and integrity. Apply the [shared commands](/compliance/pack-architecture/#commands-and-jobs) to publish, pin, activate and withdraw. Swap the entire tenant manifest by expected revision. Readers pin one snapshot. Include tenant and digest in cache keys. A race with posting uses one complete version or returns a changed preview. An incompatible bundle leaves the last trusted version visible with a warning and manual path. [review S4-66]

Rollback is a new activation event. Preserve old readers, approvals, submissions and replies. Reconcile unknown outcomes before another attempt. Show affected postings for linked adjustments. Test a crash between staging and activation and rollback after one acknowledgement.

## What tenants control

| Control | Options |
|---|---|
| Activation | Automatic (default) or approve-before-activate for a short window, for groups with change control |
| Sandbox preview | Run their own documents under the upcoming version |
| Overrides | At extension points; tested against pack tests on every pack update |
| Interpretation choices | Where the law allows options (for example, rounding, a valuation method), the pack exposes a setting with the default most businesses use |
| Pinning | Pinning is meant for the notice window. Staying on an expired statutory version after it is a check at level warn that shows what the old rules do to the statutory reports; the entity may raise it. [decision SWEEP-CMP-29] Every override of a check is recorded and shown on the exception list. |

## Detailed rules

### Whole-rupee GST amounts

- The India pack must offer whole-rupee rounding of GST as an entity setting, changed by the entity's finance administrator, dated and audited. The pack names the default and the tie rule as dated parameters. [gap GL-C-032]
- When enabled for INR documents of an India entity with INR functional currency, round each document tax account total once from precise amounts. Allocate the difference to lines by largest remainder with stable line ID ties. A foreign currency at parity remains foreign. Other cases use currency precision with a positive conversion rate where needed. Balance any gross residual within the configured round-off bound or offer unassigned posting. Compute return rounding separately and show the bridge. [gap GL-C-032] [review S4-67]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PCK-01 | Packs containing the artefact types above, versioned as a unit | P0 |
| PCK-02 | Base, country, state, industry and tenant layers with declared extension points | P0 |
| PCK-03 | Effective time and knowledge time on every rule row | P0 |
| PCK-04 | Stable internal concept codes with a dated legal reference map | P0 |
| PCK-05 | Decision-table engine with declared inputs, derived facts, hit policies and traces | P0 |
| PCK-06 | Impact analysis for future-dated and retrospective changes | P1 |
| PCK-07 | Release pipeline with expert review, tests, staging, notification and rollback | P0 |
| PCK-08 | Tenant sandbox preview and approve-before-activate option | P2 |
| PCK-09 | Restricted formula language for computations beyond tables | P1 |
