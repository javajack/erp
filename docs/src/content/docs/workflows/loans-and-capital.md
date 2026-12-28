---
title: "Loans, capital and equity"
description: "Borrowings, lender reporting, owner capital, share capital, fundraising and employee stock options."
sidebar:
  order: 6
---

[core] Finance workflow. Operational inputs follow the [module contract](/modules/module-contract/) or the assigned feed.

## Borrowings

| Facility | What the platform tracks |
|---|---|
| Term loan | Sanction, disbursements, repayment schedule, interest rate and resets, processing fees, security, prepayment |
| Cash credit and overdraft | Limit, drawing power, utilisation, interest debits, renewal date |
| Vehicle and equipment loans | Instalment split into principal and interest by schedule |
| Unsecured loans from directors, partners, relatives and other companies | Terms, interest, withholding on interest, statutory limits and disclosures |
| Invoice discounting and receivables financing | Invoices financed, advance received, discount cost, settlement on customer payment |
| Credit cards and pay-later lines | Statement liability and charges |
| Loans given | Staff loans, inter-company loans, deposits placed |

### Events and journals

| Event | Journal |
|---|---|
| Disbursement | Dr bank, Cr loan; fees to finance cost or deferred |
| Instalment | Dr loan principal, Dr interest accrued for prior accruals, Dr interest expense for the balance, Cr bank net and Cr any new withholding [review S3-44]; split from the schedule and corrected to the lender's statement |
| Interest accrual at period end | Dr interest, Cr interest accrued |
| Rate reset or restructuring | New schedule version; old one retained |
| Classification at reporting date | Current and non-current portions computed from the schedule |
| Bill discounted | Dr bank, Dr discount cost, Cr discounting liability or receivable derecognised, per the arrangement |

### Lender reporting

| Report | Source |
|---|---|
| Stock and book-debt statement for drawing power | Receivables ageing from open items; stock value from the inventory module or stock feed; margins applied by rule |
| Covenant tests | Ratios from the semantic layer with the lender's definitions saved per facility |
| Periodic financial information | Statements from the report engine |
| End-use and utilisation | Tagged payments from the loan |

## Owner capital in non-corporate entities

| Entity | Accounts and rules |
|---|---|
| Proprietorship | Capital, drawings; personal payments from the business bank flagged as drawings; profit transferred to capital at year-end |
| Partnership firm and LLP | Fixed capital and current account per partner; interest on capital, remuneration and profit share by the deed's terms; limits for tax deductibility from the country pack; admission, retirement and change of ratio |
| HUF, trust, society | Corpus, earmarked funds, restricted and unrestricted funds as dimensions |

### Partner current accounts

[review S3-117] Separate contributions, drawings and profit shares from salary, remuneration, commission, bonus and interest. For the latter, include capital-account credits in the firm’s partner withholding test under section 393(3) row 7, ordinarily 10% with a ₹20,000 threshold (`R-WF-022`). For covered remuneration of ₹30,000, Dr partner remuneration 30,000, Cr partner current account 27,000 and Cr TDS payable 3,000. Check contractual services separately for GST. Keep tax deductibility separate from the deed calculation. For a cash drawing Dr partner current account, Cr bank. Reconcile changes of ratio by effective period.

## Share capital and fundraising

| Event | Handling |
|---|---|
| Issue of equity or preference shares | Dr bank, Cr share application money; on equity allotment Dr application money, Cr share capital and securities premium. Dr application money, Cr bank for refunds. Classify preference issues by terms [review S3-44]; issue costs per policy |
| Convertible instruments | Classify by terms and standard. Split compound instruments into liability and equity (`12-007`); conversion event moves balances |
| Foreign investment | Multi-currency receipt; reporting deadlines added to the compliance calendar |
| Buy-back, reduction, bonus, split | Event templates with the statutory entries |
| Dividends | On recognition Dr distributable earnings, Cr dividend payable. Before distribution or payment Dr dividend payable, Cr withholding due for the applicable amount. Dr remaining payable, Cr bank on payment. Test domestic company dividends to residents at 10% subject to exceptions including qualifying non-cash individual payments totalling or expected to total at most ₹10,000 for the tax year (`R-WF-023`, `02-041`) [review S3-117] [review S3-44] |
| Cap table link | The platform stores class-wise share counts for the notes to accounts and can sync with a cap-table tool; it is not a cap-table manager |

## Employee stock options

Grant-date fair value, vesting schedule and forfeitures come from a valuation or an equity-management tool. The platform holds the expense schedule and posts the periodic charge to employee cost and the options reserve, then the exercise entries. [review S3-118] For equity-settled awards Dr employee cost, Cr options reserve for cumulative earned value less prior postings. At exercise Dr bank and related reserve, Cr share capital and premium. Track forfeitures, lapse and payroll tax review by grant. A fresh valuation feed proposes a delta. For loan resets freeze paid slices and compare revised future principal to outstanding, reporting any unexplained gap.

## Startup reporting

| Need | Provided by |
|---|---|
| Burn and runway | Semantic measures from cash movement, excluding financing |
| Investor updates | Scheduled management pack |
| Due-diligence data room | Read-only auditor or investor link with period scope and document sampling |
| Grant and scheme tracking | Dimension per grant with utilisation report |

## Detailed rules

### Bill discounting in foreign currency

- A discounted invoice is carried at its outstanding amount in functional currency at its carrying rate after any live revaluation [review S3-45], and that amount is converted once only. A receivable already kept in functional currency is not multiplied by the rate again. [gap GD-C-029]
- [review S3-45] Compare carrying value released with gross consideration at settlement before fees and deductions. Post the FX difference separately. When borrowing against a bill, recognise no receivable FX realisation on drawdown. Reconcile live revaluation before settlement. [gap GD-C-029]

### Financing an invoice

[review S3-45] Track offer, buyer acceptance, financier reference, proceeds, recourse, maturity, retention and settlement by funded slice. Reserve assigned amounts across lenders. Ask for a reason on competing claims and show the conflict without counting security twice. For a 100 borrowing net of 3 fee, Dr bank 97, Dr fee or deferred cost 3, Cr finance liability 100. Keep the invoice open. When the customer pays the financier in full Dr liability 100, Cr customer 100. For a qualifying outright sale under [J055.4](/core/posting-rule-catalogue/#rights-and-finance-variants) credit receivable instead at inception and match subsequent advice without another settlement. Route collection notices to the correct party.

Test interest, charges, partner remuneration, capital interest and dividends separately for dated withholding and GST treatment. Carry earlier deductions into payment. Compare lender statement to scheduled principal, interest, fees, resets, prepayments and arrears. Show eligible stock and receivable exclusions, pledged amounts, margins and covenant headroom by lender. Ask for a reason on an unsupported lender representation.

### Share registers

- Numbered holdings (distinctive number ranges and their transfer or buy-back) are out of scope and stay in the company's cap-table or secretarial tool. Class-wise counts and amounts arrive from there; the platform posts only the accounting events. [gap GD-A-059]

## Pooled entitlements

[core] (LON-09) This is a core capability, because the same allocation serves several sectors and creates party balances. [decision OPUS-9] Under LON-01 and [OPN-02](/core/open-items/), member finance, producer groups and clubs can allocate a confirmed pool by versioned shares. Capture the external award or authorised decision, period, participants, eligible weights, prior allocations and retained amounts as DOC-04 evidence. Warn on incomplete weights. Ask for a reason on subscriber exposure. Allocate the distributable balance by weight with residual rounding in stable participant order. Show unassigned shares separately. Preview matched dues and remaining obligations. Record one balanced [journal](/workflows/journals-and-adjustments/) through POS-01 and PRC-05 with linked participant items. Adjust by difference on revision. Draw execution stays external.

[pack] Supply share labels, statement columns, weights and due templates.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| LON-01 | Loan and facility master with schedules and versioned resets | P1 |
| LON-02 | Instalment split and reconciliation to lender statement | P1 |
| LON-03 | Drawing-power statement from receivables and stock value (inventory module or feed) | P2 |
| LON-04 | Covenant definitions and tests per facility | P2 |
| LON-05 | Capital, drawings and partner current accounts with deed-based appropriations | P0 |
| LON-06 | Share capital, securities premium and convertible instrument events | P1 |
| LON-07 | Option expense schedule from external valuation | P2 |
| LON-08 | Burn, runway and investor pack | P1 |
| LON-09 | [core] Pooled entitlements: a confirmed pool divided among participants by versioned weights, with residual rounding, unassigned shares shown, one balanced journal and adjustment by difference on revision [decision OPUS-9] | P1 |
