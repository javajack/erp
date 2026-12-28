---
title: "Risks and open questions"
description: "What could make this specification wrong, and the decisions that need a person."
sidebar:
  order: 2
---

## Product decisions needed

| # | Decision | Options | Recommendation |
|---|---|---|---|
| 1 | First wedge | CA co-pilot; bank-first books; finance layer for vertical software; multi-outlet control tower | CA co-pilot and vertical-software layer in parallel ([thesis](/product/disruption-thesis/)) |
| 2 | Government connectivity | Partner with a licensed provider; seek own licence later | Partner first, with verified file or manual routes [review S5-80] |
| 3 | Payroll | Integrate only; build statutory computation | Integrate first; build as a later pack |
| 4 | Billing item catalogue depth | Tax and price only; light quantity tracking | Tax and price only; quantities stay in the inventory module or external systems |
| 5 | Desktop presence | Cloud only; cloud plus a local sync agent; installable offline client | Cloud plus offline-capable counter and a small local agent for Tally exchange |
| 6 | Model providers | One; several behind an interface | Several, tenant-selectable, India-region where available |
| 7 | Autonomy defaults | Propose-only at launch; act-within-policy for narrow cases | Propose-only at launch; raise per capability on measured accuracy |
| 8 | Pricing metric | Users; entities; documents; outcomes | Entities and registrations with generous users; practice access free |
| 9 | Hosting | One Indian cloud; two | One provider, two Indian regions |
| 10 | Open-source posture for packs or connectors | Closed; open rule packs | Consider opening the statutory test suite to attract CA contributors |

## Risks

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| A statutory rule in a pack is wrong | Medium | High | Expert review on every change; certainty labels; golden tests from official examples; fast rollback; unverified rules never automate |
| An agent posts something wrong at scale | Medium | High | Proposals by default; policy limits; sampling; automatic step-down; linked corrections in books and separate follow-up for irreversible sends [review S5-80] |
| Prompt injection through a supplier document | Medium | High | Tool separation; server-side policy; no money movement or master change by reading agents |
| Cross-tenant data exposure | Low | Severe | Row-level security plus release-gating isolation tests; dedicated option |
| Government API access withdrawn or changed | Medium | Medium | Versioned adapters, verified file or manual route, explicit unknown state before any retry [review S5-80] |
| Switching cost defeats adoption | High | High | Coexistence with Tally through sync; migration with tie-outs; CA-first distribution |
| Scope creep toward full ERP | High | Medium | Use optional modules or feeds and thin sector overlays [review S5-80] |
| Research claims are wrong or stale | Medium | Medium | Validation report; verify-before-build list; packs sourced from notified text, not from this document |
| Personal-data rules tighten cross-border model use | Medium | Medium | India-region model routing; masking; provider choice per tenant |
| Model cost outruns price | Medium | Medium | Structured data before vision; small models for routine tasks; budgets |
| Professional bodies restrict AI use in practice | Low | Medium | Named human reviewer and signatory; conservative positioning |

[review S5-81] At every pilot review publish outstanding age, amount at risk, owner and next test. Operations reconciles unknown connector attempts and offline gaps daily. Security tests revocation during an export and failover during dispatch. The finance lead ties one partial payout, one late credit note and one field collection to source and ledger. Escalate unmatched evidence at warn with an assigned reviewer. Product compares time and residuals by role before widening scope.

## Limits of this specification

- **Evidence is documentary.** No customer interviews were conducted, no competitor product was used hands-on, and no government or bank integration was exercised. Competitor capabilities are what vendors document.
- **Pain-point ranking reflects a ledger of 100 items** from public reviews and forums, with at most a few independent accounts each. It indicates what exists, not how common it is.
- **Reach scores weight 30 business types equally.** National prevalence of multi-branch, multi-registration and multi-company structures could not be verified.
- **Law moves.** The original cut-off was 26 December 2026. Selected legal items were checked again on 28 December [review S5-81]. Anything marked announced or scheduled for 2027 must be re-checked.
- **Design proposals are not statutory prescriptions.** Account names, posting patterns and state machines are the authors' designs referenced to rules, and need review by a practising chartered accountant before they are built.
- **Validation was by quote-matching and audit sampling,** described in the [validation report](/evidence/validation-report/). It establishes that sources say what is claimed; it does not establish that the sources are right or complete.

## Recommended next research

1. [review S5-81] Start with 20 to 30 interviews in four sectors including counter and field staff. Observe one daily close and one monthly reconciliation per pilot. Treat the separate 35-sector ranking as hypotheses and extend to ten users in each sector before generalising.
2. Hands-on teardown of the five leading products for the gaps list (inter-branch posting, API behaviour under load, AI review flows).
3. A provider selection exercise for invoice registration, returns and bank connectivity with sandbox trials.
4. Review of the chart library and posting catalogue by a practising CA firm.
5. Legal review of roles under personal-data, payments and intermediary rules.
