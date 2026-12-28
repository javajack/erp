---
title: "Multi-tenancy and scale"
description: "How tenants are isolated, how the system grows from a single shop to a thousand-outlet chain, and how one tenant is kept from hurting another."
sidebar:
  order: 2
---

[core] Tenancy and synchronisation. [module: point of sale] The [counter](/modules/point-of-sale/) owns local checkout, tickets and shift actions.

## Tenant boundary

A **tenant** is one customer security boundary. It may hold many legal entities, registrations and branches. Isolation between tenants is absolute; isolation inside a tenant is by [grants](/multi-entity/access-and-approvals/). A balanced journal never spans tenants.

## Isolation model

| Option | Isolation | Operating cost | Use |
|---|---|---|---|
| Shared schema with row-level security | Logical; every table, key and unique index carries the tenant id; database policies deny by default | Lowest; one upgrade for all | **Default pool** for small and mid-size tenants |
| Dedicated database | Physical; own backups, keys and restore | Higher | Large chains, contractual or regulatory isolation, customer-managed keys |
| Sharded pools | Tenants routed to a pool by an versioned directory [review S5-30] | Medium | Growth beyond one database |

A tenant can be **moved** from the pool to a dedicated database without a change in behaviour: freeze writes briefly or replay the change log, then compare counts, hashes, open items and trial balances before switching.

[review S5-30] Bind writes and workers to the active routing epoch. Copy one consistent snapshot and catch up through a recorded commit position. Fence and drain the old writer, dispatchers and leases before switching authority atomically. Transfer identity indexes, number blocks, outbox, pending requests, consents and audit heads. Reject stale epochs at the store and retry through the directory with the original key. After any destination write, rollback requires reverse catch-up and a fresh fence. Test a late provider reply during failover and loss of the primary after commit.

### Isolation tests that gate every release

1. Tenant context is set per transaction from verified membership; a missing context fails closed.
2. A connection reused between two hostile test tenants leaks nothing.
3. Application roles do not own tables and cannot bypass row-level security.
4. Background jobs, caches, search, exports and file storage are checked for cross-tenant reads, not only the main query path.
5. A backup restored for one tenant contains only that tenant's rows and files.
6. Support access is time-boxed, approved by the tenant and logged in the tenant's own audit trail.

[review S5-31] Tenant and entity form part of foreign keys and object addresses. Include effective scope and grant revision in cache keys. Test joins, counts, embeddings, signed downloads, notifications and pooled connections after exceptions. A practice index holds minimal per-client references. Recheck live client grants before displaying even a count and invalidate cursors and pending exports on revocation. Record practice and client audit entries. No global practice credential.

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
| Balance rows for busy accounts (cash, sales, tax) | Balance rows keyed by account, period and dimensions; append-and-fold for reporting only. Recheck synchronous controls against complete totals under lock [review S5-32] |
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
| Numbering | Reserve non-overlapping ranges by entity, registration, series, financial year and device incarnation. Retire unused or lost ranges permanently and report gaps and cancellations. On exhaustion or year change offer a unique provisional reference with a warning and renumbering task [review S5-33] |
| Sync | Each offline document is an idempotent command with a client-generated key; conflicts go to a review queue |
| Trust | Device clock is not trusted for locks; the server applies period and rule checks at sync. A date in a closed or locked period is never refused: an actor with the right to post there posts on the date, and otherwise it posts in the first open period, linked to the intended date, with a note. A business check does not reject the document; it shows as an exception, and an override is recorded and shown on the exception list. A sync that fails technically is held as an exception, and nothing is dropped [decision SWEEP-PLT-2] |
| Statutory documents | Capture offline and mark print as pending registration where required. Warn before issue with the portal consequence. Post the business event at sync regardless of registration. Show only issuer-supplied references [review S5-33] |

[review S5-33] Use a time-limited signed offline scope for the named user and enrolled device, encrypted minimum local data and separate profiles on shared tills. Expiry ends privileged offline access. Revocation reaches disconnected devices on reconnect or local lease expiry. On reconnect recheck grants before upload and posting. Preserve unsent records from a revoked device for controlled recovery by an authorised user with original attribution.

Persist receipt, input, device sequence, payload digest, dependencies and print number atomically before printing. Reprint as a copy. Resume per item through queued, sent, acknowledged, posted or review. Keep local evidence until durable receipt. Compare sequence gaps, shift totals and counts. A replay returns the same effect. For an unattended late till bill without a locked-period grant use the first open date with a note under [POS-5](/modules/point-of-sale/#decisions-taken). An authorised person can use the intended date under the period policy. A changed payload or cloned number needs identity repair with the original retained. Process late voids against their original once, reconcile late bills to the closed shift by adjustment and preserve printed and tax dates. Test battery loss, reversed arrival order, device replacement and long outages across a year boundary.

## Data portability

A holder of full export rights can export the tenant’s business data at any time [review S5-31]: ledgers, documents, attachments, chart, configuration, rule-pack versions used, approvals and filing acknowledgements, with row counts and hashes and a documented format that can be restored into a fresh tenant. Losing access to one's own data is among the blockers reported by users of existing products ([pain points](/evidence/pain-points/)).

[review S5-31] Recheck export and field rights at download. Exclude credentials and live grants. Restore a pooled snapshot in isolation, extract only the selected tenant and verify referenced files, audit continuity and balances. Keep sends disabled in the copy. Reconcile post-snapshot events, erased data and provider outcomes before any authorised cut-over.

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
