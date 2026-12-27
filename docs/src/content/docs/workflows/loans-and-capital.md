---
title: "Loans, capital and equity"
description: "Borrowings, lender reporting, owner capital, share capital, fundraising and employee stock options."
sidebar:
  order: 6
---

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
| Instalment | Dr loan (principal), Dr interest, Cr bank; split from the schedule and corrected to the lender's statement |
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

## Share capital and fundraising

| Event | Handling |
|---|---|
| Issue of equity or preference shares | Dr bank, Cr share application money; on allotment Cr share capital and securities premium; issue costs per policy |
| Convertible instruments | Classify by terms and standard. Split compound instruments into liability and equity (`12-007`); conversion event moves balances |
| Foreign investment | Multi-currency receipt; reporting deadlines added to the compliance calendar |
| Buy-back, reduction, bonus, split | Event templates with the statutory entries |
| Dividends | Declaration and payment with withholding |
| Cap table link | The platform stores class-wise share counts for the notes to accounts and can sync with a cap-table tool; it is not a cap-table manager |

## Employee stock options

Grant-date fair value, vesting schedule and forfeitures come from a valuation or an equity-management tool. The platform holds the expense schedule and posts the periodic charge to employee cost and the options reserve, then the exercise entries.

## Startup reporting

| Need | Provided by |
|---|---|
| Burn and runway | Semantic measures from cash movement, excluding financing |
| Investor updates | Scheduled management pack |
| Due-diligence data room | Read-only auditor or investor link with period scope and document sampling |
| Grant and scheme tracking | Dimension per grant with utilisation report |

## Detailed rules

### Bill discounting in foreign currency

- A discounted invoice is carried at its outstanding amount in functional currency at the invoice's own rate, and that amount is converted once only. A receivable already kept in functional currency is not multiplied by the rate again. [gap GD-C-029]
- The difference between that carrying value and the functional value of the money received or settled is a realised exchange difference on its own line, apart from the discount cost. [gap GD-C-029]

### Share registers

- Numbered holdings (distinctive number ranges and their transfer or buy-back) are out of scope and stay in the company's cap-table or secretarial tool. Class-wise counts and amounts arrive from there; the platform posts only the accounting events. [gap GD-A-059]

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
