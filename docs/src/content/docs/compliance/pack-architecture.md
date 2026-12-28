---
title: "India pack: structure"
description: "How Indian compliance is organised as a country pack: sub-packs, the identities they hang on, the facts they maintain and the obligations they generate."
sidebar:
  order: 1
---

[core] Statutory content and evidence. [pack] Sector profiles supply field mappings, labels and report templates.

The India pack is content for the generic engines described in [rule packs](/adaptability/rule-packs/). This section describes **how each area is modelled**. The dated facts behind it (rates, thresholds, forms, due dates) live in Evidence and versioned pack data. Examples in these pages are test fixtures. Use the effective pack for real transactions. [review S4-87]

## Shared checks

[review S4-1] Apply the [flexibility principle](/product/flexibility-principle/) on every compliance and adaptability page, including examples, overrides, imports and agents. Business checks run on the server at off, inform, warn, ask for a reason, ask for approval or stop. Default to warn unless specified. Ask for a reason by default where someone else's interests need protection. Only the entity selects stop and it can lower any level. Use the more permissive conflicting business level and explain both outcomes. Show the affected return, amount and likely outside response. Record actor, delegation, time, rule, level, choice and any reason. Keep exceptions assigned until reviewed.

Missing setup uses a named provisional value or unassigned posting and a review task. Never derive a figure from invalid inputs. The five firm points always apply, including to extensions and replay. Keep permissions and separation of duties independent of check levels.

## Sub-packs

~~~mermaid
flowchart TB
  IN[India country pack] --> GST[GST]
  IN --> WHT[Income-tax withholding<br/>and collection at source]
  IN --> DT[Direct tax for the business<br/>advance tax, audit, depreciation]
  IN --> CL[Company and LLP law<br/>books, statements, filings]
  IN --> MSE[Small-supplier payment rules]
  IN --> PAY[Payroll statutory]
  IN --> ST[State content<br/>professional tax, welfare fund,<br/>e-way bill limits, shop registrations]
  IN --> FX[Foreign exchange reporting]
  IND[Sector settings] -.-> IN
~~~

| Sub-pack | Activated by | Priority |
|---|---|---|
| GST | Registration, supply, turnover or location evidence. Screen for missing registration. [review S4-2] | P0 |
| Withholding and collection | A deductor registration, or a transaction the rules catch | P0 |
| Company and LLP law | Entity type | P0 |
| Small-supplier payment rules | Any supplier with registered micro or small status | P0 |
| Direct tax for the business | Entity type and turnover facts | P1 |
| Payroll statutory | Employer registrations | P1 (booking P0, computation P2) |
| State content | Places of business and employment | P1 |
| Foreign exchange reporting | Cross-border transactions or foreign investment | P2 |
| [pack] Sector settings | Choose templates and field maps. [core] Coverage still follows the underlying facts | P1 |

Across sub-packs screen potential coverage from purchases, payroll and identity changes before enrolment. Mark missing periods and external branches unknown. Show a registration or setup task while transactions continue. [review S4-2]

## Identities

Compliance hangs on identities, and the commonest modelling mistake is to collapse them. The research on every topic reached the same conclusion: keep them separate, each with its own dated history.

| Identity | Belongs to | Decides |
|---|---|---|
| PAN | Legal entity | Aggregation of turnover for thresholds; income-tax identity |
| GST registration (GSTIN) | Entity, per state, sometimes several per state; kinds include regular, composition, input service distributor, special economic zone unit, deductor, casual, non-resident | Returns, tax ledgers, invoice series, which supplies between own locations are taxable |
| Deductor registration (TAN) | Entity or branch | Withholding statements and challans |
| Employer codes (provident fund, state insurance, professional tax, welfare fund) | Establishment | Payroll statutory filings |
| Company or LLP identification number | Entity | Registrar filing status (`12-023`) |
| Small-enterprise registration | A party (supplier) or the entity itself | Payment-term rules; reporting |
| Importer-exporter code, letter of undertaking | Entity record, linked to registration where applicable | Check IEC exemptions separately from export undertaking and refund conditions (`12-001`, `01-293`, `01-296`) |
| Branch | Entity | Management reporting; maps to registrations by dated coverage links |

A branch dimension alone can never select the law that applies.

## Maintained facts

Rules compare **facts** with **reference values**. Facts are computed by the platform, kept with history, and shown with the working.

| Fact | Scope | Used by |
|---|---|---|
| Aggregate turnover by financial year | PAN, with breakdown by registration, state and supply class | Registration, composition, quarterly filing option, e-invoice applicability, classification-code digits, annual return and reconciliation statement |
| Highest aggregate turnover in any preceding financial year from 2017–18 (`01-076`) | PAN | E-invoice applicability |
| Year-to-date payments and credits per party per withholding category | Statutory payer and payee across reporting TANs, subject to category exceptions (`02-020`, `02-021`, `02-037`, `05-053`) | Withholding thresholds |
| Year-to-date purchases from and sales to a party | Entity and party | Buyer withholding and specified collections. General goods-sale collection ended from April 2025 (`02-043`, `02-147`, `02-263`) |
| Party's tax-identity status on the transaction date | Party | Higher-rate rules |
| Days since acceptance of goods or services | Supplier bill | Small-supplier payment limit and interest |
| Document age | Document | Reporting-window limits; credit time limits |
| Employee count and wage levels | Establishment | Coverage under labour laws |
| Net worth, turnover, borrowings of the prior year | Entity | Accounting-framework selection, audit applicability, statement formats |

Each threshold fact has an **early-warning** level so the business hears about a coming obligation before it arrives.

## Obligations and the calendar

An **obligation** is generated by the pack from identities and facts: what is due, for which registration and period, by when, with what inputs and under which rule version.

| Field | Example |
|---|---|
| Kind | Return, payment, statement, certificate, filing, reconciliation, renewal |
| Subject | A registration, the entity, an establishment |
| Period | Month, quarter, half-year, year, or event-driven |
| Due date | From a dated calendar rule, including notified extensions |
| Readiness | Checks shown before it is prepared. Preparing it with a failed check is at level ask for a reason; the entity may raise it [decision SWEEP-CMP-7] |
| State | Independent preparation, approval, submission, acknowledgement and settlement states. Compute overdue per outstanding duty. Store partial payments, rejects and unknown outcomes. Bind approval to one packet digest. New evidence creates a linked revision and leaves the submitted packet intact [review S4-4] |
| Consequence | Late fee and interest computed by rule; downstream blocks (for example, a later return cannot be filed) |

The calendar is filtered by entity type and facts, so a proprietorship does not see company filings. Extensions arrive as data with their source. See [compliance calendar](/compliance/calendar/).

## Statutory documents

| Mechanism | Detail |
|---|---|
| Document types | Defined by the pack with mandatory fields by date. A missing field is a check at level warn: the document posts, is marked incomplete and raises an exception, and the user is told before it is sent to a government system [decision SWEEP-CMP-9] |
| Sub-states | Registration, movement and acknowledgement states sit beside the accounting lifecycle and can fail and retry independently |
| Numbering | Series rules on length and characters are checks at level warn at allocation, saying that the portal may not accept the number. Allocate issued numbers atomically in the pack's namespace (entity, registration, document family, year and full rendered number across series). Within that namespace two documents never share a number. Reserve identity through voids and retries. Missing series uses a unique provisional identity. Similar supplier numbers ask for a reason and can be distinct bills [review S4-3] [decision SWEEP-CMP-10] |
| Cancellation windows | Time-limited actions computed from the pack |
| Print | Templates carry the references and codes in force on the document date |

Every override of a check is recorded and shown on the exception list.

## Returns as schemas

A return is a declarative mapping from stored tax lines and ledger facts to the fields of a form version. The engine can: build the return for a period; explain every figure down to documents; diff against the portal's own computed values; produce the upload file for that form version; and rebuild an old period on its old form.

## Reconciliations as first-class objects

| Reconciliation | Sides |
|---|---|
| Purchases against supplier filings | Purchase register and portal statement, by invoice |
| Sales against registration portal | Sales register and registered documents |
| Outward return against summary return against books | Three-way, by period |
| Tax ledgers | Books and portal balances for cash, credit and liability, per registration and head |
| Withholding | Books, deposited challans, filed statements, and what counterparties reported |
| Tax deducted by customers | Books and the annual tax-credit statement |
| Payroll dues | Payroll register, challans and returns |

Each has match states, tolerances by setting, a worklist, and an agent that proposes resolutions.

## Certainty labels

Because law is sometimes unsettled or unverified, every pack rule carries a certainty label.

| Label | Meaning | Automation |
|---|---|---|
| Verified | Confirmed from the notified text by a reviewer | Full |
| Interpreted | The text allows more than one reading; the pack takes a stated position with the alternative noted | Full, with the position shown in traces |
| Unverified | Not confirmed from a primary source | Suggest only; a person decides |
| Announced | Published but not yet in force, or without a notified date | Preview only |

[review S4-8] Full in the certainty table means automatic evaluation only. It grants no authority to sign, send or pay. Distinguish a recommendation without legal effect from a notified future row that is previewable now and eligible for activation on its effective date. Unverified inputs produce an unresolved flag and manual option while books continue.

## Commands and jobs

[review S4-5] Apply the [API contract](/ai/api-design/) to every operation here and in adaptability. Register explain, preview, propose, approve, commit, reconcile and correct as applicable. Screens and MCP use the same operation IDs and allowed actions. Derive tenant from credentials. Scope entity, registration, period and object explicitly. Distinguish preparation, approval, signing, dispatch, payment and pack publication grants. Check principal and delegated scope again on commit, worker execution and result retrieval.

Preview reserves nothing and contacts nobody. Return journal, form and obligation differences, checks, sources and trace. Bind the preview and any approval to the input digest, object revisions, fact watermark, effective pack, settings, permissions and expiry. Under ordered locks recheck versions. Material change returns `409 STALE_PREVIEW` with permitted differences and a fresh preview action. Use problem details with code, status, field, rule, fix_hints, retryable, retry_after and trace_id. Carry level and consequence in `checks[]`, as the [API errors](/ai/api-design/#errors) define. Return passed warnings on success too.

Use `If-Match` for edits and `Idempotency-Key` per tenant, entity and operation for writes. Bind target and canonical payload. Identical repeats replay the authorised result. Changed payload conflicts. Retain source event uniqueness beyond key expiry. Commit effects, allocations, audit, result and outbox together. Partition bulk jobs by entity and registration with stable row keys, per-row outcomes, cursor and restart checkpoint. Race two workers on the same source under different keys and expect one effect.

Preparation uses three operations of the [operation catalogue](/ai/operation-catalogue/). `tax_return` (`comply.prepare_return`) prepares a return, a statutory statement or a refund claim working. `tax_statement.reconcile` (`comply.reconcile_tax_statement`) compares a government statement with the books, for supplier filings and for withholding. `statutory_document` (`comply.prepare_statutory_document`) prepares an invoice registration, a movement document or a change to one. Filing and sending are separate external operations. They have no MCP tool. A person files a return.

### Portal handoff

[review S4-6] Persist one dispatch intent per authority, registration, action and packet revision. Sign only through the authorised handoff. Bind signatures and callbacks to that scope and payload. Claim work with a versioned lease, perform network I/O outside the transaction and deduplicate replies by issuer and event ID. A stale worker or later arrival cannot overwrite newer evidence.

On timeout return `OUTCOME_UNKNOWN` and a status lookup. Reconcile by the original reference or natural document key before resending. If status cannot be resolved, queue manual reconciliation and retain the book entry. Retry only with proven non-execution or a provider guarantee of idempotency for that intent. A receipt, a deemed legal consequence and final success are separate facts.

## Personal data

[review S4-7] Track DPDP commencement by provision. The publication, one-year and eighteen-month phases differ. Section 6(9) and section 27(1)(d) are in the one-year phase, which began on 13 November 2026. Sections 3 to 5, the rest of section 6 and sections 7 to 17 are in the later phase, from 13 May 2027 (`R-CMP-001`). Apply access controls now. Schedule notices, rights requests and incident tasks by purpose and operative provision through [security and privacy](/platform/security-and-privacy/).

For each field and derived copy record purpose, authority, processor, retention basis, expiry and hold. Enforce field grants on traces, previews, search, exports and model inputs. Mask PAN, bank, employee and disability data by default. On expiry or withdrawal identify lawful retained records, restrict their use, remove eligible copies from indexes and processors, track proof and reapply removals after restore. Preserve posted history and audit references. Test a payroll export request by a GST-only agent.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| INP-01 | Separate, dated identities for PAN, GST registrations, deductor registrations, employer codes and branches | P0 |
| INP-02 | Maintained facts with history, working and early-warning levels | P0 |
| INP-03 | Obligation generator and calendar filtered by entity type and facts | P0 |
| INP-04 | Returns as declarative schemas per form version with explain and portal diff | P0 |
| INP-05 | Reconciliation objects with worklists | P0 |
| INP-06 | Certainty labels on rules controlling the level of automation | P0 |
| INP-07 | State content layer with its own sources and versions | P1 |

## Open questions from review

[review S4-88] No gazetted change displacing the DPDP timetable in `R-CMP-001` was found on 28 December 2026 (`S-LIT-040`, `S-LIT-041`) [review L2-095]. Which processor-specific measures and transfer restrictions apply to the chosen providers?
