---
title: "Access and approvals"
description: "Who can see and do what across entities and branches, for people and agents alike."
sidebar:
  order: 4
---

[core] Shared entity controls. [Module events](/modules/module-contract/) retain their original entity and branch.

A store cashier, a branch accountant, a group finance head, an external CA and an AI agent all work in the same system. Access control has to express all of them with one model.

## Model

A **grant** gives a **principal** a **role** over a **scope**, optionally with **limits** and **validity**.

~~~mermaid
flowchart LR
  P[Principal<br/>user, agent, API client, practice member] --> G((Grant))
  R[Role<br/>set of permissions] --> G
  S[Scope<br/>tenant, group, entities, branches, hierarchy node] --> G
  L[Limits<br/>amounts, accounts, document types, time of day] --> G
  V[Validity<br/>from, until] --> G
~~~

| Element | Detail |
|---|---|
| Principal | A person, an agent, a service account, or a member of a linked practice or audit firm. Agents are principals in their own right with their own grants |
| Role | Named set of permissions. Standard roles ship in templates; tenants define their own |
| Permission | An operation on a resource type: read, create draft, submit, approve, post, cancel, release payment, change configuration, change accounting configuration, export [decision CORE-7] |
| Scope | Any node of the organisation tree or an alternate hierarchy. A grant on a node covers authorised descendants within its tenant and grant boundaries [review S1-104] |
| Limits | Maximum amount per document and per day; allowed accounts or categories; allowed document types |
| Validity | Start and end; temporary delegation during leave; auditor access for the audit window |

[review S1-104] Deny by default. Require a complete active grant covering the requested operation, rows, fields and limits. Never splice a role from one entity to a scope in another. Explicit restrictions win. Intersect agent authority with delegation, token, client link and human authority. Use server time and half-open validity intervals. Recheck at execution, commit and delivery, including downloads and replay. A hierarchy edit previews newly exposed descendants and requires grant authority to widen access.

[review S1-105] Reserve permission limits atomically by grant, principal, currency and entity-local day before release. Include split batches and pending releases. Pin the positive conversion rate where needed. Consume once on confirmation, release once on definitive failure, and retain uncertain reservations for reconciliation. Replays use the original reservation. Test concurrent requests for 60 each against 100 remaining.

## Standard roles

| Role | Typical scope | Can | Cannot |
|---|---|---|---|
| Owner | Tenant | Everything, including users and subscription, subject to the separation-of-duties rules the entity has set to enforced [review S1-104] | |
| Group finance head | Group | All finance operations, period locks, configuration, consolidation | Change subscription |
| Finance administrator | Entity | Change accounting configuration [decision CORE-7] | |
| Entity accountant | Entity | Create and post documents, reconcile, prepare returns | Release payments above limit, change roles |
| Branch accountant | Branch | Create documents for the branch, cash and bank of the branch, branch reports | See other branches, post manual journals above limit |
| Cashier or biller | Branch | Create sales documents and receipts, cash-up | See purchases, reports beyond the day's sales, bank details |
| Approver | Any | Approve within limits | Create what they approve |
| Payment releaser | Entity or bank account | Release approved payment batches with second factor | Create or approve the same batch |
| Auditor | Entity and period | Read everything, request samples and confirmations, export | Change anything |
| External accountant (practice) | Client tenant or entity | As granted by the client, commonly entity accountant | Anything outside the grant; the client can revoke at once |
| Tax preparer | Registration | Prepare and submit returns for that registration | Post ordinary documents |
| Agent: bookkeeper | Entity or branch | Create proposals, post within policy limits | Approve, release payments, file returns, change configuration |
| Agent: analyst | Entity or group | Read, run reports, explain | Write anything |
| Integration | Feed-specific | Post events of its declared types | Read beyond what it needs |

## Field- and data-level protection

| Protection | Example |
|---|---|
| Sensitive fields | Bank account numbers, salaries, identity numbers masked unless the role permits |
| Account restrictions | Salary accounts and director loan accounts visible only to listed roles |
| Party restrictions | A salesperson sees only their customers |
| Export control | Bulk export is its own permission and is logged |
| Row scope in reports | The semantic layer applies entity and branch scope to every query, including an agent's |

## Segregation of duties

Rules stated once and checked on every grant and every action:

| Rule | Check |
|---|---|
| Maker is not checker | The approver of a document cannot be its creator, human or agent |
| Create supplier, then pay supplier | Keep destination maker separate from verifier and payment releaser, including delegated identities. Where the entity has set this rule to flag only, the release goes through and is flagged [review S1-106] |
| Post and reconcile | Warn when the same principal posts bank entries and signs the reconciliation |
| Configure and operate | Changing an approval rule and then approving under the new rule within a short window is flagged |
| Agent supervision | An agent's supervising human cannot be bypassed by another agent |

[review S1-106] Separation of duties is an access right, so the entity sets it and a business-check override does not lift it. Small businesses cannot always separate duties among few people. Each rule above is therefore **enforced** or **flag only** by entity setting. A holder of grant authority changes the setting, and the change is dated and audited. While a rule is enforced nobody passes it by giving a reason, including the owner and the emergency override role. The system offers routing to a different authorised person. Where a rule is flag only, as where the owner is the only user, the action goes through, is labelled single-person and is listed for the owner's periodic review. This matches the [claim approval rule](/workflows/expenses-and-reimbursements/), which the entity may lower where the owner is the only user (SWEEP-WF-9). Check actual actor, maker, beneficiary, delegators and supervising humans across channels. A person cannot approve through another role or an agent what they could not approve directly, and an agent never approves its own proposal. Payment release and filing stay with a person under the [agent model](/ai/agent-model/). Advisory monitoring checks such as post-and-reconcile use the [shared levels](/core/configuration-model/#layered-resolution).

## Approval matrices across the group

Approvals are [decision tables](/core/documents/#approvals). Multi-entity adds:

| Need | How |
|---|---|
| Different limits by branch size | Table rows keyed by branch or branch class |
| Head office locks branch limits | Set at entity or group with the lock flag |
| Central approval for certain spends | Rows keyed by expense category route to a group role |
| Out-of-office | Delegation grants with validity |
| Escalation | Time limit per step, then the next role up the hierarchy |
| Emergency override | A named role may override business checks within authority with a reason; listed for review [review S1-106] |

## Practice access

An accounting practice manages many clients. The practice tenant holds its staff; each client grants the practice a role over a scope. Inside the practice, a partner assigns staff to clients. The client always sees who from the practice did what, and can revoke the link at once. The practice gets a cross-client worklist: pending documents, missing information, upcoming due dates, exceptions.

[review S1-107] Bind query plans, caches, cursors, links and agent context to tenant, scope and grant revision. Revocation invalidates old revisions immediately. Recheck before each job item, tool call, export fetch and event delivery. Filter before totals, suggestions, drill-down and error generation. Use an explicit aggregate-only grant for broader totals, with no raw drill-through. Log denied attempts without disclosing hidden IDs. Test that revocation between preview and commit leaves no financial effect.

## Sessions, devices and audit

| Control | Detail |
|---|---|
| Sign-in | Passwordless or password with second factor; single sign-on for larger tenants |
| Step-up | Second factor again for payment release, bank-detail change, role change, period reopen, bulk export |
| Device and location | Optional restriction of cashier roles to registered devices or branch networks |
| Tokens for agents and integrations | Short-lived, scoped, bound to the principal; no shared keys |
| Audit | Every read of sensitive data and every write, with principal, on-behalf-of, scope and outcome |

[review S1-137] Apply the [agent model](/ai/agent-model/) ceiling even when a generic role grants more. An agent may prepare a payment or filing. An authorised human releases or signs the exact approved payload. Bind step-up to action, payee, amount, scope and expiry. Require human approval for bank-detail changes. A connector executing a signed instruction may neither alter it nor acquire approval authority.

## Detailed rules

### Change accounting configuration

- "Change accounting configuration" is the permission to change a setting that affects money. Any role can be given it. The standard owner and finance administrator roles hold it by default. [decision CORE-7]
- Where another page says "finance administrator", "accountant with configuration rights" or "user with accounting configuration permission" for changing such a setting, it means a holder of this permission. [decision CORE-7]

### Frozen accounts

- Freezing or unfreezing an [account](/core/chart-of-accounts/#account-states) needs chart configuration rights. A freeze defaults to ask for approval, given by a holder of the override role or permission named here. At entity stop an override needs the entity's override role, which the owner or group finance head names, or the permission [change accounting configuration](#change-accounting-configuration). A holder of that permission can always override, with or without a named role, so an account is never locked for everyone. Reversals, corrections and the engine's own balancing lines always post. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. Freezing, unfreezing and naming the role are dated and audited. [gap GL-C-021] [decision SWEEP-R3-5] [review S1-107]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| ACC-01 | Grants of role over scope with limits and validity, for users, agents, integrations and practice members | P0 |
| ACC-02 | Scope by organisation tree and alternate hierarchies, applied to every query | P0 |
| ACC-03 | Standard roles in templates; tenant-defined roles | P0 |
| ACC-04 | Field masking, account and party restrictions, export permission | P1 |
| ACC-05 | Segregation-of-duties rules, enforced or flag only by entity setting and never lifted by a business-check override, with separately configurable monitoring [review S1-106]. Kept at P0 because maker and checker on payment release is a kept control: separation of duties is one of the points that stay firm. The entity may set each rule to enforce or to flag only [decision OPUS-1] | P0 |
| ACC-06 | Practice-access links with cross-client worklist and instant revocation | P0 |
| ACC-07 | Step-up authentication on sensitive actions | P0 |
| ACC-08 | Time-bound auditor access with sampling requests | P1 |
