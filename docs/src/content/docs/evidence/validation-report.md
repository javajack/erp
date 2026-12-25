---
title: "Validation report"
description: "How the research was checked, what passed, what failed, and what the checks cannot establish."
sidebar:
  order: 1
---

This page reports how the research behind the specification was checked, what passed, what failed, and what the checks cannot tell you. It is deliberately unflattering where the numbers are.

## Method

~~~mermaid
flowchart LR
  R[Research<br/>10 topics] --> L[Claims ledger<br/>3396 claims, each with<br/>source and verbatim quote]
  L --> M[Machine check<br/>fetch source, find quote]
  M -- quote found --> S[Random sample<br/>re-audited]
  M -- fetch failed or<br/>quote not found --> A[Independent audit<br/>all re-examined]
  S --> C[Corrections]
  A --> C
  C --> E[Evidence pages]
  L --> X[Spot checks of<br/>high-stakes facts]
  X --> E
~~~

| Step | What was done | By |
|---|---|---|
| Research | Ten topics researched on the live web. Every factual claim recorded with source address, verbatim quote, effective date and confidence | Research agent (OpenAI Codex with live web search), one task per topic |
| Machine check | A script fetched each source address and searched the page or PDF text for the quote (exact, then whitespace-tolerant) | Script, no model involved |
| Independent audit | A separate agent, instructed to be sceptical and to open sources itself, re-examined every claim the script could not confirm and a random sample of those it could | Separate research-agent runs, six batches |
| Spot checks | Ten of the highest-stakes dates and thresholds searched again independently | The specification author, by web search |
| Consistency review | Specification pages compared with the ledgers for contradictions and unsupported statements | Separate agent run; findings applied where stated below |

## Results

### Machine quote check

| | Claims | Share |
|---|---|---|
| Total claims | 3396 | 100% |
| Quote found on the source page | 2977 | 87.7% |
| Source could not be fetched by script | 368 | 10.8% |
| Page fetched but quote not found | 51 | 1.5% |

Fetch failures are mostly sites that block scripts: review sites and forums, some government portals, and PDF hosts. They were all passed to the audit.

### Independent audit

674 claims were audited: 419 that failed the machine check and 255 sampled from those that passed.

| Verdict | Machine-check failures (419) | Random sample of passes (255) |
|---|---|---|
| Confirmed (including via an alternative copy of the source) | 192 (45.8%) | 108 (42.4%) |
| Overstated: the quote does not carry everything the claim says | 216 (51.6%) | 142 (55.7%) |
| Wrong or outdated | 5 (1.2%) | 4 (1.6%) |
| Quote not found anywhere | 6 (1.4%) | 1 (0.4%) |

### By topic

| Topic | Claims | Quote found | Fetch failed | Not found | Audited | Confirmed | Overstated | Wrong or outdated | Quote missing |
|---|---|---|---|---|---|---|---|---|---|
| GST | 427 | 401 | 3 | 23 | 56 | 22 | 30 | 2 | 2 |
| Direct tax and company law | 367 | 338 | 29 | 0 | 54 | 1 | 51 | 2 | 0 |
| Payroll and labour | 321 | 274 | 43 | 4 | 72 | 3 | 69 | 0 | 0 |
| Accounting rules and charts | 402 | 374 | 28 | 0 | 53 | 20 | 33 | 0 | 0 |
| Multi-entity | 253 | 145 | 105 | 3 | 133 | 28 | 105 | 0 | 0 |
| Competitors | 391 | 389 | 2 | 0 | 27 | 4 | 22 | 0 | 1 |
| Pain points | 193 | 105 | 85 | 3 | 113 | 85 | 24 | 1 | 3 |
| SME use cases | 315 | 293 | 19 | 3 | 47 | 29 | 17 | 0 | 1 |
| AI, MCP and ledger architecture | 342 | 334 | 6 | 2 | 33 | 28 | 4 | 1 | 0 |
| Rules-as-code, platform, integrations | 385 | 324 | 48 | 13 | 86 | 80 | 3 | 3 | 0 |

## How to read these numbers

**The outright error rate is low.** 5 of 255 sampled claims (2.0%) were wrong, outdated or unsupported. If the sample is representative, that suggests roughly 60 such claims among the machine-confirmed ones, most of them not yet found.

**The "overstated" rate is high, and needs explaining.** More than half the sampled claims were marked overstated. Reading the audit notes, this verdict almost always means the *quote was too short*: the ledger stored a short anchor phrase (often a few words containing the key number), and the claim summarised the whole provision, including scope, conditions and dates that sit in surrounding text. The auditor, opening the source, generally found those elements there and wrote a fuller statement. Of the 358 overstated claims, the author compared each claim with its correction for the 77 where a number in the claim did not reappear in the correction; nearly all were section references dropped in rewording, not changed values. A handful did narrow a fact, for example a registration rule attributed to the wrong sections and a benefit ceiling that has since been raised.

So the fair reading is: the facts are mostly right, but **the stored quotes are weaker evidence than they look**, and a reader who wants to rely on a specific rule should open the source, not trust the anchor quote.

**Auditor strictness varied.** Topics audited in different batches show very different overstated rates (from 3 of 86 to 69 of 72). That spread reflects how strictly each run applied the "quote must carry every element" test more than real differences in quality. The verdict counts are therefore not comparable across topics.

**Nobody audited the auditor.** Corrections were written by a second automated pass. They were applied to the evidence pages but not independently re-verified, apart from the spot checks below.

## Substantive corrections

Claims found wrong, outdated or without a locatable quote. Evidence pages use the corrected statement or exclude the claim.

| Claim | Verdict | Original claim | Correction |
|---|---|---|---|
| `01-093` | quote missing | INV-01 §5 — Recipient legal name, GSTIN (URP where applicable), POS State code, address 1, place and State code are mandatory. Printed form marks reci | Rows 5.9 and 5.10 each have an Optional cell. The quote rearranges them. The printed PIN description is accurate, but IRIS marks BuyerDtls.Pin mandatory and requires 999999 for direct exports. |
| `01-381` | quote missing | CTR 06/2024 — Metal scrap chapters 72–81 supplied by unregistered person to registered person enters RCM. | The inserted row is number 8. The numeral (4) is a column heading above it. The row confirms chapters 72–81 and the unregistered-to-registered direction from 10 October 2024. |
| `01-395` | wrong | GSTN API comparison 29 November 2023 — IRIS entry describes direct integration for e-invoice enabled B2B and SEZ taxpayers. Guide lists NIC sandbox ht | The 29 November 2023 guide lists e-invoice-enabled B2B and SEZ taxpayers for IRIS direct integration. It gives `https://einv-apisandbox.nic.in/` for NIC and `https://irp-sandbox.clear.in/app/onboarding` for Clear. |
| `01-363` | outdated | 57th Council recommendation — Council recommends making r96(10) omission effective from 23 October 2017. Retrospective implementation UNVERIFIED. | CBIC Circular 264/10/2026-GST confirms that Rule 96(10) was omitted retrospectively from 23 October 2017. Apply this to proceedings pending on 8 October 2024. The clarification does not automatically reopen final orders. |
| `02-148` | wrong | Legacy §206C administration — Guidelines (1-I/J), remittance and returns (3–3B), credit (4), certificates (5), defaults/interest/time limits/charge (6 | Legacy §206C(7A) limits default orders, (8) creates an asset charge, and (10A) imposed temporary 75% of the ordinary rates on specified transactions. |
| `02-235` | wrong | §206C(1G) proviso 29 — Overseas tour package excess over ₹7L • 20%. | Section 206C(1G) fourth proviso applied 20% above ₹7 lakh from October 2023 through March 2025, then above ₹10 lakh through March 2026. Section 394 now applies 2% without a floor. |
| `06-063` | quote missing | Odoo Accounting India — Custom Rs 1,080/user/month yearly selector, Rs 1,350 monthly selector. Online, Odoo.sh or on-premise, multi-company, Studio an | Odoo served USD. Its discount lasts 12 months for initial users. The INR figure was absent and the vendor evidence did not verify both Indian selector prices. |
| `07-056` | quote missing | Reported difficulty or request — Remote setup can be difficult. | Techjockey’s BUSY reviews were accessible. Searches for the cited wording and the shorter office phrase found no match. A separate Tally review cannot verify the BUSY quotation. |
| `07-088` | quote missing | Reported difficulty or request — Limited third-party links make moving accounting data cumbersome. | The accessible BUSY review listing lacks the quoted phrase. Searching for integrations also returned no match. The Marg comparison cannot establish that BUSY data transfers were cumbersome. |
| `07-104` | quote missing | A BUSY MAGIC reviewer credited AI with highlighting mismatches. | The accessible BUSY review page contains no match for the mismatch quotation. Indexed praise for AI features does not attribute mismatch detection to BUSY MAGIC. |
| `07-149` | wrong | A poster struggled to distinguish technical and professional payment codes under section 393. | A filer who distinguished payment codes 1026 and 1027 asked which identifier to enter in Form 131’s Nature of Payment field. |
| `08-062` | quote missing | Undated state page total at second retrieval. Volatile, direct page recheck unavailable. | The state page showed 10,53,06,191 and 10,53,06,192 across reads, with no as-of date. Neither reproduces 10,53,06,174. The earlier observation remains unverified. |
| `09-040` | outdated | Cursor — elicitation and Apps supported | Grok Build, formerly Cursor, lists MCP elicitation and the Apps extension as supported. |
| `10-189` | wrong | India Code anchors commencement to November 13 | India Code uses 13 November 2025. Under G.S.R. 843(E), sections 1(2), 2, 18–26, 35, 38–43 and 44(1) and (3) commenced then. Sections 36 and 37 are scheduled for 13 May 2027. |
| `10-264` | wrong | NIC sandbox URL in matrix | The GSTN matrix lists `https://einv-apisandbox.nic.in/` for both NIC IRP sandboxes. |
| `10-175` | outdated | Zoho offers 20 September early application before legal effect | For the September 2025 transition, Zoho Books offered a 20 September update to transaction defaults. The new rates took effect on 22 September 2025. |

None of these altered a design decision. Two were mis-transcribed web addresses, two concerned legacy tax sub-sections, one a commencement list, the rest product or review details.

## Spot checks

Ten high-stakes facts were searched again. All results are from secondary sources (advisers, publishers, vendors) unless noted; they corroborate, they do not prove.

| Fact as used in the specification | Result | Sources seen |
|---|---|---|
| Provident fund wage ceiling raised to ₹25,000 from 17 September 2026 | Corroborated by several sources citing a gazette notification of that date; September 2026 is a split month | [EPF Wages Ceiling Increased to ₹25,000: Impact on Salary & EPF](https://www.ujjivansfb.bank.in/banking-blogs/personal-finance/epf-wage-ceiling-25000); [EPFO Wage Ceiling ₹25,000 September 2026 — Gazette S.O. 5109(E), Effec](https://www.corplawupdates.in/updates/epfo-wage-ceiling-rs-25000-cabinet-approval-2026); [EPFO Wage Ceiling Increased to ₹25,000: Latest EPFO Notification 2026](https://vishaalconsultancy.com/epfo-wage-ceiling-increased-15000-to-25000/) |
| E-invoicing applies above ₹5 crore turnover; 30-day registration limit at ₹10 crore and above from 1 April 2025 | Corroborated; no change found in 2026 | [E-Invoice Limit 2026: Rs 5 Crore Threshold & Exemptions](https://www.xflowpay.com/blog/e-invoice-limit); [E-Invoicing Rules in India: 2026 Guidelines ExplainedTally Solutions](https://tallysolutions.com/accounting/e-invoicing-rules-in-india/); [E-Invoicing Compliance Rules in 2026: Complete Guide](https://tallysolutions.com/business-guides/e-invoicing-compliance-rules-in-2026/) |
| GST rate restructuring effective 22 September 2025 | Corroborated. **Nuance found:** compensation cess went to nil for most goods on that date, and for tobacco and pan masala on 1 February 2026; the notified collection period ran to 31 March 2026. All three dates must be modelled | [GST 2.0: New Slab Rates (5%, 18%, 40%) & Business Readiness](https://busy.in/gst/gst-2-0-transition-new-slab-rates/); [GST 2.0 New Rates List: 5%, 18% & 40% from 22 Sep 2025](https://gstinvoices.in/blog/gst-2-0-new-gst-rates-list); [India Scraps Compensation Cess Under GST 2.0: An Explainer](https://www.india-briefing.com/news/gst-cess-removal-india-2025-business-benefits-39879.html/) |
| Income-tax Act 2025 in force 1 April 2026 with new withholding sections and forms | Corroborated. **Conflict found:** sources disagree on some form numbers. Form numbers must come from the notified rules | [Income-tax Act 2025: New TDS and TCS Forms Every Deductor Must Know](https://taxguru.in/income-tax/income-tax-act-2025-tds-tcs-forms-deductor.html); [Income Tax Act, 2025: Complete guide to TDS and TCS changes (effective](https://www.zoho.com/in/books/academy/taxes-and-compliance/income-tax-act-tds-tcs-updates-india.html); [Income-tax Act, 2025](https://en.wikipedia.org/wiki/Income-tax_Act,_2025) |
| Input service distributor mandatory from 1 April 2025 | Corroborated. One source mentions a revised mechanism from 1 April 2026, not covered by the research | [Is Input Service Distributor Registration Compulsory from 1st April 20](https://taxguru.in/goods-and-service-tax/input-service-distributor-registration-compulsory-1st-april-2025.html); [Revised GST Input Service Distributor (ISD) mechanism wef 01st April 2](https://taxguru.in/goods-and-service-tax/revised-gst-input-service-distributor-isd-mechanism-wef-01st-april-2026.html); [Input Service Distributor](https://taxguru.in/goods-and-service-tax/input-service-distributor-mandatory-1st-april-2025.html) |
| Four labour codes in force 21 November 2025; central rules in 2026 | Corroborated; central rules reported as notified 8 May 2026; state rules still mixed | [Employee benefits in India](https://en.wikipedia.org/wiki/Employee_benefits_in_India); [A Guide to The New Labour Codes: What you need to know 1 A Guide to Th](https://www.cyrilshroff.com/wp-content/uploads/2025/12/Guide-to-the-Labour-Codes.pdf); [New Labour Codes 2026 Explained: Wages, Gratuity, PF, Gig Workers](https://publicandpolicy.com/new-labour-codes-explained/) |
| Audit trail that cannot be disabled, for financial years from 1 April 2023 | Corroborated. The daily-backup-in-India rule was not covered by this search; it rests on the ledger claims (02-154) | [Mandatory Activation of Audit Trail for Companies Starting FY 01.04.20](https://taxguru.in/company-law/mandatory-activation-audit-trail-companies-starting-fy-01-04-2023.html); [Demystifying Audit Trail (Edit Log)](https://taxguru.in/company-law/demystifying-audit-trail-edit-log.html); [India Audit Trail Compliance: Mandatory Obligation Since FY 2024](https://www.india-briefing.com/news/india-mandates-audit-trail-compliance-for-all-companies-explainer-key-obligations-34837.html/) |
| Personal-data rules notified November 2025; main duties 18 months later, 13 May 2027 | Corroborated. One source reports a January 2026 consultation on shortening the period; outcome not found | [DPDP Rules, 2025 Notified A Citizen-Centric Framework for Privacy Prot](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [DPDP Rules 2025: The Complete Implementation Roadmap for Indian Compan](https://www.tcsa.in/resources/dpdp-rules-2025-implementation-roadmap); [DPDP Rules: 12/18‑Month Rollout, 72h Breach & Cloud Controls](https://cy5.io/blog/dpdp-rules-2025-complete-compliance-guide-cloud-security/) |
| Small-supplier payment disallowance continues under the 2025 Act | Corroborated by secondary sources; the half-yearly return was not covered by this search | [Section 43B(h): The MSME 45-Day Payment Rule and Why Buyers Must Verif](https://dev.to/befisc/section-43bh-the-msme-45-day-payment-rule-and-why-buyers-must-verify-vendor-udyam-status-2fek); [Section 43B(h): The MSME 45-Day Payment Rule, With Examples](https://getapril.in/blog/section-43b-h-msme-payment-45-days); [Section 43B(h) MSME Payment: The 45-Day Rule](https://hisabkitab.co/blog/msme-45-day-payment-rule-43bh) |
| MCP revision of 28 July 2026: stateless requests, authorisation hardening | Corroborated by secondary sources and a vendor engineering blog | [2026-07-28 Model Context Protocol (MCP): stateless, multi-round-trip, ](https://4sysops.com/archives/2026-07-28-model-context-protocol-mcp-stateless-multi-round-trip-routable-headers-authorization-hardening/); [Model Context Protocol](https://en.wikipedia.org/wiki/Model_Context_Protocol); [Model Context Protocol Security: A Practical Guide for 2026](https://www.wiz.io/academy/ai-security/model-context-protocol-security) |

Items arising from these checks are on the [verify-before-build list](/roadmap/verify-before-build/).

## Second pass: consistency review and scenario research

After the specification was drafted, three more checks were run. They found real errors, including in pages written by the specification author.

### Consistency review of the specification

A separate agent run compared every specification page (not the evidence pages) with the claims ledgers and produced 254 findings.

| Finding | High stakes | Low stakes | What was done |
|---|---|---|---|
| Sentence contradicted by the evidence, usually because it stated a rule too broadly | 60 | 23 | 74 corrected in a further agent run; 9 about the table-stakes count corrected by the author |
| Cited claim does not support the sentence | 4 | 6 | All 10 re-pointed to the right claim |
| Tax, legal or market statement with no supporting claim | 69 | 92 | High stakes: 45 now carry evidence, 22 were reworded as open questions and listed in [verify before build](/roadmap/verify-before-build/), 2 are design decisions. Low stakes: left as written |

Examples of what was wrong:

| Page | What it said | What the evidence supports |
|---|---|---|
| Tax engine example | 5% on an ₹8,000 hotel room-night | The 5% band ends at ₹7,500 a night; the example now uses the right band |
| Principles, change model | The e-invoicing threshold "moved six times" | Six levels, so five reductions |
| GST, purchases | Input credit follows from the supplier reporting the invoice | Reporting is one condition among several, including payment of the tax and the buyer's own return |
| Rule pack example | E-invoicing applies at or above the threshold in any year | Strictly above the threshold, in a preceding financial year |
| Finance routines | Tax audit report due 30 September, deposits return and delayed-payment return for all companies | Dates depend on the return due date; the two returns apply only to companies that meet their conditions |
| Withholding | Withholding always takes priority over collection | Each overlap has its own rule |

The routines page, written late and by hand, had six of these. Every correction is logged with before and after text in the research folder (`validation/spec-fixes.md`).

### Posting rules and chart of accounts

The same review read all 163 posting rules and all 322 account roles then in the catalogue.

| Check | Result |
|---|---|
| Rules that balance | 160 of 163; the other 3 are events with no ledger effect by design |
| Rules with debit and credit swapped | None found |
| Rules that could double count or leave a clearing account open in a specific case | 8 groups covering 14 rules (card tenders, progress billing, agent collections, marketplace settlement, hotel deposits, net interest payments, goods in transit between branches, group eliminations). All amended, with a numeric check each, in the [catalogue's review notes](/core/posting-rule-catalogue/#review-notes) |
| Account roles with the wrong type or normal side | None found; 3 labels clarified and a rule added that some reserves and difference accounts can carry either sign |

The scenario work below then added 16 rules (to `J179`) and 15 account roles. Those additions were written by the research agent and read for balance by the specification author. They have not had an independent review.

### Scenario research and gap filling

Two new ledgers were created in this pass and checked the same way as the first ten.

| Ledger | Claims | Primary sources | Quote found by script | Fetch failed | Not found | Audited | Confirmed | Overstated | Outdated |
|---|---|---|---|---|---|---|---|---|---|
| 11 Invoice and payables scenarios | 127 | 126 | 99 (78%) | 20 | 8 | 50 | 41 | 8 | 1 |
| 12 Gaps found by the consistency review | 35 | 29 | 22 (63%) | 13 | 0 | 23 | 20 | 3 | 0 |

- Every claim the script could not confirm was audited (28 and 13), plus a random sample of those it could (22 and 10).
- In the random samples, 19 of 22 and 7 of 10 were confirmed. That is far better than the first pass, where under half of sampled claims were confirmed as written, because the second-pass instructions required each quote to carry every number and condition in the claim.
- The one outdated claim (`11-046`) used a 6% central-tax test in a reverse-charge entry for vehicle hire; the auditor found a notification replacing it with 9% from 1 November 2026. The scenario page now states the current figure. The other 11 overstated claims were narrowed on the pages that cite them where the page relied on the dropped condition.
- The [sales](/workflows/sales-scenarios/) and [purchase](/workflows/purchase-scenarios/) catalogues mark 22 scenarios with a question that could not be verified. They are listed in [verify before build](/roadmap/verify-before-build/#from-the-invoice-and-payables-scenarios).

With these, the evidence base is 3,558 claims in twelve ledgers.

## What validation does not establish

- **That the sources are right.** A quote match shows the source says something, not that it is correct or current. By the research agent's own labelling, 2,059 of 3,396 claims (61%) cite primary sources such as statutes, notifications, standards and official portals; 1,059 (31%) cite vendor documentation; 166 (5%) community posts and reviews; 112 (3%) other secondary sources. Those labels were not audited.
- **That the research is complete.** Checks test what was claimed, not what was missed.
- **That quotes carry their claims.** See the overstated finding above.
- **Prevalence.** Pain points come from public reviews and forum posts; competitor capabilities from vendor documentation. Neither measures how common something is, and nothing was tested hands-on.
- **Design correctness.** The organisation model, posting catalogue, chart library, agent model and the rest are design proposals. Research informs them; it does not validate them.
- **The second-pass additions.** Rules `J164` to `J179`, the 15 added account roles, and the "Accounting entry" and "What the platform checks" rows of the scenario catalogues are design, written by the research agent and read by the author. The 92 low-stakes unsupported statements were left as written.
- **Independence.** The research, the audits and the consistency review were separate runs with separate instructions, but of the same research tool. A human expert has not reviewed any of it.
- **Anything after 26 December 2026.**

## Where the raw material is

| Item | Location in the repository |
|---|---|
| Research notes, one per topic | `research/deep/NN-topic.md` |
| Claims ledgers | `research/deep/claims/NN-topic.jsonl` |
| Machine check results | `research/deep/validation/NN-topic.json` |
| Audit inputs and verdicts | `research/deep/validation/NN-topic.audit-input.jsonl`, `.audit.jsonl`, `.audit.md` |
| Checker script | `research/deep/_tools/verify_claims.py` |
| Prompts given to the research and audit agents | `research/deep/_prompts/` |
| Consistency review findings and the log of fixes | `research/deep/validation/spec-consistency.md`, `.jsonl`, `spec-fixes.md` |
| Second-pass ledgers | `research/deep/claims/11-ar-ap-scenarios.jsonl`, `12-spec-gaps.jsonl` |
