---
title: "API design"
description: "The REST contract: resources and actions, preview and commit, idempotency, versioning, events, limits and how it is published for developers and agents."
sidebar:
  order: 2
---

[core] Shared interface and policy. Each module action keeps its [registered owner](/product/layer-map/#operation-contract).

The API is the product. The web and mobile apps, the MCP server and every built-in agent call the same operations a customer's developer can call. This page fixes the conventions; the resource list follows the domain pages.

## Shape

[core] [Operation ownership](/product/layer-map/#operation-contract) applies to all resource examples. Generate capture, claim, settlement and handover routes from their owning contracts. A proposal save and a posting command carry different action IDs and grants.

| Convention | Rule |
|---|---|
| Style | JSON over HTTPS; resources for things, action sub-resources for state changes |
| Contract | Published as an OpenAPI description generated from the [operation registry](/ai/principles/#1-one-operation-surface); multi-step flows published as Arazzo workflows |
| Scope in every call | Tenant from the token; legal entity explicit for entity operations. Discovery returns only allowed scopes. Group operations name the authorised member set and report coverage within that set [review S5-1]. Make branch and tax registration explicit wherever they could be ambiguous. Nothing about "current company" is held in a session |
| Identifiers | Opaque, prefixed by type (`inv_`, `pb_`, `jr_`); external systems attach their own `source_key` |
| Time | `business_date` (date) and `recorded_at` (timestamp) are distinct on every posted object; reads accept `as_known_on` |
| Money | Decimal strings with currency; never floating point |
| Expansion | `expand` to embed related objects; `fields` to trim |

### Resources and actions

~~~text
POST   /v1/entities/{entity}/purchase-bills                 create draft or proposal
GET    /v1/entities/{entity}/purchase-bills/{id}
PATCH  /v1/entities/{entity}/purchase-bills/{id}            edit draft (If-Match required)
POST   /v1/entities/{entity}/purchase-bills/{id}:preview    what posting would do
POST   /v1/entities/{entity}/purchase-bills/{id}:submit
POST   /v1/entities/{entity}/purchase-bills/{id}:approve
POST   /v1/entities/{entity}/purchase-bills/{id}:post
POST   /v1/entities/{entity}/purchase-bills/{id}:cancel
GET    /v1/entities/{entity}/purchase-bills/{id}/journals
GET    /v1/entities/{entity}/purchase-bills/{id}/explain
GET    /v1/entities/{entity}/purchase-bills/{id}/allowed-actions
~~~

The same actions exist once for every document type. A route that names the type and a route that starts with `documents/{id}` are the same command on the same document version:

~~~text
GET    /v1/entities/{entity}/documents/{id}                  document, lineage and evidence
PATCH  /v1/entities/{entity}/documents/{id}                  edit draft (If-Match required)
POST   /v1/entities/{entity}/documents/{id}:preview          what posting would do
POST   /v1/entities/{entity}/documents/{id}:accept           a person turns a proposal into a draft
POST   /v1/entities/{entity}/documents/{id}:reject
POST   /v1/entities/{entity}/documents/{id}:submit
POST   /v1/entities/{entity}/documents/{id}:approve          a person other than the maker
POST   /v1/entities/{entity}/documents/{id}:post
POST   /v1/entities/{entity}/documents/{id}:cancel           reverse if posted, withdraw if not
POST   /v1/entities/{entity}/documents/{id}:amend            replacement or linked difference
GET    /v1/entities/{entity}/documents/{id}/explain
GET    /v1/entities/{entity}/documents/{id}/allowed-actions
~~~

Every operation, with its route, tool, permission and event, is listed in the [operation catalogue](/ai/operation-catalogue/).

`allowed-actions` returns what the caller may do to this object now, given its state, freeze level and the caller's grants. Interfaces render buttons from it; agents plan from it.

## Preview, then commit

~~~mermaid
sequenceDiagram
  participant C as Caller (person's app or agent)
  participant P as Platform
  C->>P: POST …:preview
  P-->>C: preview_id, journal, tax traces, validations,<br/>approvals needed, expires_at, bound versions
  Note over C: person or policy reviews the exact effect
  C->>P: POST …:post {preview_id}  + Idempotency-Key
  alt nothing material changed
    P-->>C: 200 posted, journal ids
  else rates, period, party, policy or the document changed
    P-->>C: 409 STALE_PREVIEW with the differences
  end
~~~

A preview runs the same validator and posting engine as a commit and has no side effects: no numbers allocated, no webhooks, no outbound calls. An approval is bound to a preview; if anything material changes, the approval is void and a fresh one is needed.

[review S5-2] `dry_run: true` on any write and its preview action run the same simulation. Store only short-lived preview metadata and a restricted access log. Return the proposed effect, exceptions, missing inputs, intended and actual dates, projected external request and unknowns. No reservation, business key consumption or outside result. Use a separate commit key.

Bind the opaque preview to tenant, entity, branch, registration, operation, target version, initiating principal and delegation, canonical input, evidence, checks, policy, pack and effects including amount, currency and beneficiary version. An authorised reviewer signs that digest separately. Recompute under commit locks, checking expiry, versions and current rights. Return `409 STALE_PREVIEW` and scoped differences on drift. Require a fresh review of changed effects. For routine writes without prior approval the server may simulate and commit in one transaction. A supplied preview is always checked.

## Idempotency

| Rule | Detail |
|---|---|
| Header | `Idempotency-Key` on every state-changing call; also for human apps and jobs [review S5-3] |
| Binding | Unique slot per tenant, entity scope, client, actor chain, operation and key. Store a separate fingerprint of target, API version, preconditions and canonical typed input including overrides. Sort object keys, preserve array order and exact decimals. Exclude transport tokens and trace ids [review S5-3] |
| Repeat with same body | After fresh access checks return the committed receipt or stored terminal problem filtered to current rights. Concurrent callers join the job or get 202 with status URL. Rolled-back transient failures allow the same attempt [review S5-3] |
| Repeat with different body | 409 `KEY_REUSED` with no effect. Use a new key for a revised command after resolving the earlier outcome [review S5-3] |
| Retention | Publish expiry (default 30 days after terminal outcome). Never expire unresolved work. Keep a compact intent id and effect pointer beyond response expiry. A late retry resolves to that pointer or reconciliation, never blind execution [review S5-3]. **Business uniqueness** of source system plus source key is enforced forever, independent of that window. [review S5-99] Check supplier registration, bill number and bill-date year within the legal entity independently of that window. Exclude cancelled bills from this comparison. Apply the same check to near matches on amount and date. Default to ask for a reason. The entity may raise or lower it. An override is recorded and shown on the exception list [decision SWEEP-PLT-3] |
| Unknown outcome | After a timeout the caller retries with the same key or looks the result up by key; it never issues a new key for the same intent |

[review S5-3] Lookup by key is scoped like the command and precedes stale-version checks on replay. Claim the slot atomically and persist the receipt with the effects or durable job. Independently enforce one effect per tenant, entity, source namespace, event id and effect kind across clients, imports and key rotation. Mint a durable origin id at first local capture. A different payload for a consumed event is a conflict with a linked correction path. Enforce feed session uniqueness even under a new event id.

[review S5-87] Use `GET /v1/entities/{entity}/operations/{operation}/result` with the original key in the header, under the original client and actor chain. Return operation id, state, effect ids, status link, trace and replay expiry subject to grants. With no visible result, a 404 is not evidence of failure. Retry only the original command. Persist outstanding intent ids across device and credential renewal.

## Concurrency

[review S5-87] Return a strong version tag on reads. Edits and state transitions carry `If-Match` or the expected version in a bound preview. A mismatch returns the current permitted version and a diff for rebase. Never silently overwrite. Posting takes locks in a stable order on the command key and affected balances, re-checks period, permission and approval under the lock, writes journal, balances, audit and outbox rows in one commit, and publishes events only after commit.

## Errors

Errors follow the problem-details format with platform extensions:

| Field | Purpose |
|---|---|
| `type`, `title`, `status`, `detail` | Standard problem details |
| `code` | Stable machine code such as `STALE_PREVIEW`, `DUPLICATE_SOURCE_KEY`, `APPROVAL_REQUIRED`, `SCOPE_DENIED`, `OUTCOME_UNKNOWN` |
| `field`, `rule` | What failed and which rule or setting caused it |
| `fix_hints` | Allowed remediations as actions the caller can take next |
| `retryable`, `retry_after` | Whether and when to retry |
| `trace_id` | For support |

A date in a closed or locked period is not an error. An actor with the right to post there posts on the date; otherwise the entry posts in the first open period, linked to the intended date, and the response carries a note. [decision SWEEP-PLT-2]

[review S5-4] Return `checks[]` on previews and commits with rule id and version, path, level, observed value, expected treatment, consequence, permitted actions and exception id where saved. Support off, inform, warn (default), ask for a reason, ask for approval and entity-selected stop. Use ask for a reason for F10. Conflicting business checks take the more permissive outcome with warning and record. Persist actor chain, time, check snapshot, decision and any reason with the effect. Expose overrides until reviewed, with reviewer and disposition retained. Access, balanced journals, immutable history, genuine outside answers and countable unique events remain firm.

| Outcome | Contract |
|---|---|
| Warning or resolved override | Success with checks and actual effect. Missing setup uses a named holding place and task |
| Input needed | 422 `REASON_REQUIRED` or `INPUT_INVALID`, field paths and draft option. A revised request gets a new key |
| Approval | 202 and review handle for queued work, otherwise 409 `APPROVAL_REQUIRED`. Entity stop gives 409 `CHECK_STOP` with draft and configuration route |
| Access | 401 for invalid authentication, 403 for insufficient rights, indistinguishable 404 for hidden or missing objects |
| Conflict | 412 `VERSION_MISMATCH` for failed If-Match, 409 for conflicting identities or previews |
| Slow or uncertain | 429 or transient 503 with retry delay in seconds. 202 `OUTCOME_UNKNOWN` with operation id and status link when accepted but unresolved. Poll before any further action |

Use `application/problem+json` for errors. Audit denied attempts separately. Recheck field rights on expanded objects, counts, evidence, hints and cached results.

Responses never reveal data outside the caller's scope, including in error text.

## Lists, search and bulk

| Need | Convention |
|---|---|
| Pagination | Opaque cursor bound to principal, scope, grants, filters, sort, snapshot and expiry. Break ties by id. Return 410 `RESYNC_REQUIRED` on expiry, restart under fresh grants after access changes [review S5-5] |
| Filtering | Declared filter fields per resource; `updated_since` for convenience. For lossless sync page a snapshot then read committed changes after its inclusive high-water mark, including removals and reversals. Track a contiguous position per partition, never wall time alone [review S5-5] |
| Search | One endpoint across documents and parties, scope-filtered |
| Bulk write | Asynchronous **jobs**: publish byte and row caps per operation. Bind job key to manifest hash. Commit each independent document atomically with row id, dependency status and durable outcome. Resume unfinished rows under current grants. Cancellation leaves committed receipts visible [review S5-5]. Poll or subscribe using the returned job id. Resubmit safely with the same job key |
| Bulk read | Export jobs to files for large extracts |
| Long operations | Any call that may exceed a few seconds returns a job handle; polling a job never repeats its effect |

[review S5-88] Job responses include `job_id`, `status_url`, state, submitted and completed counts, failures, checkpoint and result expiry. Expose queued, running, awaiting review, completed, partial, failed and cancelled states. Authorise poll, resume, download and cancel separately. Defaults for pilots are 100 rows per page, maximum 500, and 10,000 rows or 20 MiB per upload, whichever comes first. Offer chunked continuation under the same manifest beyond either bound. The figures on this page for key retention, retry and replay windows, page and upload sizes and version support are starting defaults to confirm at build time, not measured values or commitments.

## Events and webhooks

| Property | Detail |
|---|---|
| Catalogue | Every committed business state change emits an event [review S5-99]: `document.posted`, `bank_line.unmatched`, `approval.requested`, `period.locked`, `pack.version.activated`, `return.due_soon`. The full list, with one name for each fact, is the [event catalogue](/ai/operation-catalogue/#events) |
| Delivery | At least once, signed, with a unique event id; order is not guaranteed, so each event carries the object's version |
| Retry | Backoff with jitter for 24 hours by default and event retrieval for 30 days before snapshot recovery [review S5-88]; a dead-letter view; a replay endpoint by time range or object |
| Reconciliation | An `events` list endpoint lets a consumer fetch anything it missed |
| Filters | Subscribe by event type, document type, entity, branch |

[review S5-6] Sign timestamp, subscription id, event id and raw body with a rotating key identified in the header. Verify endpoint ownership and restrict destinations to approved public HTTPS addresses on every connection, including redirects. Recheck grants before delivery and replay. Use minimal payloads. Verify signature and freshness (default five minutes), acknowledge after durable inbox insert and deduplicate by tenant, subscription and event id. Retry with a fresh signature and the same event id. Publish retry and replay windows. On version gaps retrieve authorised changes or a fresh snapshot. Ignore older state without losing independent events.

## Rate limits and fairness

Limits are per tenant and per principal, published, and reported on every response (remaining, reset). Batch work belongs in jobs, which have their own generous quotas, so that a month-end import cannot be cut off mid-run. A tenant can see its own consumption and which agent or integration is using it.

## Versioning and change

| Policy | Detail |
|---|---|
| Version pinning | Pin `API-Version` per client and echo the resolved date. Pin event schema per subscription. Publish sunset and test migration before retirement [review S5-88] |
| Compatible change | Additive changes ship continuously; clients must ignore unknown fields |
| Breaking change | New dated version; old version supported for a minimum 12 months after replacement by default with advance notice [review S5-88], deprecation headers and a migration guide with fixtures |
| Statutory change | Reaches clients as pack versions, not API versions, wherever the document shape is unchanged |

## Authentication and authorisation

| Caller | Mechanism |
|---|---|
| People in first-party apps | OAuth 2.1 authorisation-code flow with proof key; second factor at sign-in and step-up on sensitive actions |
| Third-party apps and personal assistants | OAuth 2.1 with consent listing scopes and entities; short-lived access tokens |
| Server integrations | A service principal with client credentials or workload identity; scoped to explicit operations, entities, event types and field grants [review S5-87] |
| Agents acting for a person | Token exchange producing a token that names both the person and the acting agent; the platform evaluates the intersection of their grants |
| Practice members | Their practice identity plus the client's practice-access grant |

[review S5-87] Validate issuer, audience, expiry, grant revision and client binding at every entry point. Bind interactive consent to state, proof key and exact registered redirect. Rotate refresh credentials, detect reuse and revoke the affected session. Carry original actor and tenant through jobs and token exchange. Log denial and consent changes without bearer material.

Scopes are coarse (`books.read`, `books.draft`, `books.post`, `compliance.prepare`, `payments.prepare`, `admin.config`); fine-grained control comes from [grants](/multi-entity/access-and-approvals/).

## Developer experience

| Item | Detail |
|---|---|
| Sandbox | A free test tenant with sample data and **simulators** for government and bank systems, so e-invoice registration, return upload and payment release can be exercised without touching the real ones |
| Golden fixtures | Sample requests and the journals they must produce, per document type and pack version |
| SDKs and CLI | Generated from the contract |
| Machine-readable docs | The contract, workflows, event catalogue and error codes are published in forms agents can fetch and read, alongside human guides |
| Change log | Dated, with pack releases and API releases separated |
| Status and limits | Public status page; per-tenant usage endpoint |

## Evidence

- Idempotency keys, cursor pagination, signed webhooks with unordered delivery and published deprecation windows are the common practice across the accounting and payments APIs studied; several incumbent APIs for Indian SMEs publish daily and per-minute caps that interrupt batch work. See [API policy comparison](/evidence/ai-and-architecture/) (claims 09-135 to 09-166) and pain point 07-032.
- OpenAPI and Arazzo as the contract and workflow formats: claims 09-050 to 09-053.
- Token exchange with an actor chain for delegated agents: claim 09-059.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| API-01 | Resource and action API generated from the operation registry, with explicit entity scope as above [review S5-1] | P0 |
| API-02 | Preview and commit with version-bound `preview_id` and `STALE_PREVIEW` | P0 |
| API-03 | Idempotency keys bound to request digest, plus permanent business uniqueness | P0 |
| API-04 | Problem-details errors with stable codes and fix hints | P0 |
| API-05 | `allowed-actions` and `explain` on every document | P0 |
| API-06 | Asynchronous jobs for bulk and long operations, resumable and idempotent | P0 |
| API-07 | Signed, replayable event delivery with an events list endpoint | P0 |
| API-08 | Dated API versions with published support window | P1 |
| API-09 | OAuth 2.1 for all callers; token exchange for agent delegation | P0 |
| API-10 | Sandbox tenant with government and bank simulators | P1 |
| API-11 | Published limits with per-tenant usage visibility [review S5-88] | P0 |
| API-12 | One name for each operation, route, tool and event, listed in the [operation catalogue](/ai/operation-catalogue/) and generated from the registry | P0 |
