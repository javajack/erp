---
title: "Compliance calendar"
description: "One calendar of everything a business owes the government, generated from its own identities and facts, with readiness checks and consequences."
sidebar:
  order: 6
---

[core] Statutory content and evidence. [pack] Sector profiles supply field mappings, labels and report templates.

Owners ask one question more than any other: *what do I have to file and pay, and when?* The calendar answers it for exactly this business, and the agents work it.

## How it is built

~~~mermaid
flowchart LR
  ID[Identities<br/>entity type, registrations,<br/>employer codes] --> GEN[Obligation generator]
  FACT[Facts<br/>turnover, head-count,<br/>filing frequency, elections] --> GEN
  PACK[Pack calendar rules<br/>+ notified extensions] --> GEN
  EVT[Events<br/>AGM date, new charge,<br/>share allotment, exit] --> GEN
  GEN --> CAL[Calendar of obligations]
  CAL --> AG[Agents prepare]
  CAL --> PPL[People review, sign, pay]
  CAL --> ESC[Escalation and cost of delay]
~~~

## Recurring obligations by rhythm

The table is a design illustration for an ordinary business; the pack generates the actual list. Dates are those the research found in force at the cut-off and are held as pack data.

| Rhythm | Obligation | Who has it |
|---|---|---|
| Monthly or special route | Ordinary non-government TDS and TCS within seven days after month end, March by 30 April. Government office without challan same day, with challan within seven days after month end. Apply approved quarterly exceptions separately | Deductors and collectors. Check the Form 141 route first. Covered deductions use one payment and statement within 30 days after deduction month end (`R-CMP-002`, `R-CMP-003`) [review S4-9] |
| Monthly, by the 11th | Outward supplies return | Monthly GST filers |
| Monthly, by the 13th | Invoice-furnishing facility (optional) | Quarterly GST filers, first two months of a quarter |
| Monthly, by the 13th | Input service distributor return | Distributor registrations |
| Monthly, by mid-month | Provident fund and state insurance contributions | Covered employers |
| Monthly, by the 20th | Summary return with payment | Monthly GST filers |
| Monthly, by the 25th | Tax payment challan | Quarterly GST filers, first two months |
| By jurisdiction | Professional tax, monthly in MP and half-yearly locally in Tamil Nadu (`03-258`, `03-275`) | Employers in levying states |
| Quarterly | Ordinarily GSTR-1 by the 13th after quarter end. GSTR-3B by the 22nd or 24th of that month by state or UT (`R-CMP-046`, `R-CMP-047`) [review S4-82] | Quarterly GST filers |
| Quarterly | Withholding and collection statements. Under the 2026 Rules, June, September, December and March quarters due 31 July, 31 October, 31 January and following 31 May respectively (`R-CMP-004`). Generate certificate deadlines independently | Quarterly deductors and collectors. Keep the earlier Act's timetable for earlier periods (`02-297`) [review S4-10] |
| Normally quarterly | Advance tax instalments (15 June, 15 September, 15 December, 15 March) | Liable businesses. §58(2) rows 1 and 3 pay in full by 15 March (`02-124`) |
| Quarterly | Composition payment statement | Composition dealers |
| Half-yearly | Return of dues to micro and small suppliers | Specified companies with covered payments pending over 45 days from acceptance or deemed acceptance (`R-CMP-009`) [review S4-11] |
| Half-yearly or yearly | Labour welfare fund | Employers in levying states |
| Yearly | Annual GST return and reconciliation statement | Registrations above the thresholds |
| Yearly | Income-tax return; tax audit report where applicable | Companies and firms including LLPs. Individual filing tests for proprietors (`02-146`) |
| Annual and other cycles | Annual financial statements and return, annual DPT-3 for covered non-government companies only (`02-185`). Notify auditor appointment within 15 days of meeting, usual tenure first to sixth AGM (`02-183`, `02-184`). DIR-3 KYC Web by 30 June after every third consecutive financial year, or within 30 days of specified contact changes (`02-190`, `02-191`) | Companies and covered DIN holders |
| Yearly | Annual return and statement of account and solvency | LLPs |
| Yearly | Statutory bonus payment | Covered employers |
| Event-driven | Charge creation (`12-021`), share allotment (`12-012`), director change (`12-013`), beneficial ownership change | Companies |
| Event-driven | Final settlement clocks on employee exit | Employers |
| Rolling | Payment to micro and small suppliers within the statutory period | Buyers of covered supplies, using the [acceptance clock](/compliance/company-law-and-entities/#payments-to-micro-and-small-suppliers) (`R-CMP-007`) [review S4-11] |
| Rolling | Invoice registration within the reporting-age limit; movement-document validity | Applicable GST registrations |
| Rolling | Time limit to claim input credit; reversal for unpaid supplier bills | GST registrations |

## What each item shows

| Element | Example |
|---|---|
| Plain title | "GST summary return for November, Maharashtra registration" |
| Due date and days left | With any notified extension and its source |
| Readiness | "3 of 5 checks passed: 12 purchase bills unmatched; bank not reconciled after the 24th" |
| Amount | Estimated payable, updated daily |
| Owner | Preparer, reviewer, signatory |
| Cost of delay | Late fee per day and interest computed by rule; downstream blocks |
| One action | "Review draft", "Approve payment", "Open to sign" |
| History | Previous periods with acknowledgements |

## Dependencies

Obligations are ordered. The summary return depends on the outward return. Reconcile covered invoices from the IRP before outward filing (`12-026`, `06-263`). Check remittance before the withholding statement, allowing for government book transfers (`02-334`). TRACES requires the quarterly statement for Form 131 (`02-102`, `12-014`). The calendar shows the chain. Failed readiness on preparation and the GST amendment-order check default to ask for a reason [decision SWEEP-CMP-7]. Another out-of-order step defaults to a warning [review S4-12] that shows the consequence, and where the portal would reject it the user is told before it is sent. The entity may raise it. [decision SWEEP-CMP-1] Every override of a check is recorded and shown on the exception list.

## Extensions and changes

A notified extension is a data row with its source, scope (which states, which class of taxpayer, which period) and date. Calendars update for the tenants in scope and the change is announced. An extension never rewrites history: the original due date stays on record.

## For practices

A CA firm sees one calendar across all clients: everything due this week, by client, by status, by staff member, with bulk preparation and a client-chasing queue for missing inputs. Intersect live client mandates and role grants before counts, search or export. Use the [shared command contract](/compliance/pack-architecture/#commands-and-jobs) per client, with explicit send grants and scoped recipient previews. Revocation during a bulk run removes access to that client's pending rows and results. [review S4-14]

## Generation and reminders

[review S4-13] Key each duty by tenant, entity, statutory subject, stable concept, period or source event ID, and instalment. Dates, assignees and pack versions can change without creating another duty. Keep revisions with original, extended and actual dates. Calculate in the rule's timezone and calendar, including day-count convention and cut-off. Use holiday relief only where the rule provides it. A missing anchor creates an undated task with an owner.

Index by subject and next action. Recompute affected keys on a fact or extension change, including withdrawal. Recalculate estimated fees and interest separately for filing and unpaid principal after part payments. Preserve amounts paid and raise differences for review. Version-check queued reminders at dispatch and deduplicate by duty, revision, recipient, channel and milestone. Replaying an extension twice after payment produces one history change and no stale payment reminder.

## Daily cash view

[review S4-15] The [daily cash calendar](/workflows/budgets-and-forecasts/#daily-cash-calendar) owns the forecast: available cash, expected receipts, the first shortfall and scenarios. This calendar supplies it with each duty's legal date, estimated amount and status, counted once. Moving an expected receipt in a scenario never changes a legal date. Show the accountant an ageing queue of duties by owner, site, registration, amount at risk, missing evidence and next action, with a phone summary for the owner. Mask payroll detail.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| CAL-01 | Obligations generated from identities, facts, pack rules and events | P0 |
| CAL-02 | Readiness checks, estimated amount and cost of delay per item | P0 |
| CAL-03 | Dependency ordering between obligations | P1 |
| CAL-04 | Extensions as scoped data with source | P0 |
| CAL-05 | Reminders through app, e-mail and messaging to the right role | P0 |
| CAL-06 | Cross-client calendar for practices | P1 |
| CAL-07 | Acknowledgement archive per obligation | P0 |
