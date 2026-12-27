---
title: "Architecture"
description: "The runtime shape of the platform: a small set of services around one command path and one append-only store, with agents and connectors at the edge."
sidebar:
  order: 1
---

The architecture exists to protect three properties: **one command path** for every caller, **books that cannot be corrupted** by any caller, and **rules delivered as content**.

## System view

~~~mermaid
flowchart TB
  subgraph Callers
    WEB[Web and mobile apps]
    AIC[AI clients over MCP]
    DEV[Customer and partner systems over REST]
    BIA[Built-in agents]
    FEED[External sub-ledger feeds]
  end
  subgraph Edge
    GW[API gateway<br/>auth, scopes, limits, idempotency]
    MCPS[MCP server]
  end
  subgraph Core
    OPS[Operation registry and command service]
    POL[Policy and approvals]
    DOC[Document service]
    RULE[Rules engine + pack store]
    TAXE[Tax engine]
    POST[Posting engine]
    LED[(Ledger store<br/>append-only)]
    PROJ[(Projections<br/>balances, open items, reports)]
    AUD[(Audit and evidence store)]
    OUT[(Outbox)]
  end
  subgraph Async
    BUS[Event bus]
    JOBS[Job runner]
    AGT[Agent runtime]
    CONN[Connector workers<br/>credential vault]
  end
  EXT[Government portals, banks,<br/>payment providers, messaging]
  WEB & DEV & FEED --> GW
  AIC --> MCPS --> GW
  BIA --> OPS
  GW --> OPS
  OPS --> POL --> DOC
  DOC --> RULE & TAXE --> POST --> LED
  POST --> OUT --> BUS
  LED --> PROJ
  OPS --> AUD
  BUS --> JOBS & AGT & CONN
  CONN <--> EXT
  AGT --> OPS
~~~

## Components

| Component | Responsibility | Notes |
|---|---|---|
| API gateway | Authentication, token validation, scope check, rate limits, idempotency-key handling, version pinning | Stateless |
| MCP server | Projects operations as tools, resources and prompts | Thin; calls the same gateway path |
| Operation registry and command service | The single entry for every state change: validates input against schema, resolves scope, calls policy, runs the handler, writes audit | Source of the REST contract, MCP tools and forms |
| Policy and approvals | Grants, segregation of duties, agent policy tables, approval routing | Deny when policy is missing; re-checked at commit |
| Document service | Lifecycle, numbering, lineage, freeze levels, proposals | |
| Rules engine and pack store | Decision tables, reference data, formulas, legal reference map, two-axis time selection | Packs are signed bundles; hot-loaded |
| Tax engine | Five-step determination with stored trace | Deterministic |
| Posting engine | Events to journals through versioned rules; preview and commit share code | Deterministic |
| Ledger store | Journals and lines, append-only, hash-chained per entity | Relational database; constraints enforce balance at commit |
| Projections | Balances, open items, registers, report cubes, search index | Rebuildable from the ledger; each returns a high-water mark |
| Audit and evidence store | Who did what, on whose behalf, with which inputs; source files with hashes | Write-once; cannot be disabled |
| Outbox and event bus | Events written in the same transaction as the change, published after commit | At-least-once delivery |
| Job runner | Imports, exports, reconciliations, report generation, scheduled work | Per-tenant concurrency limits |
| Agent runtime | Runs built-in agents: model calls, tool calls through the command service, budgets, traces | Models are replaceable; no direct database access |
| Connector workers | Talk to portals, banks and providers; hold credentials in a vault; versioned adapters | Secrets never leave this boundary and never enter a model prompt |

## The command path

~~~mermaid
sequenceDiagram
  participant C as Any caller
  participant G as Gateway
  participant O as Command service
  participant P as Policy
  participant E as Engines
  participant L as Ledger store
  C->>G: Operation + token + Idempotency-Key
  G->>G: Token, scope, limit, key lookup
  G->>O: Authenticated command
  O->>O: Schema validation, scope resolution (entity, branch, registration)
  O->>P: May this principal do this, now, for this amount?
  P-->>O: Allow / needs approval / deny (with reason)
  O->>E: Validate document, determine tax, build journal
  E-->>O: Result or structured errors
  O->>L: One transaction: document state, journal, balances,<br/>number allocation, audit row, outbox row
  L-->>O: Committed
  O-->>C: Result (same for a retry with the same key)
~~~

No other path writes to the ledger store. There are no back-door scripts, no direct table access for integrations, and no "import that skips validation".

## Posting transaction

Within the commit: take locks in a stable order on the idempotency key and affected balance rows; re-check period state, permission and approval under the lock; validate all lines as a set; write journal and lines; update balance rows; append audit and outbox rows. Events are published only after commit. Tests must prove that interrupted writes, concurrent retries and stale approvals cannot create partial or duplicate journals.

A limit on a balance, such as an account's [required side](/core/chart-of-accounts/#required-balance-side), must be tested inside the commit, after the locks are taken. The lock must cover everything the limit adds up, so two concurrent postings cannot each pass a limit that together they break. [gap GL-B-002]

Posting never calls an outside exchange rate provider. The provider, where enabled, only loads the rate table, so posting gives the same journal every time. A missing rate never stops a posting: see [finding an exchange rate](/core/dimensions-and-books/#finding-an-exchange-rate). [decision CORE-1]

Every other effect of a submission, including usage counters, loyalty points and order quantities and statuses, is written in this same transaction or not at all. Calls to outside systems leave through the outbox. [gap GD-C-008]

A payment request's open balance must be reserved and reduced under a row lock, and an allocation that would take it below zero is refused; a cancellation adds it back. A gateway callback is deduplicated on provider and provider payment reference, so one payment settles once. Money reported against a cancelled, expired or already paid request settles nothing on it: it is recorded as unallocated and raised as a task. [gap GD-C-030]

## Technology choices

These are defaults to be confirmed at build time, chosen for boring reliability.

| Concern | Choice | Reason |
|---|---|---|
| System of record | PostgreSQL | Transactions, constraints, row-level security, mature operations |
| Ledger enforcement | Database constraints and a protected posting routine in addition to service checks | The books must hold even if an application bug slips through |
| Projections and analytics | Read replicas first; a columnar store when report volume demands | Start simple |
| Search | Database full-text first; dedicated index later | Start simple |
| Files | Object storage with content hashes | Evidence integrity |
| Events | Transactional outbox to a durable log | No lost or phantom events |
| Rules | An in-house typed table evaluator with a restricted expression language, modelled on decision-table standards | Small surface; deterministic; traceable. Candidates and gates are compared in [platform evidence](/evidence/platform-and-integrations/) |
| Access policy | A policy engine with principal, action, resource and context; default deny | Same engine for people and agents |
| Models | Provider-neutral interface; tenant-selectable provider and region | No lock-in; residency control |
| Deployment | Indian cloud regions, two for recovery | Statutory backup and access requirements; see [security](/platform/security-and-privacy/) |

## Consistency and freshness

| Data | Guarantee |
|---|---|
| Ledger, document state, open items used for settlement, number series | Strongly consistent in the commit |
| Balances used for control checks (budget, credit limit, cash) | Updated in the commit |
| Reports, dashboards, search | Near real time, with a visible "as of" mark; a caller may request read-your-writes |
| Cross-entity views | Eventually consistent across entities; consolidation runs state the positions they used |

## Performance targets

| Measure | Target |
|---|---|
| Interactive post (invoice with ten lines) | Under 300 ms at the 95th percentile |
| Counter billing keystroke-to-screen | Under 100 ms, including offline |
| Trial balance, any entity | Under 1 second from projections |
| Ledger drill, one account, one year | Under 2 seconds |
| Bulk import | 1,000 documents per minute per tenant without affecting others |
| Preview | Same latency class as post |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| ARC-01 | Single command path for every caller; no alternative write path | P0 |
| ARC-02 | Database-level balance enforcement and protected posting routine | P0 |
| ARC-03 | Transactional outbox; events only after commit | P0 |
| ARC-04 | Rebuildable projections with high-water marks | P0 |
| ARC-05 | Connector boundary holding all external credentials | P0 |
| ARC-06 | Provider-neutral model interface with region control | P1 |
| ARC-07 | Fault-injection tests for interrupted commits, concurrent retries and stale approvals | P0 |
