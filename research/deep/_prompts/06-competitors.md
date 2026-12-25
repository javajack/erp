CONTEXT
We are specifying an AI-first, API- and MCP-driven accounting and finance platform for Indian SMEs and startups. It is NOT a full ERP: inventory and operational modules are out of scope except for their accounting interfaces. It must serve single-owner shops up to multi-company, multi-branch, multi-GSTIN organisations (franchises, hotel groups, retail chains, pharmacy chains, factories, trading and services firms). Competitors to beat: TallyPrime, Zoho Books, Marg, Busy, Vyapar. Today is 26 December 2026. India first, but the design must generalise.

YOUR JOB
Deep web research on the topic below, written to files. Nothing may be guessed. The research will be machine-checked and independently audited.

RULES
1. Every factual claim must come from a page you actually opened in this session. Prefer primary or official sources (gazette notifications, cbic.gov.in, gst.gov.in, gstcouncil.gov.in, incometax.gov.in / incometaxindia.gov.in, mca.gov.in, epfindia.gov.in, esic.gov.in, labour.gov.in, rbi.org.in, npci.org.in, icai.org, official vendor documentation and pricing pages, official specs and standards). Use secondary sources only when the primary is unreachable, and label them.
2. For every claim record: source URL, a short VERBATIM quote (30 words or fewer) copied exactly from the page text, the effective date, and your confidence.
3. If you cannot verify something, write UNVERIFIED and say what you tried. Never fill gaps from memory. If sources conflict, record both and say which is more authoritative and why.
4. Be exhaustive and specific: numbers, thresholds, rates, field names, form numbers, section numbers, dates, edge cases. Prefer tables to prose. Long is fine; shallow is not.
5. State what is true as of December 2026, and separately list anything already announced to take effect in 2027.

DELIVERABLES (create the directories if missing)
A. research/deep/06-competitors.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/06-competitors.jsonl, one JSON object per line, fields: id ("06-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 100 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
Feature teardown of accounting and finance software used by Indian SMEs, from official documentation, help centres, pricing pages, API docs and release notes.

Products (cover every one): TallyPrime (including TallyPrime Server, Tally on cloud, release 5.x and 6.x features), Zoho Books India (all plans, plus Zoho Payroll, Expense and Inventory integration points), Marg ERP 9+ and Marg Books, Busy (Basic, Standard, Enterprise, Busy Online), Vyapar, myBillBook, Khatabook, RealBooks, Giddh, ProfitBooks, Refrens, Swipe, Zoho Invoice, QuickBooks (note its India exit), Xero (as a global reference), Odoo Accounting with the India localisation, ERPNext with the India Compliance app, SAP Business One India localisation, Microsoft Dynamics 365 Business Central India localisation, and compliance tools ClearTax and Suvit.

Key questions for each product
- Target segment, deployment (desktop, cloud, mobile, offline), pricing by plan in INR as shown on the official page today, user and company limits.
- Accounting core: chart of accounts, voucher types, bill-wise outstanding, cost centres, multi-currency, budgets, bank reconciliation and bank feeds, fixed assets, interest calculation, period locks, audit trail or edit log.
- Multi-company, multi-branch, multi-GSTIN, multi-location, consolidation, inter-branch, user roles and approvals.
- India compliance: GST invoicing, e-invoice, e-way bill, GSTR-1/3B/2B reconciliation, IMS, GSTR-9, TDS/TCS, payroll statutory, audit trail, Schedule III reports, MSME tracking.
- Banking and payments: connected banking partners, UPI, payment links, vendor payouts.
- Integrations and openness: public API (REST, auth method, rate limits, webhooks), marketplace, Tally XML/ODBC/TDL, import and export formats, any MCP server or AI agent interface.
- AI features shipped as of December 2026 (assistants, auto-categorisation, OCR bill capture, natural-language reports, agents) with dates.
- Known limits stated in official docs (transaction caps, user caps, features absent in lower plans).

Topic-specific tables (mandatory): (1) a feature matrix with products as columns and at least 70 feature rows, each cell Yes / No / Partial / Not documented, with the source; (2) pricing table; (3) API and openness table; (4) AI feature table; (5) "table stakes" list: features present in at least 4 of the 5 main Indian products (Tally, Zoho Books, Marg, Busy, Vyapar); (6) "gaps" list: capabilities none or only one of the five documents.