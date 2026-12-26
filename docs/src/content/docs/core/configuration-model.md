---
title: "Configuration model"
description: "How the platform stays highly configurable without becoming unmanageable: typed settings, layered resolution, effective dates and explainability."
sidebar:
  order: 2
---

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
values: [none, nearest_rupee, up, down]
default: nearest_rupee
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

- The value set at the nearest level wins.
- A higher level may **lock** a setting so lower levels cannot override it. Head office can fix approval limits for every branch.
- A setting declares which levels it may be set at. Fiscal year cannot be set per branch; number series can.

### Effective dates

A setting value carries `valid_from` and `valid_to`. Resolution uses the **business date of the document**, never today's date. A firm that turns on mandatory cost centres from 1 April still posts a back-dated March bill under the March rule.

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

Settings are grouped into capabilities that can be turned on per entity: bill-wise tracking, cost centres, multi-currency, TDS, e-invoicing, branch balancing, budgets, approvals. Turning a capability on runs a short guided setup and creates what it needs (accounts, series, roles). Turning it off is allowed only when nothing depends on it.

## Detailed rules

### Rounding

- One server-side rounding function, on exact decimals, is the authority for every amount. Screens and previews show its results. Every rounding setting and pack rule must name its tie rule, either half away from zero (the default) or half to even; no unnamed or binary floating-point method is offered. The platform's [amount classes](/workflows/sales-and-receivables/#rounding) use half away from zero; half to even applies only where a rule pack names it for a statutory amount. [gap GL-B-010]
- Invoice total rounding goes to the [rounding unit](/workflows/sales-and-receivables/#rounding) the entity has set for the currency and document kind; by default this is the currency's smallest cash unit, or the whole unit where the currency defines none. An exact half rounds away from zero for positive and negative totals alike. The difference is kept as its own rounding adjustment, in document and functional currency, and posted to the round-off account (`J060`, `J061`). [gap GL-B-011]

### Settings that affect money

The registry must hold at least these. The entity's finance administrator changes them; each change is dated and audited. [gap GL-A-106]

| Setting | Behaviour | Default [gap GL-A-106] |
|---|---|---|
| Maximum age of an exchange rate | See [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate) | 7 days |
| Date of an exchange difference journal | Invoice date, payment date or date of matching | Payment date |
| Over-billing allowance | Percentage by which a bill may exceed the amount or quantity on the order or receipt line it draws on; an item's own value takes precedence ([billing ceiling](/workflows/purchases-and-payables/#billing-ceiling-against-orders-and-receipts)); a named role may exceed the allowance | 0, no role |
| Refuse sales on overdue balance | Turns on the separate [overdue-amount limit](/workflows/sales-and-receivables/#credit-exposure-and-overdue-amount): a new sales invoice is refused when the customer's overdue amount is above that limit; a named role may proceed | Off |

A supplier's bill number is unique per legal entity, supplier registration and year of the bill date, always ([validations](/workflows/purchases-and-payables/#validations)); it is not a setting. Tax on an early-payment discount is reduced only through a credit note ([cash discount](/core/open-items/#cash-discount)), so it needs no setting either. [gap GL-A-106]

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
