---
title: "Source knowledge base"
description: "What the ERPNext family of applications actually does, written as rules that cite the code, so the behaviour can be rebuilt on a different architecture."
sidebar:
  order: 1
---

This section records what a mature open-source ERP does, in enough detail to rebuild the behaviour without reading its code. It covers accounting, tax, inventory, payroll, human resources, manufacturing and the India-specific compliance logic that the earlier, research-based parts of this specification could only describe from the outside.

It is a record of **behaviour**, not a design. The applications it describes are built on one framework, one language and one database style. None of that is carried over. What is carried over is the domain knowledge those projects accumulated over years: which checks run on an invoice, how a rounding difference is posted, what a back-dated stock entry does to valuation, when an e-way bill may be cancelled.

## What was digested

| Application | What it contributes | Licence |
|---|---|---|
| ERPNext | Accounts, stock, buying, selling, manufacturing, assets, projects, shared transaction logic | GPL-3.0 |
| Frappe HR | Leave, attendance, expense claims, payroll, income tax on salary | GPL-3.0 |
| India Compliance | GST on transactions, e-invoice, e-way bill, GSTR-1, 2A, 2B, 3B, reconciliation, input service distribution | GPL-3.0 |
| Lending | Loans, repayment schedules, interest accrual, classification | GPL-3.0 |
| Frappe framework (selected parts) | Document lifecycle, naming, permissions, workflow, rounding helpers the applications rely on | MIT |
| Payments | Payment gateway integrations | MIT |

Each was read at one pinned commit. The commits are listed in `research/kb/sources.lock.json` in the repository.

:::caution[Licence]
Most of these projects are licensed under the GPL, not MIT. This knowledge base contains none of their source code, comments or message text: behaviour is described in our own words, and the code is cited by file and line with links to the original repositories. Whether software written from such a description carries GPL obligations is a legal question that has not been put to a lawyer. Take advice before shipping code built from this material.
:::

## How it is organised

~~~mermaid
flowchart LR
  A[Pinned source code] --> B[Inventory by parser]
  B --> C[Work packages]
  C --> D[Rules with citations]
  D --> E[Mechanical checks]
  E --> F[Independent audit]
  F --> G[Line-by-line pass]
  G --> E
  D --> H[Chapter per package]
~~~

- **Packages.** The in-scope code is split into 62 packages by area, each a few thousand lines.
- **Rules.** Every behaviour is one rule: a validation, a calculation, a ledger posting, a state change, a default, a permission, a scheduled job, an integration call. A rule states the behaviour in plain language and cites the exact lines that implement it.
- **Chapters.** Each package has a chapter that explains the area: its entities, flows, calculations, postings, settings and porting hazards, with links into the rules.
- **Reference.** A catalogue of every entity and of the event wiring between applications.

Start with a chapter. Follow a rule link when you need the exact condition. Follow the evidence link on a rule when you need to see the code.

## How far to trust it

Every rule is tied to real code by a script: the cited file, function and lines exist at the pinned commit, and every number and identifier in the rule appears in those lines. That shows a rule is *about* the code it cites. It does not show the rule is *right*.

Correctness is estimated by independent audits of random samples, reported package by package on the [coverage and audit status](/kb/status/) page. Read that page before relying on any area. The [method page](/kb/method/) explains what each check can and cannot establish.

Nothing here was verified by running the software.

## Reading a rule

| Field | Meaning |
|---|---|
| Kind | validation, calculation, posting, state, defaulting, permission, automation, integration, report, data-model or naming |
| Trigger | When it runs: a document event, a scheduled job, a callable method, a browser action, or the function that calls it |
| Statement | The behaviour: inputs, condition, outcome |
| Conditions, steps, formula | Guards, ordered procedure and algebra, where they apply |
| Settings | Configuration that changes the behaviour |
| Refused when | Each situation in which the operation is rejected |
| Ledger effects | Which ledger, which side, which amount, and what cancellation does |
| Edge cases | Returns, cancellations, part quantities, multi-currency, back-dating, zero and missing values |
| Porting notes | What the code assumes from its framework, and concurrency or performance hazards |
| Evidence | Links to the cited lines at the pinned commit, and the tests that demonstrate the behaviour |

The same records are in the repository as JSON lines under `research/kb/rules/`, one file per package, for tools and coding agents to read directly.
