---
title: "Product principles"
description: "The ten rules that settle design arguments, each traced to evidence."
sidebar:
  order: 1
---

When two good ideas conflict, these decide. Each is tied to something the research found.

One rule sits above all ten and was set by the product owner on 27 December 2026: the system stays flexible and never blocks a user when a rule and the real situation conflict. It is set out on its own page, the [flexibility principle](/product/flexibility-principle/).

| # | Principle | In practice | Why |
|---|---|---|---|
| 1 | **Finance core, optional modules** | Ledger, receivables, payables, bank, tax, close, reporting, multi-entity. Stock, production, point of sale, payroll and assets are [optional modules](/modules/module-contract/) or external systems through feeds; property and clinic systems connect through feeds | Operations differ by industry; money and compliance do not. 38 of 102 finance use cases are shared by at least 80% of the 30 business types studied |
| 2 | **One book on day one, a group when needed** | Entity, registration and branch identifiers exist from the start behind defaults; turning on a branch or a second company is configuration | Micro enterprises are over 99% of registrations, yet branches, multiple registrations and multiple companies are documented in four or five of five leading product families |
| 3 | **Compliance is content** | Rates, thresholds, forms and workflows are versioned, dated pack data with tests | The e-invoice threshold fell five times in under three years (`10-078` to `10-083`); an entire Income-tax Act was replaced in 2026 |
| 4 | **Agents propose, policy disposes, people remain accountable** | Proposals with evidence; autonomy per capability; payments and filings always released by a person | Existing finance AI connectors differ on whether writes are confirmed; returns require an authorised signatory |
| 5 | **One operation surface** | App, API and MCP expose permitted operations with the same checks [review S5-61] | Only one of the five leading Indian product families documents a self-service REST API, webhooks or MCP |
| 6 | **Nothing is a black box** | Every number explains itself down to documents and rules; learned behaviour is a visible rule | Users cross-check AI output against their own records; trust depends on being able to |
| 7 | **Never lose the keyboard, the spreadsheet or the offline counter** | Keyboard-first entry, command search, Excel round trip, offline billing | These are the behaviours users praise in incumbents; connectivity loss and device lock-in are reported blockers |
| 8 | **The CA is a user, not an export target** | Free practice access, cross-client worklists, Tally-compatible export | "My CA uses different software" is a top-ranked pain |
| 9 | **Stop problems before the government does** | Validate before registration, warn before thresholds and deadlines, show the cost of delay | Late discovery of e-invoice applicability, validation failures at registration, and statement defaults are the reported blockers |
| 10 | **Your data is yours** | Full authorised export in open format plus Tally-compatible files and an unmapped-field list [review S5-61]; India-hosted; no lock-in by licence state | Losing access to working data and unexpected licence expiry are reported blockers |

[review S5-96] Apply this to all business checks in product, platform, start, AI and roadmap examples. A required field, limit, hold, deadline, match or readiness test defaults to warn unless specified. Protection of outsiders defaults to ask for a reason. Every level is adjustable from off through inform, warn, ask for a reason and ask for approval to stop, which only the entity selects. Conflicting checks take the more permissive result with a warning and record. Missing setup goes to a named provisional record or unassigned postings with a task.

Show the consequence before sending, including likely rejection outside. Record the actor chain, time, rule, level, choice and any reason. Keep each override on the exception list until reviewed. Run the same fixtures at all six levels on forms, API, imports and MCP. Confirm the five firm points still hold with checks off. Agent grants limit unattended action. An authorised person can pick up the same work.

## Non-goals

| Not building | Instead |
|---|---|
| Inventory, warehouse and manufacturing inside the core | [Optional modules](/modules/module-contract/), or a stock valuation feed; item catalogue for billing |
| Point of sale inside the core; hotel, clinic and school operational systems beyond the sector packs | [Point-of-sale module](/modules/point-of-sale/) and [sector packs](/sectors/), or daily sales and settlement feeds |
| A payroll engine at launch | Payroll register feed; optional [payroll and HR module](/modules/payroll-and-hr/) later |
| Payment aggregation or holding customer funds | Connections to the customer's bank and authorised providers |
| Autonomous filing | Preparation by agents, release by a signatory |
| A general-purpose low-code platform | A bounded [extensibility ladder](/adaptability/extensibility/) |
| Large-enterprise needs (complex Ind AS, treasury, listed-company reporting) at launch | Layer mechanism leaves room; P2 |

## Quality bars

| Area | Bar |
|---|---|
| Correctness | No unbalanced or orphaned journal can exist, by construction and by database constraint |
| Explainability | Every balance, tax amount and agent action has an explain path |
| Speed of statutory change | Data and rule changes live before their effective date when notified ahead |
| Entry speed | A practised user enters a ten-line invoice without touching the mouse |
| Daily control | [review S5-62] Reconcile cash with each custodian and age all unexplained payouts and supplier credits. Each owner alert opens the same evidence and resolution history as the accountant queue |
| Agent accuracy | Each capability measured; autonomy raised only on evidence and lowered automatically |
| Recoverability | Correct posted errors by linked entries. Reconcile outside effects separately. Human release for payments and filings, bounded dispatch grants for other sends [review S5-61] |

Evidence for the "why" column: [business types](/evidence/business-types/), [competitors](/evidence/competitors/), [pain points](/evidence/pain-points/), [regulatory change history](/evidence/regulatory-change-history/), [AI and architecture](/evidence/ai-and-architecture/).
