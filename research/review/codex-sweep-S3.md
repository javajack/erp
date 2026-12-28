# Workflow review, 28 December 2026

Reviewed all 14 workflow pages. The [change log](codex-sweep-S3.jsonl) records 123 findings, with 52 high, 66 medium and 5 low. The [evidence ledger](codex-sweep-S3.claims.jsonl) records 25 primary-source claims. The catalogues now cover 52 sales and 51 purchase scenarios, up from 40 each.

## Ten findings that matter most

| Risk | Correction and example |
|---|---|
| Bank statements could hide partial clearance | Reconcile per bank leg and date. Of 100 booked and 60 cleared, only 40 is outstanding. S3-23 to 27 |
| Payment retries could spend reserved cash twice | Keep unknown outcomes reserved. Bind release to beneficiary version and reopen only returned shares. S3-21, 97, 106 |
| Sales credits could strand deferred revenue | Split earned and unearned reductions. With 100 billed, 40 earned and 30 future service cancelled, release 30 more. S3-15 |
| Deductions could disappear into short receipts | Split income tax, GST, retention, fees, reserves and disputes. Keep unsupported amounts open. S3-8, 29, 81 |
| Parallel branches could miss withholding | Serialize the cumulative base and certificate use. Recompute backdated deltas without replacing filed history. S3-75, 99, 120 |
| Credit could be reversed or reclaimed twice | Track causes against the same input amount. Release only when all applicable causes clear. S3-19, 72, 80 |
| Supplier deadlines cited motor vehicle credit restrictions | Correct P04 and P37, track accepted slices and separate statutory interest, tax adjustments and payment ageing. S3-69, 74 |
| Rate and registration changes lacked operational tests | Apply the GST change-date test, retail valuation, refund amendment and recipient registration cutover separately. S3-56, 59, 103, 121 |
| Close could sign stale data | Compare committed positions at sign-off, invalidate affected openings on reopen and preserve earlier signed figures. S3-32 to 34, 111 |
| Agent schedules could imply authority | Apply scoped preview, retry, evidence, approval and dispatch checks across all interfaces. A human releases money and filings. S3-3, 105, 119 |

## What I would redesign

Use one allocation record for cash, credit, reserves, tax and disputed amounts. Give each source share an identity, remaining amount, effective date and evidence history. Build the cashier handover, supplier claim and settlement screens on it. The owner sees today's unexplained money. The accountant can trace each amount into the close. Generate scenario tests from the same operation definitions used for REST and MCP.

## Cross-part issues

- In `product/flexibility-register.md`, reconcile SWEEP-WF-18 and SWEEP-WF-28 with funded voucher exceptions and recoverable report drafts. SWEEP-WF-27 should distinguish standing permission to send from personal payment and filing release.
- In `core/documents.md`, the audited-year row narrows corrections to a current-year item or cancellation. Include the applicable restatement and authorised audit-adjustment routes.
- In `reports/books-and-registers.md`, make the bank date drill expose dated portions. A voucher-level date cannot explain a partly cleared balance.

## Verification limits

The original catalogues cite evidence through 26 December. I verified selected provisions and amendments against official texts and kept unresolved points at the ends of both catalogues. State and contract exceptions, treaty positions, competing disposal calculations and future portal behaviour still need evidence. These are specification checks and worked examples. No live filing, bank integration, concurrency benchmark or site build was performed.
