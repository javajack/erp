---
title: "Access and approvals"
description: "Who can see and do what across entities and branches, for people and agents alike."
sidebar:
  order: 4
---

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
| Scope | Any node of the organisation tree or an alternate hierarchy. A grant on a node covers everything beneath it |
| Limits | Maximum amount per document and per day; allowed accounts or categories; allowed document types |
| Validity | Start and end; temporary delegation during leave; auditor access for the audit window |

## Standard roles

| Role | Typical scope | Can | Cannot |
|---|---|---|---|
| Owner | Tenant | Everything, including users and subscription | |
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
| Create supplier, then pay supplier | Flagged when one principal both created or changed a supplier's bank details and releases its payment |
| Post and reconcile | Warn when the same principal posts bank entries and signs the reconciliation |
| Configure and operate | Changing an approval rule and then approving under the new rule within a short window is flagged |
| Agent supervision | An agent's supervising human cannot be bypassed by another agent |

Small businesses cannot always separate duties among few people. Rules are therefore **warn** or **stop** by setting, and warnings are listed for the owner's periodic review.

## Approval matrices across the group

Approvals are [decision tables](/core/documents/#approvals). Multi-entity adds:

| Need | How |
|---|---|
| Different limits by branch size | Table rows keyed by branch or branch class |
| Head office locks branch limits | Set at entity or group with the lock flag |
| Central approval for certain spends | Rows keyed by expense category route to a group role |
| Out-of-office | Delegation grants with validity |
| Escalation | Time limit per step, then the next role up the hierarchy |
| Emergency override | A named role may override with a reason; listed for review |

## Practice access

An accounting practice manages many clients. The practice tenant holds its staff; each client grants the practice a role over a scope. Inside the practice, a partner assigns staff to clients. The client always sees who from the practice did what, and can revoke the link at once. The practice gets a cross-client worklist: pending documents, missing information, upcoming due dates, exceptions.

## Sessions, devices and audit

| Control | Detail |
|---|---|
| Sign-in | Passwordless or password with second factor; single sign-on for larger tenants |
| Step-up | Second factor again for payment release, bank-detail change, role change, period reopen, bulk export |
| Device and location | Optional restriction of cashier roles to registered devices or branch networks |
| Tokens for agents and integrations | Short-lived, scoped, bound to the principal; no shared keys |
| Audit | Every read of sensitive data and every write, with principal, on-behalf-of, scope and outcome |

## Detailed rules

### Change accounting configuration

- "Change accounting configuration" is the permission to change a setting that affects money. Any role can be given it. The standard owner and finance administrator roles hold it by default. [decision CORE-7]
- Where another page says "finance administrator", "accountant with configuration rights" or "user with accounting configuration permission" for changing such a setting, it means a holder of this permission. [decision CORE-7]

### Frozen accounts

- Freezing or unfreezing an [account](/core/chart-of-accounts/#account-states) needs chart configuration rights. A new posting to a frozen account needs the entity's override role, which the owner or group finance head names, or the permission [change accounting configuration](#change-accounting-configuration). A holder of that permission can always override, with or without a named role, so an account is never locked for everyone. Reversals, corrections and the engine's own balancing lines always post. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. Freezing, unfreezing and naming the role are dated and audited. [gap GL-C-021] [decision SWEEP-R3-5]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| ACC-01 | Grants of role over scope with limits and validity, for users, agents, integrations and practice members | P0 |
| ACC-02 | Scope by organisation tree and alternate hierarchies, applied to every query | P0 |
| ACC-03 | Standard roles in templates; tenant-defined roles | P0 |
| ACC-04 | Field masking, account and party restrictions, export permission | P1 |
| ACC-05 | Segregation-of-duties rules with warn or stop | P1 |
| ACC-06 | Practice-access links with cross-client worklist and instant revocation | P0 |
| ACC-07 | Step-up authentication on sensitive actions | P0 |
| ACC-08 | Time-bound auditor access with sampling requests | P1 |
