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
A. research/deep/01-gst.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/01-gst.jsonl, one JSON object per line, fields: id ("01-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 90 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
India GST: complete compliance rules that an accounting platform must implement, plus the full history of change.

Key questions
- Registration model: GSTIN per state, distinct persons, registration types (regular, composition, casual, non-resident, SEZ, ISD, TDS/TCS deductor, UIN), registration thresholds, QRMP eligibility.
- Rate structure as of December 2026 after the 56th GST Council changes: slabs, special rates, compensation cess status, any 2026 Council changes. HSN/SAC digit requirements and GSTR-1 Table 12 HSN reporting rules.
- Place of supply, time of supply, value of supply (including Rule 28 for related and distinct persons), tax on advances.
- Reverse charge: notified categories, self-invoice rules and time limits, payment and ITC, and the e-invoicing for RCM self-invoices announced for 1 January 2027.
- Invoice and document rules (tax invoice fields, bill of supply, credit and debit notes and their time limits and ITC-reversal conditions, receipt/refund/payment vouchers, delivery challans, invoice numbering constraints).
- E-invoicing: threshold history, current schema version and mandatory fields, list of IRPs, API flow (auth, generate IRN, cancel, get by IRN, e-way bill by IRN), 30-day reporting rule, B2C dynamic QR, exempt classes, sandbox, direct API vs GSP route and eligibility.
- E-way bill: thresholds including state-specific intra-state limits, validity, Part A and B, 180-day and 360-day rules, 2FA, 2026 changes and their real status, API.
- Returns: GSTR-1, GSTR-1A, IFF, GSTR-3B (table structure, hard-locking status for liability and for ITC), GSTR-2A/2B, Invoice Management System (actions, deemed acceptance, credit note handling, legal backing), GSTR-9 and 9C, CMP-08 and GSTR-4, GSTR-6 and mandatory ISD, GSTR-7 and 8, ITC-04; due dates, late fee, interest, the three-year filing bar.
- Input tax credit: section 16(2) conditions, 16(4) time limit, 17(5) blocked credits, Rule 36(4) history, Rule 37 and 37A reversals, Rule 42 and 43, Rule 86B, electronic cash, credit and liability ledgers, set-off order, RCM liability/ITC statement, ITC reclaim statement.
- Multi-GSTIN and branch specifics: inter-branch supplies, cross charge versus ISD, stock transfers, e-way bills for transfers.
- Sector points that change accounting: hotels and restaurants (rate rules tied to room tariff or specified premises), pharmacies, retail B2C, job work, franchise royalty and fees, e-commerce operators (sections 9(5) and 52), GST TDS under section 51.
- Exports, SEZ, LUT and refunds at the level an accounting system must record.

Topic-specific table (mandatory): CHANGE HISTORY 2017 to 2026. One row per material change, at least 80 rows: date effective, notification or advisory reference, what changed, change type from this fixed list (rate, threshold, new-form, form-field, deadline, process-or-portal, api-schema, new-concept, withdrawal, penalty), and software impact (which part of an accounting system had to change). Follow it with a frequency count by change type and by year.