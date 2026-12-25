# Changing accounting rules, Indian integrations and hosting

## Summary

- **Decision for the product** — keep a deterministic posting core. Ship tax values, decision tables, form mappings, filing adapters and approval flows independently. Reserve imperative changes for new semantics. Evidence [10-039–041, 10-160–164, 10-214–218].
- Retain both the period a decision covers and the time the business learned it. A tax change can depend on supply, payment and invoice dates, and a later correction may still belong under an older statute [10-022–026, 10-051–052, 10-169, 10-299, 10-369].
- Distinguish e-invoice eligibility from reporting latency. The ₹5 crore threshold step and the ₹10 crore 30-day control have different scopes [10-029–030, 10-083–085, 10-185].
- Track vendor readiness with separate dates for publication, supported build, tenant activation and first accepted document. A dated help article proves very little about deployment [10-171–176, 10-231, 10-312–318].
- Prefer delegated connections first. An IRP direct-access threshold, a GSP agreement and a tax return filing mandate answer different access questions [10-092–102, 10-262–271].
- Keep collection, settlement, AA data access, lending and reconciliation as separate permissions. Run regulatory review before taking custody or operating as an intermediary [10-115–126, 10-131–134, 10-211–212].
- For companies, design for continuous access from India and daily backups on Indian servers. Keep the CERT-In clock independent of personal-data breach reporting [10-017–021, 10-108–110, 10-235].
- Prepare for the main DPDP tranche in May 2027. Use 13 May as the planning boundary below [10-001–016, 10-189–199].
- Offer pooled PostgreSQL for ordinary tenants with a tested move to dedicated storage. Tenant-aware keys, queues, recovery and audit evidence belong in both models [10-060–067, 10-147–151, 10-225].

## Findings

### Reading this audit as of 26 December 2026

Brackets point to IDs in the [claim ledger](claims/10-rules-as-code-platform-integrations.jsonl). A shortened range such as 10-022–026 includes 10-022 through 10-026. Each row there contains the supporting excerpt, URL, evidence class, confidence and effective date. Null means no reliable exact commencement established or a descriptive fact. A release date applies to the feature or build, never implicitly to the law. High confidence describes direct support for the stated proposition. Medium flags historical guidance, date interpretation or extraction limitations. Provider documentation establishes that provider's offer. Archived tables do not establish live access rights. **UNVERIFIED** includes unresolved currency, missing specifications and negative search results. No conclusion about nonexistence follows.

The proposed architecture, example inputs, acceptance tests, prioritisation and risk ratings are design judgments. The evidence IDs identify their premises. This is a scoped research snapshot. A dated example stays tied to its source even if a later amendment is possible.

### Design of a regulatory release

OECD's proposal puts machine-consumable rules in the hands of the issuing authority. New Zealand's discovery work links policy design to multidisciplinary teams, while France records OpenFisca use including Mes Aides and LexImpact [10-177–178, 10-154]. For this product, label every vendor-authored interpretation explicitly. Require a named reviewer even when an AI extracted the first draft.

| Proposed record | Minimum data | Enforcement and evidence |
|---|---|---|
| Authority | jurisdiction, issuing body, instrument, clause, source URL, extract, retrieved time, document digest, status, supersession link | Separate recommendation, notified text, clarification, technical enforcement and withdrawal. Require a reviewer to decide precedence [10-165–166, 10-180, 10-278, 10-330]. |
| Scope | legal entity, registration, branch, PAN aggregation group, classification and exception, jurisdiction, document class, date selector | Preserve previous FY turnover observations and prove the scope decision. Use a separate country pack to define equivalents outside India [10-085, 10-185, 10-058, 10-162]. |
| Version | immutable ID, parent, valid_from, valid_to, known_from, known_to, source IDs, engine and data revisions | Use half-open intervals. For each scope and precedence tier reject two simultaneously applicable defaults. Preserve planned and withdrawn records outside executable selection [10-039–041, 10-051–052, 10-163]. |
| Execution | fact snapshot, selected clause and row, intermediate amounts, rounding policy, result, reason for override, approval, posting reference | Produce a reproducible explanation for each line. An unresolved scope, missing lookup or multiple exclusive hits should route to review [10-042–043, 10-169]. |
| Submission | return period, form/schema revision, original payload digest, connector version, request key, remote acknowledgement, reconciliation state | Preserve each retry and cancellation. A transport receipt cannot establish final settlement [10-077, 10-102–104, 10-214–217]. |
| Distribution | signed manifest, content hashes, dependencies, tests, activation condition, rollback target, tenant exceptions | Validate before promotion. Keep the last verified bundle for periods where still valid. Block affected new work after expiry [10-046–047, 10-159–161]. |

**Two-time lookup.** For a supplied business date D and knowledge timestamp K, select rows where valid_from ≤ D < valid_to and known_from ≤ K < known_to, treating an open end as infinity. Select D using the legal event rule first. Keep “as posted” pinned to its recorded IDs. For “as corrected”, recompute against the latest approved knowledge, compare line deltas, and propose a linked adjustment in an open period. Never revise a submitted payload in place. Test a backdated invoice, credit note referencing an old sale, revoked exemption, changed PAN evidence, split payment and late return [10-051–052, 10-169, 10-174, 10-299].

**API and MCP contract.** Proposed read tools are `rules.explain`, `tax.simulate`, `filings.validate` and `connectors.capabilities`. Return the selected dates and pack IDs, input requirements, reasons, confidence of evidence and unresolved items. Separate `changes.propose`, `changes.approve`, `changes.activate`, `filings.submit` and `payments.initiate`. Bind approval to a hash of the exact tenant, legal entity, GSTIN, period, counterparty, amount and payload. Reject replay across tenants, environment changes, changed bank details, stale bundles and edits after approval. Treat attachments and remote responses as untrusted inputs. Never put credentials, DSC PINs or live authorisation codes in model context [10-073, 10-095–102, 10-122–126, 10-205–207, 10-243].

### Three regulatory transitions to replay

| Applicable from | IRIS threshold history in crore rupees | Instrument as listed | Evidence |
|---|---:|---|---|
| 2020-10-01 | 500 | 61/2020 | 10-078 |
| 2021-01-01 | 100 | 88/2020 | 10-079 |
| 2021-04-01 | 50 | 05/2021 | 10-080 |
| 2022-04-01 | 20 | 01/2022 | 10-081 |
| 2022-10-01 | 10 | 17/2022 | 10-082 |
| 2023-08-01 | 5 | 10/2023, ten replaced by five | 10-083–084, 10-346 |

GSTN uses **exceeds** on a PAN basis in any preceding FY since 2017–18 [10-085, 10-185]. Test exactly ₹5 crore and one rupee above it. Do not infer full mandate scope from turnover alone. Separately, from 1 April 2025 IRIS describes AATO **₹10 crore and above** and 30 days from invoice date for invoices and both credit and debit notes [10-029–030]. Exercise day 29, 30 and 31 against provider fixtures. Exact timestamp inclusivity and the full exemption matrix are UNVERIFIED.

**September 2025 GST.** The 3 September FAQ, the 17 September rate notification referenced in a GST Council-hosted decision, the 21 September IRIS release and the general 22 September effective date are separate events [10-165–168, 10-180, 10-032]. The main bands were described as 5% and 18% with a special 40% rate. The FAQ excludes cigarettes, chewing tobacco such as zarda, unmanufactured tobacco and beedi from that general start [10-166–168]. Never convert these headlines into a universal HSN mapping.

| Section 14 example for testing | Decision under the FAQ | Product behaviour |
|---|---|---|
| Supply before change, invoice and receipt after change | Earlier receipt or issue date [10-169] | Re-evaluate the evidence when receipt is attached. |
| Supply and receipt before change, invoice after change | Receipt date [10-299] | Do not accept a master default without checking source events [10-174]. |

**Income-tax transition.** Keep the 1961 rules for tax years beginning before April 2026. Start Tax Year treatment for FY 2026–27 [10-022–023]. For earlier-event TDS, a March credit followed by April payment selects the March regime. Salary uses payment timing. The department warns about 194C versus section 393(1), table 6(i) [10-024–026]. Store an event-specific legal citation separately from the validation utility version. Tally's October release pairs FVU 1.2 with Forms 144, 143, 140 and salary Form 138. It also calls out interest, other allocation and payment date in CD and DD [10-307–310]. This is a product compatibility example. Complete statutory form migration, rates and first permissible filing dates remain UNVERIFIED.

### Content distribution and customisation

| System | Verified behaviour | Adaptation proposed for the ledger |
|---|---|---|
| Avalara / Stripe Tax | AvaTax exposes taxOverride of type taxDate. Stripe documents discount-before-tax ordering [10-301, 10-053]. | Persist the requested date, reason, taxable base and order of operations. |
| Vertex / Sovos | Vertex O Series describes monthly content. Sovos advertises automated rule and rate updates [10-155–156]. | Check for urgent patches between scheduled releases. Ask for effective period and coverage separately. |
| Anrok / Fonoa / ClearTax | Current product-sale calculator, change monitoring and G1–G9 ASP/GSP offer respectively [10-179, 10-157–158]. | Compare signed test vectors before procurement. Demand historical replay and correction feeds. Public content version guarantees are UNVERIFIED. |
| Oracle / NetSuite | Default rate periods scoped by regime, owner, tax and status. SuiteTax routes by nexus and warns enablement is irreversible [10-163, 10-162, 10-281]. | Validate uniqueness and require an explicit migration plan for irreversible features. |
| Microsoft | New RCS provisioning stopped at 10.0.39 GA. Studio derives versions from Dataverse and groups ER formats and mappings [10-159–161]. | Maintain upstream, local derivative and approved merged version. Record compatibility separately for output and transmission. |
| Odoo / ERPNext | Odoo branches inherit localisation and posted entries constrain switching. ERPNext documents India Compliance as an app [10-058–059, 10-164]. | Scope fiscal bases by company with registration overlays. Refuse silent package substitution after posting. |
| Salesforce / ServiceNow | Custom metadata fullName and CLI deployment. Test update sets on staging and commit fixes in order [10-226–228, 10-280]. | Namespaced IDs, dependency graph, diff, fixtures, drift check, staged promotion. |
| Frappe / Odoo Studio / Tally | DocType JSON and table generation, JSON fixture sync, RestrictedPython and multilevel approvals. Studio provides no-code changes. TDL includes HTTP JSON collections [10-054–057, 10-300, 10-306]. | Offer typed custom objects and fields first, workflow second, isolated code only after review. |

**Extension contract.** Proposed layers are core invariant → country pack → organisation policy → company → registration → branch → user presentation. Narrower layers can constrain permissions and supply facts. They cannot override balance, declared period locks or mandatory validation. Export each custom field with stable ID, type, scale, nullability, historical labels, visibility and sensitivity. Review migration when optional becomes required or precision drops. Deny ambient SQL, shell, network, secrets and clock access to script workers. Enforce budgets per invocation and tenant. For marketplace distribution require signed provenance, permission diff, compatibility matrix, migration rehearsal, revocation and data export on removal [10-046–049, 10-054–059, 10-226–228]. These are recommended controls, without any implied vendor sandbox guarantee.

### Connector boundaries and data exchange

| Surface | Verified interface | Proposed reconciliation and fallback |
|---|---|---|
| TallyPrime | 7.0 imports JSON alongside Excel and XML. Export includes XML and JSON. Connector can send both, with a local XML example on port 9000 requiring a loaded company [10-105, 10-229–230, 10-304–305]. | Pair a local agent with an explicit company, allowlist requests, make outbound authenticated calls to the SaaS and record source keys. Compare counts, signed voucher totals and control accounts before cutover. |
| Tally as client | HTTP XML/JSON, ODBC access and TDL collection example [10-106–107, 10-306]. | Negotiate exact version, schema and direction. Prefer staged reads and approved voucher writes. Do not expose a workstation listener to the public network. |
| Zoho Books | OAuth access/refresh. Per organisation 100 requests/minute. Daily Free 1,000, Standard 2,000, Professional 5,000, Premium/Elite/Ultimate 10,000. HTTP 429 on excess [10-068–072]. | Rate-limit by remote organisation across workers. Refresh once under a lock. Checkpoint page cursor and reconcile edits since watermark. |
| BUSY / Marg | Excel reports and sale bill Excel/PDF respectively [10-233, 10-257]. | Require example files for each edition. Preserve original sheet, header mapping and unresolved formulas. PDF is review evidence unless totals reconcile. |
| Bank statements | Zoho US documentation enumerates CSV, TSV, OFX, QIF, CAMT.053, CAMT.054, MT940 and PDF [10-256]. | Treat as parser targets. Validate opening + net movement = closing, debit/credit orientation, value vs posting date, currency, duplicates and reversals. Indian bank-by-bank availability UNVERIFIED. |
| GST | Excel import into returns tool, JSON upload and SEZ flag in B2B reporting [10-103–104, 10-279]. | Maintain a per-period schema registry and preserve original validator errors. Reject spreadsheet coercion of invoice IDs, account numbers and dates. |
| Income tax | AIS PDF, JSON or CSV. Department FAQ describes TRACES 26AS as TDS/TCS from AY 2023–24 [10-027–028]. | Separate the taxpayer's information statement, tax credit evidence and books. Match by counterparty, payment date and amount with user review of differences. TRACES machine download contract UNVERIFIED. |

**Proposed CA import workbook.** No common mandatory CA workbook was verified in the GST, Tally, BUSY or Marg materials above. Offer separate Companies, Registrations, Accounts, OpeningBalances, Vouchers, Lines, TaxBreakup, Withholding, BankRows and ExternalRefs sheets. Require stable source IDs, textual document numbers, ISO dates, original precision, signed totals, currency, account, source period and import batch. Reject conflicting duplicate IDs. Keep unmapped or unbalanced batches in staging. An inventory source supplies valuation journal totals and invoice classification facts only.

### Announced for 2027

| Planning date | Status in the opened instruments | Engineering consequence |
|---|---|---|
| 13 May 2027 | India Code's eighteen-month anchor, read with GSR 843(E), covers sections 3–5, most of 6, sections 7–17 and 44(2), among others. Rule 1(4) schedules rules 3, 5–16, 22 and 23 on that interval [10-003–004, 10-007, 10-191–192, 10-113, 10-379]. | Rehearse notice, consent and withdrawal, processor controls, breach communications, retention, rights handling and conditional transfer checks before activation. Review the 43A transition with counsel. |
| Other 2027 integration deadlines | UNVERIFIED in the examined release notes, regulator pages and access specifications. | Keep scheduled releases disabled without a reviewed instrument and effective date. |

## Topic-specific tables

### 1. Rules-engine comparison

“Use” and “gate” are recommendations. Confirm numeric semantics, language bindings, deterministic replay, version support, licensing and resource limits against the exact build before adoption.

| Engine or notation | Documented primitive | Use | Gate before selection |
|---|---|---|---|
| OpenFisca | Multi-date parameters, legislative reference and expected values [10-039–041] | Rate schedules and scenario comparison | Distinguish proposed values from executable dates. |
| Catala | Legislative literate programming [10-152] | Clause-linked high-risk computations | Validate exceptional cases against independently prepared fixtures. |
| Blawx | Web-based declarative logic [10-153] | Explore exceptions with domain reviewers | Prove treatment of missing facts and contradictory outcomes. |
| DMN tables | Camunda UNIQUE default, Rule Order and Collect support multiple hits [10-042–043] | Eligibility and classification | Require explicit hit policy, disjointness checks and tests for gaps. |
| FEEL | Readable expression language [10-044] | Table predicates and date expressions | Pin runtime and test null, decimal and date boundaries. |
| Drools | Facts held in working memory [10-045] | Interdependent validations | Bound re-evaluation and verify firing-order independence. |
| OPA / Rego | Verified bundles, previous version retained on failure [10-046–047] | Tenant, approval and tool policy | Log policy revision. Require fresh grants for writes. |
| CEL | Host-supplied data, non-Turing-complete [10-048] | Field validation and guards | Limit host functions and input sizes. |
| JsonLogic | No loops or setters in documented model [10-049] | Portable UI conditions | Test type coercion parity across clients. |
| GoRules ZEN | Visual tables, switches, expressions and functions [10-050] | Editable routing graphs | Disallow unreviewed function nodes. |

**Proposed first implementation** — one typed calculation service with effective-dated rates, exclusive tables for applicability and an independent permission evaluator. Pilot any additional engine by replaying the three transitions above. Demand identical postings, a trace to the source clause, explicit handling of incomplete facts and reversible deployment.

### 2. Regulatory change taxonomy

| Change | Mechanism to ship | Real example | Test or rollback |
|---|---|---|---|
| Data | Dated master delta | IRIS 40% rate [10-032] | Rate present before activation, unavailable on wrong supply date. |
| Rule | Scoped predicates + exception set | IRIS RSP relaxation from 1 February 2026 for a notified HSN line, suppressing errors 2194, 2234 and 2235 [10-187–188] | Replay mixed lines and old dates. Retain original validator set. |
| Schema | Versioned contract and parser | 21 November 2026 EWB note specifies 14 digits, consolidated 11, sandbox availability and a Metro Rail transport option [10-276–277, 10-298, 10-331, 10-350] | Keep both widths as strings. Require production evidence before enforcing. |
| Workflow | New state and credential transition | IRIS portal MFA on 10 July 2025 [10-031] | Pause for human action, never assume unattended authentication. |
| Integration | New adapter or handshake version | EWB old authentication deprecated, replacement encrypts complete payload [10-216–217] | Run contract tests, block silent downgrade. Removal date UNVERIFIED. |
| Report | Separate form/layout mapping | BUSY 274 adds voucher number, date and invoice value to GSTR-7 [10-313–314, 10-382] | Regenerate without changing journal rows. |
| Compound | Coordinated enum, payload and validation bundle | IRIS 22 December 2026 RCM self-invoice note. RCMDOM for unregistered domestic, RCMIMP for imported services. URP, matching buyer login and non-IN import origin [10-033–036, 10-186] | Test both paths and invalid combinations. Do not infer statutory mandate from release note. |
| Withdrawal | Supersession record and feature flag | July 2026 hold on EWB closure and mandatory Ship-to GSTIN [10-278, 10-330] | Disable enforcement while retaining captured data and adoption history. |

### 3. Indian government API catalogue

**U = UNVERIFIED** against the cited portal, onboarding or release material. “Portal” records a user route only. No permission to automate it is inferred. Unless dated otherwise, all quotas and fees need live confirmation.

| Interface | Route | Authentication or authority | Sandbox | Limits, cost and evidence |
|---|---|---|---|---|
| GST returns | Offline workbook → JSON, or contract for ASP/GSP service such as ClearTax | GSTN production grant U | Clear example below | G1–G9 advertised. Direct taxpayer return API entitlement and wholesale fees U [10-103–104, 10-158]. |
| IRP 1 and 2, NIC | einvoice1.gst.gov.in and einvoice2.gst.gov.in. Direct or provider | GSP client credentials on GSP route | einvapisandbox.nic.in | ₹100 crore direct gate in 29 Nov 2023 matrix. Current gate and QPS U [10-087, 10-092, 10-262–265, 10-270]. |
| IRP 3, Cygnet | einvoice3.gst.gov.in | Provider onboarding | GSTN matrix lists testing, live endpoint U | Same historical direct threshold. No subscriber cap stated then [10-088, 10-266, 10-268]. |
| IRP 4, Clear | einvoice4.gst.gov.in | Eligible e-invoicers in historical matrix | U | No call cap stated then [10-089, 10-267, 10-332]. |
| IRP 5, EY | einvoice5.gst.gov.in | U | U | Current quota U [10-090]. |
| IRP 6, IRIS | einvoice6.gst.gov.in | Sandbox OTP, production client ID + secret, core auth token | At least one test GSTIN before production application | Free core after onboarding, usage-priced VAS. Portal MFA is distinct from API auth [10-031, 10-091, 10-093–094, 10-223–224, 10-259, 10-271]. |
| GSTIN verification | IRIS Get GSTIN Details, sync from CP | IRIS core credentials | IRIS route | Address, registration date, type [10-221–222]. GSTZen separate annual validator list ₹3,500/5,000 calls, ₹5,000/10,000 or ₹8,250/25,000 before taxes, renewal may differ [10-260–261]. |
| E-way bill | v1.03 generation, direct prerequisites | Production allowlist up to 3 Indian static IPs, encrypted auth | Pre-production testing | Approximately 10,000 transactions/month/GSTIN indicated for direct integration. From 1 Jan 2025 generation within 180 days of document, extension within 360 days of generation. SAC-only rejected [10-037–038, 10-214–218, 10-293–295]. |
| Income-tax ERI | Type 1 professional, 2 acting software provider via gateway, 3 software provider via web API | Type 2 ClientID, Client Secret, ERIUserID, ERIPassword. AUTH cookie. Consent to add client and prefill | U | Comparison gives inactivity 24 hours / 45 minutes for Types 2/3. PreFillSchemaJSON_V6.5 and validate/submit listed. Current schema by year U [10-095–102, 10-348–349]. |
| PAN / TAN | Protean online PAN verification software interface, separate department bulk route | Bulk service restricted to external agencies | U | Department bulk PAN CSV up to 100, date DD-MMM-YYYY, last name mandatory for individuals, organisation name for others, validated JSON [10-219, 10-272–275]. New PAN forms per Protean from 1 April 2026 [10-335]. |
| TRACES / TIN | 26AS taxpayer evidence, Protean validation workflow | U | U | Programmatic TRACES download and filing access U [10-028, 10-308–310]. |
| MCA V3 / XBRL | Vendor notice on latest schema for validation tool | Specific form signing matrix U | U | Versioned instance validation proposed [10-333]. |
| EPFO | Historical ECR text delimiter #~# | U | U | **Legacy only**. Current file version U [10-258]. |
| ESIC | Consolidated monthly contribution Excel across subcodes | U | U | Current workbook version U [10-220]. |
| ICEGATE | API integration entry and DSC update guidance | DSC guidance only | U | Message permissions, schema and limits U [10-296–297]. |
| Udyam | Self-declaration registration | Verification grant U | U | Public verification API U. Registration evidence alone insufficient [10-334]. |

**GSP procurement.** IRIS identifies itself as a GSP [10-360]. Clear documents api-sandbox.clear.in and api.clear.in, with fortnightly sandbox GSTIN processing in that guide [10-355–357]. Its older IRP flow uses OTP, Through GSP and Defmacro [10-358–359, 10-383]. Verify the live name before granting access. Clear labels GST 1.0 and a file-upload reference deprecated and lists 2.0 [10-371–373]. A separate Clear Finance Cloud token API permits 288 requests/day/client secret with midnight UTC reset [10-361–362]. Do not apply that limit to GSTN filing operations. For GSTR exports include a period test for the Table 12 B2B/B2C split that BUSY dates from May 2025 [10-366].

The six portal IDs come from GSTN [10-086–092, 10-263]. Verify authorisation and credentials on each failover target. Record submission intent before sending, query status after a timeout and obtain evidence of rejection before trying another route. Keep taxpayer delegation separate from provider credentials and rate limits. GSTN's historical matrix describes free core APIs [10-269]. It gives no basis for a zero-cost ASP support contract.

### 4. Banking and payment integration catalogue

| Candidate | Evidence of route or capability | First integration or diligence test (proposal) |
|---|---|---|
| ICICI | Balance and statement retrieval [10-200] | Match opening and closing balances before enabling writes. |
| HDFC | Corporate initiation from ERP through aggregator [10-201] | Correlate bank reference and request key. |
| Axis | NEO transaction banking APIs [10-202] | Obtain contracted account and transaction scopes. |
| YES | UNVERIFIED after Yes Connect and ERP integration page attempts | Hold automated posting pending provider docs. |
| IDFC FIRST | API exploration and testing [10-203] | Get production entitlement separately. |
| Kotak | NetIT host-to-host ERP integration [10-204] | Obtain transport spec and file acknowledgement examples. |
| SBI | Yono Business direct STP or checker flow, registration via sandbox hub [10-205–206] | Model pending approval and rejection independently of posting. |
| RazorpayX / Smart Collect | Test keys and VPA payouts. Idempotency required from 15 March 2025. Customer identifiers for NEFT, RTGS and IMPS [10-073–075, 10-139] | Allocate a stable virtual identifier per receipt scope. Test wrong payer and duplicate notifications. |
| Cashfree Payouts | v2 sample uses x-client-id, x-client-secret, transfer_id, cf_transfer_id and RECEIVED [10-076–077] | Persist both references and confirm final outcome separately. |
| OPEN | Single or batch initiation followed by OTP submit [10-207] | Expire outstanding approvals, preserve partial results. |
| Decentro | Virtual Account Collections v3 creation [10-140] | Check reassignment and late credits before reuse. |
| Setu | UPI/BBPS collection. GST verification uses x-client-id and x-client-secret, dg-sandbox.setu.co / dg.setu.co [10-141, 10-364–365] | Split identity credentials from collection credentials. |
| M2P | API core banking offer [10-142] | Exact SME account or payout product UNVERIFIED. |
| UPI checkout | Razorpay describes Collect deprecation on 28 February 2026. Use Intent or QR outside exceptions. Exceptions include 6012/6211 market uses, iOS app/web, execute/modify/revoke mandates, eRupi and PACB [10-135–138] | Confirm provider, device, operation and category. Do not extend this provider notice to every participant. |
| UPI limits | OC185B references ₹5 lakh per transaction for tax categories, verified merchants for enhanced limits, bank discretion and 15 September 2025 implementation. P2P stays under existing guidelines [10-127–130, 10-367] | Store per-transaction and rolling limits by payer bank, payee category, purpose and effective period. Universal December ceiling UNVERIFIED. |
| AutoPay / 123Pay / credit | Recurring mandates. OC209 dated 25 Oct 2024 directs ₹10,000 per 123Pay transaction, voice and sound channels. Bank credit line under RBI para 11.1 requires prior individual consent and excludes payment banks and RRBs [10-248–253] | Keep mandate authority, funding source and payment as separate records. |
| NACH | Repetitive interbank debit and credit [10-244] | Add sponsor-specific file, mandate, rejection and settlement adapters. |
| BBPS B2B | Announcement names MyJio, Arzooo and Axis as BOU, supports grouping and partial payment [10-245–247] | Many-to-many allocation plus unallocated remainder. Verify live biller coverage. |
| TReDS | RXIL and Invoicemart. Factoring units represent invoices. RBI 2026 paras 20–21 provide for no seller recourse and no insurance premium on seller [10-208–210, 10-336–337] | Separate receivable, acceptance, financing proceeds, fees and settlement. Require accountant review of derecognition. |
| Account Aggregator | Sahamati mapping reports 130+ FIPs including banks, NBFCs and insurers. RBI includes GSTN with GSTR-1 and GSTR-3B [10-254–255, 10-131, 10-123] | Check actual FIP × AA × account type before presenting a connection. Coverage date and live data completeness UNVERIFIED. |

**AA data and consent.** RBI scope also covers fixed, savings, recurring and current accounts, funds, equity, bonds, insurance and NPS balances [10-374–376]. Record the nature of information requested [10-377]. Gate by FIU status. RBI defines an FIU as registered with and regulated by a financial-sector regulator. Seek a regulated partner where needed. Display the requested information, purpose, recipients, creation and expiry. Preserve the signed consent reference. Handle partial revocation and stop further pulls outside scope. The NBFC-AA cannot use the customer's account credentials or retain the accessed financial information [10-122–126, 10-327–328]. Model the SaaS's own storage permissions separately. Do not reuse a lending consent for general bookkeeping.

**Recovery design.** Create a transfer request once per approved economic intent. Use states draft → authorised → submitted → acknowledged → confirmed → reconciled, with distinct rejected, unknown and reversed transitions. On an unknown response, query by reference before retry. Use verified callbacks plus independent statement matching. Hold ambiguous matches for review. Treat payment rail, bank, source statement and ledger as separate evidence records [10-073, 10-077, 10-205–207, 10-246–247].

### 5. Hosting and legal requirement checklist

Apply each row only to its named role. The implementation column is proposed. Review contractual flow-down, current amendments and customer classification before relying on a control.

| Trigger and legal reference | Requirement or verified boundary | Implementation and evidence to retain |
|---|---|---|
| Company, Companies Act §128(5) | At least eight preceding financial years, shorter life covers prior years with vouchers. Investigation can extend retention [10-238–239, 10-321]. | Fiscal-year retention partitions, voucher links and legal hold. |
| Electronic books, Companies (Accounts) Rules 2014 r3(1),(5), Fourth Amendment GSR 624(E), Gazette 11 August 2022 | Continuous India accessibility, Indian backup servers even for offshore books. Read original proviso with change from periodic to daily [10-108–109, 10-235, 10-344–345, 10-381]. | India storage for recoverable daily copies, independent key recovery, daily proof by company and regular restore drills. |
| Rule 3(6) disclosures | Provider name, IP, applicable location and cloud address. Overseas provider adds Indian controller details [10-110, 10-236–237, 10-378]. | Generate annual service-provider evidence packet with change history. |
| IT Act §70B(6), CERT-In directions 28 April 2022 (i)–(iv), Annexure I | 60-day general commencement interval. Includes service providers and bodies corporate. NIC/NPL or traceable clock, geographic alternative without deviation. Designate PoC. Rolling 180 days of ICT logs in India. Report listed incidents including breach/leak within **6 hours** of noticing or being notified [10-017–021, 10-286, 10-341–343, 10-351, 10-370, 10-380]. | Capture first notice, time drift, incident classification, report receipt and redacted evidence. Do not wait for root cause. |
| CERT-In direction (v), specified provider categories | Covers listed cloud, data centre, VPS and VPN providers. Registration information retention five years or longer after cancellation or withdrawal [10-325–326]. | Classify the actual provider role before applying a subscriber retention policy. |
| IT Act §43A and SPDI rr3,7,8 | Bank and card information listed. Transfer requires equivalent protection and contract necessity or consent. ISO/IEC 27001 is named [10-111–112, 10-319, 10-322–323]. DPDP 44(2) omission is in the later tranche [10-004, 10-113, 10-191]. | Keep SPDI safeguards through transition. Independent repeal or saving treatment of every rule UNVERIFIED. |
| DPDP Act §6(9), rule 4 | Consent Manager registration in one-year phase, planning date 13 Nov 2026 [10-002, 10-006, 10-190, 10-324, 10-352]. | Separate provider role from customer consent UI. |
| **2027** DPDP §§5,6,8 and rr3,6 | Itemised notice and purposes, affirmative consent where relied upon, comparable withdrawal ease, processor contract, security including encryption or masking [10-008, 10-193, 10-196, 10-289–292]. | Map purpose to data and processors. Version notices and log withdrawal propagation. Track the separate one-year security log baseline [10-384]. |
| **2027** DPDP r7 | Notify affected principals and Board without delay. Detailed Board update within 72 hours of awareness unless extension allowed on written request [10-009–011, 10-197]. | Parallel notice tasks, evidence of delivery, revised estimates and exception approval. |
| **2027** DPDP r8 and Seventh Schedule | One-year processing retention minimum for specified purposes including personal data, associated traffic and logs [10-012, 10-353–354, 10-385]. | Separate deletion schedules by purpose, overriding retention and hold. No blanket shortening of company books. |
| **2027** DPDP §10 and r13 | Significance factors include volume, sensitivity, rights, sovereignty, elections, state security and public order. India-based DPO, twelve-month DPIA and audit cycle [10-013–014, 10-114, 10-194–195]. | Track notified status and trigger review. Numeric designation threshold UNVERIFIED. |
| **2027** DPDP §16, rr13(4),15 | Country restrictions by notification, higher protections preserved, orders may condition foreign-state access. Specified significant-fiduciary data and associated traffic can face transfer restrictions [10-015–016, 10-198–199, 10-287–288]. | Map subprocessors, AI inference, prompts, support exports, telemetry and backup locations. Require destination checks. |
| RBI 2018 Storage of Payment System Data, system provider | Entire payment-system data in India with limited foreign-leg copy provision. Original compliance period six months [10-132–133, 10-329]. | Isolate payment records and support traces. Check sponsor contract before enabling offshore processing. |
| RBI PA Master Direction §§4–6,16, version updated 11 Nov 2026 | Gateway definition excludes funds handling. PA definition includes settlement. Non-bank authorisation, Indian incorporation, ₹15 crore application net worth, ₹25 crore by end of third FY of grant, separate SCB escrow in India [10-115–119, 10-134, 10-339–340, 10-368]. | Prefer merchant-owned settlement with authorised partners. Review actual money flows before adding collection or split settlement. |
| RBI IT outsourcing directions, RE contract [10-120–121] | Ensure access to data and audit including subcontractors. | Negotiate audit evidence, exit export, subcontractor inventory and restoration tests. |
| RBI Digital Lending Directions 2025 §13(iv) | RE to ensure India server storage. Offshore processing requires removal abroad and return within 24 hours [10-211–212]. | Dedicated lending processing boundary, timed deletion receipts. |
| SEBI master circular §67.3–4 | Cloud framework includes stock brokers and depository participants. Immediate application for new onboarding [10-213, 10-284–285]. | Obtain RE sign-off on cloud controls before activation. IRDAI equivalent scope UNVERIFIED. |
| CCA eSign, income-tax DSC FAQ and ICEGATE guidance | CCA describes e-KYC eSign. Non-individual tax filing FAQ identifies Principal Contact DSC. ICEGATE has separate update guidance [10-363, 10-243, 10-297]. | Determine signature by form, entity and portal. Use human-controlled signing and store certificate reference, signed hash and acknowledgement. |

**Infrastructure shortlist** — AWS ap-south-1 Mumbai and ap-south-2 Hyderabad, Azure centralindia Pune and southindia Chennai, Google asia-south1 Mumbai and asia-south2 Delhi in its Workload Manager listing, and Yotta facilities NM1, D1 and G1 [10-143–146, 10-240–241]. Validate specific service, key, replica, backup, support and AI-region availability before selection. Obtain ISO 27001 scope and SOC 2 reports where appropriate [10-112, 10-242]. Buyer demand frequency, certification of these particular services and an ICAI blanket cloud approval are UNVERIFIED.

### 6. Multi-tenancy option comparison

Proposed comparison assumes one customer security boundary can own multiple companies. Enforce company, branch and registration grants within that boundary. Do not shard a balanced journal across unrelated tenants.

| Option | Isolation / operating burden | Recovery and keys | Selection evidence |
|---|---|---|---|
| Database per tenant | Dedicated grants and independent migrations. Higher provisioning and connection cost to budget for. | Restore one database to a quarantine target, validate then switch. Offer separate keys and region policy. | Dedicated restore isolation [10-060, 10-147]. Choose for contractual isolation or exceptional load. |
| Schema per tenant | Namespace separation with shared instance resources. Fix search paths and forbid ambiguous unqualified names. Fan out migration tracking. | Rehydrate schema and dependencies from side restore. Keep global dictionary versions. | Citus documents schema and row alternatives [10-148]. Choose only with automated migration rehearsal. |
| Shared schema with PostgreSQL RLS | Efficient common upgrades. Tenant ID in all object, uniqueness and relationship keys. RLS default deny when enabled and no policy. Superuser and BYPASSRLS escape it, owner can be forced [10-062–064]. | Restore isolated snapshot, extract authorised rows and files, verify balances, reimport as a new version. Encrypt sensitive fields per tenant. | Proposed starting pool. Test cross-tenant reads, writes, jobs, caches and export [10-061, 10-225]. |
| Sharded pools / dedicated heavy tenants | Route by immutable tenant directory, use tenant predicates in joins, keep queues local. Partition pruning is a performance technique [10-065–067, 10-149]. | Freeze writes briefly at cutover or replay change log. Compare counts, hashes, open items and trial balance. | Shopify paired data centres per pod. Stripe describes dual writing [10-150–151]. Test rollback before migration. |

**Operational tests.** Set tenant context transaction-locally from verified membership. Remove owner privileges from app roles. Reuse a connection between hostile tenants in tests and fail closed when tenant context is missing. Limit worker concurrency, export memory, remote API budgets and queue age separately per tenant. Quarantine bulk imports. Rate-control examples include Xero plan-based daily limits, QuickBooks production 500 requests/minute per realm and 10/second per realm/app, and NetSuite per-integration concurrency allocation [10-338, 10-302–303]. Zoho Analytics describes engine RLS and sandboxing. AWS quotes Intuit on commerce migration to Aurora MySQL [10-282–283]. Neither establishes the internal architecture of their accounting ledgers.

**Export and BYOK.** Package ledgers, source documents, chart, tax versions, approvals, filing receipts, statement links and extension definitions with row counts, signatures and a documented restore format. Use a tenant data key wrapped by a versioned tenant key. Offer customer control only with rotation, disable, revocation, escrow policy and historical restore tests. Map customer key loss to a documented service state. Do not claim a logical dump can independently recover a distributed tenant until drill evidence exists [10-060, 10-147, 10-225].

### 7. Indian statutory-update speed

The reference event for September is 17 September 2025 in the advance ruling [10-180, 10-347]. Deltas are calendar-day subtraction. The 22 September start is five days later. The notification text for the complete rate schedules is UNVERIFIED. Dates below are typed to prevent a scheduled date being treated as release speed.

| Product | Observed evidence | User action | Defensible interval |
|---|---|---|---|
| TallyPrime | Rate guide updated 22 Sep 2025 [10-231] | Enter effective date, inspect Alt+W history [10-170, 10-232] | Documentation +5 days from referenced notification, same day as general effective date. Build latency UNVERIFIED. |
| Zoho Books | Scheduler options 20, 21 and 22 Sep. More than 250 items hides preview [10-171–176] | Schedule through banner, verify backdated defaults | Earliest offered date +3 days. Launch timestamp UNVERIFIED. |
| Marg ERP | Instructions specify 22 Sep [10-181–184] | Update GST PFO, back up FY, replace rates | Target effective date only. Release lag UNVERIFIED. |
| BUSY 21 | 273 on 11 Sep and 274 on 9 Oct. The latter describes GSTR-7 [10-312–314] | Review statutory updates and edition [10-234] | 28 days between listed entries. First GST rate support UNVERIFIED. |
| BUSY 21, separate event | 277 on 7 Feb, 278 on 12 Feb, 279 on 22 Feb 2026. 278 describes GST changes for most tobacco products and pan masala effective 1 Feb [10-315–318]. | Verify installed calculation against effective date | Intervals 5 and 10 days. 278 is 11 days after vendor-stated effect. Earlier workaround and notification lag UNVERIFIED. |
| IRIS IRP comparator | Production 40% master on 21 Sep [10-032] | Check accepted rate, keep legal date separate | +4 days from referenced notification and one day before effect. |
| TallyPrime 7.2 | 12 Oct 2026, FVU 1.2 and extended e-invoicing/EWB sessions up to 30 days [10-307–311] | Validate return compatibility separately from token expiry | First support date for the new Act UNVERIFIED. |

## Conflicts and unknowns

| Issue | Adjudication or remaining gap |
|---|---|
| Gazette vs technical timestamp | GSR 843(E) uses publication intervals. The file carries a 14 November digital stamp [10-320]. India Code expressly annotates 13 November 2025 and both anniversary rules [10-189–191]. The Rules issue bears 13 November [10-192]. Use the official legal annotation and issue date for the dates in this report. The later signature is weaker evidence of legal commencement. Attempts to open MeitY's index and identify the separate corrigendum text did not establish an alternative commencement. Full corrigendum impact UNVERIFIED. |
| Periodic vs daily | The India Code original rule preserves the server-location requirement [10-235]. MCA's later amending text explicitly substitutes daily [10-109]. Apply both together. The full MCA V3 signing matrix and a separately binding ICAI cloud position are UNVERIFIED after checking MCA notices and ICAI publication results. |
| Threshold shorthand | The IRIS history uses plus signs [10-078–083]. Use GSTN's explicit “exceeds” for the turnover comparator [10-185], with the gazetted substitution for the amount [10-084]. The IRIS reporting rule uses an inclusive comparator [10-029]. No silent conversion of one into the other. |
| GST dates and rates | The FAQ is interpretive and the Tarwani advance ruling references notifications [10-165–169, 10-180, 10-347]. Apply the instrument for each supply. Complete notification schedules, exceptions and subsequent amendments were not established through the GST Council search. Vendor guides cannot settle conflicting legal treatment. |
| EWB rollout | Public announcement reports number expansion, release note also specifies sandbox [10-276–277, 10-350]. Neither proves every production endpoint cut over together. Likewise a historical matrix with no cap is weak evidence for a December 2026 throughput promise [10-262–268]. |
| GSTN, ERI and filing channels | GSTN ecosystem and empanelment pages failed to load reliably. Clear and IRIS documentation support the named examples. Complete current roster, taxpayer direct return access, nationwide rate limits, GSP contracts, GST JSON field-by-field schemas and current ERI sandbox are UNVERIFIED. The department spec is evidence for its described flow only. TRACES exposed a shell. EPFO's retrieved format is labelled OLD. ESIC consolidated guidance does not confirm current validation rules. Udyam verification and API Setu attempts did not yield a usable official API contract. |
| Payments and oversight | YES pages were inaccessible. Bank contracts, pricing, authentication and tenant quotas beyond the displayed evidence are UNVERIFIED. NPCI FAQ access failed. OC185B and OC209 establish specific changes only. Current full UPI category matrix, P2P ceiling, AutoPay caps, NACH sponsor limits and full licensed TReDS roster are UNVERIFIED. IRDAI guideline searches and legacy pages did not yield a usable governing text. |
| Pack distribution | SAP Help pages for statutory reporting, legal changes and support packages returned a shell. SAP country pack mechanics and response times are UNVERIFIED. For other providers, published features and examples do not establish version retention, patch delivery guarantees, rollback support or marketplace review controls. Frappe marketplace access failed. |
| Architecture attribution | Xero FAQ, Zoho Analytics, Intuit material and NetSuite limits support the specific claims above. Actual tenant placement, backup and key designs inside Xero, Zoho Books, QuickBooks and NetSuite are UNVERIFIED. A corporate engineering example is not proof for every product. |

## Product requirements derived

- MUST retain immutable original posting and evidence references and expose original versus restated tax decisions [10-022–026, 10-051–052].
- MUST save each legal date selector and require reasoned approval for overrides or retroactive changes [10-169, 10-174, 10-299, 10-301].
- MUST distinguish PAN turnover history, GSTIN registration, exemption status and IRP reporting clock [10-029–030, 10-085, 10-185].
- MUST make entity, branch, registration and period mandatory in permissions and scoped API/MCP tools wherever applicable [10-058, 10-062–064, 10-122–126].
- MUST keep secrets in connector workers and bind every filing or payment to human-approved immutable input and replay protection [10-073, 10-100–101, 10-205–207, 10-243].
- MUST negotiate connector version, operation, credentials, environmental limits and deprecation state independently [10-214–217, 10-270–271, 10-355–362].
- MUST maintain an India-accessible daily recovery set for each applicable company, with provider details and testable voucher retention [10-108–110, 10-235–239, 10-321].
- MUST monitor CERT-In reporting, Indian log retention and time-source compliance separately from DPDP notification logic [10-009–012, 10-017–021, 10-341–343].
- MUST support purpose-specific consent, revocation, deletion exceptions and incident evidence ahead of the scheduled privacy phase [10-189–199, 10-287–292, 10-353–354, 10-384–385].
- MUST obtain role-specific legal approval before taking custody, assuming FIU privileges or processing digital lending data [10-115–126, 10-211–212, 10-339–340].
- MUST test isolation under connection reuse, background jobs, cross-tenant exports, backup restoration and elevated access [10-060–067, 10-147–149].
- SHOULD distribute signed packs through staged environments with a canary, reference cases, failure reporting and explicit supersession [10-046–047, 10-160–161, 10-227–228, 10-278].
- SHOULD instrument notification-to-interpretation, release-to-activation and activation-to-acceptance separately [10-165–166, 10-180, 10-231, 10-315–318].
- SHOULD ship offline import and reconciliation paths alongside authorised integrations [10-027–028, 10-103–107, 10-233, 10-256–257].
- SHOULD test BBPS split allocation, duplicate transfers, rejected approvals and unknown payout status with provider fixtures [10-077, 10-205–207, 10-245–247].
- SHOULD export a portable, restorable tenant dataset and offer isolation escalation based on load, key and recovery requirements [10-060–067, 10-147, 10-225].
- COULD add a reviewed extension marketplace after implementing typed metadata, restricted execution and migration checks [10-054–057, 10-226–228, 10-300].
- COULD offer invoice-finance interfaces via an authorised TReDS partner after accounting review [10-208–210, 10-336–337].

## Sources

The [JSONL ledger](claims/10-rules-as-code-platform-integrations.jsonl) is the claim-level source register. The index below groups the same opened URLs by first use. Excerpts are contiguous visible text, with whitespace collapsed for HTML or PDF extraction. Read PDF tables in their original column order. Publication, announcement and access evidence is kept distinct from commencement. The community classification covers author or ecosystem commentary. Vendor material is used for the vendor's own statements.

**Recheck** — 20 distinct URLs sampled without replacement from the first 261 claims using seed 561225. Reopened HTML and PDF text matched all 20 excerpts after whitespace normalisation, including three browser retries. Sample IDs were 10-154, 10-049, 10-200, 10-100, 10-257, 10-165, 10-131, 10-122, 10-005, 10-221, 10-051, 10-162, 10-170, 10-053, 10-207, 10-235, 10-159, 10-113, 10-240, 10-054.

| Opened source and first indexed finding | Class | Claim IDs |
|---|---|---|
| [www.meity.gov.in · GSR 843(E) starts sections 18–26 at publication](<https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf>) | primary | 10-001, 10-002, 10-003, 10-004, 10-320, 10-379 |
| [www.meity.gov.in · Rules 1, 2 and 17–21 commence on publication](<https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf>) | primary | 10-005, 10-006, 10-007, 10-008, 10-009, 10-010, 10-011, 10-012, 10-013, 10-014, 10-015, 10-016, 10-192, 10-196, 10-197, 10-198, 10-199, 10-292, 10-352, 10-353, 10-354, 10-384, 10-385 |
| [www.cert-in.org.in · CERT-In section 70B(6) directions specify a 60-day commencement interval](<https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf>) | primary | 10-017, 10-018, 10-019, 10-020, 10-021, 10-286, 10-325, 10-326, 10-341, 10-342, 10-343, 10-351, 10-370, 10-380 |
| [www.incometax.gov.in · 1961 Act still governs earlier tax years](<https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act-faq>) | primary | 10-022, 10-023 |
| [www.incometax.gov.in · For TDS subject to the earlier-event test use credit or payment](<https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20tds%20compliance-faq>) | primary | 10-024, 10-025, 10-026 |
| [www.incometax.gov.in · AIS download choices](<https://www.incometax.gov.in/iec/foportal/ais-faq>) | primary | 10-027, 10-028 |
| [einvoice6.gst.gov.in · IRIS limits reporting to 30 days for AATO at least ₹10 crore](<https://einvoice6.gst.gov.in/content/release-notes/>) | official-vendor | 10-029, 10-030, 10-031, 10-032, 10-033, 10-034, 10-035, 10-036, 10-186, 10-187, 10-188 |
| [docs.ewaybillgst.gov.in · E-way bill generation docs identify v1.03 schema](<https://docs.ewaybillgst.gov.in/apidocs/>) | primary | 10-037, 10-038 |
| [openfisca.org · OpenFisca parameter values support multiple dates](<https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html>) | primary | 10-039, 10-040, 10-041 |
| [docs.camunda.io · Camunda defaults to UNIQUE](<https://docs.camunda.io/docs/components/modeler/dmn/decision-table-hit-policy/>) | official-vendor | 10-042, 10-043 |
| [docs.camunda.io · FEEL targets readable expressions](<https://docs.camunda.io/docs/components/modeler/feel/what-is-feel/>) | official-vendor | 10-044 |
| [docs.drools.org · Drools stores facts in working memory](<https://docs.drools.org/latest/drools-docs/drools/rule-engine/index.html>) | primary | 10-045 |
| [www.openpolicyagent.org · OPA signed bundle activation depends on verification](<https://www.openpolicyagent.org/docs/management-bundles>) | primary | 10-046, 10-047 |
| [cel.dev · CEL limits data access to host input and is non-Turing-complete](<https://cel.dev/>) | primary | 10-048 |
| [jsonlogic.com · JsonLogic excludes setters and loops](<https://jsonlogic.com/>) | primary | 10-049 |
| [github.com · GoRules ZEN supports visual decisions with tables and functions](<https://github.com/gorules/zen>) | primary | 10-050 |
| [martinfowler.com · Fowler distinguishes actual time from record time](<https://martinfowler.com/articles/bitemporal-history.html>) | community | 10-051, 10-052 |
| [docs.stripe.com · Stripe Tax applies discounts before computing tax](<https://docs.stripe.com/tax/calculating>) | official-vendor | 10-053 |
| [docs.frappe.io · Creating a Frappe DocType generates JSON and a table](<https://docs.frappe.io/framework/user/en/basics/doctypes>) | official-vendor | 10-054 |
| [docs.frappe.io · Frappe fixtures synchronise records through JSON](<https://docs.frappe.io/framework/user/en/python-api/hooks>) | official-vendor | 10-055 |
| [docs.frappe.io · Frappe restricts server scripts using RestrictedPython](<https://docs.frappe.io/framework/user/en/desk/scripting/server-script>) | official-vendor | 10-056 |
| [www.odoo.com · Studio offers no-code customization](<https://www.odoo.com/documentation/19.0/applications/studio.html>) | official-vendor | 10-057 |
| [www.odoo.com · Companies can differ in localisation, branches inherit](<https://www.odoo.com/documentation/19.0/applications/finance/fiscal_localizations.html>) | official-vendor | 10-058, 10-059 |
| [learn.microsoft.com · Single database recovery isolates tenant restore impact in the dedicated pattern](<https://learn.microsoft.com/en-us/azure/azure-sql/database/saas-tenancy-app-design-patterns>) | official-vendor | 10-060, 10-061 |
| [www.postgresql.org · When RLS is enabled absence of policy denies rows](<https://www.postgresql.org/docs/current/ddl-rowsecurity.html>) | primary | 10-062, 10-063, 10-064 |
| [www.postgresql.org · Partition pruning is for query optimization](<https://www.postgresql.org/docs/current/ddl-partitioning.html>) | primary | 10-065 |
| [docs.citusdata.com · Citus describes moving large tenants to dedicated nodes](<https://docs.citusdata.com/en/stable/use_cases/multi_tenant.html>) | official-vendor | 10-066, 10-067 |
| [www.zoho.com · Zoho Books limits at organisation level](<https://www.zoho.com/books/api/v3/introduction/>) | official-vendor | 10-068, 10-069, 10-070, 10-071 |
| [www.zoho.com · Zoho Books OAuth issues access and refresh tokens](<https://www.zoho.com/books/api/v3/oauth/>) | official-vendor | 10-072 |
| [razorpay.com · RazorpayX requires payout idempotency keys](<https://razorpay.com/docs/api/x/payouts/>) | official-vendor | 10-073, 10-074, 10-075 |
| [www.cashfree.com · Cashfree v2 sample uses client ID and client secret headers](<https://www.cashfree.com/docs/api-reference/payouts/v2/transfers-v2/standard-transfer-v2>) | official-vendor | 10-076, 10-077 |
| [einvoice6.gst.gov.in · IRIS threshold history starts at ₹500 crore](<https://einvoice6.gst.gov.in/content/einvoice-mandate/>) | official-vendor | 10-078, 10-079, 10-080, 10-081, 10-082, 10-083, 10-085 |
| [einvoice6.gst.gov.in · Notification substitutes five for ten crore](<https://einvoice6.gst.gov.in/content/wp-content/uploads/2023/05/GST-notification-10-central-tax-english-2023.pdf?x16745=>) | primary | 10-084, 10-346 |
| [tutorial.gst.gov.in · GSTN directs enabled taxpayers to register on any of six IRPs](<https://tutorial.gst.gov.in/downloads/news/e_invoice_overview.pdf>) | primary | 10-086, 10-087, 10-185 |
| [tutorial.gst.gov.in · GSTN lists Cygnet on host 3](<https://tutorial.gst.gov.in/downloads/news/e_invoice_services_offered_by_the_new_irps_updated_irps_final_1Aug2023.pdf>) | primary | 10-088, 10-089, 10-090, 10-091, 10-092 |
| [einvoice6.gst.gov.in · OTP gates IRIS sandbox credentials](<https://einvoice6.gst.gov.in/content/kb/access-to-sandbox/>) | official-vendor | 10-093, 10-094 |
| [www.incometax.gov.in · ERI 1 is a tax professional acting for taxpayers](<https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/ERI%20API%20Specification.pdf>) | primary | 10-095, 10-096, 10-097, 10-098, 10-099, 10-348, 10-349 |
| [www.incometax.gov.in · Client onboarding requires taxpayer consent](<https://www.incometax.gov.in/iec/foportal/api-specifications>) | primary | 10-100, 10-101, 10-102 |
| [tutorial.gst.gov.in · Offline returns tool imports Excel templates](<https://tutorial.gst.gov.in/downloads/invoiceuploadofflineutility.pdf>) | primary | 10-103, 10-104 |
| [help.tallysolutions.com · TallyPrime 7.0 adds JSON imports alongside Excel and XML](<https://help.tallysolutions.com/import-data-from-xml-or-json/>) | official-vendor | 10-105 |
| [help.tallysolutions.com · Tally client can use HTTP and ODBC](<https://help.tallysolutions.com/integration-initiated-from-tally/>) | official-vendor | 10-106, 10-107, 10-306 |
| [www.mca.gov.in · Companies Accounts rule 3(1) amendment requires continuous India access](<https://www.mca.gov.in/bin/ebook/dms/getdocument?doc=MTcyODIyOTI0&docCategory=Notifications&type=open>) | primary | 10-108, 10-109, 10-110, 10-344, 10-345, 10-381 |
| [meity.gov.in · SPDI rule 3 covers bank and card details](<https://meity.gov.in/sites/upload_files/dit/files/GSR313E_10511%281%29.pdf>) | primary | 10-111, 10-112, 10-319, 10-322, 10-323 |
| [www.indiacode.nic.in · DPDP Act 44(2) provides for omission of IT Act 43A](<https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf>) | primary | 10-113, 10-114, 10-189, 10-190, 10-191, 10-193, 10-194, 10-195 |
| [rbi.org.in · RBI payment gateway definition excludes handling funds](<https://rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?Id=12896>) | primary | 10-115, 10-116, 10-117, 10-118, 10-119, 10-134, 10-339, 10-340, 10-368 |
| [rbi.org.in · RBI outsourcing contract terms include audits down to subcontractors](<https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12486>) | primary | 10-120, 10-121 |
| [www.rbi.org.in · An FIU must be registered and regulated](<https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12936>) | primary | 10-122, 10-123, 10-124, 10-125, 10-126, 10-327, 10-328, 10-374, 10-375, 10-376, 10-377 |
| [www.npci.org.in · OC185B enhancements are for verified merchants](<https://www.npci.org.in/uploads/UPI_OC_No185_B_FY_2025_26_Addendum_to_OC_185_A_Implementation_of_higher_per_transaction_limit_for_specific_categories_in_UPI_ba517a0902.pdf>) | primary | 10-127, 10-128, 10-129, 10-130, 10-367 |
| [rbi.org.in · RBI includes GSTN as AA FIP](<https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12412&Mode=0>) | primary | 10-131 |
| [www.rbi.org.in · RBI directs system providers to store entire payment system data in India](<https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244>) | primary | 10-132, 10-133, 10-329 |
| [razorpay.com · Razorpay announces Collect deprecation with exceptions](<https://razorpay.com/docs/payments/payment-methods/upi/>) | official-vendor | 10-135, 10-136, 10-137, 10-138 |
| [razorpay.com · Smart Collect assigns customer identifiers for bank transfer receipts](<https://razorpay.com/docs/payments/smart-collect/>) | official-vendor | 10-139 |
| [docs.decentro.tech · Decentro documents virtual account creation](<https://docs.decentro.tech/docs/virtual-accounts>) | official-vendor | 10-140 |
| [docs.setu.co · Setu advertises BBPS and UPI collections](<https://docs.setu.co/>) | official-vendor | 10-141 |
| [m2pfintech.com · M2P advertises API banking core](<https://m2pfintech.com/>) | official-vendor | 10-142 |
| [docs.aws.amazon.com · AWS documents Hyderabad region](<https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html>) | official-vendor | 10-143, 10-144 |
| [learn.microsoft.com · Azure lists Pune Central India](<https://learn.microsoft.com/en-us/azure/reliability/regions-list>) | official-vendor | 10-145, 10-146 |
| [learn.microsoft.com · Azure design guidance singles out tenant keys and individual recovery policies](<https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data>) | official-vendor | 10-147 |
| [docs.citusdata.com · Citus compares separate schemas with shared tenant-keyed tables](<https://docs.citusdata.com/en/stable/get_started/concepts.html>) | official-vendor | 10-148, 10-149 |
| [shopify.engineering · Shopify assigned pods paired data centres](<https://shopify.engineering/a-pods-architecture-to-allow-shopify-to-scale>) | official-vendor | 10-150 |
| [stripe.com · Stripe describes dual writes in online migrations](<https://stripe.com/blog/online-migrations>) | official-vendor | 10-151 |
| [github.com · Catala uses legislative literate programming](<https://github.com/CatalaLang/catala>) | primary | 10-152 |
| [github.com · Blawx encodes declarative logic in a web tool](<https://github.com/Lexpedite/blawx>) | primary | 10-153 |
| [www.beta.gouv.fr · French government records OpenFisca use by Mes Aides and LexImpact](<https://www.beta.gouv.fr/startups/openfisca.html>) | primary | 10-154 |
| [www.vertexinc.com · Vertex O Series describes monthly content updates](<https://www.vertexinc.com/sites/default/files/2022-07/mm-vertex-o-series-data-sheet.pdf>) | official-vendor | 10-155 |
| [sovos.com · Sovos advertises automated indirect tax rule updates](<https://sovos.com/global-tax-determination/>) | official-vendor | 10-156 |
| [www.fonoa.com · Fonoa advertises monitoring and impact assessment](<https://www.fonoa.com/solutions/topics/tax-content-as-a-service>) | official-vendor | 10-157 |
| [cleartax.in · ClearTax advertises G1–G9 and ASP/GSP](<https://cleartax.in/enterprise>) | official-vendor | 10-158 |
| [learn.microsoft.com · Microsoft stops new RCS provisioning at 10.0.39 GA](<https://learn.microsoft.com/en-us/dynamics365/finance/localizations/global/rcs-overview>) | official-vendor | 10-159 |
| [learn.microsoft.com · Studio imports from Dataverse and supports own versions](<https://learn.microsoft.com/en-us/dynamics365/finance/localizations/rcs-lcs-repo-dep-faq>) | official-vendor | 10-160, 10-161 |
| [docs.oracle.com · SuiteTax selects engines by nexus](<https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_4283864113.html>) | official-vendor | 10-162 |
| [docs.oracle.com · Oracle default period effectivity is unique by regime, owner, tax and status](<https://docs.oracle.com/en/cloud/saas/financials/26d/faitx/tax-rate-setup.html>) | official-vendor | 10-163 |
| [docs.frappe.io · ERPNext documents separate India Compliance app](<https://docs.frappe.io/erpnext/india-compliance-app>) | official-vendor | 10-164 |
| [www.pib.gov.in · Council FAQ publication timestamp](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163560&lang=2&reg=3>) | primary | 10-165, 10-166, 10-169, 10-299, 10-369 |
| [www.pib.gov.in · PIB describes main GST slabs](<https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=159075&id=159075&lang=1&reg=3>) | primary | 10-167, 10-168 |
| [help.tallysolutions.com · TallyPrime allows dated GST revisions](<https://help.tallysolutions.com/gst-master-setup/india-gst-rate-setup-tally/>) | official-vendor | 10-170 |
| [www.zoho.com · Zoho tells users to update by 22 September](<https://www.zoho.com/in/books/kb/taxes/update-new-gst-rates.html>) | official-vendor | 10-171, 10-172 |
| [www.zoho.com · Over 250 items suppresses preview](<https://www.zoho.com/in/books/kb/taxes/update-tax-rate-steps.html>) | official-vendor | 10-173, 10-174, 10-175, 10-176 |
| [www.oecd.org · OECD proposes official machine-consumable versions](<https://www.oecd.org/en/publications/cracking-the-code_3afe6ba5-en.html>) | primary | 10-177 |
| [www.digital.govt.nz · NZ discovery proposes cross-discipline co-design](<https://www.digital.govt.nz/blog/labplus-better-rules-for-government-discovery-report>) | primary | 10-178 |
| [help-center.anrok.com · Anrok calculator advertises current rates for a product sale](<https://help-center.anrok.com/hc/en-us/articles/46227418672915-Manually-calculate-tax-using-the-Tax-calculator>) | official-vendor | 10-179 |
| [gstcouncil.gov.in · GST Council-hosted decision references 17 September integrated tax rate notification effective 22 September](<https://gstcouncil.gov.in/sites/default/files/AAR/tarwani_soap_industries.pdf>) | primary | 10-180, 10-347 |
| [care.margcompusoft.com · Marg ERP instructions give September effective date](<https://care.margcompusoft.com/margerp/gstr-setting/185726/1/how-to-update-gst-tax-rate-of-all-items-in-marg-erp-software>) | official-vendor | 10-181, 10-182, 10-183, 10-184 |
| [www.icici.bank.in · ICICI advertises account balance and statements](<https://www.icici.bank.in/personal-banking/blogs/accounts/current-account/api-banking-icici>) | official-vendor | 10-200 |
| [developer.hdfc.bank.in · HDFC aggregator product takes ERP payment initiation](<https://developer.hdfc.bank.in/corporate-aggregator-payment-v1>) | official-vendor | 10-201 |
| [www.axis.bank.in · Axis NEO Connect promotes transaction banking APIs](<https://www.axis.bank.in/corporate/neo-by-axis-bank/neo-connect>) | official-vendor | 10-202 |
| [www.idfcfirst.bank.in · IDFC FIRST offers API testing](<https://www.idfcfirst.bank.in/wholesale-banking/cms/channels/api-host>) | official-vendor | 10-203 |
| [www.kotak.bank.in · Kotak NetIT links ERP by host-to-host](<https://www.kotak.bank.in/en/corporate/cash-management-services/digital-payments/h2h-payments.html>) | official-vendor | 10-204 |
| [yonobusiness.sbi.bank.in · SBI Yono Business supports direct or checker paths](<https://yonobusiness.sbi.bank.in/assets/Whatsnew/Whats-new.html>) | official-vendor | 10-205, 10-206 |
| [docs.enterprise-connected-banking.open.money · OPEN batch payout initiation needs OTP submit](<https://docs.enterprise-connected-banking.open.money/reference/fund-transfer-initiate-single-bulk>) | official-vendor | 10-207 |
| [www.rbi.org.in · RBI describes factoring unit as a TReDS invoice representation](<https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138>) | primary | 10-208 |
| [rbi.org.in · TReDS directions paragraph 20 excludes seller recourse](<https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13526>) | primary | 10-209, 10-210 |
| [rbi.org.in · Digital Lending paragraph 13(iv) requires RE to ensure India storage](<https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12848&Mode=0>) | primary | 10-211, 10-212 |
| [www.sebi.gov.in · SEBI circular section 67 includes cloud framework](<https://www.sebi.gov.in/sebi_data/attachdocs/jun-2025/1750158789381.pdf>) | primary | 10-213, 10-284, 10-285 |
| [docs.ewaybillgst.gov.in · EWB generation limited by document age](<https://docs.ewaybillgst.gov.in/apidocs/release-notes.html>) | primary | 10-214, 10-215, 10-216, 10-217, 10-218, 10-276, 10-277, 10-278, 10-298, 10-330, 10-331 |
| [tinpan.proteantech.in · Protean offers software-based PAN verification](<https://tinpan.proteantech.in/faqs/online-pan-verification/faq-pan-verify-general.html>) | official-vendor | 10-219 |
| [portal.esic.gov.in · ESIC consolidated contribution accepts spreadsheet across subcodes](<https://portal.esic.gov.in/InsuranceGlobalWebV4/ESICInsurancePortal/Documents/consolidated_mc_%26_edit_mc_helpfile.pdf>) | primary | 10-220 |
| [einvoice6.gst.gov.in · IRIS GSTIN details include address, registration date and type](<https://einvoice6.gst.gov.in/content/kb/get-gstin-details/>) | official-vendor | 10-221, 10-222 |
| [einvoice6.gst.gov.in · IRIS core APIs are free subject to onboarding](<https://einvoice6.gst.gov.in/content/e-invoice-apis-for-solution-providers/>) | official-vendor | 10-223, 10-224 |
| [aws.amazon.com · AWS describes symmetric customer managed key per tenant across services](<https://aws.amazon.com/blogs/architecture/simplify-multi-tenant-encryption-with-a-cost-conscious-aws-kms-key-strategy/>) | official-vendor | 10-225 |
| [developer.salesforce.com · Salesforce addresses custom objects and fields by fullName](<https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-metadata.html>) | official-vendor | 10-226 |
| [www.servicenow.com · ServiceNow recommends staging tests](<https://www.servicenow.com/docs/r/zurich/application-development/system-update-sets/update-set-create-test-move-custom.html?contentId=ylUzT1on6uQXkQU~~J5eOw>) | official-vendor | 10-227, 10-228 |
| [help.tallysolutions.com · Tally integration requires loaded company](<https://help.tallysolutions.com/pre-requisites-for-integrations/>) | official-vendor | 10-229 |
| [help.tallysolutions.com · Tally Connector example sends XML to local port 9000](<https://help.tallysolutions.com/developer-reference/tally-prime-developer-tools/tally-connector/>) | official-vendor | 10-230, 10-305 |
| [tallysolutions.com · Tally rate-change guide displays September 22 update](<https://tallysolutions.com/gst/gst-rate-change-how-to-update-gst-rates-in-tallyprime/%3Fsrsltid%3DAfmBOooDIaCEkiW1oJE9-XYSgvnFVTIJhwJuSpWj_Is7djDSJLQjWi80>) | official-vendor | 10-231, 10-232 |
| [busy.in · BUSY documents Excel report export](<https://busy.in/faqs/how-do-i-importexport-data-from-excel-or-other-programs-into-busy-answerid-52182/>) | official-vendor | 10-233 |
| [busy.in · BUSY download lists a versioned 21 release](<https://busy.in/download/>) | official-vendor | 10-234 |
| [upload.indiacode.nic.in · Original rule 3(5) requires India servers for backups even if books abroad](<https://upload.indiacode.nic.in/showfile?actid=AC_CEN_22_29_00008_201318_1517807327856&filename=OCR27.03.2014.pdf&type=rule>) | primary | 10-235, 10-236, 10-237, 10-378 |
| [upload.indiacode.nic.in · Companies Act 128(5) generally covers at least eight preceding financial years](<https://upload.indiacode.nic.in/showfile?actid=AC_CG_61_1375_00003_00003_1594717497353&filename=the_companies_act%2C_2013_no._18_of_2013_date_29.08.2013.pdf&type=actfile>) | primary | 10-238, 10-239, 10-321 |
| [docs.cloud.google.com · Google lists Mumbai and Delhi for Workload Manager](<https://docs.cloud.google.com/workload-manager/docs/deploy/locations>) | official-vendor | 10-240 |
| [colocation.yotta.com · Yotta names facilities in Navi Mumbai, NCR and Gujarat](<https://colocation.yotta.com/data-center/>) | official-vendor | 10-241 |
| [stripe.com · Stripe SaaS guidance discusses SOC 2 and ISO 27001](<https://stripe.com/resources/more/saas-compliance-requirements-and-how-companies-meet-them>) | official-vendor | 10-242 |
| [www.incometax.gov.in · e-filing DSC FAQ identifies principal contact for nonindividuals](<https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/register-digital-signature-certificate?mobile-app=1>) | primary | 10-243 |
| [www.npci.org.in · NACH supports frequent interbank debit and credit batches](<https://www.npci.org.in/uploads/Product_Booklet_5_f2e22ecd58.pdf>) | primary | 10-244 |
| [www.npci.org.in · Bharat BillPay B2B launch identifies MyJio, Arzooo and Axis BOU](<https://www.npci.org.in/PDF/npci/press-releases/2023/NBBL-Press-Release-NPCI-Bharat-BillPay-Forays-into-B2B-Category-Offers-Payments-and-Collections-for-Businesses.pdf>) | primary | 10-245, 10-246, 10-247 |
| [www.npci.org.in · OC209 raises UPI 123Pay per transaction to ₹10,000](<https://www.npci.org.in/uploads/UPI_OC_NO_209_FY_24_25_Guidelines_on_UPI_features_for_UPI_123_Pay_028aef71ad.pdf>) | primary | 10-248, 10-249 |
| [www.npci.org.in · UPI AutoPay uses recurring mandates](<https://www.npci.org.in/PDF/npci/digital-press-kit/UPI-AutoPay-Brand-Guidelines.pdf>) | primary | 10-250 |
| [rbi.org.in · UPI can draw a sanctioned credit line](<https://rbi.org.in/Scripts/NotificationUser.aspx/www.mastercirculars.rbi.org.in/Scripts/NotificationUser.aspx?Id=13808&Mode=0>) | primary | 10-251, 10-252, 10-253 |
| [sahamati.org.in · Sahamati reports 130+ connected FIPs on mapping page](<https://sahamati.org.in/fip-aa-mapping/>) | community | 10-254, 10-255 |
| [www.zoho.com · Zoho US help lists statement interchange formats](<https://www.zoho.com/us/books/help/banking/add-transactions.html>) | official-vendor | 10-256 |
| [care.margcompusoft.com · Marg guides sale bill export to Excel or PDF](<https://care.margcompusoft.com/margerp/billing/15819/1/how-to-export-single-sale-bill-in-excel-pdf-format-in-marg-erp-software>) | official-vendor | 10-257 |
| [epfindia.gov.in · Archived EPFO ECR uses hash-tilde-hash delimiters](<https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/ECR_ForEmployers_FileStructure--OLD.pdf>) | primary | 10-258 |
| [einvoice6.gst.gov.in · IRIS core APIs require authentication token](<https://einvoice6.gst.gov.in/content/kb/overview-of-core-apis/>) | official-vendor | 10-259 |
| [gstzen.in · GSTZen annual validator list pairs rupees with API-call bundles](<https://gstzen.in/gst-validator-api-pricing-details>) | official-vendor | 10-260, 10-261 |
| [tutorial.gst.gov.in · GSTN IRP matrix is a dated 2023 snapshot](<https://tutorial.gst.gov.in/downloads/news/e-invoice_api_integration_guide_irps.pdf>) | primary | 10-262, 10-263, 10-264, 10-265, 10-266, 10-267, 10-268, 10-269, 10-332 |
| [gstn.org.in · GSP e-invoicing route uses provider client credentials](<https://gstn.org.in/assets/mainDashboard/Pdf/GST%20e-invoice%20System%20-%20FAQs%20-%20Version%201.4%20Dt.%2030-3-2021.pdf>) | primary | 10-270 |
| [einvoice6.gst.gov.in · IRIS production core requests use client ID and secret](<https://einvoice6.gst.gov.in/content/kb/api-credentials/>) | official-vendor | 10-271 |
| [www.incometax.gov.in · Bulk PAN/TAN is for external agencies](<https://www.incometax.gov.in/iec/foportal/help/how-to-verify-bulk-pan-tan>) | primary | 10-272, 10-273, 10-274, 10-275 |
| [tutorial.gst.gov.in · GSTR-1 reports SEZ with flag in B2B section](<https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm>) | primary | 10-279 |
| [developer.salesforce.com · Salesforce CLI supports metadata retrieval and deployment](<https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-develop-any-org.html>) | official-vendor | 10-280 |
| [docs.oracle.com · NetSuite warns against treating SuiteTax enablement as reversible](<https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1513063459.html>) | official-vendor | 10-281 |
| [aws.amazon.com · AWS publishes Intuit commerce Aurora MySQL migration account](<https://aws.amazon.com/rds/aurora/customers/>) | official-vendor | 10-282 |
| [www.zoho.com · Zoho Analytics describes engine RLS with sandboxing](<https://www.zoho.com/analytics/embedded-analytics-architecture.html>) | official-vendor | 10-283 |
| [www.meity.gov.in · DPDP section 16 permits country restrictions by notification](<https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf>) | primary | 10-287, 10-288, 10-289, 10-290, 10-291, 10-324 |
| [docs.ewaybillgst.gov.in · EWB prerequisites reference approximate monthly volume per GSTIN](<https://docs.ewaybillgst.gov.in/apidocs/pre-requisites.html>) | primary | 10-293, 10-294, 10-295 |
| [www.icegate.gov.in · ICEGATE portal advertises API integration](<https://www.icegate.gov.in/>) | primary | 10-296 |
| [www.icegate.gov.in · ICEGATE lists DSC maintenance guidance](<https://www.icegate.gov.in/icegate-services/registration>) | primary | 10-297 |
| [docs.frappe.io · ERPNext supports multi-level workflow approvals](<https://docs.frappe.io/erpnext/user/manual/en/workflows>) | official-vendor | 10-300 |
| [developer.avalara.com · Avalara permits alternative tax calculation dates](<https://developer.avalara.com/products/avatax/api/models/CreateMultiDocumentModel/>) | official-vendor | 10-301 |
| [static.developer.intuit.com · QuickBooks production limit by realm and app](<https://static.developer.intuit.com/output_html/qbo/docs/learn/limits-and-throttles.html>) | official-vendor | 10-302 |
| [docs.oracle.com · NetSuite can reserve concurrency by integration](<https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_164095787873.html>) | official-vendor | 10-303 |
| [help.tallysolutions.com · TallyPrime offers XML and JSON export](<https://help.tallysolutions.com/tally-prime/data-exchange-tally-prime/export-data-in-tally/>) | official-vendor | 10-304 |
| [help.tallysolutions.com · Tally 7.2 release date](<https://help.tallysolutions.com/release-notes-tallyprime-7-2/>) | official-vendor | 10-307, 10-308, 10-309, 10-310, 10-311 |
| [download2.busy.in · BUSY 21 records statutory release 273](<https://download2.busy.in/Busy21/StatutoryUpdatesBusy21v14.1.pdf>) | official-vendor | 10-312, 10-313, 10-314, 10-315, 10-316, 10-317, 10-318, 10-366, 10-382 |
| [www.mca.gov.in · MCA V3 notice directs vendors to latest XBRL schema](<https://www.mca.gov.in/content/mca/global/en/home.html>) | primary | 10-333 |
| [udyamregistration.gov.in · Udyam describes registration as free and paperless](<https://udyamregistration.gov.in/>) | primary | 10-334 |
| [tinpan.proteantech.in · Protean notes new PAN application forms](<https://tinpan.proteantech.in/services/pan/pan-index.html>) | official-vendor | 10-335 |
| [www.rxil.in · RXIL presents a TReDS platform](<https://www.rxil.in/>) | official-vendor | 10-336 |
| [www.invoicemart.com · Invoicemart operates a TReDS platform](<https://www.invoicemart.com/about-us/overview>) | official-vendor | 10-337 |
| [developer.xero.com · Xero describes daily API limits by app plan](<https://developer.xero.com/faq>) | official-vendor | 10-338 |
| [docs.ewaybillgst.gov.in · EWB announcement states wider numbers](<https://docs.ewaybillgst.gov.in/apidocs/announcements.html>) | primary | 10-350 |
| [docs.cleartax.in · Clear documents a GST GSP sandbox hostname](<https://docs.cleartax.in/cleartax-docs/gst-gsp-api/gst-gsp-api-reference>) | official-vendor | 10-355, 10-356, 10-357, 10-372, 10-373 |
| [docs.cleartax.in · Clear e-invoice onboarding includes Through GSP selection](<https://docs.cleartax.in/cleartax-docs/e-invoicing-gsp-api/getting-started-with-einv-gsp-api/how-to-register-einv-gsp-on-irp>) | official-vendor | 10-358, 10-359, 10-383 |
| [einvoice6.gst.gov.in · IRIS identifies itself as an authorised GST Suvidha Provider](<https://einvoice6.gst.gov.in/content/about-us/>) | official-vendor | 10-360 |
| [docs.cleartax.in · Clear Finance Cloud token endpoint has per-secret daily cap](<https://docs.cleartax.in/cleartax-docs/clear-finance-cloud/cfc-api-reference/generate-access-token-api>) | official-vendor | 10-361, 10-362 |
| [cca.gov.in · CCA describes eSign via e-KYC](<https://cca.gov.in/eSign.html>) | primary | 10-363 |
| [docs.setu.co · Setu GST verification uses two client headers](<https://docs.setu.co/data/gst/quickstart>) | official-vendor | 10-364, 10-365 |
| [docs.cleartax.in · Clear identifies an obsolete GST upload reference](<https://docs.cleartax.in/cleartax-docs/gst-api-1/gst-api-reference/file-upload-api-reference>) | official-vendor | 10-371 |
