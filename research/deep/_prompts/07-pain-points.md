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
A. research/deep/07-pain-points.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/07-pain-points.jsonl, one JSON object per line, fields: id ("07-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 100 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
Validated pain points of Indian SMEs, accountants and chartered accountants with their accounting, billing and compliance software and processes. Evidence only: real user statements, reviews, forum threads, surveys and reports.

Where to look: Google Play and App Store reviews (Vyapar, Zoho Books, myBillBook, Khatabook, Tally apps, Marg, Busy), G2, Capterra, SoftwareSuggest, Techjockey, Trustpilot, Reddit (r/IndiaTax, r/CharteredAccountants, r/StartUpIndia, r/smallbusinessindia, r/IndianStartups, r/developersIndia), Quora, CAclubindia and TaxGuru forums, Tally and Zoho community forums, GSTN grievance discussions, X/Twitter and LinkedIn posts by CAs, YouTube comment sections where accessible, published surveys and reports on MSME digitisation and compliance burden (for example from ICAI, industry bodies, consulting firms, NASSCOM, RBI, SIDBI, CRISIL, Bain, Redseer, Zinnov, the Economic Survey).

Key questions
- What do users complain about most, by product (TallyPrime, Zoho Books, Marg, Busy, Vyapar, myBillBook and others)? Quote them.
- Pain points by persona: business owner, in-house accountant, external CA or bookkeeper serving many clients, branch or store manager, finance head of a multi-entity group, startup founder dealing with investors and due diligence.
- Pain points by workflow: data entry and bill capture, bank reconciliation, GST return preparation and GSTR-2B/IMS matching, vendor non-compliance and lost ITC, e-invoice and e-way bill failures, TDS compliance, payment follow-up and receivables, month-end close, multi-branch consolidation, inter-branch reconciliation, audit and CA collaboration, data migration between products, backups and data loss, licence and pricing complaints, mobile and remote access, multi-user conflicts, performance at scale, customisation (TDL and the like), integrations and API limits, support quality.
- Pain caused by regulatory change itself: specific episodes (for example the e-invoice threshold reductions, the 30-day rule, GSTR-3B locking, the audit-trail mandate, GST 2.0 rate change in September 2025, the Income-tax Act 2025 section renumbering, labour codes) and how users and vendors struggled.
- What users say they wish existed; what they praise and would not give up (speed of keyboard entry in Tally, simplicity of Vyapar, and so on).
- Evidence on AI features in accounting tools: adoption, trust, complaints.
- Quantitative data: number of MSMEs, GST registrants, e-invoice-eligible taxpayers, accounting software penetration, share using Tally, share still on paper or spreadsheets, CA-to-client ratios, typical compliance cost and time.

Topic-specific tables (mandatory): (1) pain-point ledger of at least 80 distinct pain points: ID, statement, persona, workflow, products named, number of independent pieces of evidence found, 2 to 3 evidence URLs with verbatim quotes, severity (blocker, major, minor), and the product capability that would remove it; (2) ranked top 25 by evidence count and severity; (3) "do not break" list of loved behaviours; (4) market sizing table.
For the claims JSONL, each pain point with its strongest quote is one claim (source_type community is acceptable here).