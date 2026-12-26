---
title: "Income tax, audit trail, VAT and remaining India compliance modules"
description: "What the resilient-tech/india-compliance code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 8
pagefind: true
---

:::note[Where this comes from]
Digested from `resilient-tech/india-compliance` at commit `e5fa88154747` (4,412 lines of logic in 60 files). **261 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **28 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rules: `research/kb/rules/I-REST.jsonl`. Ids below refer to that file. Source: the India Compliance application, read from the code only.

## Purpose and scope

The package collects the India-specific modules that sit beside the main GST flows:

- **Audit trail**: once switched on, change history on accounting and stock documents cannot be turned off, edited or deleted, and a report shows who created and changed what ([I-REST-002](/kb/rules/i-rest-1/#i-rest-002) to [I-REST-025](/kb/rules/i-rest-1/#i-rest-025)).
- **Income tax**: tax-book depreciation, tax withholding (TDS) categories and party identification, and two India withholding reports ([I-REST-079](/kb/rules/i-rest-1/#i-rest-079) to [I-REST-153](/kb/rules/i-rest-2/#i-rest-153)).
- **VAT**: the C-Form register ([I-REST-035](/kb/rules/i-rest-1/#i-rest-035) to [I-REST-048](/kb/rules/i-rest-1/#i-rest-048)).
- **Shared plumbing**: session start data, one-time prompts, bulk field updates, custom field management, installation, removal and first-company setup ([I-REST-001](/kb/rules/i-rest-1/#i-rest-001), [I-REST-026](/kb/rules/i-rest-1/#i-rest-026) to [I-REST-034](/kb/rules/i-rest-1/#i-rest-034), [I-REST-049](/kb/rules/i-rest-1/#i-rest-049) to [I-REST-078](/kb/rules/i-rest-1/#i-rest-078)).
- **Hooks into the host application**: data kept on transaction deletion, log links ignored on deletion, print grouping, help links, number card colour and the required ERP app ([I-REST-253](/kb/rules/i-rest-3/#i-rest-253) to [I-REST-258](/kb/rules/i-rest-3/#i-rest-258)).
- **Data mapping for GST returns** ([I-REST-154](/kb/rules/i-rest-2/#i-rest-154) to [I-REST-169](/kb/rules/i-rest-2/#i-rest-169)).
- **Browser behaviour** for GST parties, transactions, returns, reconciliation, Input Service Distributor (ISD) documents and the service account and credit purchase pages ([I-REST-170](/kb/rules/i-rest-2/#i-rest-170) to [I-REST-252](/kb/rules/i-rest-3/#i-rest-252)). Several of these also state what the server does when the browser calls it.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| C-Form | A declaration received from a customer covering sales invoices ([I-REST-035](/kb/rules/i-rest-1/#i-rest-035), [I-REST-036](/kb/rules/i-rest-1/#i-rest-036)) | series `ACC-CF-.YYYY.-`, `c_form_no`, `received_date`, customer, optional company, quarter (blank, I to IV), declared `total_amount`, state, computed `total_invoiced_amount`, `amended_from` | Customer, Company, child rows, tags Sales Invoices through `c_form_no` | Submittable and importable, up to three attachments. The listed roles have no submit, cancel, amend or delete grant ([I-REST-037](/kb/rules/i-rest-1/#i-rest-037)) |
| C-Form Invoice Detail | One invoice line of a C-Form ([I-REST-038](/kb/rules/i-rest-1/#i-rest-038)) | `invoice_no`, date, territory, net and grand totals (read-only, company currency) | Child of C-Form, links Sales Invoice | Child table, nothing mandatory |

Records this package extends or manipulates but does not define:

| Record | How it is used | Rules |
|---|---|---|
| Accounts Settings | Holds the audit switch | [I-REST-003](/kb/rules/i-rest-1/#i-rest-003) to [I-REST-005](/kb/rules/i-rest-1/#i-rest-005), [I-REST-014](/kb/rules/i-rest-1/#i-rest-014) |
| Property Setter, Version | Carry and protect change tracking and history | [I-REST-006](/kb/rules/i-rest-1/#i-rest-006), [I-REST-010](/kb/rules/i-rest-1/#i-rest-010) to [I-REST-013](/kb/rules/i-rest-1/#i-rest-013), [I-REST-053](/kb/rules/i-rest-1/#i-rest-053), [I-REST-054](/kb/rules/i-rest-1/#i-rest-054) |
| Custom Field | India fields are created, hidden and removed | [I-REST-056](/kb/rules/i-rest-1/#i-rest-056) to [I-REST-059](/kb/rules/i-rest-1/#i-rest-059), [I-REST-065](/kb/rules/i-rest-1/#i-rest-065) to [I-REST-067](/kb/rules/i-rest-1/#i-rest-067) |
| Company, Customer, Supplier | PAN field and defaults | [I-REST-077](/kb/rules/i-rest-1/#i-rest-077), [I-REST-079](/kb/rules/i-rest-1/#i-rest-079) |
| Finance Book | `for_income_tax` marks the tax book | [I-REST-079](/kb/rules/i-rest-1/#i-rest-079), [I-REST-093](/kb/rules/i-rest-1/#i-rest-093) |
| Tax Withholding Category, Tax Withholding Entry, Lower Deduction Certificate | Section and entity setup, thresholds, certificates, reports | [I-REST-080](/kb/rules/i-rest-1/#i-rest-080) to [I-REST-090](/kb/rules/i-rest-1/#i-rest-090), [I-REST-104](/kb/rules/i-rest-1/#i-rest-104) to [I-REST-153](/kb/rules/i-rest-2/#i-rest-153) |
| Asset, Asset Depreciation Schedule, Journal Entry | Tax depreciation and disposal | [I-REST-091](/kb/rules/i-rest-1/#i-rest-091) to [I-REST-103](/kb/rules/i-rest-1/#i-rest-103) |
| Turnover Record, ISD Distribution Invoice, ISD Recipient Invoice | Branch turnover and credit distribution | [I-REST-206](/kb/rules/i-rest-2/#i-rest-206) to [I-REST-221](/kb/rules/i-rest-2/#i-rest-221) |

## Lifecycle and states

| Object | States and transitions | Rules |
|---|---|---|
| Audit trail setting | Off to on only. Turning it off is refused. Turning it on clears linked ledger deletion and queues tracking setup | [I-REST-003](/kb/rules/i-rest-1/#i-rest-003), [I-REST-004](/kb/rules/i-rest-1/#i-rest-004) |
| Audit reminder | Per-user flag. Shown while auditing is off, cleared on any dismissal, or cleared in the background once auditing is on | [I-REST-029](/kb/rules/i-rest-1/#i-rest-029), [I-REST-030](/kb/rules/i-rest-1/#i-rest-030), [I-REST-015](/kb/rules/i-rest-1/#i-rest-015) |
| C-Form | Draft rows may be blank or repeated. Submission needs at least one row and tags invoices. Cancellation releases every tag | [I-REST-042](/kb/rules/i-rest-1/#i-rest-042) to [I-REST-048](/kb/rules/i-rest-1/#i-rest-048) |
| Tax depreciation entry | Booked for a disposal. Entries of tax books from the disposal fiscal year onward are cancelled on the reversal path | [I-REST-101](/kb/rules/i-rest-1/#i-rest-101) to [I-REST-103](/kb/rules/i-rest-1/#i-rest-103) |
| Payment order (account pages) | Created, stored, consumed once, verified only when reported PAID | [I-REST-250](/kb/rules/i-rest-3/#i-rest-250), [I-REST-251](/kb/rules/i-rest-3/#i-rest-251) |

## Main flows

### Activating and enforcing the audit trail
1. A user switches it on in Accounts Settings, accepts the reminder, or ticks the setup wizard box ([I-REST-005](/kb/rules/i-rest-1/#i-rest-005), [I-REST-030](/kb/rules/i-rest-1/#i-rest-030), [I-REST-071](/kb/rules/i-rest-1/#i-rest-071), [I-REST-014](/kb/rules/i-rest-1/#i-rest-014)).
2. Validation forbids switching it off and forbids combining it with linked ledger deletion ([I-REST-003](/kb/rules/i-rest-1/#i-rest-003), [I-REST-004](/kb/rules/i-rest-1/#i-rest-004)).
3. A short-queue job writes a `track_changes` property setter for every protected type. Fixture setup and migration repair them too ([I-REST-006](/kb/rules/i-rest-1/#i-rest-006)).
4. From then on tracking cannot be removed through Customize Form or Property Setter, and history of protected types cannot be edited, moved or deleted ([I-REST-007](/kb/rules/i-rest-1/#i-rest-007) to [I-REST-013](/kb/rules/i-rest-1/#i-rest-013)).

### Writing many records at once with history
1. Reject field names with no metadata definition, for the whole batch ([I-REST-049](/kb/rules/i-rest-1/#i-rest-049)).
2. Unless the caller disables it, require type-level write access and field-level write access ([I-REST-050](/kb/rules/i-rest-1/#i-rest-050)).
3. Keep only the values that really differ after type casting ([I-REST-051](/kb/rules/i-rest-1/#i-rest-051)).
4. Bulk-write them with one modifier and timestamp, clear caches, and build Version records unless told not to ([I-REST-052](/kb/rules/i-rest-1/#i-rest-052) to [I-REST-054](/kb/rules/i-rest-1/#i-rest-054)). Document validation and lifecycle checks do not run.
5. A change comment table can be composed separately ([I-REST-055](/kb/rules/i-rest-1/#i-rest-055)).

### Installing, setting up and removing
1. The ERP application is installed first as a requirement ([I-REST-258](/kb/rules/i-rest-3/#i-rest-258)). Install creates audit fixtures, then income-tax fields, then GST defaults, then the account page restriction and the ordered patches ([I-REST-060](/kb/rules/i-rest-1/#i-rest-060) to [I-REST-064](/kb/rules/i-rest-1/#i-rest-064)).
2. Companion apps (hrms, education, healthcare) get their fields when installed and lose them before removal ([I-REST-065](/kb/rules/i-rest-1/#i-rest-065), [I-REST-067](/kb/rules/i-rest-1/#i-rest-067)). Uninstall removes customizations but does not call any audit teardown ([I-REST-066](/kb/rules/i-rest-1/#i-rest-066)).
3. The setup wizard adds GSTIN, default rate and audit controls for India ([I-REST-069](/kb/rules/i-rest-1/#i-rest-069), [I-REST-070](/kb/rules/i-rest-1/#i-rest-070)). On a site with no company it enables auditing if ticked, then creates tax templates, GST account groups, company registration data and a permanent address ([I-REST-071](/kb/rules/i-rest-1/#i-rest-071) to [I-REST-078](/kb/rules/i-rest-1/#i-rest-078)). If the base ERP wizard has already completed, the browser only marks this app as set up ([I-REST-260](/kb/rules/i-rest-3/#i-rest-260)).
4. A company whose country becomes India gets the TDS Payable account and withholding categories ([I-REST-082](/kb/rules/i-rest-1/#i-rest-082) to [I-REST-086](/kb/rules/i-rest-1/#i-rest-086)).

### Tax depreciation
1. The India override replaces the written-down-value and double-declining amount, only for books marked for income tax; other books keep the standard method ([I-REST-087](/kb/rules/i-rest-1/#i-rest-087), [I-REST-091](/kb/rules/i-rest-1/#i-rest-091)).
2. Schedule dates are rebuilt and the first-year half-rate test applied ([I-REST-092](/kb/rules/i-rest-1/#i-rest-092) to [I-REST-094](/kb/rules/i-rest-1/#i-rest-094)).
3. The amount is computed for a yearly or monthly frequency; any other frequency is refused ([I-REST-095](/kb/rules/i-rest-1/#i-rest-095) to [I-REST-098](/kb/rules/i-rest-1/#i-rest-098)).
4. Rows are rounded, carried forward and corrected to the residual value; a disposal gets one prorated row ([I-REST-099](/kb/rules/i-rest-1/#i-rest-099), [I-REST-100](/kb/rules/i-rest-1/#i-rest-100)).
5. On disposal, due entries are booked first, then tax-book entries from the disposal fiscal year onward are reversed ([I-REST-101](/kb/rules/i-rest-1/#i-rest-101) to [I-REST-103](/kb/rules/i-rest-1/#i-rest-103)).

### Withholding
1. Suppliers and customers are identified by PAN ([I-REST-088](/kb/rules/i-rest-1/#i-rest-088)).
2. Cumulative thresholds are shared across parties with the same PAN ([I-REST-089](/kb/rules/i-rest-1/#i-rest-089)), and so are lower deduction certificates for suppliers ([I-REST-090](/kb/rules/i-rest-1/#i-rest-090)).

### C-Form
1. Pick submitted invoices of the customer and company that are flagged for C-Form and not yet tagged (browser filter, [I-REST-039](/kb/rules/i-rest-1/#i-rest-039)); amounts are filled from the invoice ([I-REST-040](/kb/rules/i-rest-1/#i-rest-040), [I-REST-041](/kb/rules/i-rest-1/#i-rest-041)).
2. On save the server checks applicability, existing tags and submission status, and totals the rows ([I-REST-042](/kb/rules/i-rest-1/#i-rest-042) to [I-REST-045](/kb/rules/i-rest-1/#i-rest-045)).
3. Submission tags the invoices and cancellation releases them ([I-REST-046](/kb/rules/i-rest-1/#i-rest-046) to [I-REST-048](/kb/rules/i-rest-1/#i-rest-048)).
4. The server never re-reads the invoice amounts held on the rows, so imported or programmatic rows are totalled as given ([I-REST-261](/kb/rules/i-rest-3/#i-rest-261)).

### Bulk ISD distribution from a purchase
1. Offer the action on an eligible submitted purchase and show tax still available ([I-REST-206](/kb/rules/i-rest-2/#i-rest-206)).
2. Load branch addresses and last fiscal year's turnover, and compute ratios ([I-REST-207](/kb/rules/i-rest-2/#i-rest-207), [I-REST-208](/kb/rules/i-rest-2/#i-rest-208)).
3. Submit the selected branches; the server rechecks permissions and purchase eligibility ([I-REST-209](/kb/rules/i-rest-2/#i-rest-209), [I-REST-210](/kb/rules/i-rest-2/#i-rest-210)).
4. Create one draft per branch and eligibility group, each under its own savepoint, then store turnover after commit ([I-REST-211](/kb/rules/i-rest-2/#i-rest-211), [I-REST-212](/kb/rules/i-rest-2/#i-rest-212)).

### Reconciliation actions
Filter and sort matches, expand summary selections, then unlink, copy portal bill details, link one pair, or prepare a purchase from a portal-only row ([I-REST-226](/kb/rules/i-rest-2/#i-rest-226) to [I-REST-235](/kb/rules/i-rest-2/#i-rest-235)).

### Service account and credits
Check page permission, authenticate by secret or email session, enroll or verify, view usage and invoices, price credits, order and verify payment ([I-REST-240](/kb/rules/i-rest-2/#i-rest-240) to [I-REST-252](/kb/rules/i-rest-3/#i-rest-252)).

## Calculations

### GSTIN check digit, PAN and category
- Browser validation of PAN and GSTIN, including the alternating-weight check digit over digits then capital letters ([I-REST-170](/kb/rules/i-rest-2/#i-rest-170), [I-REST-171](/kb/rules/i-rest-2/#i-rest-171)). The wizard's server check works the same way with weights counted from the other end ([I-REST-075](/kb/rules/i-rest-1/#i-rest-075)).
- Category from the registration pattern ([I-REST-172](/kb/rules/i-rest-2/#i-rest-172), [I-REST-077](/kb/rules/i-rest-1/#i-rest-077)). PAN is characters three to twelve of the GSTIN when they have PAN shape ([I-REST-077](/kb/rules/i-rest-1/#i-rest-077)).

### Tax template rates at company setup
For a chosen default rate other than 18, rows that carried 18 get the new rate and every other row gets half of it, to three decimals ([I-REST-072](/kb/rules/i-rest-1/#i-rest-072)). The new values carry no sign, so the negative rates of the sales reverse charge rows turn positive ([I-REST-259](/kb/rules/i-rest-3/#i-rest-259); read from code and data, not run). The rounding method follows System Settings ([I-REST-073](/kb/rules/i-rest-1/#i-rest-073)).

### Withholding thresholds
| Step | Rule |
|---|---|
| Single-threshold-only mode compares the current amount inclusively | [I-REST-089](/kb/rules/i-rest-1/#i-rest-089) |
| Remaining = cumulative limit less under-withheld sum, capped by the single threshold unless that check is off; any settled history passes | [I-REST-089](/kb/rules/i-rest-1/#i-rest-089) |
| Certificate unused amount = limit less utilization under the same PAN | [I-REST-090](/kb/rules/i-rest-1/#i-rest-090) |

### Income-tax depreciation
| Case | Amount | Rules |
|---|---|---|
| First year, used 180 days or fewer (inclusive) | rate halved | [I-REST-093](/kb/rules/i-rest-1/#i-rest-093) |
| Yearly frequency, first year | net purchase amount times adjusted rate | [I-REST-095](/kb/rules/i-rest-1/#i-rest-095) |
| Yearly frequency, later years | opening written-down value times rate; with daily proration times 366/365 in a leap year of the schedule date | [I-REST-095](/kb/rules/i-rest-1/#i-rest-095) |
| Monthly, by days | annual amount times elapsed days over first-year days in use, later over 365 | [I-REST-096](/kb/rules/i-rest-1/#i-rest-096) |
| Monthly, even | first-year amount split over months in use, later one twelfth | [I-REST-097](/kb/rules/i-rest-1/#i-rest-097) |
| Standard declining book under the same override | fiscal opening pending value times rate, split by period | [I-REST-091](/kb/rules/i-rest-1/#i-rest-091) |

The override itself does not round. Rounding, residual correction and accumulated totals happen in the schedule loop ([I-REST-099](/kb/rules/i-rest-1/#i-rest-099)). Disposal proration is by inclusive days, capped at the remaining depreciable value ([I-REST-100](/kb/rules/i-rest-1/#i-rest-100)).

### Audit report counts
New and modified counts come from two separate queries on creation time; each Version counts once ([I-REST-023](/kb/rules/i-rest-1/#i-rest-023) to [I-REST-025](/kb/rules/i-rest-1/#i-rest-025)).

### Browser tax arithmetic
| Item | Behaviour | Rules |
|---|---|---|
| Number parsing and rounding | Three rounding methods; precision from field, currency or float settings | [I-REST-202](/kb/rules/i-rest-2/#i-rest-202) |
| Taxable value on movement documents | Stock Entry: transfer quantity times basic rate, plus additional value; Asset Movement: the existing taxable value re-rounded; other rows: quantity times rate | [I-REST-203](/kb/rules/i-rest-2/#i-rest-203) |
| Item tax rates and totals | Per item and account map; zero mapped rate falls back to the row rate; listed accounts may round to whole units | [I-REST-204](/kb/rules/i-rest-2/#i-rest-204), [I-REST-205](/kb/rules/i-rest-2/#i-rest-205) |
| Net inward amounts | Reversals subtracted, duplicate reclaims skipped | [I-REST-185](/kb/rules/i-rest-2/#i-rest-185) |
| Branch ratios | Share of total turnover, zero when the total is zero | [I-REST-208](/kb/rules/i-rest-2/#i-rest-208) |
| ISD shares and preview | Share negated for credit notes; interstate combines the three main heads into integrated tax; cesses stay separate | [I-REST-218](/kb/rules/i-rest-2/#i-rest-218) to [I-REST-220](/kb/rules/i-rest-2/#i-rest-220) |
| Credit pricing | Tranche pricing, rates in paise per credit divided by 100, tax on the total net | [I-REST-248](/kb/rules/i-rest-3/#i-rest-248), [I-REST-249](/kb/rules/i-rest-3/#i-rest-249) |

### Return data helpers
Field projection, safe inversion, default overlay, value transforms, code decoding, item totals, grouping and blank stripping ([I-REST-154](/kb/rules/i-rest-2/#i-rest-154) to [I-REST-164](/kb/rules/i-rest-2/#i-rest-164)). Item accumulation is not repeatable without doubling ([I-REST-160](/kb/rules/i-rest-2/#i-rest-160)).

## Withholding category defaults

Each row creates one category per listed entity, named category and entity joined by a spaced hyphen. All rates run from 2026-04-01 to 2027-03-31 on Net Total with tax rounding off. Rates are percent; thresholds are single and cumulative; a dash means the entity is not listed. Only rate rows that have not ended are installed ([I-REST-083](/kb/rules/i-rest-1/#i-rest-083)), and existing categories are matched on section and entity and extended, not overwritten ([I-REST-084](/kb/rules/i-rest-1/#i-rest-084) to [I-REST-086](/kb/rules/i-rest-1/#i-rest-086)).

| Rule | Category | Section | Individual | Company | Company Assessee | No PAN | Single | Cumulative | Excess only |
|---|---|---|---|---|---|---|---|---|---|
| [I-REST-111](/kb/rules/i-rest-1/#i-rest-111) | Premature EPF Withdrawal | 392(7) - 1004 | 10 | - | - | 20 | 0 | 0 | no |
| [I-REST-112](/kb/rules/i-rest-1/#i-rest-112) | Insurance Commission | 393(1) [Table: Sl. No. 1(i)] - 1005 | 2 | 10 | 10 | 20 | 20000 | 20000 | no |
| [I-REST-113](/kb/rules/i-rest-1/#i-rest-113) | Commission / Brokerage | 393(1) [Table: Sl. No. 1(ii)] - 1006 | 2 | 2 | - | 20 | 20000 | 20000 | no |
| [I-REST-114](/kb/rules/i-rest-1/#i-rest-114) | Rent on Plant / Machinery | 393(1) [Table: Sl. No. 2(ii).D(a)] - 1008 | 2 | 2 | - | 20 | 50000 | 600000 | no |
| [I-REST-115](/kb/rules/i-rest-1/#i-rest-115) | Rent on Land / Building / Furniture / Fitting | 393(1) [Table: Sl. No. 2(ii).D(b)] - 1009 | 10 | 10 | - | 20 | 50000 | 600000 | no |
| [I-REST-116](/kb/rules/i-rest-1/#i-rest-116) | Payments Under Specified Agreement | 393(1) [Table: Sl. No. 3(ii)] - 1011 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-117](/kb/rules/i-rest-1/#i-rest-117) | Compensation on Acquiring Immovable Property | 393(1) [Table: Sl. No. 3(iii)] - 1012 | 10 | 10 | - | 20 | 500000 | 500000 | no |
| [I-REST-118](/kb/rules/i-rest-1/#i-rest-118) | Income from Mutual Fund Units | 393(1) [Table: Sl. No. 4(i)] - 1013 | 10 | 10 | - | 20 | 10000 | 10000 | no |
| [I-REST-119](/kb/rules/i-rest-1/#i-rest-119) | Business Trust - Interest | 393(1) [Table: Sl. No. 4(ii)] - 1014 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-120](/kb/rules/i-rest-1/#i-rest-120) | Business Trust - Dividend | 393(1) [Table: Sl. No. 4(ii)] - 1015 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-121](/kb/rules/i-rest-2/#i-rest-121) | Business Trust - Rental Income | 393(1) [Table: Sl. No. 4(ii)] - 1016 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-122](/kb/rules/i-rest-2/#i-rest-122) | Income from Units of Investment Fund | 393(1) [Table: Sl. No. 4(iii)] - 1017 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-123](/kb/rules/i-rest-2/#i-rest-123) | Income from Securitisation Trust | 393(1) [Table: Sl. No. 4(iv)] - 1018 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-124](/kb/rules/i-rest-2/#i-rest-124) | Interest on Securities | 393(1) [Table: Sl. No. 5(i)] - 1019 | 10 | 10 | - | 20 | 10000 | 10000 | no |
| [I-REST-125](/kb/rules/i-rest-2/#i-rest-125) | Interest - Senior Citizen | 393(1) [Table: Sl. No. 5(ii).D(a)] - 1020 | 10 | 10 | - | 20 | 100000 | 100000 | no |
| [I-REST-126](/kb/rules/i-rest-2/#i-rest-126) | Interest - Bank / Post Office | 393(1) [Table: Sl. No. 5(ii).D(b)] - 1021 | 10 | 10 | - | 20 | 50000 | 50000 | no |
| [I-REST-127](/kb/rules/i-rest-2/#i-rest-127) | Interest Other than Securities | 393(1) [Table: Sl. No. 5(iii)] - 1022 | 10 | 10 | - | 20 | 10000 | 10000 | no |
| [I-REST-128](/kb/rules/i-rest-2/#i-rest-128) | Payment to Contractors (Individual / HUF) | 393(1) [Table: Sl. No. 6(i).D(a)] - 1023 | 1 | - | - | 20 | 30000 | 100000 | no |
| [I-REST-129](/kb/rules/i-rest-2/#i-rest-129) | Payment to Contractors (Others) | 393(1) [Table: Sl. No. 6(i).D(b)] - 1024 | - | 2 | - | 20 | 30000 | 100000 | no |
| [I-REST-130](/kb/rules/i-rest-2/#i-rest-130) | Technical Fees | 393(1) [Table: Sl. No. 6(iii).D(a)] - 1026 | 2 | 2 | - | 20 | 50000 | 50000 | no |
| [I-REST-131](/kb/rules/i-rest-2/#i-rest-131) | Professional Fees | 393(1) [Table: Sl. No. 6(iii).D(b)] - 1027 | 10 | 10 | - | 20 | 50000 | 50000 | no |
| [I-REST-132](/kb/rules/i-rest-2/#i-rest-132) | Director Remuneration | 393(1) [Table: Sl. No. 6(iii).D(b)] - 1028 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-133](/kb/rules/i-rest-2/#i-rest-133) | Dividends | 393(1) [Table: Sl. No. 7] - 1029 | 10 | 10 | - | 20 | 0 | 0 | no |
| [I-REST-134](/kb/rules/i-rest-2/#i-rest-134) | Life Insurance Policy Payout | 393(1) [Table: Sl. No. 8(i)] - 1030 | 2 | 2 | - | 20 | 100000 | 100000 | no |
| [I-REST-135](/kb/rules/i-rest-2/#i-rest-135) | TDS on Purchase of Goods | 393(1) [Table: Sl. No. 8(ii)] - 1031 | 0.1 | 0.1 | - | 5 | 5000000 | 5000000 | yes |
| [I-REST-136](/kb/rules/i-rest-2/#i-rest-136) | Benefit or Perquisite | 393(1) [Table: Sl. No. 8(iv)] - 1033 | 10 | 10 | - | 20 | 20000 | 20000 | no |
| [I-REST-137](/kb/rules/i-rest-2/#i-rest-137) | Benefit or Perquisite (Not Wholly in Cash) | 393(1) [Table: Sl. No. 8(iv)] Note 6 - 1034 | 10 | 10 | - | 20 | 20000 | 20000 | no |
| [I-REST-138](/kb/rules/i-rest-2/#i-rest-138) | E-Commerce Participant | 393(1) [Table: Sl. No. 8(v)] - 1035 | 0.1 | 0.1 | - | 5 | 0 | 0 | no |
| [I-REST-139](/kb/rules/i-rest-2/#i-rest-139) | Virtual Digital Asset Transfer | 393(1) [Table: Sl. No. 8(vi)] - 1037 | 1 | 1 | - | 20 | 0 | 0 | no |
| [I-REST-140](/kb/rules/i-rest-2/#i-rest-140) | Virtual Digital Asset Transfer (Not Wholly in Cash) | 393(1) [Table: Sl. No. 8(vi)] Note 6 - 1038 | 1 | 1 | - | 20 | 0 | 0 | no |
| [I-REST-141](/kb/rules/i-rest-2/#i-rest-141) | Lottery / Gambling Winnings | 393(3) [Table: Sl. No. 1] - 1058 | 30 | 30 | - | 30 | 10000 | 10000 | no |
| [I-REST-142](/kb/rules/i-rest-2/#i-rest-142) | Lottery / Gambling Winnings (Not Wholly in Cash) | 393(3) [Table: Sl. No. 1] Note 2 - 1059 | 30 | 30 | - | 30 | 10000 | 10000 | no |
| [I-REST-143](/kb/rules/i-rest-2/#i-rest-143) | Online Game Winnings | 393(3) [Table: Sl. No. 2] - 1060 | 30 | 30 | - | 30 | 0 | 0 | no |
| [I-REST-144](/kb/rules/i-rest-2/#i-rest-144) | Online Game Winnings (Not Wholly in Cash) | 393(3) [Table: Sl. No. 2] Note 2 - 1061 | 30 | 30 | - | 30 | 0 | 0 | no |
| [I-REST-145](/kb/rules/i-rest-2/#i-rest-145) | Horse Race Winnings | 393(3) [Table: Sl. No. 3] - 1062 | 30 | 30 | - | 30 | 10000 | 10000 | no |
| [I-REST-146](/kb/rules/i-rest-2/#i-rest-146) | Lottery Commission | 393(3) [Table: Sl. No. 4] - 1063 | 2 | 2 | - | 20 | 20000 | 20000 | no |
| [I-REST-147](/kb/rules/i-rest-2/#i-rest-147) | Cash Withdrawal - Co-operative Society | 393(3) [Table: Sl. No. 5.D(a)] - 1064 | 2 | 2 | - | 20 | 30000000 | 30000000 | no |
| [I-REST-148](/kb/rules/i-rest-2/#i-rest-148) | Cash Withdrawal | 393(3) [Table: Sl. No. 5.D(b)] - 1065 | 2 | 2 | - | 20 | 10000000 | 10000000 | no |
| [I-REST-149](/kb/rules/i-rest-2/#i-rest-149) | NSS Payments | 393(3) [Table: Sl. No. 6] - 1066 | 10 | 10 | - | 20 | 2500 | 2500 | no |
| [I-REST-150](/kb/rules/i-rest-2/#i-rest-150) | Partner Remuneration | 393(3) [Table: Sl. No. 7] - 1067 | 10 | 10 | - | 20 | 20000 | 20000 | no |
| [I-REST-151](/kb/rules/i-rest-2/#i-rest-151) | Rent by Individual / HUF | 393(1) Sl.2(i) | 2 | 2 | - | 20 | 50000 | 600000 | no |
| [I-REST-152](/kb/rules/i-rest-2/#i-rest-152) | Payment for Transfer of Immovable Property | 393(1) Sl.3(i) | 1 | 1 | - | 20 | 5000000 | 5000000 | no |
| [I-REST-153](/kb/rules/i-rest-2/#i-rest-153) | Payment to Contractors and Professionals by Individual / HUF | 393(1) Sl.6(ii) | 2 | 2 | - | 20 | 5000000 | 5000000 | yes |

## Ledger postings

| Event | Debit | Credit | Amount | Reversal | Rules |
|---|---|---|---|---|---|
| Depreciation booked at disposal | Depreciation expense (Expense root) or accumulated depreciation (Income root) | Accumulated depreciation (Expense root) or depreciation income (Income root) | Scheduled charge | Journal cancellation | [I-REST-101](/kb/rules/i-rest-1/#i-rest-101) |
| Cancelling that journal | Original credit account | Original debit account | Opposite amounts in company, account and transaction currency; asset book value restored | This is the reversal | [I-REST-102](/kb/rules/i-rest-1/#i-rest-102), [I-REST-103](/kb/rules/i-rest-1/#i-rest-103) |

No other rule in the package posts to a ledger. ISD tax rows in the browser are previews.

## Validations by document

| Document or area | Refused when | Rules |
|---|---|---|
| Accounts Settings | auditing switched off; auditing together with linked ledger deletion | [I-REST-003](/kb/rules/i-rest-1/#i-rest-003), [I-REST-004](/kb/rules/i-rest-1/#i-rest-004) |
| Customize Form, Property Setter | tracking removed or deleted on a protected type | [I-REST-008](/kb/rules/i-rest-1/#i-rest-008), [I-REST-010](/kb/rules/i-rest-1/#i-rest-010), [I-REST-011](/kb/rules/i-rest-1/#i-rest-011) |
| Version | edited, moved or deleted for a protected type | [I-REST-012](/kb/rules/i-rest-1/#i-rest-012), [I-REST-013](/kb/rules/i-rest-1/#i-rest-013) |
| C-Form | invoice not applicable, tagged elsewhere or not submitted; no rows at submission; no read access to the invoice | [I-REST-041](/kb/rules/i-rest-1/#i-rest-041) to [I-REST-044](/kb/rules/i-rest-1/#i-rest-044), [I-REST-046](/kb/rules/i-rest-1/#i-rest-046) |
| Bulk update | unknown fields; missing write permission | [I-REST-049](/kb/rules/i-rest-1/#i-rest-049), [I-REST-050](/kb/rules/i-rest-1/#i-rest-050) |
| Company setup | no company write access; malformed existing PAN; registration errors are caught and the number dropped | [I-REST-072](/kb/rules/i-rest-1/#i-rest-072), [I-REST-075](/kb/rules/i-rest-1/#i-rest-075), [I-REST-077](/kb/rules/i-rest-1/#i-rest-077) |
| Setup wizard flag | caller is not System Manager | [I-REST-068](/kb/rules/i-rest-1/#i-rest-068) |
| Installation and removal | any failing step stops with advice and re-raises | [I-REST-060](/kb/rules/i-rest-1/#i-rest-060), [I-REST-066](/kb/rules/i-rest-1/#i-rest-066) |
| Tax Withholding Category | only one of section and entity filled | [I-REST-081](/kb/rules/i-rest-1/#i-rest-081) |
| Depreciation | date outside active fiscal years; unsupported frequency; missing or wrong depreciation accounts | [I-REST-092](/kb/rules/i-rest-1/#i-rest-092), [I-REST-098](/kb/rules/i-rest-1/#i-rest-098), [I-REST-101](/kb/rules/i-rest-1/#i-rest-101) |
| Withholding reports | missing or reversed dates; summary across two fiscal years | [I-REST-105](/kb/rules/i-rest-1/#i-rest-105) |
| Return key maps | inversion would lose keys | [I-REST-155](/kb/rules/i-rest-2/#i-rest-155) |
| Party entry (browser) | bad PAN or GSTIN; duplicates only warn | [I-REST-170](/kb/rules/i-rest-2/#i-rest-170), [I-REST-171](/kb/rules/i-rest-2/#i-rest-171), [I-REST-173](/kb/rules/i-rest-2/#i-rest-173), [I-REST-174](/kb/rules/i-rest-2/#i-rest-174) |
| Transactions (browser) | overseas categories while disabled; registration inactive at the date | [I-REST-196](/kb/rules/i-rest-2/#i-rest-196), [I-REST-197](/kb/rules/i-rest-2/#i-rest-197) |
| Invoice naming (browser) | warning only for length or characters | [I-REST-182](/kb/rules/i-rest-2/#i-rest-182) |
| Return edits and filters (browser) | column validator fails; filter group without parent | [I-REST-222](/kb/rules/i-rest-2/#i-rest-222), [I-REST-223](/kb/rules/i-rest-2/#i-rest-223) |
| ISD (browser and called services) | missing permissions or company or party; negative turnover or share above 100 percent; ineligible purchase; no positive total | [I-REST-207](/kb/rules/i-rest-2/#i-rest-207), [I-REST-209](/kb/rules/i-rest-2/#i-rest-209), [I-REST-210](/kb/rules/i-rest-2/#i-rest-210), [I-REST-213](/kb/rules/i-rest-2/#i-rest-213) to [I-REST-218](/kb/rules/i-rest-2/#i-rest-218) |
| Reconciliation (browser) | no complete pair or no field chosen | [I-REST-229](/kb/rules/i-rest-2/#i-rest-229), [I-REST-230](/kb/rules/i-rest-2/#i-rest-230) |
| Account pages | no page access; invalid enrollment; reversed invoice dates; order or payment failure | [I-REST-240](/kb/rules/i-rest-2/#i-rest-240), [I-REST-243](/kb/rules/i-rest-3/#i-rest-243), [I-REST-244](/kb/rules/i-rest-3/#i-rest-244), [I-REST-247](/kb/rules/i-rest-3/#i-rest-247), [I-REST-250](/kb/rules/i-rest-3/#i-rest-250), [I-REST-251](/kb/rules/i-rest-3/#i-rest-251) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Accounts Settings `enable_audit_trail` | Activates all protections; one way | [I-REST-003](/kb/rules/i-rest-1/#i-rest-003) to [I-REST-013](/kb/rules/i-rest-1/#i-rest-013), [I-REST-029](/kb/rules/i-rest-1/#i-rest-029) |
| Accounts Settings `delete_linked_ledger_entries` | Must be off while auditing | [I-REST-004](/kb/rules/i-rest-1/#i-rest-004), [I-REST-005](/kb/rules/i-rest-1/#i-rest-005) |
| Accounts Settings `automatically_process_deferred_accounting_entry` | When on (default), hides Process Deferred Accounting from the report types | [I-REST-016](/kb/rules/i-rest-1/#i-rest-016) |
| Accounts Settings `enable_accounting_dimensions` | Shows or hides dimension sections | [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) |
| Accounts Settings `enable_immutable_ledger` | Reversal is posted as new active rows on the cancellation day | [I-REST-103](/kb/rules/i-rest-1/#i-rest-103) |
| Document `track_changes` | Whether bulk updates record history | [I-REST-053](/kb/rules/i-rest-1/#i-rest-053) |
| User defaults `needs_audit_trail_notification`, `needs_item_tax_template_notification`, `needs_new_gst_category_notification` | One-time prompts | [I-REST-029](/kb/rules/i-rest-1/#i-rest-029) to [I-REST-033](/kb/rules/i-rest-1/#i-rest-033) |
| System Settings `rounding_method`, first weekday, country | Rounding, report weeks, regional override fallback | [I-REST-073](/kb/rules/i-rest-1/#i-rest-073), [I-REST-202](/kb/rules/i-rest-2/#i-rest-202), [I-REST-018](/kb/rules/i-rest-1/#i-rest-018), [I-REST-087](/kb/rules/i-rest-1/#i-rest-087) |
| Global Defaults `default_company` | Fallback for company fixtures | [I-REST-082](/kb/rules/i-rest-1/#i-rest-082) |
| Finance Book `for_income_tax`; finance row `daily_prorata_based` | Tax method and day weighting | [I-REST-091](/kb/rules/i-rest-1/#i-rest-091), [I-REST-095](/kb/rules/i-rest-1/#i-rest-095), [I-REST-096](/kb/rules/i-rest-1/#i-rest-096), [I-REST-102](/kb/rules/i-rest-1/#i-rest-102) |
| Site configuration `ic_api_secret` | Enables API from site; restricts account page | [I-REST-027](/kb/rules/i-rest-1/#i-rest-027), [I-REST-063](/kb/rules/i-rest-1/#i-rest-063) |
| GST Settings `enable_api`, `api_secret`, `sandbox_mode`, `archive_party_info_days` | Live lookup and its cache | [I-REST-061](/kb/rules/i-rest-1/#i-rest-061), [I-REST-070](/kb/rules/i-rest-1/#i-rest-070), [I-REST-076](/kb/rules/i-rest-1/#i-rest-076), [I-REST-176](/kb/rules/i-rest-2/#i-rest-176) |
| GST Settings `autofill_party_info`, `validate_gstin_status` | Party autofill; status refusals (installed off) | [I-REST-176](/kb/rules/i-rest-2/#i-rest-176), [I-REST-187](/kb/rules/i-rest-2/#i-rest-187), [I-REST-197](/kb/rules/i-rest-2/#i-rest-197) |
| GST Settings `enable_e_invoice`, `enable_e_waybill` and the per-source waybill switches | Self-invoice and waybill gates, naming warnings | [I-REST-178](/kb/rules/i-rest-2/#i-rest-178), [I-REST-179](/kb/rules/i-rest-2/#i-rest-179), [I-REST-182](/kb/rules/i-rest-2/#i-rest-182) |
| GST Settings `validate_hsn_code`, `min_hsn_digits` | HSN suggestions | [I-REST-180](/kb/rules/i-rest-2/#i-rest-180) |
| GST Settings `enable_overseas_transactions` | Allows overseas and SEZ categories | [I-REST-196](/kb/rules/i-rest-2/#i-rest-196) |
| GST Settings `enable_sales_through_ecommerce_operators` | Operator liability defaults | [I-REST-199](/kb/rules/i-rest-2/#i-rest-199) |
| GST Settings `round_off_gst_values` | Whole-unit tax on listed accounts | [I-REST-201](/kb/rules/i-rest-2/#i-rest-201), [I-REST-205](/kb/rules/i-rest-2/#i-rest-205) |
| GST Settings `distribute_expense_with_isd_credit` | Expense distribution with ISD credit | [I-REST-213](/kb/rules/i-rest-2/#i-rest-213), [I-REST-219](/kb/rules/i-rest-2/#i-rest-219) |
| Print setting `group_same_items` | Merged print rows also total the taxable value and tax amounts | [I-REST-255](/kb/rules/i-rest-3/#i-rest-255) |

Installation also writes a large set of GST defaults ([I-REST-061](/kb/rules/i-rest-1/#i-rest-061), [I-REST-062](/kb/rules/i-rest-1/#i-rest-062)).

## Scheduled and background work

The application's cron jobs all point into the GST modules, outside this package. Background work described here:

| Work | When | Rules |
|---|---|---|
| Create tracking property setters | Short queue on activation; also at fixture setup and after migration | [I-REST-003](/kb/rules/i-rest-1/#i-rest-003), [I-REST-006](/kb/rules/i-rest-1/#i-rest-006) |
| Dismiss audit prompt | Short queue at session start when already on | [I-REST-029](/kb/rules/i-rest-1/#i-rest-029), [I-REST-015](/kb/rules/i-rest-1/#i-rest-015) |
| Registration status record update | Long queue after a live lookup | [I-REST-076](/kb/rules/i-rest-1/#i-rest-076) |
| Store branch turnover | After the bulk creation commit | [I-REST-212](/kb/rules/i-rest-2/#i-rest-212) |
| Poll a return regeneration | Browser timers, nine increasing delays | [I-REST-192](/kb/rules/i-rest-2/#i-rest-192) |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_audit_trail_doctypes` | Protected type list | [I-REST-002](/kb/rules/i-rest-1/#i-rest-002) |
| `CustomizeForm.fetch_to_customize`, `CustomizeForm.save_customization` | Audit lock in Customize Form | [I-REST-007](/kb/rules/i-rest-1/#i-rest-007), [I-REST-008](/kb/rules/i-rest-1/#i-rest-008) |
| `enable_audit_trail` (POST) | Switch auditing on through normal validation | [I-REST-014](/kb/rules/i-rest-1/#i-rest-014) |
| `disable_audit_trail_notification` (POST) | Dismiss the prompt | [I-REST-015](/kb/rules/i-rest-1/#i-rest-015) |
| `get_reportable_doctypes` | Report type suggestions | [I-REST-016](/kb/rules/i-rest-1/#i-rest-016) |
| `CForm.get_invoice_details` | Invoice date, territory and totals | [I-REST-041](/kb/rules/i-rest-1/#i-rest-041) |
| `enable_setup_wizard_complete` | Mark setup complete (System Manager) | [I-REST-068](/kb/rules/i-rest-1/#i-rest-068) |

The browser rules also call services that live in other packages, for example bulk ISD creation ([I-REST-210](/kb/rules/i-rest-2/#i-rest-210)), party defaults ([I-REST-215](/kb/rules/i-rest-2/#i-rest-215)), tax details ([I-REST-195](/kb/rules/i-rest-2/#i-rest-195)) and the external account provider ([I-REST-242](/kb/rules/i-rest-3/#i-rest-242)).

## Browser and server notes worth copying

- A user's GST exclusion also clears the reverse charge and export-with-tax flags; submitted documents receive only the category, place of supply and address registrations ([I-REST-195](/kb/rules/i-rest-2/#i-rest-195)).
- In sandbox mode with autofill configured, quick entry says autofill is unsupported ([I-REST-188](/kb/rules/i-rest-2/#i-rest-188)).
- On ISD documents, a party address with no matching turnover record empties any turnover already typed ([I-REST-216](/kb/rules/i-rest-2/#i-rest-216)).

## Host application integration

| Behaviour | Rules |
|---|---|
| `GST Account` and `GST Credential` survive company transaction deletion | [I-REST-253](/kb/rules/i-rest-3/#i-rest-253) |
| e-Waybill and e-Invoice logs do not block deleting the documents they point to | [I-REST-254](/kb/rules/i-rest-3/#i-rest-254) |
| Documentation links in the help menu | [I-REST-256](/kb/rules/i-rest-3/#i-rest-256) |
| Empty pending number cards lose their warning colour | [I-REST-257](/kb/rules/i-rest-3/#i-rest-257) |
| The ERP application is a required dependency | [I-REST-258](/kb/rules/i-rest-3/#i-rest-258) |

## India-specific behaviour

The whole package serves Indian compliance. The points most tied to Indian law or portals:

- Permanent audit trail ([I-REST-003](/kb/rules/i-rest-1/#i-rest-003) to [I-REST-013](/kb/rules/i-rest-1/#i-rest-013)).
- Income-tax depreciation with the 180-day half rate, on the fiscal year ([I-REST-092](/kb/rules/i-rest-1/#i-rest-092) to [I-REST-098](/kb/rules/i-rest-1/#i-rest-098)).
- PAN-based withholding, section and entity pairing and the 2026-27 rate tables ([I-REST-081](/kb/rules/i-rest-1/#i-rest-081), [I-REST-088](/kb/rules/i-rest-1/#i-rest-088) to [I-REST-090](/kb/rules/i-rest-1/#i-rest-090), [I-REST-111](/kb/rules/i-rest-1/#i-rest-111) to [I-REST-153](/kb/rules/i-rest-2/#i-rest-153)).
- GSTIN and PAN formats, portal categories and state codes ([I-REST-075](/kb/rules/i-rest-1/#i-rest-075), [I-REST-077](/kb/rules/i-rest-1/#i-rest-077), [I-REST-170](/kb/rules/i-rest-2/#i-rest-170) to [I-REST-172](/kb/rules/i-rest-2/#i-rest-172)).
- GST return code maps, sheet names, ITC-04 and Invoice Management System shapes ([I-REST-165](/kb/rules/i-rest-2/#i-rest-165) to [I-REST-169](/kb/rules/i-rest-2/#i-rest-169)).
- C-Form register ([I-REST-035](/kb/rules/i-rest-1/#i-rest-035) to [I-REST-048](/kb/rules/i-rest-1/#i-rest-048)).
- ISD distribution ([I-REST-206](/kb/rules/i-rest-2/#i-rest-206) to [I-REST-221](/kb/rules/i-rest-2/#i-rest-221)).
- Regional replacement happens only when India is the resolved region ([I-REST-087](/kb/rules/i-rest-1/#i-rest-087)).

## Reports

### Audit Trail (System Manager and Administrator)
- **Answers**: which protected documents were created or changed, and by whom.
- **Filters**: company, view (Detailed, Summary by DocType, Summary by User) and period are required in the browser; user and type optional ([I-REST-017](/kb/rules/i-rest-1/#i-rest-017), [I-REST-018](/kb/rules/i-rest-1/#i-rest-018)).
- **Types**: the protected set without Accounts Settings, and without deferred processing when automatic ([I-REST-016](/kb/rules/i-rest-1/#i-rest-016)).
- **Detailed**: documents modified in the period, filtered on owner; no sort or limit ([I-REST-019](/kb/rules/i-rest-1/#i-rest-019)). Columns are type, document, amount chosen per type and shown as an integer, party, remarks, creator, modifier and dates ([I-REST-020](/kb/rules/i-rest-1/#i-rest-020) to [I-REST-022](/kb/rules/i-rest-1/#i-rest-022)). The displayed creation date is derived from the modification time.
- **Summaries**: new count from documents, modified count from Version rows, both by creation time. Version counts ignore company ([I-REST-023](/kb/rules/i-rest-1/#i-rest-023)). Grouped by type or by user ([I-REST-024](/kb/rules/i-rest-1/#i-rest-024), [I-REST-025](/kb/rules/i-rest-1/#i-rest-025)).

### Tax Withholding Details-India
- **Answers**: each withholding event with Indian section attributes.
- **Filters**: from and to date required, party type blank, Supplier or Customer, party ([I-REST-104](/kb/rules/i-rest-1/#i-rest-104), [I-REST-105](/kb/rules/i-rest-1/#i-rest-105)).
- **Selection**: submitted entries with a withholding document, excluding duplicates, limited to parties the user may read ([I-REST-106](/kb/rules/i-rest-1/#i-rest-106), [I-REST-107](/kb/rules/i-rest-1/#i-rest-107)).
- **Columns and figures**: taxable amount, rate and tax taken directly from the entry; company and transaction totals taken from the referenced document by type; sorted by category, date and document ([I-REST-108](/kb/rules/i-rest-1/#i-rest-108)). Current section, old section and entity columns follow category ([I-REST-109](/kb/rules/i-rest-1/#i-rest-109)).

### TDS Computation Summary-India
- **Answers**: totals per party, category and rate.
- **Filters**: as above, party type Supplier or Customer required in the browser, both dates in one fiscal year ([I-REST-104](/kb/rules/i-rest-1/#i-rest-104), [I-REST-105](/kb/rules/i-rest-1/#i-rest-105)).
- **Figures**: sums of taxable and withheld amounts per group, without extra rounding; company and PAN are not grouping keys ([I-REST-110](/kb/rules/i-rest-1/#i-rest-110)).

## Porting notes

**Framework assumptions**
- Behaviour relies on the document status lifecycle, hook order and the regional override mechanism, where the last registered override wins ([I-REST-087](/kb/rules/i-rest-1/#i-rest-087)).
- Audit protection is enforced by document events only; direct database writes are not covered by the guards (compare the bulk writes in [I-REST-047](/kb/rules/i-rest-1/#i-rest-047), [I-REST-048](/kb/rules/i-rest-1/#i-rest-048), [I-REST-052](/kb/rules/i-rest-1/#i-rest-052)).
- The activation job is queued with no explicit after-commit guard ([I-REST-003](/kb/rules/i-rest-1/#i-rest-003)).

**Concurrency hazards**
- Check-then-insert without locks for property setters, categories and turnover records ([I-REST-006](/kb/rules/i-rest-1/#i-rest-006), [I-REST-084](/kb/rules/i-rest-1/#i-rest-084), [I-REST-212](/kb/rules/i-rest-2/#i-rest-212)).
- Invoices are not locked between the C-Form tag check and submission ([I-REST-043](/kb/rules/i-rest-1/#i-rest-043)).
- Bulk update reads and writes without locking and skips document validation ([I-REST-052](/kb/rules/i-rest-1/#i-rest-052)).
- Late browser responses can overwrite newer input ([I-REST-040](/kb/rules/i-rest-1/#i-rest-040), [I-REST-243](/kb/rules/i-rest-3/#i-rest-243)). The account verification session is global and shared ([I-REST-240](/kb/rules/i-rest-2/#i-rest-240)).

**Performance**
- The detailed audit report runs one unlimited query per type, and summaries two ([I-REST-019](/kb/rules/i-rest-1/#i-rest-019), [I-REST-023](/kb/rules/i-rest-1/#i-rest-023)).

**Fragile areas, decide deliberately before copying**
- The displayed audit creation date is really the modification date ([I-REST-022](/kb/rules/i-rest-1/#i-rest-022)).
- The fiscal year used for tax depreciation is looked up without a company ([I-REST-092](/kb/rules/i-rest-1/#i-rest-092)).
- Monthly day-based allocation divides by 365 even in leap years, while yearly rows scale by 366/365 ([I-REST-095](/kb/rules/i-rest-1/#i-rest-095), [I-REST-096](/kb/rules/i-rest-1/#i-rest-096)).
- Disposal cancellation has no upper date limit ([I-REST-102](/kb/rules/i-rest-1/#i-rest-102)).
- A custom default GST rate drops the sign of reverse charge template rows ([I-REST-259](/kb/rules/i-rest-3/#i-rest-259)).
- C-Form row details are trusted as stored ([I-REST-261](/kb/rules/i-rest-3/#i-rest-261)).
- A failed account-input check in the sign-up form leaves it loading ([I-REST-244](/kb/rules/i-rest-3/#i-rest-244)). Saving the billing address with invalid authorization clears the secret but still reports success ([I-REST-252](/kb/rules/i-rest-3/#i-rest-252)).
- The C-Form total uses a database method that may not exist ([I-REST-045](/kb/rules/i-rest-1/#i-rest-045)); a row with no invoice satisfies the submission check ([I-REST-046](/kb/rules/i-rest-1/#i-rest-046)); a null in the exclusion list can stop tag cleanup ([I-REST-047](/kb/rules/i-rest-1/#i-rest-047)).
- Return polling can settle early or never ([I-REST-192](/kb/rules/i-rest-2/#i-rest-192)). The reconciliation dimension filters may never appear ([I-REST-226](/kb/rules/i-rest-2/#i-rest-226)). A document status comparison can never be true ([I-REST-235](/kb/rules/i-rest-2/#i-rest-235)).
- The stock origin address change does not trigger the intended place-of-supply refresh ([I-REST-194](/kb/rules/i-rest-2/#i-rest-194)).
- The registration status cache ignores company and date ([I-REST-197](/kb/rules/i-rest-2/#i-rest-197)).
- The ISD browser preview can differ from the server result ([I-REST-219](/kb/rules/i-rest-2/#i-rest-219)).
- Payment provider error handling assumes a response object ([I-REST-242](/kb/rules/i-rest-3/#i-rest-242)).

## Open questions

| Question | Rule |
|---|---|
| Which roles or overrides grant C-Form submit and cancel? | [I-REST-037](/kb/rules/i-rest-1/#i-rest-037) |
| Does the C-Form state data field use the link query set on it? | [I-REST-039](/kb/rules/i-rest-1/#i-rest-039) |
| Where are the Sales Invoice columns `c_form_applicable` and `c_form_no` provisioned? | [I-REST-042](/kb/rules/i-rest-1/#i-rest-042) |
| Is the database method used to store the C-Form total available at runtime? | [I-REST-045](/kb/rules/i-rest-1/#i-rest-045) |
| Which address priorities and category templates will the tax detail service apply on a given site? | [I-REST-195](/kb/rules/i-rest-2/#i-rest-195) |
| Which party-account fallback wins when party and group defaults conflict? | [I-REST-215](/kb/rules/i-rest-2/#i-rest-215) |
| What time window applies when reconciliation search dates are omitted? | [I-REST-231](/kb/rules/i-rest-2/#i-rest-231) |
| How does the payment provider settle and ensure credits are applied once? | [I-REST-251](/kb/rules/i-rest-3/#i-rest-251) |
| Does any later step correct the sign of rescaled reverse charge template rows? | [I-REST-259](/kb/rules/i-rest-3/#i-rest-259) |

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/i-rest-1/) | I-REST-001 to I-REST-120 |
| [Part 2](/kb/rules/i-rest-2/) | I-REST-121 to I-REST-240 |
| [Part 3](/kb/rules/i-rest-3/) | I-REST-241 to I-REST-261 |
