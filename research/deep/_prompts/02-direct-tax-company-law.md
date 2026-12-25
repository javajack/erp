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
A. research/deep/02-direct-tax-company-law.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/02-direct-tax-company-law.jsonl, one JSON object per line, fields: id ("02-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 90 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
India direct tax and corporate law compliance for businesses: TDS/TCS under the Income-tax Act, 2025, income-tax obligations of a business, Companies Act and LLP Act obligations, MSME payment rules, and the full history of change.

Key questions
- Income-tax Act, 2025 (in force 1 April 2026): structure of TDS and TCS provisions (sections 392, 393, 394 and related), the complete table of payment types with rate, threshold, payer and payee conditions, and the mapping from each old 1961 Act section (192, 193, 194, 194A, 194C, 194H, 194I, 194IA/IB, 194J, 194M, 194N, 194O, 194Q, 194R, 194S, 194T, 195, 206C and its sub-sections) to the new reference. Transition rules for transactions spanning 31 March 2026.
- New Income-tax Rules and forms: new form numbers replacing 16, 16A, 24Q, 26Q, 27Q, 27EQ, 26AS, 15G/15H, 13, 3CA/3CB/3CD, 12BB and the challan; quarterly return due dates; certificate due dates; higher-rate rules for missing or inoperative PAN; lower-deduction certificates; interest and late fees.
- TCS changes from the 2025 and 2026 Finance Acts.
- Business income compliance an accounting system must support: tax year concept, advance tax instalments, presumptive taxation limits, tax audit thresholds and report contents, cash transaction limits (receipts and payments), depreciation under the tax law (blocks and rates), MSME payment disallowance and where it now sits in the 2025 Act, statement of financial transactions.
- Companies Act, 2013: books of account (section 128, Rule 3 including audit trail and India-located daily backup), retention period, Schedule III divisions and mandatory disclosures (ageing schedules, ratios, MSME dues, rounding), Schedule II depreciation, annual filings (AOC-4, MGT-7/7A, ADT-1, DPT-3, MSME-1, DIR-3 KYC, PAS-6, BEN-2 and others) with due dates and applicability, CARO 2020 clauses that need data from the accounting system, small company and startup relaxations, any 2025 to 2026 MCA V3 form changes.
- LLP Act filings (Form 8, Form 11) and audit thresholds; partnership and proprietorship obligations.
- Applicability of accounting standards: Ind AS versus AS thresholds, and the ICAI framework and financial statement formats for non-corporate entities and LLPs.
- MSMED Act: classification limits (including the 2025 revision), section 15 and 16 payment and interest rules, Udyam verification, MSME-1 reporting, TReDS mandate thresholds.
- A compliance calendar by entity type (private limited startup, LLP, partnership, proprietorship) for a full year, month by month.

Topic-specific table (mandatory): CHANGE HISTORY 2015 to 2026, at least 60 rows: date effective, legal reference, what changed, change type (rate, threshold, new-form, form-field, deadline, process-or-portal, new-concept, withdrawal, renumbering, penalty), software impact. Follow with frequency counts by type and year.