---
title: "How to read this spec"
description: "Conventions, requirement identifiers, priority bands and the evidence standard used throughout."
sidebar:
  order: 3
---

## Structure

| Section | Answers |
|---|---|
| Start here | What is this and what is it not |
| Evidence | What did the research find, and how sure are we |
| Product | For whom, on what principles, in what priority |
| Core | The kernel every other part depends on |
| Workflows | Finance processes built on the kernel |
| Modules | First-party optional modules on the same kernel |
| Sector packs | What an industry adds on top of the core and modules |
| Multi-entity | Branches, registrations, companies, franchises |
| India compliance | Statutory behaviour, delivered as packs |
| AI, API and MCP | How people and agents use the system |
| Adaptability | How the system absorbs changes in law |
| Platform | Architecture, scale, security, integrations, migration |
| Roadmap | Order of build, risks, open questions |

## Requirement identifiers

[review S5-57] Requirements tables appear on many pages. Interpret narrative and generated source behaviour under the [flexibility principle](/product/flexibility-principle/). Preserve decision and gap tags. A review tag identifies a change in a review ledger. It does not certify legal accuracy. Identifiers are a page prefix and a number, for example `LED-03` (ledger kernel), `GST-07` (GST pack), `AGT-02` (agent model). They are stable handles for backlog items and tests.

## Priority bands

| Band | Meaning |
|---|---|
| **P0** | Core. Everything else depends on it, or it is statutory with wide reach, or it is an entry ticket customers assume |
| **P1** | Needed by a large minority, or builds a differentiator on P0 |
| **P2** | Narrow reach or deferrable |
| **Sector** | Delivered as an industry overlay |
| **Module** | Delivered as a first-party optional module; not scored |

[review S5-57] Priority describes importance. Phase describes delivery order. The [phase plan](/roadmap/phases/) distinguishes a pilot from complete coverage. The reasoning behind each band is in the [capability map](/product/capability-map/).

## Three kinds of statement

This specification mixes three kinds of content. They are kept distinguishable.

| Kind | How to recognise it | How much to trust it |
|---|---|---|
| **Researched fact** | Carries claim identifiers such as `01-123` and appears on Evidence pages with a source link | The source says this; see validation below |
| **Design decision** | Stated as what the platform does, with a requirement identifier | A reasoned proposal by the authors, open to challenge |
| **Pack data** | Rates, thresholds, due dates, section numbers | Must be taken from the notified legal text when the pack is built, never from this document |

## Evidence standard

Claims ledgers record source addresses, quotes, effective dates and confidence. Dates can be blank and the audit could not recover every quote. Roughly 3,550 claims in twelve ledgers. Three checks were then applied:

1. **Machine quote check.** A script fetched each source and looked for the quote.
2. **Independent audit.** A separate research pass re-examined the claims the script could not confirm, plus a random sample of those it could, asking whether the quote truly supports the claim.
3. **Spot checks.** The highest-stakes dates and thresholds were searched again independently.

Results, including what failed, are in the [validation report](/evidence/validation-report/).

## Certainty labels on legal content

| Label | Meaning |
|---|---|
| Verified | Matched to a primary source (statute, notification, official portal) |
| Interpreted | From professional commentary or vendor documentation |
| Unverified | Reported but not confirmed; never drives automation |
| Notified for later | Published instrument with future commencement. Test in preview and select by applicable event date, separately from portal readiness (`S-RSF-015`) [review S5-58] |
| Announced | Published intention with a future date; not yet in force |

## Diagrams

Diagrams are drawn with Mermaid and render in the browser. They illustrate; where a diagram and a table disagree, the table governs.

## Dates

[review S5-58] Original research cut-off **26 December 2026**. Review on 28 December 2026 rechecked selected items. Open questions are outside the rule set. The financial year is April to March. "Tax year" follows the Income-tax Act 2025 usage.
