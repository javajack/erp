CONTEXT
We are writing a verified specification for an AI-first, API- and MCP-driven business platform for Indian SMEs. Scope was widened on 26 December 2026: beyond the accounting and finance core it now covers HR and payroll, inventory management and deep GST integration. Earlier research (ten topics, ledgers 01 to 12 under research/deep/claims/) already covers GST law, direct tax, payroll and labour law, accounting rules, competitors in accounting, pain points in accounting, and platform design; read the relevant earlier ledger first and do not repeat it. Today is 26 December 2026. India first.

YOUR JOB
Deep web research on the topic below, written to files. Nothing may be guessed. The research will be machine-checked (a script fetches each source and searches for each quote) and independently audited.

RULES
1. Every factual claim must come from a page you actually opened in this session. Prefer primary or official sources (government portals, API specifications and sandbox documentation, gazette notifications, official vendor documentation, help centres and pricing pages, the project's own issue tracker). Use secondary sources only when the primary is unreachable, and label them.
2. For every claim record: source URL, a VERBATIM contiguous quote of 15 to 60 words copied exactly from the page text that carries EVERY number, date, name and condition stated in the claim, the effective date where one applies, and your confidence. If one quote cannot carry the whole claim, narrow the claim or split it.
3. If you cannot verify something, write UNVERIFIED and say what you tried. Never fill gaps from memory. If sources conflict, record both and say which is more authoritative and why.
4. Be exhaustive and specific: error codes, field names, limits, tolerances, time windows, version numbers, prices, edge cases. Prefer tables to prose. Long is fine; shallow is not.
5. State what is true as of December 2026 and list separately anything announced to take effect in 2027.
6. Do not copy more than the short quotes. Write findings in your own words.

DELIVERABLES
A. research/deep/13-gst-integration-field-issues.md with sections in order: Summary (15 bullets or fewer) / Findings (organised by the key questions) / the topic-specific tables requested / Conflicts and unknowns / Product requirements derived (each tagged MUST, SHOULD or COULD, citing claim IDs) / Sources.
B. research/deep/claims/13-gst-integration-field-issues.jsonl, one JSON object per line: id ("13-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote, confidence (high | medium | low), category. At least 120 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3) and every quote is 15 to 60 words.
- Re-open at least 15 randomly chosen claim URLs and confirm each quote is on the page and carries its claim; fix or drop any that do not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/13-gst-integration-field-issues.md and research/deep/claims/13-gst-integration-field-issues.jsonl. Reply with ONLY the JSON verdict.

TOPIC
Real-world GST system integration: how software actually talks to the government systems, where it breaks, and the workarounds practitioners use.

Where to look: einv-apisandbox.nic.in (e-invoice API specifications, schema, validations, error code lists, release notes), docs.ewaybillgst.gov.in and ewaybillgst.gov.in (e-way bill API, validations, error codes, FAQs), developer.gst.gov.in and gst.gov.in advisories, tutorial.gst.gov.in, services.gst.gov.in help, gstn.org.in, GSP and ASP documentation (ClearTax, Masters India, IRIS, Adaequare, Cygnet, Tally, Zoho), the GitHub issue tracker and pull requests of resilient-tech/india-compliance (github.com/resilient-tech/india-compliance/issues), discuss.frappe.io, Tally and Zoho community forums, CAclubindia and TaxGuru for practitioner accounts.

Key questions
- Access model: how a business or a software vendor gets API access for e-invoice, e-way bill and returns (direct, through a GSP, through an ASP); eligibility, onboarding, credentials, IP whitelisting, sandbox versus production, costs.
- Authentication and sessions for each system: token lifetimes, encryption (app key, session key, public keys and their rotation), OTP flows for return APIs, what expires when, rate limits and throttling, timeouts, retry and idempotency behaviour, duplicate request handling.
- E-invoice: schema version in force and announced changes, mandatory versus optional fields, every validation that commonly fails with its error code and meaning, value tolerances and rounding rules, duplicate IRN behaviour, cancellation rules, the 30-day reporting window and who it applies to, B2C dynamic QR, exports and SEZ specifics, reverse-charge and self-invoice reporting from January 2027, linking e-way bill generation to IRN, multiple IRPs and their differences.
- E-way bill: generation, Part A and Part B, vehicle and transporter updates, consolidated e-way bills, validity and distance rules, extension, cancellation and rejection windows, blocking for non-filers, PIN-to-PIN distance validation, value thresholds, error codes that commonly occur, two-factor authentication, the newer portal(s), changes announced.
- Returns APIs: GSTR-1 and the invoice furnishing facility (sections, HSN summary split, document series table, amendments, e-invoice auto-population and conflicts with books), GSTR-1A, GSTR-2A and 2B download (generation date, regeneration), the Invoice Management System (actions, pending limits, deemed acceptance, credit note handling, recomputation), GSTR-3B (auto-population, locking of tables, ITC reversal and reclaim ledger, reverse-charge ledger, negative liability), GSTR-9 and 9C, ITC-04, return filing through API with EVC or DSC, file size and batch limits, asynchronous status polling.
- Public and verification APIs: GSTIN search, return filing status, HSN search, e-invoice enablement status, PAN-based lookups; who may call them and limits.
- Recurring failure patterns reported by users and developers: mismatches between e-invoice and GSTR-1, rounding differences, place-of-supply and state code errors, PIN code master lag, HSN length rules by turnover, UQC mapping, document number format rules, back-dated documents, credit and debit note linking, amendments after filing, portal downtime around due dates. For each: symptom, cause, fix or workaround, source.
- What mature integrations do that naive ones miss: queues and retries, storing signed payloads and acknowledgements, reconciliation jobs, fallbacks, audit logs, per-GSTIN credential isolation.

Topic-specific tables (mandatory): (1) error-code catalogue for e-invoice and e-way bill with at least 80 codes: code, system, meaning, typical cause, fix; (2) limits and windows table: every time window, size limit, rate limit, tolerance and threshold with its source; (3) field-issue ledger of at least 60 distinct integration problems reported in the wild: ID, system, symptom, cause, workaround, evidence URL and quote; (4) change log of API and schema changes from 2024 to announced 2027 items.