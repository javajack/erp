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
A. research/deep/04-accounting-rules-coa.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/04-accounting-rules-coa.jsonl, one JSON object per line, fields: id ("04-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 90 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
Accounting rules and charts of accounts for every common Indian entity type and SME industry: what a rules-driven posting engine and a chart-of-accounts template library must contain.

Key questions
- Entity types and how their books differ: sole proprietorship, HUF, partnership firm, LLP, private limited, one person company, public limited, section 8 company, trust and society (including fund accounting), co-operative society, branch or liaison office of a foreign company. Capital, drawings, partner current accounts, reserves, appropriations, remuneration and interest to partners.
- Chart-of-accounts structures in use: the default groups and ledgers shipped by TallyPrime (all predefined groups), Zoho Books India, Busy, Marg, Vyapar, ERPNext India and Odoo India localisation; Schedule III Division I and II line items; ICAI formats for non-corporate entities. Produce a consolidated master chart of accounts (group, sub-group, typical ledgers, account type, normal balance, Schedule III mapping) of at least 150 lines.
- Industry overlays to the chart of accounts and their special accounts: trading/wholesale, retail chain, pharmacy, manufacturing (including cost and WIP accounts), job work, services and consulting, IT/SaaS startup (deferred revenue, ESOP, capitalised development), hotels (Uniform System of Accounts for the Lodging Industry departments), restaurants and cloud kitchens (aggregator commissions), franchise (franchisor and franchisee), construction and real estate (percentage of completion, retention), transport and logistics, healthcare clinics and hospitals, education, NGOs, agri-trading and commission agents, jewellery, e-commerce sellers (marketplace settlements), professionals (CA, doctors, lawyers).
- Voucher and document types and their posting rules: for each of at least 60 business events give the journal entry pattern (debit and credit accounts, tax lines, timing), covering sales, purchases, returns, advances, GST under forward and reverse charge, ITC reversal, TDS deducted and suffered, TCS, round-off, discounts, bad debts, bank and cash, cheques and PDCs, loans and EMIs, interest, fixed assets (purchase, capitalisation, depreciation, sale, CWIP), prepaid and accruals, provisions, payroll and statutory dues, reimbursements and expense claims, petty cash, foreign currency and revaluation, inter-branch and inter-company, dividends, share capital and securities premium, ESOP, deferred revenue and revenue recognition, grants, leases, inventory valuation journals from an external stock system, year-end closing and opening entries.
- Accounting standards that drive posting logic: AS versus Ind AS differences that matter to an SME system (revenue, leases, PPE, inventories, forex, borrowing costs, provisions, deferred tax), with the specific standard numbers; ICAI guidance notes relevant to SMEs.
- Accounting configuration rules found in existing products: bill-wise details, cost centres and categories, multi-currency, interest calculation, budgets, scenarios, voucher numbering methods, period locking, year-end process, opening balance handling, bank reconciliation rules.
- Cash basis versus accrual basis, and the tax rules on which entities may use which.

Topic-specific tables (mandatory): (1) the master chart of accounts; (2) industry overlay table; (3) the posting-rule catalogue of at least 60 events.