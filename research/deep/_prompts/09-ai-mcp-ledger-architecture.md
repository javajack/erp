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
A. research/deep/09-ai-mcp-ledger-architecture.md with these sections in order: Summary (15 bullets or fewer) / Findings (detailed, organised by the key questions below) / the topic-specific tables requested below / Conflicts and unknowns / Product requirements derived (each line tagged MUST, SHOULD or COULD, and citing claim IDs) / Sources.
B. research/deep/claims/09-ai-mcp-ledger-architecture.jsonl, one JSON object per line, fields: id ("09-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote (verbatim, 30 words or fewer, an exact substring of the page text so a script can find it), confidence (high | medium | low), category. Include at least 80 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3).
- Re-open at least 12 randomly chosen claim URLs and confirm each quote is really on the page; fix or downgrade any that are not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/. Reply with ONLY the JSON verdict.

TOPIC
State of the art, as of December 2026, for building an AI-first, agentic, API- and MCP-driven accounting system, and for the ledger architecture underneath it.

Key questions
- Model Context Protocol: current specification version and date, transports, authorisation model (OAuth 2.1, protected resource metadata, dynamic client registration or its successors), tools, resources, prompts, elicitation, structured tool output, tool annotations (read-only, destructive, idempotent hints), sampling, tasks or long-running operations, the registry, MCP Apps or UI extensions, security guidance (confused deputy, token passthrough, prompt injection). What changed in each spec revision. Client support across major assistants and IDEs.
- Existing accounting, finance and payments MCP servers and agent interfaces: Xero, QuickBooks/Intuit, Zoho, Stripe, Ramp, Brex, Mercury, Razorpay, Cashfree, Plaid, NetSuite, Sage, Odoo, ERPNext, Tally-related community servers, ClearTax. For each: official or community, tools exposed, auth, write capabilities, guardrails, date launched.
- Design guidance for agent-facing tools and APIs from primary sources (the MCP specification and docs, Anthropic and OpenAI engineering guidance on writing tools for agents, Google A2A and AP2 agent-payment protocols, OpenAPI and Arazzo, AGENTS.md and llms.txt conventions): tool granularity, naming, descriptions, error messages that help recovery, pagination, idempotency keys, dry-run and preview, confirmation and human-in-the-loop, least privilege and scoped tokens, audit logging of agent actions, rate limiting, evaluation.
- AI-native accounting and finance products: Digits, Puzzle, Rillet, Campfire, Light, Numeric, Basis, Pilot, Truewind, Zeni, Ramp and Brex agents, Intuit Assist and agents, Xero JAX, Zoho Zia and Zoho agent offerings, Tally's AI features, Sage Copilot, NetSuite AI, Microsoft Copilot for Finance, and Indian entrants (Suvit, Vyapar AI, ClearTax AI and others). What each automates, autonomy level, how humans review, published accuracy or adoption figures, pricing model.
- Regulatory and professional constraints on AI in accounting in India and globally: ICAI guidance on AI, audit-trail implications of automated entries, accountability for filings, DPDP Act implications of sending financial and personal data to model providers, data residency options offered by major model providers in India.
- Ledger architecture references from primary engineering sources: Stripe's ledger, Square Books, Uber's ledger systems, Airbnb, Modern Treasury Ledgers API, TigerBeetle, Formance, Fragment, Medici, pgledger and other open-source double-entry designs; Oracle Subledger Accounting; SAP Universal Journal; ERPNext GL Entry design; Odoo account.move. Extract concrete design choices: immutability, double-entry enforcement in the database, balance materialisation, pending versus posted states, idempotency, effective versus recorded time (bitemporal), multi-currency, dimensions, reconciliation, scaling approach, and reported throughput.
- API design references for accounting platforms: Xero, QuickBooks, Zoho Books, Stripe, Modern Treasury, Codat, Rutter, Merge accounting unified API. Their resource models, webhooks, idempotency, versioning and deprecation policies, rate limits.
- Patterns for safe agent autonomy in financial systems: maker-checker with agents as makers, confidence thresholds, policy engines (OPA, Cedar), simulation and what-if ledgers, reversible actions, anomaly detection, separation of read and write agents, agent identity and delegation (on-behalf-of tokens), and evaluation methods.

Topic-specific tables (mandatory): (1) MCP capability table by spec revision; (2) finance MCP server catalogue; (3) AI-native product comparison; (4) ledger design-choice matrix across the reference systems; (5) API policy comparison (versioning, idempotency, webhooks, limits); (6) agent-safety pattern catalogue with the source for each pattern.