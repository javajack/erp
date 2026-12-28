---
title: "Company law and entity types"
description: "What each form of business must keep, prepare and file, and how the platform adapts books, statements and controls to the entity."
sidebar:
  order: 4
---

[core] Statutory content and evidence. [pack] Sector profiles supply field mappings, labels and report templates.

Entity type is the first configuration choice and it changes more than labels: the capital structure in the chart, the method of accounting the law allows, the statement formats, the filings and the audit data. Choosing another method is a check at level warn that shows the consequence; the entity may raise it. [decision SWEEP-CMP-2] Every override of a check is recorded and shown on the exception list.

## Entity profiles

| Entity | Capital model | Method | Statements | Notable rules |
|---|---|---|---|---|
| Sole proprietor | Owner's capital and drawings | Cash or accrual for tax, by regular practice | Non-corporate format from the professional body's guidance | Personal and business kept apart; proprietor's own PAN (`12-015`) |
| Hindu undivided family | Family capital and member loans as configured | Confirm applicable tax method | Non-corporate guidance (`04-150`) | Verify signing authority by form (Karta example `12-029`) |
| Partnership firm | Capital and current account per partner (fixed or fluctuating) | As above | Non-corporate format with partner schedules | Deed terms drive remuneration, interest on capital and profit share; defaults apply where the deed is silent |
| Limited liability partnership | Contribution (agreed and received) and current account per partner | Cash or accrual, double entry | Statement of account and solvency; LLP format | Annual return and statement filings; audit above limits |
| Private limited company | Share capital by class, securities premium, reserves, retained earnings | Accrual and double entry only | Schedule III, Division I, II or III according to framework and class [review S4-83] | Audit trail; daily India backup; retention for eight financial years; registrar filings; small-company and start-up reliefs |
| One person company | As company | Accrual | Schedule III; cash-flow statement may be omitted | Company rules with reliefs |
| Public company | As company, with instrument types set by the user | Accrual | Schedule III | Additional filings |
| Section 8 company | Company capital, optional restriction tracking | Accrual (`02-151`) | Confirm applicable fund disclosures | No dividends to members (`12-016`) |
| Trust, society | Corpus, general, designated and restricted funds | As permitted by its statute | Receipts and payments, income and expenditure, balance sheet | Donor restrictions; utilisation |
| Co-operative society | Member shares, deposits, statutory reserves | As per the governing Act | As prescribed | Reserve and fund appropriations by statute |
| Branch or liaison office of a foreign company | Head-office account | Accrual | India books; annual activity certificate | Liaison offices cannot earn income |

The entity profile selects: the equity section of the chart, the owner or partner sub-ledgers, the year-end appropriation rules, the statement templates and the obligation calendar.

## Partners and owners

| Requirement | Model |
|---|---|
| Deed as data | Versioned agreement: profit ratio, remuneration terms, interest on capital and on drawings, effective dates |
| Appropriation | Year-end rule: remuneration and interest per deed, then the residual by ratio, posted to current accounts. Split at dated deed changes. Calculate each entitlement, subtract interim amounts already booked and apportion the residual once. Reconcile rounding by partner ID. If ratios are incomplete warn and leave the difference in unallocated result. Send actual partner credit and payment events to withholding when they occur [review S4-27] |
| Tax limits | The deductible limit for partners' remuneration and interest is computed separately from what the deed pays; the excess is a tax add-back, not a change to the books |
| Withholding on partner credits | Handled by the [withholding pack](/compliance/withholding-tax/) |
| Movement schedule | Opening, introduced, remuneration, interest, share of profit, withdrawals, closing; per partner; reconciles to the ledger |
| Change in constitution | Admission, retirement, change of ratio as dated events with revaluation and goodwill entries by template |

## Companies: books and controls

| Obligation | Platform control |
|---|---|
| Accrual, double entry | Kernel |
| Audit trail that records each change with date and cannot be disabled | Kernel covers people, imports, API, agents and administrative changes. Record old and new values, actor, source, time, version and reversals. Reconcile journal sequence to audit records and surface missing intervals to the auditor [review S4-28] |
| Books accessible in India; daily backup on servers in India | [Platform control](/platform/security-and-privacy/) with per-company proof. Test continuous access from India, including branch originals. Snapshot provider, IP, location and cloud address for annual disclosure. For offshore providers include the name and address of the person controlling the books in India (`R-CMP-049`, `02-155`, `02-157`) [review S4-84] |
| Retention | Keep current books plus at least eight preceding financial years, or all preceding years if younger, with related vouchers. Extend for investigations, longer duties and holds (`R-CMP-010`). Record daily India backup location, manifest and failures per company. Test restore against journal counts, balances, evidence links and edit history [review S4-28] |
| Schedule III presentation, including ageing schedules for receivables, payables and capital work in progress, dues to micro and small enterprises, ratios, and rounding by income size | [Report mapping](/workflows/reporting/) by account role tags; ageing from open items; rounding at presentation only |
| Depreciation by useful life with components | [Fixed assets](/workflows/fixed-assets/) book area |
| Related-party transactions | Relationship register; flag on parties; disclosure report |
| Loans, deposits, charges | [Loans and capital](/workflows/loans-and-capital/) registers feeding the returns |
| Auditor's report order | Data extracts by paragraph: fixed-asset records and physical verification, inventory discrepancies from the external feed, loans granted, statutory dues outstanding, defaults, and so on |
| Corporate social responsibility | Applicability facts; unspent-amount tracking |

For each filing snapshot rebuild open amounts at the reporting date from invoices, allocations, returns and reversals. Preserve due date and transaction date, dispute class, unbilled status, MSE evidence and dated relationships. Expose unmapped balances separately. Tie each schedule before presentation rounding to its control accounts. A later receipt or master edit leaves that snapshot reproducible. Use the [shared commands](/compliance/pack-architecture/#commands-and-jobs) for preparation, release and correction. [review S4-29]

## Accounting framework

| Framework | Who | Effect on the platform |
|---|---|---|
| Accounting Standards with small-entity reliefs | Most small and medium companies and non-company entities | Default ledger layer; reliefs recorded as dated elections |
| Ind AS | By entity class, listing venue, qualifying net worth and specified group links, with an SME exchange carve-out (`04-254`, `02-304`) | Additional treatments (leases on balance sheet, revenue by performance obligation, expected credit loss); Division II for ordinary Ind AS companies and Division III for covered Ind AS NBFCs (`R-CMP-048`, `02-162`). If a specialist format is unavailable, flag the gap and offer a mapped trial balance for professional completion. Supported through the tax-or-statutory **layer** mechanism where a group member needs both [review S4-83] |
| Tax computation standards | The 2025 Act lets the Government notify the classes covered (`S-LIT-018`). The earlier notification continues (`S-LIT-002`): taxpayers on the mercantile system, except individuals and Hindu undivided families not liable to tax audit (`12-017`). No newer notification was found [review L2-052] | Tax layer adjustments |

The classification tests for "small company", "small and medium company" for accounting reliefs, the professional body's MSME versus Large classification for non-company entities (`02-227`), and "micro or small enterprise" for supplier payments are **four different tests** with different thresholds. The platform keeps four separate facts and never derives one from another.

## Payments to micro and small suppliers

| Step | Model |
|---|---|
| Supplier status | Registration number and category with evidence and date; status as at each transaction. By default a supplier registered only for trade is outside the tax disallowance, with a warning, because the Ministry limits traders' benefits to priority sector lending and no court or tax board text decides the point [review L2-041]. A supplier that also makes goods or gives services is covered by default [review L2-042]. Protection starts from the registration date by default; the Supreme Court has referred earlier supplies to a larger bench, so show those as a warning [review L2-043]. High Courts differ on works contracts, so warn and use contract interest [review L2-044] |
| Clock | Start per accepted quantity or service milestone from delivery or performance, adjusted for the timely written objection below. Without written terms pay within 15 days. With them use the earlier of the agreed date and acceptance plus 45 days (`R-CMP-007`). A late invoice does not reset either date. Show missing evidence and a provisional earliest exposure [review S4-30] |
| Alerts | Due-soon and overdue lists per supplier; payment proposals prioritise them |
| Interest | From the appointed day without written terms or the day after the applicable agreed deadline, apply three times the RBI Bank Rate with monthly rests (`R-CMP-007`). Count months from the appointed day, with simple daily interest in the last part month. The part-month method is our convention, since the Act is silent [review L2-046]. Split at rate changes and partial settlements. Show base, days, rate source and accrued interest separately. Debit delayed-payment interest expense and credit interest payable for the new accrual only [review S4-31] |
| Tax effect | Track each otherwise deductible principal slice through its deadline, even after close. A March balance due in April paid on time has no delay adjustment. If late, defer to the actual payment year even if paid before the return deadline. Release each prior disallowance once. Track disallowed statutory interest separately, without release on payment (`R-CMP-007`, `R-CMP-008`, `02-220`). Keep tax adjustments outside supplier principal [review S4-32] |
| Reporting | For specified companies test pending amounts over 45 days from acceptance or deemed acceptance (`02-221`). Include the form's paid-late amounts too (`R-CMP-009`). The return is due by 31 October for April to September and by 30 April for October to March (`S-LIT-039`) [review L2-047]. Separately reconcile Schedule III and audited buyer disclosures of principal, delayed payments, paid, accrued and continuing interest (`02-216`) [review S4-31] |
| Disputes | A written objection within 15 days shifts acceptance to the date the supplier removes the objection (`02-213`); the evidence is kept |

Late payment by buyers and the 45-day rule are among the best-evidenced pains on both sides of the ledger ([pain points](/evidence/pain-points/)).

Show buyer and supplier views by bill with agreed terms, dispute attachments, part payments, interest, ageing and next action. Allocate a payment once under a bill revision check. A returned transfer restores the open slice by a linked entry. Surface disputed classification and missing registration evidence for review. [review S4-33]

## Restricted funds

For restricted funds show each grant's balance, restrictions, application target, forecast gap and voucher evidence. Default departures to ask for a reason. Split shared spending by amount with a stable rounding remainder. The same spend cannot be attributed twice. Show unallocated amounts and reconcile each funder export to the book allocation. [review S4-33]

## Registrar and annual cycle

The obligation generator produces the entity's cycle: board and general meetings, financial statements, annual return, auditor appointment, deposits return, director identity renewals, beneficial-ownership changes, small-supplier dues return, and event-based filings for charges (`12-021`), share allotments (`12-012`) and director changes (`12-013`). The platform prepares data and tracks status; signing and upload remain with the company's officers and its professionals.

## Evidence

- Entity types, books and methods: 04-001 to 04-024, 04-122 to 04-124, 04-149 to 04-157, 04-201 to 04-210.
- Partner defaults, tax limits and presentation: 04-008 to 04-012, 04-125 to 04-137, 04-204 to 04-208.
- Schedule III content, ageing and rounding: 04-025 to 04-043, 04-212 to 04-227; 02-160 to 02-168.
- Audit trail, India backups and retention: 02-151 to 02-157, 02-300, 02-320, 02-321; 09-224 to 09-227.
- Framework gates and reliefs: 04-240 to 04-256; 02-169 to 02-173, 02-192, 02-193, 02-209 to 02-211.
- Small-supplier payment rules and reporting: 02-213 to 02-223.
- LLP audit where only one limit is exceeded: the rule exempts an LLP when turnover does not exceed ₹40 lakh or contribution does not exceed ₹25 lakh (`S-LIT-042`). Practice requires audit when either is crossed. Default to audit and show the rule's words. [review L2-087]
- Developers outside Ind AS: use percentage of completion where the sale has the substance of a construction contract, after approvals, 25% of construction cost, 25% of saleable area sold and 10% of each agreement received (`S-LIT-044`, `S-LIT-045`). Other sales follow the revenue standard. [review L2-090]
- Doubtful debts outside Ind AS stay under AS 4, with a group estimate allowed (`S-LIT-046`). Expected credit loss belongs to the Ind AS layer only. [review L2-091]
- A Hindu undivided family's return is verified by the karta, or by another adult member if the karta is abroad or incapacitated (`S-LIT-019`). [review L2-053]
- Open points (final formats for non-company statements, some registrar relief notices) are under [verify before build](/roadmap/verify-before-build/).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| ENT-01 | Entity profiles selecting equity structure, owner sub-ledgers, statements and calendar | P0 |
| ENT-02 | Partner deed as versioned data with year-end appropriation and movement schedules | P0 |
| ENT-03 | Tax limit on partner remuneration and interest computed separately from book entries | P1 |
| ENT-04 | Schedule III Division I statements with ageing schedules, small-enterprise dues and ratios | P0 |
| ENT-05 | Non-corporate and LLP statement formats | P0 |
| ENT-06 | Four separate size-classification facts with history | P0 |
| ENT-07 | Small-supplier clock, alerts, interest, year-end report and half-yearly return data | P0 |
| ENT-08 | Related-party register and disclosure | P1 |
| ENT-09 | Auditor's report data extracts | P1 |
| ENT-10 | Registrar obligation calendar with event-based filings | P1 |
| ENT-11 | Fund accounting for trusts, societies and section 8 companies | P1 |
| ENT-12 | Ind AS layer with separate Division II and covered NBFC Division III mappings | P2 [review S4-83] |
| ENT-13 | Change in partnership constitution templates | P2 |

## Open questions from review

[review S4-34] Which non-company statement versions and registrar relief notices are confirmed? [review L2-041] Trader eligibility, registration after supply, works contracts and the single-limit LLP audit are settled as defaults with warnings above, but the law itself is still disputed. The half-yearly filing dates are settled. Written terms beyond 45 days are cut to 45 days (`R-CMP-007`).
