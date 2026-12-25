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
A. research/deep/03-payroll-labour.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/03-payroll-labour.jsonl, one JSON object per line, fields: id ("03-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 80 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
India payroll and labour-law compliance that the finance side of a business must compute, account for, pay and report, with the full history of change. Scope is payroll accounting and statutory dues, not HR management.

Key questions
- Provident fund: applicability, wage definition and ceiling, employee and employer contribution rates and their split (EPF, EPS, EDLI, admin charges), voluntary contributions, international workers, ECR file format and fields, due dates, interest and damages, any 2025 to 2026 changes (wage ceiling, EPFO 3.0, higher pension).
- ESI: applicability, wage ceiling, rates, contribution periods, returns, due dates.
- Professional tax: for every state that levies it, the current salary slabs, employer registration and payment frequency, and due dates. List the states that do not levy it.
- Labour welfare fund: states, amounts, frequency.
- Gratuity, bonus, leave encashment, notice pay: computation rules, eligibility, ceilings, accounting provisions.
- The four labour codes: exact legal status as of December 2026 (which provisions and which rules, central and state, are in force), the new wage definition and the 50 percent rule with worked treatment, effect on PF, ESI, gratuity and bonus bases, fixed-term employment, full-and-final settlement timelines, overtime, any official FAQs or clarifications.
- Income tax on salary under the Income-tax Act, 2025: section references, old and new regime slabs and rebates for tax year 2026-27, standard deduction, perquisite valuation rules, HRA, employer NPS, the forms replacing Form 16, 12BB, 12BA and 24Q, monthly TDS computation method, treatment of arrears and of previous-employer income.
- Minimum wages (structure by state, zone, skill; revision cadence; the national floor wage), Shops and Establishment basics that affect pay.
- Payroll accounting entries: salary accrual, employer contributions, statutory payables, payment, reimbursements, loans and advances, provisions for gratuity and leave, variable pay accruals, contractor versus employee payments, cost allocation of salaries to branches, departments and projects.
- Statutory payment channels and file formats (EPFO, ESIC, state PT portals, income-tax challan), and what leading payroll products (Zoho Payroll, greytHR, Keka, RazorpayX Payroll, TallyPrime payroll) automate.

Topic-specific tables (mandatory): (1) statutory component table: component, legal basis, wage base, rates, ceilings, due date, return, penalty; (2) state-wise professional tax and labour welfare fund table; (3) CHANGE HISTORY 2014 to 2026, at least 40 rows, with change type and software impact, followed by frequency counts.