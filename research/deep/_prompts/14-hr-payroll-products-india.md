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
A. research/deep/14-hr-payroll-products-india.md with sections in order: Summary (15 bullets or fewer) / Findings (organised by the key questions) / the topic-specific tables requested / Conflicts and unknowns / Product requirements derived (each tagged MUST, SHOULD or COULD, citing claim IDs) / Sources.
B. research/deep/claims/14-hr-payroll-products-india.jsonl, one JSON object per line: id ("14-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote, confidence (high | medium | low), category. At least 120 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3) and every quote is 15 to 60 words.
- Re-open at least 15 randomly chosen claim URLs and confirm each quote is on the page and carries its claim; fix or drop any that do not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/14-hr-payroll-products-india.md and research/deep/claims/14-hr-payroll-products-india.jsonl. Reply with ONLY the JSON verdict.

TOPIC
HR and payroll software used by Indian SMEs: what the leading products do, how they handle Indian statutory compliance, where users struggle, and what a new entrant must match.

Products: Keka, greytHR, Zoho Payroll and Zoho People, RazorpayX Payroll, Darwinbox, HROne, Pocket HRMS, Kredily, factoHR, sumHR, Saral PayPack, Spine HR, TallyPrime payroll, Marg payroll, BUSY payroll, ERPNext HRMS (Frappe HR), Odoo payroll India localisation, plus any other product with strong SME presence you find.

Where to look: official product documentation, help centres, feature and pricing pages, release notes; G2, Capterra, SoftwareSuggest, Techjockey and Play Store reviews; Reddit and practitioner forums; official statutory portals (epfindia.gov.in, esic.gov.in, incometax.gov.in, state professional tax and labour welfare fund sites, labour.gov.in) where a product behaviour depends on a rule. Earlier ledger research/deep/claims/03-payroll-labour.jsonl already holds the statutory rules; cite its claim ids where they apply and add only what is new or was missing.

Key questions
- Employee master and lifecycle: onboarding, documents, probation and confirmation, transfers, promotions, exit, full and final settlement. What fields are India-specific (UAN, ESIC number, PAN, Aadhaar, PRAN, bank and IFSC, tax regime choice)?
- Attendance, shifts, overtime, leave: policies supported (accrual, carry forward, encashment, lapse, sandwich rules, comp-off, holiday calendars by location, week-off rules), biometric and geofenced capture, regularisation, how leave and attendance feed payroll (loss of pay, arrears).
- Payroll calculation as products document it: salary structures and CTC breakup, formula components, proration, arrears and revisions, loans and advances, reimbursements, flexible benefits, variable pay, bonus, gratuity, leave encashment, off-cycle runs, payroll locking and approvals, payslips, bank payment files and payout integrations.
- Statutory handling: PF (wage ceiling, voluntary contributions, international workers, ECR file), ESI (ceiling, contribution periods, monthly return), professional tax by state, labour welfare fund by state, TDS on salary under the Income-tax Act 2025 (regime choice, declarations and proofs, Form numbers in force for 2026-27, quarterly statements), bonus and gratuity, labour-code wage definition changes; which products generate which statutory files and returns and how they keep up with rule changes.
- Accounting integration: how payroll posts to the books (journal structure, cost centres, branches), integrations with Tally, Zoho Books and others.
- Multi-entity and multi-location: several companies, establishments, PF and ESI codes, PT registrations, pay groups.
- Employee self-service, mobile apps, chat or AI assistants, APIs and webhooks, integrations marketplace.
- Pricing and packaging: per-employee prices, minimums, which features sit in which plan.
- Pain points: recurring complaints by product and by workflow with quotes; what users praise.
- Gaps: what no product does well.

Topic-specific tables (mandatory): (1) feature matrix of at least 80 capabilities across the products with a claim id per filled cell; (2) statutory output matrix: which product generates which statutory file or return; (3) pricing table; (4) pain-point ledger of at least 50 items with product, workflow, quote and URL; (5) table-stakes list (capabilities documented by most leading products) and differentiator opportunities.