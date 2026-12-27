---
title: "Multi-tenancy and scale"
description: "How tenants are isolated, how the system grows from a single shop to a thousand-outlet chain, and how one tenant is kept from hurting another."
sidebar:
  order: 2
---

## Tenant boundary

A **tenant** is one customer security boundary. It may hold many legal entities, registrations and branches. Isolation between tenants is absolute; isolation inside a tenant is by [grants](/multi-entity/access-and-approvals/). A balanced journal never spans tenants.

## Isolation model

| Option | Isolation | Operating cost | Use |
|---|---|---|---|
| Shared schema with row-level security | Logical; every table, key and unique index carries the tenant id; database policies deny by default | Lowest; one upgrade for all | **Default pool** for small and mid-size tenants |
| Dedicated database | Physical; own backups, keys and restore | Higher | Large chains, contractual or regulatory isolation, customer-managed keys |
| Sharded pools | Tenants routed to a pool by an immutable directory | Medium | Growth beyond one database |

A tenant can be **moved** from the pool to a dedicated database without a change in behaviour: freeze writes briefly or replay the change log, then compare counts, hashes, open items and trial balances before switching.

### Isolation tests that gate every release

1. Tenant context is set per transaction from verified membership; a missing context fails closed.
2. A connection reused between two hostile test tenants leaks nothing.
3. Application roles do not own tables and cannot bypass row-level security.
4. Background jobs, caches, search, exports and file storage are checked for cross-tenant reads, not only the main query path.
5. A backup restored for one tenant contains only that tenant's rows and files.
6. Support access is time-boxed, approved by the tenant and logged in the tenant's own audit trail.

## Growing with a customer

~~~mermaid
flowchart LR
  A[One shop<br/>1 entity, 1 registration,<br/>1 branch, 1 user] --> B[Shop + accountant + CA<br/>roles, practice access]
  B --> C[Several branches<br/>branch P&L, cash by counter]
  C --> D[Several registrations<br/>state-wise returns, transfers]
  D --> E[Several entities<br/>inter-company, consolidation]
  E --> F[Network<br/>franchisees as linked tenants,<br/>royalty, network views]
~~~

Every step is a configuration change. Identifiers for entity, registration and branch exist from the first day, hidden behind defaults, so no migration is needed when the business opens its second outlet. The design assumes that the single-book owner is the overwhelming majority of registered enterprises. The MSME counts by size include UAP (08-001, 08-005) and do not measure books per owner. Branches, multiple registrations and multiple companies are documented capabilities in four or five of the five leading product families (see [competitors](/evidence/competitors/)).

## Scale dimensions

| Dimension | Small | Large design point | Technique |
|---|---|---|---|
| Journal lines per year, per tenant | Thousands | Hundreds of millions | Partition by entity and period; balances as projections |
| Branches | 1 | 5,000 | Branch as an indexed dimension; no per-branch tables |
| Documents per day | Tens | Millions (summarised POS and e-commerce feeds) | Feeds post summaries; detail stays in the source with drill links |
| Concurrent users | 1 | Thousands | Stateless services; optimistic concurrency on documents |
| Counter billing | 1 till | 20,000 tills | Offline-first clients with reserved number ranges; sync as idempotent commands |
| Entities in a consolidation | 1 | Hundreds | Incremental consolidation by changed entity and period |
| Practice clients | 1 | 5,000 per firm | Cross-tenant worklists built from per-tenant event streams, never a shared query |

### Hot spots and remedies

| Hot spot | Remedy |
|---|---|
| Gapless number series under heavy concurrency | Allocation at commit under a short lock per series; high-volume counters get their own series; offline clients hold reserved blocks |
| Balance rows for busy accounts (cash, sales, tax) | Balance rows keyed by account, period and dimensions; append-and-fold for the busiest |
| Month-end reporting peaks | Projections precomputed; heavy exports as jobs |
| Return-filing days | Queueing with per-tenant fairness; government rate limits tracked per registration |
| Large imports | Staged, validated and committed in chunks; resumable |

## Fairness between tenants

| Control | Detail |
|---|---|
| Rate limits | Per tenant and per principal at the gateway |
| Job quotas | Per-tenant concurrency and queue-age targets; noisy tenants are slowed, never others |
| Outbound budgets | Calls to each portal or provider are budgeted per tenant and per registration |
| Model spend | Per-tenant and per-agent budgets with alerts |
| Resource classes | Dedicated tenants get reserved capacity |

## Offline and poor connectivity

A substantial share of small establishments work with unreliable connectivity; in one national survey only about four in ten unincorporated establishments reported using the internet (claim 08-024 to 08-026). Counter billing and data entry therefore work offline.

| Aspect | Design |
|---|---|
| What works offline | Sales bills, receipts, expense capture, party and item lookup, printing |
| What does not | Statutory registration of documents, payments, filings, approvals |
| Numbering | Each device holds a reserved block from its series; unused numbers are returned and reported |
| Sync | Each offline document is an idempotent command with a client-generated key; conflicts go to a review queue |
| Trust | Device clock is not trusted for locks; the server applies period and rule checks at sync. A date in a closed or locked period is never refused: an actor with the right to post there posts on the date, and otherwise it posts in the first open period, linked to the intended date, with a note. A business check does not reject the document; it shows as an exception, and an override is recorded and shown on the exception list. A sync that fails technically is held as an exception, and nothing is dropped [decision SWEEP-PLT-2] |
| Statutory documents | Created offline as drafts awaiting registration; the printed copy says so until the reference is obtained, where the law requires one |

## Data portability

A tenant can export everything at any time: ledgers, documents, attachments, chart, configuration, rule-pack versions used, approvals and filing acknowledgements, with row counts and hashes and a documented format that can be restored into a fresh tenant. Losing access to one's own data is among the blockers reported by users of existing products ([pain points](/evidence/pain-points/)).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| MTS-01 | Shared-schema pool with row-level security and release-gating isolation tests | P0 |
| MTS-02 | Tenant move from pool to dedicated database with balance proof | P1 |
| MTS-03 | Per-tenant limits for requests, jobs, outbound calls and model spend | P0 |
| MTS-04 | Offline counter billing with reserved number blocks and idempotent sync | P0 |
| MTS-05 | Partitioning by entity and period; projections for balances | P0 |
| MTS-06 | Full tenant export in a restorable, documented format | P0 |
| MTS-07 | Practice worklists across tenants without shared queries | P1 |
