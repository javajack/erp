---
title: "Security, privacy and residency"
description: "Controls for data location, backups, audit trail, incident reporting, personal-data law and AI data handling, tied to the Indian rules that require them."
sidebar:
  order: 3
---

[core] Shared infrastructure. Connected operations keep their [registered owner](/product/layer-map/#operation-contract).

This page lists the obligations that shape the platform and the control that answers each. Legal references are from the research in [platform evidence](/evidence/platform-and-integrations/) and must be confirmed with counsel before launch; items the research could not verify from a primary source are marked.

## Obligations and controls

| Source of obligation | What it requires | Platform control |
|---|---|---|
| Companies Act, books of account kept electronically | Books accessible in India at all times; backups kept on servers physically in India, on a **daily** basis (`S-RSF-023`) [review S5-90]; with annual financials disclose provider name, IP, applicable location and cloud address. For overseas providers include the India controller's name and address (`02-155`) | Primary and backup storage in Indian regions; daily backup proof per company; an annual "service provider details" report the company can file; restore drills |
| Companies Act, retention | Keep books and related vouchers for at least eight preceding financial years or all preceding years for a younger company. A Central Government direction on investigation may extend this (`S-RSF-001`) [review S5-40] | Retention by financial year with legal hold; nothing in a retained year can be purged |
| Companies (Accounts) Rules, audit trail | [review S5-90] For financial years starting on or after 1 April 2023 a company keeping books with accounting software needs a transaction audit trail and dated edit log that cannot be disabled (`S-RSF-021`, `S-RSF-022`) | Kernel-level audit trail on every change by a person, import, API call or agent; no setting turns it off; applied to all entity types as policy |
| Income-tax rules on electronic books | Under Income-tax Rules 2026 rule 46(8) to (10), covered records under sub-rules (1), (4) and (6) need seven tax years after the relevant tax year. Retain records held at reopening through completion. Electronic records need continuous India access and daily backup on servers physically in India (`S-RSF-002`, `S-RSF-003`) [review S5-40] | Same control; longest applicable retention wins |
| CERT-In directions, 2022 | Report listed incident types within **6 hours** of noticing or being notified (`S-RSF-007`) [review S5-41]; keep system logs for a rolling 180 days within India; synchronise clocks to the specified time sources; name a point of contact | Incident runbook with a 6-hour clock that starts at first notice; log retention in India; time-source configuration; this clock runs independently of any personal-data breach duty |
| Digital Personal Data Protection Act and Rules | Notice and consent or another lawful basis; processor contracts; security safeguards; prompt notice to affected people and initial Board notice without delay, with Board details within 72 hours of awareness unless extended (`10-009` to `10-011`); retention and deletion duties including processor erasure (`10-385`, `12-020`); possible transfer restrictions. Commencement is phased. The November 2025 instruments schedule the main processing duties and rules 3, 5 to 16, 22 and 23 at 18 months from publication, which is 13 May 2027 on the gazette date of 13 November 2025 (`S-RSF-004`, `S-RSF-005`) [review S5-41] | Purpose register per data category; consent and withdrawal records; processor register covering model providers; breach workflow; deletion schedules that respect statutory retention |
| Information Technology Act, sensitive personal data rules | Reasonable security practices for financial information until superseded | Kept through the transition |
| Reserve Bank rules, where the platform or a partner touches payments, lending or account-aggregator data | Payment data stored in India; payment aggregation needs authorisation; account-aggregator data only to regulated users under consent | The platform does not hold customer funds or act as an aggregator; it integrates with authorised partners; consent artefacts are stored and honoured |

:::caution[Roles matter]
Several of these rules bind a specific role (a company keeping books, a payment system provider, a regulated lender). The platform is usually a service provider to the party that is bound. Each control above is designed so that the customer can meet its own duty and prove it.
:::

## Data location

~~~mermaid
flowchart LR
  subgraph India region A
    APP[Application] --> DB[(Database)]
    APP --> OBJ[(Files)]
    APP --> LOG[(Logs, 180+ days)]
  end
  subgraph India region B
    BK[(Daily backups)]
    DR[Standby]
  end
  DB --> BK
  OBJ --> BK
  DB -.-> DR
  APP --> M{Model call?}
  M -->|tenant policy: India only| MI[Model endpoint in India]
  M -->|tenant policy allows| MO[Other region, masked fields only]
~~~

| Data | Location | Notes |
|---|---|---|
| Books, documents, attachments | India, two regions | Daily backup with per-company proof |
| Logs and audit | India | Rolling 180 days minimum for system logs; audit trail for the life of the books |
| Payment-related data | India | |
| Data sent to language models | Per tenant policy | Default: India-region endpoints where the chosen provider offers them; no silent cross-region fallback; fields masked before sending; no provider training on tenant data |
| Support tooling and telemetry | Inventoried and mapped like any other processor | |

Several model providers document India-region processing for some models (claims 09-243 to 09-246, 09-306). End-to-end India-only custody for a whole AI stack was **not verified** and must be tested per provider and model before it is promised.

[review S5-41] Track fiduciary or processor role per purpose. When applicable, rule 8(3) requires the fiduciary to retain personal data, related traffic data and processing logs, including those held by processors, for Seventh Schedule purposes for at least one year from processing, then ensure erasure subject to further legal or notified retention (`S-RSF-006`). Calculate each due date independently. Restrict retained copies to the permitted purpose. Keep a minimal proof of disposal. Apply deletion schedules to files, search, caches, model traces and processors. Reapply erasures and holds before restored data becomes accessible.

Capture first notice, awareness time, reporter, severity, scope, duty owner and independent deadlines. Page the incident lead immediately, record submissions, receipts and follow-ups and test a processor report arriving after hours. Give people an authenticated route for access, correction, withdrawal and grievances. Correct posted history by linked entry.

## Identity and access

| Control | Detail |
|---|---|
| People | Password-less or password plus second factor; step-up for sensitive actions (bank details, payments release, period reopen, role changes) |
| Organisations | Single sign-on for larger customers and practices |
| Agents and integrations | Own principals; short-lived, audience-bound tokens; no shared keys |
| Authorisation | Grants and policy evaluated on every call; default deny |
| Segregation of duties | Maker and checker distinct; beneficiary editor and payment releaser distinct; an agent cannot approve its own proposal; a person cannot approve through an agent what they could not approve directly |
| Sole owner | Separation of duties is an access right the entity sets as enforced or flag only ([access and approvals](/multi-entity/access-and-approvals/)). Where a rule is flag only, as where the owner is the only user, the action goes through, is labelled single-person, recorded as such and listed for the owner's periodic review. Where a rule is enforced, check distinct human identities behind accounts and delegations and offer routing to a different authorised person [review S5-42] |
| Sessions and devices | Device list, remote sign-out, offline device revocation |
| Support access | Requested, approved by the tenant, time-boxed, logged in the tenant's audit trail |

## Protecting data

| Layer | Control |
|---|---|
| In transit | Encrypted everywhere, including service-to-service |
| At rest | Encrypted storage; per-tenant data keys wrapped by a tenant key; customer-managed keys for dedicated tenants |
| Field level | Bank account numbers, identity numbers and portal credentials encrypted separately and masked by default in screens, exports, logs and tool results |
| Secrets | Portal passwords, API keys, signing certificates held in a vault inside the connector boundary; never returned by any API; never placed in a model prompt |
| Integrity | Hash chain over journals per entity; content hashes on evidence files; periodic verification job |
| Backups | Daily, in India, restore-tested; tenant-level restore to a quarantine area |

[review S5-43] Capture insertions, changes and removals including drafts, masters and policy with server time, actor chain, protected before and after values or immutable references, reason and command id. Store secrets separately and log only versions. Anchor daily audit and ledger heads in separate immutable storage. Alert on a gap or mismatch. Produce a period export including attempted privilege changes and integrity results.

As a starting target to confirm at build time, design for zero lost acknowledged postings on failover and recovery within four hours. Use synchronous durable replication before acknowledgement, fenced promotion and point-in-time recovery. During loss of quorum offer local capture with explicit pending status. Verify daily backup manifests per entity and alert on misses. Quarterly restore drills test key recovery, evidence hashes, ledger totals, pending commands and external reconciliation without re-sending.

## Signing and filing

Digital signature certificates, portal one-time codes and return submission stay under a person's control. [review S5-42] Bind a single-use, expiring approval to entity, registration, beneficiary and account version where applicable, amount, currency, documents, period and payload digest. Any change requires fresh review. The platform prepares a frozen packet (totals, sources, validations), the authorised signatory reviews and signs on a trusted page, and the acknowledgement is archived. An agent never holds a signing credential. The GST return flow itself asks for an authorised signatory and a signature or verification code (claim 09-228).

## AI-specific controls

| Risk | Control |
|---|---|
| Sensitive data leaving the boundary | Tenant-level provider and region policy; field masking; data-minimised prompts per task |
| Prompt injection through documents | Content treated as data; reading agents have no money-moving or master-changing tools; policy enforced server-side |
| Unexplained actions | Every agent action has a trace: inputs, tools called, policy decision, model and version |
| Model change altering behaviour | Evaluation gates before a model or prompt change reaches production; shadow runs |
| Professional accountability | Filings released by a named person; the reviewer's decision is recorded |

[review S5-43] Apply region and purpose policy to OCR, embeddings, traces, support and model subprocessors too. Permit only approved endpoints for the data class. Keep payment data in India even when a tenant permits foreign inference. If routing or masking fails offer manual processing and a visible exception.

## Assurance

| Item | Plan |
|---|---|
| Certifications | ISO 27001 and SOC 2 as early commercial requirements |
| Testing | Independent penetration tests; continuous dependency scanning; isolation tests on every release |
| Transparency | Sub-processor list; data-flow diagram per feature; status page |
| Customer evidence | Downloadable audit-trail export, backup proofs and access logs |

## Open legal questions

- Exact scope of transfer restrictions under the personal-data rules for model inference abroad: unverified; treat as restricted until notified.
- Whether any sector regulator of a customer (insurance, securities) adds cloud conditions: check per customer segment.
- [review S5-90] For businesses changing software mid-year, test continuity of earlier edit logs through source archive and export. Record gaps at warn without inventing prior edits.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| SEC-01 | India-region primary and backup storage with daily per-company backup proof | P0 |
| SEC-02 | Non-disableable audit trail covering people, imports, API and agents | P0 |
| SEC-03 | Record-specific retention clocks, preceding financial years for companies and legal holds [review S5-40] | P0 |
| SEC-04 | Incident process meeting the 6-hour reporting clock; 180-day logs in India | P0 |
| SEC-05 | Personal-data purpose register, consent records, processor register and breach workflow from first live processing [review S5-41] | P0 |
| SEC-06 | Field-level encryption and masking for bank and identity data | P0 |
| SEC-07 | Vaulted connector credentials never exposed to APIs or models | P0 |
| SEC-08 | Tenant policy for model provider and region; no silent fallback [review S5-43] | P0 |
| SEC-09 | Human-controlled signing and filing | P0 |
| SEC-10 | Journal hash chain with periodic verification [review S5-43] | P0 |

## Open questions from review

[review S5-44] [review L2-095] No later notification changing the dates was found on 28 December 2026. An order of October 2026 corrected wording in sections 9 and 10 only (`S-LIT-041`, a secondary report). The notification is dated 13 November 2025 and its Gazette identifier carries 14 November 2025 (`S-LIT-040`). Plan the main duties for 13 May 2027, the earlier reading. Confirm sector cloud terms and end-to-end model custody with counsel and providers.
