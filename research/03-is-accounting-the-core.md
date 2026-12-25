---
type: research
title: Does accounting sit at the core of an ERP?
created: 2026-12-26
updated: 2026-12-26
agent: claude-code
repo: erp
status: draft
tags: [erp, architecture, india, accounting]
---

# 03 — Does a solid accounting system really sit at the core?

## 1. Short answer

**Yes as a kernel, no as a module.**

What sits at the core is a small posting kernel: masters, a document engine, and two append-only ledgers (the stock ledger for quantity, the general ledger for money) written by a single posting engine. Accounting rules govern that kernel. The accounting module that accountants see (journal vouchers, trial balance, financial statements) is not the core; it is one user of the kernel, alongside sales, purchasing and payroll.

So the popular claim is right in substance and slightly wrong in wording. Build the ledgers and posting rules first and make them unbreakable. Do not make every user think in debits and credits.

## 2. Three tests for "core"

| Test | Question | Result |
|---|---|---|
| Dependency | What does everything else depend on, while it depends on nothing above it? | Masters, document engine, ledgers. Sales depends on the ledgers; the ledgers do not depend on sales |
| Convergence | Where do all processes meet? | Only in the general ledger. A sale, a salary, a machine purchase and a production run share nothing except that each ends as money |
| Irreplaceability | What can be swapped for another product without breaking the rest? | CRM, HR, even manufacturing can be swapped. Replace the ledgers and it is a new system |

All three tests point at the ledger kernel, and none of them points at the accounting user interface.

## 3. The case for accounting at the core

1. **It is the only common denominator.** Operations are measured in pieces, hours, kilograms and tickets. Money is the one unit every process converts into, so the general ledger is the one place the whole business is visible together.
2. **It is the legal record.** Books of account are what the law requires, what the auditor signs and what tax is assessed on. Operational records are evidence; the books are the statement.
3. **Double entry is a built-in integrity check.** Every posting must balance, and every sub-ledger must equal its control account. No other part of an ERP has an equivalent self-checking property. When the books do not reconcile, something upstream is wrong, and the books are how you find out.
4. **It forces completeness.** A rule that every economically relevant document must post to the ledger means no module can quietly keep its own version of the truth.
5. **It is the hardest part to retrofit.** Systems that start as order or inventory tools and add accounting later carry permanent scars: stock value that never matches the balance sheet, back-dated edits that change closed periods, tax computed in reports that disagrees with invoices.
6. **History agrees.** SAP began as a financial accounting system. In India, Tally began as accounting and grew inventory, and most Indian SMEs still describe their ERP need as "accounts plus stock plus GST".

## 4. The case against

1. **Accounting does not originate anything.** Business events happen in operations. The ledger only receives them. A system with perfect books and poor order handling does not run the business.
2. **The general ledger is a lossy summary.** A ledger line says stock went down by ₹40,000. It does not say which batch, from which bin, on which truck. That truth lives in the stock ledger and the documents. You cannot rebuild inventory from the general ledger.
3. **The stock ledger is a co-equal core.** For any business that holds goods, quantity and valuation are as fundamental as money, and stock value feeds the books rather than the other way round. ERP's other root is materials planning, not accounting.
4. **Modern designs treat the ledger as a projection.** Oracle places a rules layer (subledger accounting) between business events and the ledger. SAP's current generation merged its financial and management-accounting tables into one line-item journal. In both, the primary fact is the business event and the accounting entry is derived by rule. The same events could be re-posted under different accounting rules.
5. **Putting the accounting module at the centre harms usability.** If salespeople and storekeepers must pick ledger accounts, the design has leaked. Voucher-first products are loved by accountants and avoided by everyone else.
6. **Value is often elsewhere.** A manufacturer buys an ERP for planning and costing, a distributor for scheme and route management. Accounting is hygiene for them, not the reason to buy.

## 5. Resolution

Both sides are right about different things, and they stop disagreeing once "accounting" is split in two.

| | Accounting as kernel | Accounting as module |
|---|---|---|
| What it is | Ledgers, posting engine, double-entry and period rules | Journal entry screens, bank reconciliation, statements, closing tasks |
| Layer | C (kernel) | D (process module, "record to report") |
| Who uses it | Every module, automatically | Accountants |
| At the core? | Yes | No |

The flow in a well-built ERP:

```text
Business document (order, delivery, invoice, payslip, work order)
        |
        v  on submit
Posting engine  <-- account determination rules, tax engine, valuation method
        |
        +--> Stock ledger     (quantity and value, append-only)
        +--> General ledger   (debit and credit, append-only)
        +--> Tax ledgers      (per tax, per registration)
        |
        v
Sub-ledgers and reports are views over these ledgers
```

What each event does:

| Event | Stock ledger | General ledger |
|---|---|---|
| Goods receipt | Quantity in, at purchase cost | Dr stock, Cr goods received not billed |
| Purchase invoice | Nothing | Dr goods received not billed, Dr input tax, Cr supplier, Cr tax withheld |
| Delivery to customer | Quantity out, at valuation cost | Dr cost of goods sold, Cr stock |
| Sales invoice | Nothing | Dr customer, Cr revenue, Cr output tax |
| Customer receipt | Nothing | Dr bank, Cr customer |
| Material issue to production | Raw material out | Dr work-in-progress, Cr raw material stock |
| Finished goods receipt | Finished goods in, at computed cost | Dr finished goods stock, Cr work-in-progress |
| Payroll run | Nothing | Dr salary expense, Cr statutory payables, Cr salaries payable |
| Depreciation | Nothing | Dr depreciation, Cr accumulated depreciation |

No user in that table chose an account. The storekeeper received goods; the kernel did the accounting. That is what "accounting at the core" should mean in practice.

## 6. Why India pushes accounting further toward the core

In many countries a business can run operations in one system, keep books in another and file tax from the books at month end. In India the tax system reaches into individual transactions as they happen:

- An e-invoice must be registered with the government portal before it is a valid invoice, so the tax computation must be final at the moment of billing.
- GSTR-1 is filed invoice by invoice, and the buyer's input credit depends on a line-level match with it.
- Output liability in GSTR-3B is now locked to what GSTR-1 reported, so the return cannot be adjusted to match the books afterwards; the books must already agree.
- TDS is triggered at the earlier of booking or payment, per vendor, per nature of payment, with cumulative thresholds. Only the posting engine knows enough to compute it.
- An edit log on the books is mandatory for companies and cannot be turned off.
- An inter-state transfer between branches of one company is itself a taxable invoice.

Each of these removes a gap between "what operations did" and "what the books and returns say". When that gap is zero by law, operations and accounting must share one kernel. This is the main reason accounting-first products dominate the Indian SME market and why operations-first tools there end up bolted to an accounting package.

## 7. What "solid" means: the invariants

A solid accounting core is defined by rules it never breaks.

1. Every posting balances: total debits equal total credits, per document, per company.
2. Posted ledger entries are never edited or deleted. Corrections are reversal plus re-post, with both visible.
3. Only the posting engine writes to the ledgers. No module, script or import bypasses it.
4. Every ledger line points to its source document, and every posted document can list its ledger lines.
5. Each sub-ledger equals its control account at all times, by construction and not by month-end fixing.
6. Stock value in the stock ledger equals the stock accounts in the general ledger (perpetual inventory), because both are written in one database transaction.
7. A closed period accepts no postings. Back-dated stock entries re-value forward in a controlled, logged way or are refused.
8. Tax is computed once, on the document line, stored, and never recomputed by a report.
9. Money uses exact decimal arithmetic with one central rounding policy.
10. Every change to anything that affects the books is in an audit log that no user can disable.
11. Document numbers are gapless per series where the law requires, and cancelled numbers stay accounted for.
12. Posting is idempotent: submitting twice, or a retried integration call, yields one set of entries.

A system that holds these twelve can add any module safely. A system that breaks even one will spend its life in reconciliation.

## 8. What goes wrong when accounting is bolted on

| Symptom | Root cause |
|---|---|
| Stock report and balance sheet disagree on inventory value | Stock and general ledger posted separately (invariant 6) |
| Last year's profit changes after the audit | Edits or back-dated entries in closed periods (2, 7) |
| GST return differs from the sales register | Tax recomputed in reports with newer rates or rounding (8, 9) |
| Customer statement does not match receivables in the trial balance | Sub-ledger kept apart from control account (5) |
| Duplicate invoices after a network retry | Non-idempotent posting (12) |
| Nobody can explain a ledger balance | Missing link from ledger line to document (4) |
| Auditor qualifies the report on audit trail | Edit log added late and incomplete (10) |

## 9. Design consequences

- Build layers A, B and C before any process module, and test the invariants harder than anything else in the system.
- Give the stock ledger the same respect as the general ledger. Treat them as one kernel with two ledgers.
- Keep account determination in rules and configuration, so operational users never see an account code.
- Put country logic behind the tax engine and localisation framework, never inside module code.
- Let the accounting module be thin: it adds manual journals, reconciliation, closing and statements on top of what the kernel already recorded.
- Make every feature request answer one question first: what does this post, and when?
