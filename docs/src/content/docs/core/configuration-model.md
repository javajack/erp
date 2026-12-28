---
title: "Configuration model"
description: "How the platform stays highly configurable without becoming unmanageable: typed settings, layered resolution, effective dates and explainability."
sidebar:
  order: 2
---

[core] Financial records and checks. [Module events](/modules/module-contract/) enter through the same interfaces.

"Highly configurable" usually ends as hundreds of unexplained switches. This platform treats configuration as **typed, layered, dated data that can explain itself**, so a person or an agent can ask what a setting is, where its value came from and what would change if it changed.

## Four kinds of configuration

| Kind | Answers | Examples | Mechanism |
|---|---|---|---|
| Parameters | "Which option?" | Fiscal year start, rounding method, credit days, whether cost centre is mandatory on expenses | Settings registry |
| Rules | "Given these facts, what applies?" | Which tax applies, which account to post to, who must approve, which number series | Decision tables in the [rules engine](/adaptability/rule-packs/) |
| Structure | "What does our data look like?" | Custom fields, extra dimensions, document types, print templates, report layouts | Metadata definitions |
| Extensions | "What else should happen?" | Webhooks, scheduled jobs, sandboxed functions, agents, apps | Extension points |

All four are stored as data, versioned, audited and exportable as files.

## The settings registry

Every parameter is declared once:

~~~yaml
key: sales.invoice.rounding
title: Invoice total rounding
description: How the grand total of a sales invoice is rounded. The difference posts to the round-off account.
type: enum
values: [none, nearest_unit, up, down]
default: nearest_unit
scopes: [country_pack, tenant, entity, branch]   # levels at which it may be set
effective_dated: true
owner: base
affects: [sales.invoice, sales.credit_note]
~~~

The declaration is what the user interface renders, what the API validates against, and what an agent reads through MCP to understand the system. An undeclared setting cannot exist.

## Layered resolution

A value is looked up along a chain, nearest level first:

~~~mermaid
flowchart LR
  P[Platform default] --> C[Country pack] --> I[Industry template] --> T[Tenant] --> G[Group] --> E[Legal entity] --> R[Tax registration] --> B[Branch] --> D[Document type or user]
~~~

[review S1-1] Across Core and Multi-entity, every business check, including a requirement, limit or default described as mandatory, has levels off, inform, warn, ask for a reason, ask for approval and stop. Default to warn unless stated, or ask for a reason when protecting outsiders. Only the entity chooses stop. Show consequences, apply the more permissive conflicting check with a warning and record actor, time, rule, level, decision and any reason in the exception queue until reviewed. Missing setup uses a named holding state. UI, API, imports and MCP use the same server policy. Only the [five firm points](/product/flexibility-principle/#what-stays-firm) survive every override. A permission or separation of duties still applies when a check is off.

- The value set at the nearest level wins.
- [review S1-1] An authorised parent within the tenant may **lock** a setting so lower levels cannot override it. Head office can fix approval limits for every branch.
- A setting declares which levels it may be set at. Fiscal year cannot be set per branch; number series can.

### Effective dates

A setting value carries `valid_from` and `valid_to`. Resolution uses the **business date of the document**, never today's date. A firm that turns on mandatory cost centres from 1 April still posts a back-dated March bill under the March rule.

[review S1-2] Resolve inclusive dates at one committed revision. Walk from platform to leaf, taking the last declared match up to the first lock. Use the designated configuration group, then document type before user at the last level. Within one scope prefer latest start then highest revision and warn on overlap. Keep absent distinct from false and zero. Publish a change set atomically against its expected revision. Undo appends a compensating revision. Key caches by tenant, revision, date and all scope IDs. Recheck current access separately. Mask secrets in exports, explanations and sandbox copies.

### Explain

One call answers "why is it this value?":

~~~json
{
  "key": "purchase.bill.approval_limit",
  "context": {"entity": "Acme Retail Pvt Ltd", "branch": "Mysuru store", "date": "2026-12-26"},
  "value": 50000,
  "resolved_from": "entity",
  "chain": [
    {"level": "platform", "value": null},
    {"level": "tenant", "value": 100000},
    {"level": "entity", "value": 50000, "locked": true, "set_by": "Finance head", "valid_from": "2026-04-01"},
    {"level": "branch", "value": 75000, "ignored": "locked at entity"}
  ]
}
~~~

## Change safely

| Capability | What it does |
|---|---|
| Impact preview | Before saving, shows what the change touches: open documents, pending approvals, recurring templates, reports |
| Change sets | Related changes are grouped, described, reviewed and applied together, with a single undo |
| Sandbox | A copy of the tenant's configuration with sample or cloned data. Changes are tried there first and promoted |
| Configuration as files | Export any scope as declarative files; diff two entities; apply a file through the API |
| Audit | Who changed what, when, from which value, under which change set, by which person or agent |

## Templates

A template is a bundle of configuration applied at creation: chart of accounts, settings, rule overrides, number series, document layouts, report layouts and dimensions.

| Template axis | Examples |
|---|---|
| Entity type | Proprietorship, partnership, LLP, private limited, trust |
| Industry | Trading, retail chain, pharmacy, hotel, restaurant, manufacturing, services, SaaS startup, contractor |
| Size or stage | Single owner, growing team with approvals, multi-entity group |

Templates compose: "private limited" plus "hotel" plus "multi-entity group". After creation the tenant owns the result; later template releases are offered as diffs, never forced.

## Capabilities, not switches

Settings are grouped into capabilities that can be turned on per entity: bill-wise tracking, cost centres, multi-currency, TDS, e-invoicing, branch balancing, budgets, approvals. Turning a capability on runs a short guided setup and creates what it needs (accounts, series, roles). On disabling, warn with a dependency list. Stop new defaults while retaining history, reporting, correction and settlement of existing items. [review S1-3]

## Detailed rules

### Rounding

- One server-side rounding function, on exact decimals, is the authority for every amount. Screens and previews show its results. Every rounding setting and pack rule must name its tie rule, either half away from zero (the default) or half to even; no unnamed or binary floating-point method is offered. The platform's [amount classes](/workflows/sales-and-receivables/#rounding) use half away from zero; half to even applies only where a rule pack names it for a statutory amount. [gap GL-B-010]
- Invoice total rounding goes to the [rounding unit](/workflows/sales-and-receivables/#rounding) the entity has set for the currency and document kind; by default this is the currency's smallest cash unit, or the whole unit where the currency defines none. An entity may choose nearest, up or down for invoice totals. With nearest, an exact half rounds away from zero for positive and negative totals alike. [decision CORE-13] The difference is kept as its own rounding adjustment, in document and functional currency, and posted to the round-off account (`J060`, `J061`). [gap GL-B-011]

[review S1-4] The registry example uses the currency unit setting. Up rounds magnitude away from zero and down towards zero, then restores sign. None keeps minor units. Show the adjustment and apply the posting bound.

### Settings that affect money

Every setting that affects money is changed by a holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration); each change is dated and audited. Where another page says "finance administrator", "accountant with configuration rights" or "user with accounting configuration permission" for changing such a setting, it means a holder of this permission. [decision CORE-7]

The registry must hold at least these. [gap GL-A-106]

| Setting | Behaviour | Default [gap GL-A-106] |
|---|---|---|
| Maximum age of an exchange rate | A check at level warn; an entity may raise or lower it. See [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate) [decision CORE-1] | 7 days |
| Merging journal lines from different document lines | When on, lines that match on everything else are merged ([merging journal lines](/core/posting-rule-catalogue/#merging-journal-lines)) [decision CORE-5] | Off [decision CORE-5] |
| Date of an exchange difference journal | Invoice date, payment date or date of matching | Payment date |
| Over-billing allowance | Percentage by which a bill may exceed the amount or quantity on the order or receipt line it draws on; an item's own value takes precedence ([billing ceiling](/workflows/purchases-and-payables/#billing-ceiling-against-orders-and-receipts)); going above the allowance is a check at level warn by default; an entity may raise or lower it, and at stop only a user with the over-billing permission (a role the setting names) proceeds [decision SWEEP-R4-2] | 0, no role |
| Check sales on overdue balance | Turns on the separate [overdue-amount limit](/workflows/sales-and-receivables/#credit-exposure-and-overdue-amount): a check at level warn by default on a new sales invoice when the customer's overdue amount is above that limit. The entity may raise or lower the level; at stop, only a holder of the override permission proceeds [decision F2] | Off |

A supplier's bill number is expected to be unique per legal entity, supplier registration and year of the bill date ([validations](/workflows/purchases-and-payables/#validations)). A repeat is a check at level ask for a reason by default; an entity may raise or lower the level, but the match rule itself is not a setting [decision SWEEP-R4-1]. Tax on an early-payment discount is reduced only through a credit note ([cash discount](/core/open-items/#cash-discount)), so it needs no setting either. [gap GL-A-106]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| CFG-01 | Every setting is declared in a registry with type, allowed values, scopes, description and owner | P0 |
| CFG-02 | Layered resolution with nearest-wins and lock | P0 |
| CFG-03 | Effective-dated values resolved on the document's business date | P0 |
| CFG-04 | Explain endpoint for any setting in any context | P0 |
| CFG-05 | Impact preview before applying a change | P1 |
| CFG-06 | Change sets with review and single undo | P1 |
| CFG-07 | Export, diff and apply configuration as files | P1 |
| CFG-08 | Sandbox tenant with promotion | P1 |
| CFG-09 | Composable templates by entity type, industry and stage | P0 |
| CFG-10 | Capabilities with guided enablement and dependency checks | P0 |
