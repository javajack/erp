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
A. research/deep/08-sme-usecases.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/08-sme-usecases.jsonl, one JSON object per line, fields: id ("08-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 80 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
The common kinds of SME and startup businesses in India and the finance and accounting use cases each one has, so a platform can prioritise a core that serves most of them.

Key questions
- What SMEs exist: counts and shares by sector and size from Udyam registration data, the MSME Annual Report, GSTN statistics, NSS and ASUSE surveys, Economic Census, MCA company and LLP statistics, DPIIT startup data. Entity-type mix (proprietorship, partnership, LLP, company). State distribution. How many have multiple GSTINs or branches where data exists.
- For each of these business types describe the finance workflows, documents, special accounting needs, typical systems they already run for operations, and how accounting receives data from them: kirana and general retail; retail chains and franchise stores; pharmacies and pharma distributors; wholesale traders and distributors (FMCG, electronics, hardware, textiles, agri-commodities); manufacturers (discrete, process, job work); hotels, resorts and homestays; restaurants, QSR chains and cloud kitchens; salons, gyms and clinics; hospitals and diagnostic labs; schools and coaching centres; IT services and SaaS startups; D2C and marketplace sellers; professional firms (CA, law, architecture, consulting); contractors and real estate developers; transporters and logistics; travel agents; exporters and importers; NGOs and trusts; commission agents and brokers; jewellers; petrol pumps; agencies and freelancers.
- For each: revenue model and billing pattern (B2B credit, B2C cash and UPI, subscriptions, advances, milestones, commission, settlements from aggregators and marketplaces), cost structure, working-capital pattern, common statutory touchpoints beyond GST and TDS, and what the owner wants to see weekly.
- The universal finance processes and their steps, using a recognised process framework (APQC Process Classification Framework finance category, and comparable frameworks): invoice to cash, procure to pay, expense management, bank and cash management, payroll accounting, fixed assets, tax and compliance, period close, reporting and analysis, budgeting and forecasting, treasury and borrowing, audit support, investor and lender reporting.
- Startup-specific finance needs: fundraising accounting (SAFE, CCPS, convertible notes, valuation reports), ESOP accounting, cap-table links, due-diligence data rooms, MIS for investors, burn and runway, FEMA filings for foreign investment (FC-GPR, FLA), Startup India tax benefits, R&D capitalisation, revenue recognition for SaaS.
- Borrowing and lender reporting common to SMEs: cash credit and overdraft, stock and book-debt statements, term loans, CGTMSE, TReDS, invoice discounting, GST-based lending, account aggregator data.
- Interfaces: the operational systems each sector uses in India (named POS, PMS, pharmacy, restaurant, e-commerce, payment gateway and marketplace systems) and the accounting data they emit (daily sales summary, settlement reports, tender-wise collections, tax summaries).

Topic-specific tables (mandatory): (1) business-type catalogue of at least 22 types with the columns above; (2) use-case frequency matrix: finance use cases as rows (at least 60), business types as columns, each cell core / common / rare; (3) the derived "universal core" list: use cases that are core for at least 80 percent of types, and the "sector pack" list for the rest; (4) market statistics table with sources.