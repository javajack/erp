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
A. research/deep/05-multi-entity.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/05-multi-entity.jsonl, one JSON object per line, fields: id ("05-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 80 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
Multi-company, multi-branch, multi-GSTIN and franchise accounting: every configuration complexity an Indian accounting platform must handle, and how existing products model it.

Key questions
- Organisational patterns among Indian SMEs and mid-size groups: single entity with many branches in one state; one entity with GSTINs in many states; several legal entities under common ownership; holding and subsidiary structures; LLP plus private limited combinations; franchisor with company-owned and franchised outlets (COCO, COFO, FOCO, FOFO models, with definitions and who books revenue, costs, assets and tax in each); hotel groups (owner, operator, management contract, lease); retail and pharmacy chains with warehouses; factories with depots and job workers; shared service centres; joint ventures.
- Branch accounting theory and practice: dependent versus independent branches, head-office accounts, inter-branch transfers and their reconciliation, goods in transit, branch P&L and balance sheet, allocation of head-office costs, cash and bank per branch, daily sales and cash-up posting from POS or PMS, petty cash and imprest, branch-level budgets.
- Inter-company accounting: due-to and due-from, automatic mirror entries, inter-company invoicing with GST, loans and interest between group companies, management fees, royalty and franchise fees, transfer pricing documentation thresholds in India, related-party disclosures, sections 185, 186 and 188 of the Companies Act.
- Consolidation: Companies Act section 129 and AS 21 or Ind AS 110 requirements and exemptions, elimination entries, minority interest, different year-ends, multi-currency translation, consolidated versus combined statements for owner reporting.
- GST across entities and branches: distinct persons, cross charge, ISD, branch stock transfers, one PAN many GSTINs, GSTIN-level ledgers and returns, centralised versus decentralised registration for services.
- TDS with multiple TANs; PF and ESI sub-codes; professional tax per state; Shops and Establishment per location.
- Configuration dimensions a system must support per entity and per branch: chart of accounts sharing versus override, number series, fiscal year, base currency, tax registrations, bank accounts, approval matrices, period locks, user access scoping, price lists, cost centres and other dimensions, document templates, opening balances, data partitioning, cut-over of a branch into its own company and the reverse.
- How these products model it, from their official documentation: Oracle NetSuite OneWorld (subsidiaries, intercompany framework, elimination), Sage Intacct (entities, dimensions, inter-entity transactions, consolidation), Microsoft Dynamics 365 Business Central (companies, dimensions, intercompany), SAP Business One (branches, multi-company), Odoo (multi-company and branches), ERPNext (company tree, cost centres, accounting dimensions, inter-company journal), Zoho Books (branches, locations, multi-GSTIN, organisations), TallyPrime (multi-company, group company, cost centres, multi-GSTIN from release 3.0), Busy (branch management), Marg (multi-store), Xero and QuickBooks (multi-entity gaps and add-ons). Note the limits each one documents.
- Access control and workflow patterns in multi-entity finance: maker-checker, approval limits by branch and amount, segregation of duties, central versus local payment control.

Topic-specific tables (mandatory): (1) organisation pattern catalogue with at least 15 patterns, each with a small structure description, who is the legal and tax entity, and the accounting consequences; (2) franchise model table (COCO, COFO, FOCO, FOFO) by revenue, cost, asset, GST and royalty treatment; (3) product comparison table of multi-entity capabilities; (4) configuration dimension matrix: setting by level (tenant, group, company, GSTIN, branch, department) with whether it can be inherited or overridden in the products studied.