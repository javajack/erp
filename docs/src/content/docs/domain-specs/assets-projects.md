---
title: "Fixed assets and projects"
description: "Scope, records, lifecycles, asset categories, registration, submission and status of fixed assets."
sidebar:
  order: 110
---

&lt;!-- parts:start -->
:::note[This specification has 5 parts]
1. [Fixed assets and projects](/domain-specs/assets-projects/): 31 requirements, AST-R-001 to AST-R-159
2. [Fixed assets and projects (part 2)](/domain-specs/assets-projects-2/): 28 requirements, AST-R-030 to AST-R-057
3. [Fixed assets and projects (part 3)](/domain-specs/assets-projects-3/): 43 requirements, AST-R-058 to AST-R-100
4. [Fixed assets and projects (part 4)](/domain-specs/assets-projects-4/): 57 requirements, AST-R-101 to AST-R-157
5. [Fixed assets and projects (part 5)](/domain-specs/assets-projects-5/)

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

## Scope

This specification covers fixed assets (acquisition, capitalisation, depreciation, revaluation, repair, movement, maintenance, disposal, splitting, reports) and projects (projects, tasks, timesheets, project costing and budgets seen from a project).

It is written in five parts:

| Part | Contents |
|---|---|
| 1 (this page) | Scope, records, lifecycles, asset categories, asset registration, submission, cancellation and status |
| 2 | Depreciation terms, schedules, calculation methods, shifts, booking |
| 3 | Disposal, splitting, capitalisation, repair, movement, maintenance, revaluation, reports |
| 4 | Projects, tasks, timesheets, project costing and budgets |
| 5 | Worked examples, settings, architecture-neutral requirements, India, competitors, defects not to copy, open questions, traceability |

It leaves to other pages: the general ledger kernel and period locking; stock valuation, serial and batch tracking; purchase and sales documents (including the sales invoice that sells an asset); the budget engine that stops purchases; payroll and expense claims.

The asset and project rules behind the requirements in every part have been read twice, the second time line by line against the code, and each requirement that cites a revised rule was re-checked against it.

Two conventions apply throughout. **Carrying value** is what is left of an asset's value after depreciation; it is held on the asset header and, for depreciating assets, on each finance book row. A **finance book** is a named set of depreciation terms for one asset (for example one for company accounts and one for income tax). Where a rule says a value is read as a number, a missing or unreadable value counts as zero ([E-ASSETS-001](/kb/rules/e-assets-1/#e-assets-001)).

## Concepts and records

| Record | What it represents | Key data | ERPNext name |
|---|---|---|---|
| Asset | One fixed asset, or a quantity of identical ones | net purchase amount, additional cost, quantity, category, location, custodian, availability date, type (normal, existing, composite, composite component), status | Asset |
| Asset category | Defaults for a class of assets | work-in-progress switch, non-depreciable flag, book terms, accounts per company | Asset Category, Asset Category Account |
| Finance book row | Depreciation terms of one asset (or category) for one book | method, number of depreciations, frequency in months, start date, salvage value and percentage, rate, carrying value, booked count, daily and shift flags, extra life in months | Asset Finance Book |
| Depreciation schedule | The plan of charges for one asset and one book | method, rate, opening figures, status | Asset Depreciation Schedule |
| Schedule row | One dated charge | date, amount, accumulated amount, journal link, shift | Depreciation Schedule |
| Asset capitalisation | Consumes stock, assets and services into a composite asset | target, three item tables, totals | Asset Capitalization |
| Asset repair | A repair, optionally added to asset value | failure and completion times, status, parts, invoice shares, life increase | Asset Repair |
| Asset movement | Receipt, issue or transfer of assets | purpose, date and time, locations, custodians | Asset Movement |
| Location | A tree of physical places with map shapes | parent, group flag, map data, area | Location |
| Value adjustment | Revaluation up or down | date, new value, difference, book, journal | Asset Value Adjustment |
| Shift allocation | Re-planning of shift-based charges | asset, book, rows with shifts | Asset Shift Allocation |
| Shift factor | Weight of a named shift | factor, default flag | Asset Shift Factor |
| Maintenance plan, task, log, team | Periodic upkeep of an asset | periodicity, due date, assignee, status | Asset Maintenance, Asset Maintenance Task, Asset Maintenance Log, Asset Maintenance Team |
| Asset activity | Audit line on an asset | subject, user, time | Asset Activity |
| Project | A piece of work with team, plan, progress and money | status, progress method, dates, totals, users | Project, Project User |
| Project template | Named set of template tasks | tasks, project type, disabled | Project Template |
| Task | A unit of work in a tree | subject, parent, status, dates, weight, progress, dependencies | Task, Task Depends On, Task Type |
| Timesheet | Time logs of one person, priced | employee, currency, exchange rate, totals, status | Timesheet |
| Time log | One row of a timesheet | activity, times, hours, billable flag, rates, amounts, invoice link | Timesheet Detail |
| Activity type and activity cost | Kind of work and its hourly rates | default and per-employee cost and billing rate | Activity Type, Activity Cost |
| Project update | A progress request and its replies | date, sent flag, replies | Project Update |

Field names used in this page, with their ERPNext names:

| Neutral term | ERPNext field |
|---|---|
| Carrying value | `value_after_depreciation` |
| Net purchase amount, purchase amount | `net_purchase_amount`, `purchase_amount` |
| Salvage (expected residual) | `expected_value_after_useful_life` |
| Number of depreciations, frequency | `total_number_of_depreciations`, `frequency_of_depreciation` |
| Extra life in months | `increase_in_asset_life` |
| Availability date | `available_for_use_date` |

~~~mermaid
flowchart LR
  CAT[Asset category] --> A[Asset]
  P[Purchase receipt or invoice] --> A
  CAP[Capitalisation] --> A
  A --> FB[Finance book rows]
  FB --> S[Schedule and rows]
  S --> J[Depreciation journals]
  REP[Repair] --> A
  ADJ[Value adjustment] --> A
  MOV[Movement] --> A
  PT[Project template] --> PR[Project]
  PR --> T[Task tree]
  TS[Timesheet rows] --> T
  TS --> PR
  TS --> SI[Sales invoice]
~~~

## Lifecycles

### Asset

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit
  Submitted --> PartiallyDepreciated: depreciation booked
  PartiallyDepreciated --> FullyDepreciated: value reaches salvage
  Submitted --> Scrapped: scrap
  Submitted --> Sold: sales invoice
  Submitted --> Capitalized: consumed by capitalisation
  Submitted --> Cancelled: cancel
~~~

| Status | When it applies | Rules |
|---|---|---|
| Draft, Work In Progress | Unsubmitted; Work In Progress for a draft composite | ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |
| Submitted | Submitted and no other status applies | ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |
| Partially Depreciated, Fully Depreciated | Derived from the carrying value (of the default or first book, or of the asset header when depreciation is not calculated); the manual fully depreciated flag also gives Fully Depreciated | ([E-ASSETS-044](/kb/rules/e-assets-1/#e-assets-044)) |
| Scrapped, Sold | Scrap journal; or disposal date plus a submitted non-return sales invoice | ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |
| Capitalized | Forced when a capitalisation consumes the asset | ([E-ASSETS-136](/kb/rules/e-assets-2/#e-assets-136)) |
| Out of Order, In Maintenance | Overlay from a pending repair or due maintenance | ([E-ASSETS-042](/kb/rules/e-assets-1/#e-assets-042)) |
| Cancelled | Cancelled document | ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |

| Transition | Trigger | Checks | Effects | Rules |
|---|---|---|---|---|
| Draft to Submitted | User submits | availability date, capitalisation for composites | receipt movement, ledger posting if eligible, schedules activated | ([E-ASSETS-033](/kb/rules/e-assets-1/#e-assets-033), [E-ASSETS-034](/kb/rules/e-assets-1/#e-assets-034), [E-ASSETS-035](/kb/rules/e-assets-1/#e-assets-035)) |
| Submitted or depreciated to Cancelled | User cancels | only Submitted, Partially or Fully Depreciated | movements, journals, schedules, capitalisations cancelled; ledger reversed | ([E-ASSETS-037](/kb/rules/e-assets-1/#e-assets-037), [E-ASSETS-038](/kb/rules/e-assets-1/#e-assets-038)) |
| To Scrapped | Scrap action | state and date bounds | depreciation to date, disposal journal | ([E-ASSETS-092](/kb/rules/e-assets-1/#e-assets-092), [E-ASSETS-093](/kb/rules/e-assets-1/#e-assets-093), [E-ASSETS-095](/kb/rules/e-assets-1/#e-assets-095)) |
| Scrapped back | Restore action | a scrap journal must exist | reversals, new schedules, journal cancelled | ([E-ASSETS-096](/kb/rules/e-assets-1/#e-assets-096)) |

### Depreciation schedule and row

| Transition | Trigger | Checks | Effects | Rules |
|---|---|---|---|---|
| Draft to Active | Asset submission | asset submitted and calculating depreciation | schedule becomes live | ([E-ASSETS-158](/kb/rules/e-assets-2/#e-assets-158), [E-ASSETS-162](/kb/rules/e-assets-2/#e-assets-162)) |
| Active to Cancelled | Replacement or asset cancel | asset not submitted, unless journals are preserved | journals cancelled, or kept on replacement | ([E-ASSETS-159](/kb/rules/e-assets-2/#e-assets-159), [E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163)) |
| Row unbooked to booked | Depreciation journal | expense-root debit line | row linked, carrying value lowered | ([E-ASSETS-089](/kb/rules/e-assets-1/#e-assets-089)) |
| Row booked to unbooked | Journal cancelled | same | link cleared, value restored | ([E-ASSETS-090](/kb/rules/e-assets-1/#e-assets-090)) |

An active schedule is never edited: it is copied, rebuilt and swapped ([E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163), [E-ASSETS-243](/kb/rules/e-assets-3/#e-assets-243)).

### Other asset documents

| Document | States and transitions | Rules |
|---|---|---|
| Capitalisation | Draft, Submitted, Cancelled; submit needs at least one consumed row | ([E-ASSETS-113](/kb/rules/e-assets-1/#e-assets-113), [E-ASSETS-114](/kb/rules/e-assets-1/#e-assets-114)) |
| Repair | Draft with status Pending, Completed or Cancelled; only Completed can be submitted; then Cancelled | ([E-ASSETS-218](/kb/rules/e-assets-2/#e-assets-218), [E-ASSETS-224](/kb/rules/e-assets-2/#e-assets-224), [E-ASSETS-225](/kb/rules/e-assets-2/#e-assets-225)) |
| Movement | Draft, Submitted, Cancelled; both submit and cancel recompute location and custodian | ([E-ASSETS-215](/kb/rules/e-assets-2/#e-assets-215)) |
| Value adjustment | Draft, Submitted, Cancelled | ([E-ASSETS-252](/kb/rules/e-assets-3/#e-assets-252)) |
| Shift allocation | Draft, Submitted, Cancelled; cancel restores the earlier schedule | ([E-ASSETS-243](/kb/rules/e-assets-3/#e-assets-243), [E-ASSETS-244](/kb/rules/e-assets-3/#e-assets-244)) |
| Maintenance task | Planned and Overdue swap with the due date; Cancelled or completed closes an occurrence | ([E-ASSETS-196](/kb/rules/e-assets-2/#e-assets-196), [E-ASSETS-205](/kb/rules/e-assets-2/#e-assets-205), [E-ASSETS-207](/kb/rules/e-assets-2/#e-assets-207)) |
| Maintenance log | Draft Planned or Overdue; submitted as Completed or Cancelled; retired drafts set Cancelled | ([E-ASSETS-199](/kb/rules/e-assets-2/#e-assets-199), [E-ASSETS-204](/kb/rules/e-assets-2/#e-assets-204), [E-ASSETS-205](/kb/rules/e-assets-2/#e-assets-205)) |

### Project, task, timesheet

~~~mermaid
stateDiagram-v2
  [*] --> Open
  Open --> Working: time logged
  Working --> PendingReview
  Open --> Overdue: end date passed
  Working --> Completed
  Completed --> Open: reopen
  Open --> Cancelled
~~~

| Record | Transition | Trigger | Checks and effects | Rules |
|---|---|---|---|---|
| Project | Open to Completed and back | automatic from percent complete, unless On hold or Cancelled or method Manual | hand completion below 100 percent refused | ([E-PROJECTS-163](/kb/rules/e-projects-2/#e-projects-163), [E-PROJECTS-166](/kb/rules/e-projects-2/#e-projects-166), [E-PROJECTS-167](/kb/rules/e-projects-2/#e-projects-167)) |
| Project | to Completed or Cancelled with tasks | set-status action | all tasks set, predecessors first | ([E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193), [E-PROJECTS-194](/kb/rules/e-projects-2/#e-projects-194)) |
| Task | to Completed | user, time log | predecessors closed; assignments closed | ([E-PROJECTS-242](/kb/rules/e-projects-2/#e-projects-242), [E-PROJECTS-295](/kb/rules/e-projects-3/#e-projects-295)) |
| Task | to Overdue | daily job | not Pending Review with a future review date | ([E-PROJECTS-268](/kb/rules/e-projects-3/#e-projects-268), [E-PROJECTS-269](/kb/rules/e-projects-3/#e-projects-269)) |
| Task | Completed to other | user | completion data cleared | ([E-PROJECTS-244](/kb/rules/e-projects-3/#e-projects-244)) |
| Timesheet | Draft, Submitted, Cancelled; derived Partially Billed, Billed, Completed | submit, billing | see part 4 | ([E-PROJECTS-290](/kb/rules/e-projects-3/#e-projects-290)) |
| Timesheet draft | to Cancelled | discard | status written directly | ([E-PROJECTS-282](/kb/rules/e-projects-3/#e-projects-282)) |
| Project update | sent 0 to sent 1 | daily summary job | replies mailed | ([E-PROJECTS-184](/kb/rules/e-projects-2/#e-projects-184), [E-PROJECTS-186](/kb/rules/e-projects-2/#e-projects-186)) |

## Requirements: numeric conventions and asset categories

### AST-R-001 Numeric conversion and rounding method
The system must read numeric inputs leniently (strip thousands separators; treat missing or unconvertible values as zero; integers by integer then truncated-float conversion) and must round only where a precision is given, with one configured rounding method. ([E-ASSETS-001](/kb/rules/e-assets-1/#e-assets-001))

| Method | Behaviour |
|---|---|
| Legacy banker's (the fallback when unset) | Scale by ten to the precision, round to 8 decimals, then nearest integer; an exact half goes to even at precision 0 and toward positive infinity otherwise; unscale |
| Modern banker's | Scale the absolute value, round to 12 places, round half to even within a tolerance of 2 to the power (log2 of the scaled magnitude minus 52) when that tolerance is below 0.5; restore sign and scale; zero stays zero |
| Commercial | Add one signed unit of floating-point spacing, then round halves away from zero; zero (or spacing at least a quarter step) gives zero; very large values use exact decimal rounding |

Refusal: an unknown rounding method stops with a configuration error. ([E-ASSETS-001](/kb/rules/e-assets-1/#e-assets-001))

On asset validation the net purchase amount and the opening accumulated depreciation are rounded to their own field precision when non-zero. ([E-ASSETS-001](/kb/rules/e-assets-1/#e-assets-001))

### AST-R-002 Asset category settings
A category must hold, per finance book, method, number of depreciations, frequency, salvage percentage, rate and daily and shift flags, and, per company, the fixed asset, accumulated depreciation, depreciation expense and capital work in progress accounts. Saving must check in this order:

1. Non-depreciable cannot be selected while any asset of the category that calculates depreciation is Submitted, Partially Depreciated, In Maintenance or Out of Order. ([E-ASSETS-148](/kb/rules/e-assets-2/#e-assets-148))
2. Each book: count and frequency at least 1 (integers); salvage percentage 0 to 100 inclusive; rate not negative. Zero salvage and zero rate are allowed. ([E-ASSETS-149](/kb/rules/e-assets-2/#e-assets-149))
3. Each populated account must use the company's default currency; the first mismatch is reported with row and role. ([E-ASSETS-150](/kb/rules/e-assets-2/#e-assets-150))
4. Each populated role must have the matching account type (fixed asset, accumulated depreciation, depreciation, capital work in progress), then belong to the company, be a leaf and be enabled, checked in that order. ([E-ASSETS-151](/kb/rules/e-assets-2/#e-assets-151))
5. With work in progress enabled, every listed company needs a work-in-progress account on the row or on the company record. An empty table passes. ([E-ASSETS-152](/kb/rules/e-assets-2/#e-assets-152))
6. An account role already filled for a company cannot be changed or removed (compared against the last current row per company) while an asset of that company and category exists that is not cancelled, not Sold, Scrapped or Capitalized, and is submitted or carries a purchase receipt or invoice. ([E-ASSETS-153](/kb/rules/e-assets-2/#e-assets-153))

### AST-R-003 Account resolution
Every posting must resolve accounts from the category row for the asset's company, with company fallbacks. ([E-ASSETS-066](/kb/rules/e-assets-1/#e-assets-066), [E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105))

- The fixed asset account is always required from the category. ([E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105))
- Unless the category is non-depreciable, missing accumulated depreciation and depreciation expense accounts are each filled from the company record, and both are then required. ([E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105))
- A general lookup takes the category account and falls back to the company field of the same name; a missing result is refused (asking for company setup, or category or company setup when a category is known). ([E-ASSETS-066](/kb/rules/e-assets-1/#e-assets-066))
- Category account lookup: a fixed-asset item's category replaces a supplied category; otherwise, when category or company is missing, a supplied account that is not a fixed asset account is discarded, and if no account remains the category and company are loaded from the asset or both cleared. ([E-ASSETS-154](/kb/rules/e-assets-2/#e-assets-154))
- For capital posting the work-in-progress account comes from category then company; a failed work-in-progress lookup is ignored unless the caller explicitly asks for it to be enforced (off by default; the capital posting does not ask, so the account is then left empty on its ledger row). A missing fixed account is refused. ([E-ASSETS-049](/kb/rules/e-assets-1/#e-assets-049))

## Requirements: registering an asset

### AST-R-004 Validation order and total cost
Saving a draft asset must check, in order: category restriction; precision; linked purchases and row selection; asset values; opening balance; reference; item; cost center; defaults; amount comparison; finance books; salvage synchronisation. The manual fully-depreciated flag is cleared for assets that calculate depreciation. ([E-ASSETS-002](/kb/rules/e-assets-1/#e-assets-002)) Before saving, total cost = net purchase amount + additional cost, and the base status is derived without the maintenance overlay. ([E-ASSETS-003](/kb/rules/e-assets-1/#e-assets-003))

- The checks run on save and on submit, not on an update after submission, and are skipped for assets created automatically from purchase documents. Total cost is set on a draft save only. ([E-ASSETS-002](/kb/rules/e-assets-1/#e-assets-002), [E-ASSETS-003](/kb/rules/e-assets-1/#e-assets-003))

### AST-R-005 Category and depreciation choice
Calculation of depreciation must be refused for a category marked non-depreciable (turn calculation off or change category). The supplied category is used before item defaults. ([E-ASSETS-004](/kb/rules/e-assets-1/#e-assets-004)) A missing category is filled from the item; with an item and no finance books the category's books are copied, checking the user's category visibility only when requested and permissions apply. Company ownership defaults the owner company to the asset company. ([E-ASSETS-016](/kb/rules/e-assets-1/#e-assets-016)) Each copied book takes, in category row order: method, count, frequency, daily and shift flags, percentage, rate; salvage = net amount × (percentage / 100) with no explicit rounding; start date = the category's, else the month end of the availability date or today. ([E-ASSETS-065](/kb/rules/e-assets-1/#e-assets-065)) Before the category defaults are returned to a user, the category must be visible to that user. ([E-ASSETS-064](/kb/rules/e-assets-1/#e-assets-064))

- The restriction tests the category on the asset at that step and is not repeated after a missing category is filled from the item. ([E-ASSETS-004](/kb/rules/e-assets-1/#e-assets-004))
- A calculating asset without finance book rows is refused by the depreciation checks before the category books can be copied. ([E-ASSETS-016](/kb/rules/e-assets-1/#e-assets-016))

### AST-R-006 Item, cost center and company
The item must exist, be enabled, be a fixed-asset item and not be a stock item (refusals in that order). ([E-ASSETS-014](/kb/rules/e-assets-1/#e-assets-014)) An explicit cost center must belong to the company and not be a group; with none, the company must have a depreciation cost center (not copied onto the asset). ([E-ASSETS-015](/kb/rules/e-assets-1/#e-assets-015)) The purchase invoice's company (else the receipt's) must equal the asset company; an existing asset must not reference an invoice. ([E-ASSETS-013](/kb/rules/e-assets-1/#e-assets-013))

### AST-R-007 Purchase link and quantity ceiling
Except during a split, each linked receipt and invoice must not be a draft (a cancelled one does not fail this test). ([E-ASSETS-005](/kb/rules/e-assets-1/#e-assets-005)) For the selected document and item, the quantity of other non-cancelled assets linked to it plus the requested quantity must not exceed the item quantity on the document; equality passes, and two empty sums are both zero. Quantities are compared in the document's transaction unit (no unit conversion) and purchase returns are not subtracted. The refusal reports document, purchased, existing and requested quantities. ([E-ASSETS-006](/kb/rules/e-assets-1/#e-assets-006))

Architecture-neutral requirement: two assets saved at once must not both consume the same remaining quantity (the source takes no lock). ([E-ASSETS-006](/kb/rules/e-assets-1/#e-assets-006))

### AST-R-008 Purchase row selection
For assets that are neither existing nor composite, the purchase amount is copied from the net amount (even with no reference), and the chosen item row is recorded on the receipt, else the invoice. ([E-ASSETS-007](/kb/rules/e-assets-1/#e-assets-007)) Row selection among rows of the same item: ([E-ASSETS-008](/kb/rules/e-assets-1/#e-assets-008))

1. On an existing record or a split, keep a matching stored row.
2. Otherwise keep rows whose quantity less the quantity already linked (assets with document status below cancelled, excluding this one) covers the request.
3. Prefer the stored row, then the first row whose base net rate, or valuation rate × conversion factor (default 1), multiplied by asset quantity equals the net amount after rounding both to net purchase precision.
4. Otherwise use the sole candidate, or leave unset.

When a user picks a purchase document, the lookup returns the first row (current row first) with a strictly positive remaining quantity, with net amount = valuation rate × conversion factor (or 1) × remaining quantity, plus company, posting date, cost center and location; it refuses when no quantity remains. ([E-ASSETS-072](/kb/rules/e-assets-1/#e-assets-072)) Only receipts and invoices are accepted, and the user needs write on assets, read on the document, a matching item row and, if an asset is given, write on it. ([E-ASSETS-071](/kb/rules/e-assets-1/#e-assets-071))

- On entry, a draft asset names either a receipt or an invoice: choosing one clears and locks the other and requires its item row; with neither chosen both are asked for. Existing and composite assets have these references cleared while unsubmitted, and all of them are read-only after submission. ([E-ASSETS-366](/kb/rules/e-assets-4/#e-assets-366))

### AST-R-009 Purchase basis and amounts
An asset that is not composite must have a non-zero net purchase amount; composites may have zero (negative values are not rejected, see part 5). ([E-ASSETS-009](/kb/rules/e-assets-1/#e-assets-009)) For assets other than existing ones, a non-zero net amount must equal the purchase amount exactly, without further rounding. ([E-ASSETS-017](/kb/rules/e-assets-1/#e-assets-017)) With category work in progress enabled, an asset that is neither existing nor composite must reference a receipt or invoice, and an invoice used without a receipt must update stock. ([E-ASSETS-010](/kb/rules/e-assets-1/#e-assets-010))

### AST-R-010 Depreciation eligibility and opening balances
With calculation on, the asset must have finance books, must not be flagged fully depreciated and must have an availability date; except for existing assets, availability must not be before purchase (equality allowed). ([E-ASSETS-011](/kb/rules/e-assets-1/#e-assets-011)) Opening accumulated depreciation and opening count are cleared on all types except existing assets. An existing asset without automatic calculation may carry an opening balance up to and including the net purchase amount. ([E-ASSETS-012](/kb/rules/e-assets-1/#e-assets-012))

### AST-R-011 Several finance books
With depreciation calculated and more than one book, book names must be unique and not blank (duplicate test first, per row). ([E-ASSETS-018](/kb/rules/e-assets-1/#e-assets-018))

### AST-R-012 Salvage value and percentage
Salvage value and salvage percentage must be kept consistent; skip for splits, when calculation is off, and at zero net cost. ([E-ASSETS-019](/kb/rules/e-assets-1/#e-assets-019))

- Compare each row with its previous saved version (zero for new rows). If the user changed both, keep both.
- If only the value changed and it differs from net × percentage / 100 at net precision: percentage = round(value × 100 / net) at percentage precision.
- Otherwise, when the percentage changed, or the net amount changed with a non-zero percentage: value = round(net × percentage / 100) at net precision.
- On entry, changing the percentage or the value recomputes the other (without retriggering), and a changed net purchase amount recomputes the value of every row with a non-zero percentage and refreshes its rate. ([E-ASSETS-370](/kb/rules/e-assets-4/#e-assets-370))

### AST-R-013 Declining-balance rate
The system must derive a rate only for Double Declining Balance and Written Down Value. ([E-ASSETS-052](/kb/rules/e-assets-1/#e-assets-052), [E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053))

- Double declining: rate = round(200.0 / ((round(count, 2) × frequency) / 12), system precision, default 2). ([E-ASSETS-052](/kb/rules/e-assets-1/#e-assets-052))
- Written down value: keep a supplied non-zero rate during validation, or when there is no numeric residual. Otherwise current value = the given non-zero current value, else net less opening balance; pending years = ((round(total count, 2) − opening count − booked count) × frequency + extra life in months) / 12 (a filled booked count already includes the opening count, so opening periods are then deducted twice); rate = round(100 × (1 − (residual / current value)^(1 / pending years)), system precision, default 2). ([E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053))

The source guards neither denominator. ([E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053))

Design decision: refuse a zero current value or zero pending years, because an undefined rate cannot be posted.

### AST-R-014 Entered rates are preserved
A written-down-value rate counts as typed by the user only when non-zero: with no salvage it is always typed; otherwise it is typed when, at book-rate precision, it differs from the rate derived from method, residual, count and frequency. ([E-ASSETS-024](/kb/rules/e-assets-1/#e-assets-024)) After book validation, a stored rate is replaced by the newly derived one only when the row already existed before the save, method is Written Down Value, salvage is non-zero, the typed flag is off, old and new rates are equal at row precision, and the previous rate was derived from the previous inputs. The classification is then saved. ([E-ASSETS-023](/kb/rules/e-assets-1/#e-assets-023))

- On entry, a rate is suggested when method, expected residual, frequency or count changes, only if count, frequency and residual are all non-zero, and never over a typed written-down-value rate; a suggested rate is rounded at rate precision and marked not typed, while editing the rate marks it typed when non-zero. ([E-ASSETS-371](/kb/rules/e-assets-4/#e-assets-371))

### AST-R-015 Finance book validation
For each book, with expected residual rounded to net precision and a missing start date defaulted to the month end of the availability month, the system must check the following. The order is: residual, start date, count, frequency, written down inputs, opening figures, first period length. The checks run on draft save and on submission, only when calculation is on and the asset is not a split. ([E-ASSETS-025](/kb/rules/e-assets-1/#e-assets-025))

| Check | Refusal condition | Rules |
|---|---|---|
| Residual | negative, or at least the net cost | ([E-ASSETS-025](/kb/rules/e-assets-1/#e-assets-025)) |
| Start date | missing, before purchase date, or before availability (equal passes) | ([E-ASSETS-030](/kb/rules/e-assets-1/#e-assets-030)) |
| Count, then frequency | not strictly positive | ([E-ASSETS-029](/kb/rules/e-assets-1/#e-assets-029)) |
| Written down inputs | method is Written Down Value and both rate and residual are zero | ([E-ASSETS-027](/kb/rules/e-assets-1/#e-assets-027)) |
| Opening figures (existing assets only; otherwise cleared) | opening balance above round(net − round(residual)) at net precision; a balance without a booked count; total count at or below the opening count. No balance clears the count | ([E-ASSETS-028](/kb/rules/e-assets-1/#e-assets-028)) |
| First period length | with zero opening count and an availability date: availability earlier than (start − frequency months, month end kept) | ([E-ASSETS-026](/kb/rules/e-assets-1/#e-assets-026)) |

- On entry, a start date earlier than the availability date is cleared with a warning; an equal date is accepted. ([E-ASSETS-372](/kb/rules/e-assets-4/#e-assets-372))

### AST-R-016 Draft residual floor
When a draft schedule has rows, let m be its largest accumulated amount (ignore zero). If the expected residual is empty it takes round(net − m, net precision) in memory; a non-zero residual below that figure is refused; larger residuals are accepted. ([E-ASSETS-032](/kb/rules/e-assets-1/#e-assets-032))

### AST-R-017 Initial carrying value and booked count
Carrying value = net cost − opening depreciation + additional cost, saved on the header and, with calculation on, on every book (splits keep their own values). ([E-ASSETS-022](/kb/rules/e-assets-1/#e-assets-022)) Each book's booked count = opening count + number of its active schedule rows that have a journal. ([E-ASSETS-031](/kb/rules/e-assets-1/#e-assets-031))

### AST-R-018 Draft schedules follow the asset
On every save of a calculating asset (not a split) the system must fill missing rates, create a draft schedule per book or re-evaluate the existing one, then check residuals and set booked counts. ([E-ASSETS-020](/kb/rules/e-assets-1/#e-assets-020)) A draft is regenerated when it has no rows or its method is not Manual; a populated manual draft is regenerated only when net amount, opening balance or count, method, total count, frequency, first date against the start date, or expected residual differ. ([E-ASSETS-021](/kb/rules/e-assets-1/#e-assets-021))

## Requirements: submission, cancellation, status

### AST-R-019 Submit
Design decision: submission is atomic. It must, in order: check availability, create and submit a receipt movement, post to the ledger if the asset is unbooked, not a composite component and eligible, activate draft schedules (calculating assets that are not splits), set status and log. ([E-ASSETS-034](/kb/rules/e-assets-1/#e-assets-034)) Availability is required except for composite components, and every book start date must be on or after it, even when depreciation is not calculated (a composite component without an availability date is compared against today). ([E-ASSETS-035](/kb/rules/e-assets-1/#e-assets-035)) A composite needs a submitted capitalisation targeting it; a split may rely on the capitalisation of its source. ([E-ASSETS-033](/kb/rules/e-assets-1/#e-assets-033))

- The asset entry form also blocks submitting a composite asset that has no active capitalisation, and offers to create one for a draft. ([E-ASSETS-361](/kb/rules/e-assets-4/#e-assets-361))

### AST-R-020 Initial receipt movement
The receipt movement records asset, destination location, receiving custodian and company, references the receipt (else the invoice), and is dated at that document's posting date and time, else the purchase date. ([E-ASSETS-036](/kb/rules/e-assets-1/#e-assets-036))

### AST-R-021 Capital posting eligibility
Composite assets are eligible. Others need a receipt or a stock-updating invoice. For an invoice, a ledger row of that voucher on the fixed asset account blocks posting, otherwise a row on the work-in-progress account permits it; for a receipt a row on the work-in-progress account is required. The ledger search includes cancelled rows. A missing fixed asset account is refused at this test even when work in progress accounting is off. ([E-ASSETS-048](/kb/rules/e-assets-1/#e-assets-048)) For a composite, posting is suppressed when there is no submitted capitalisation targeting it, or that capitalisation already debited the target fixed asset account. ([E-ASSETS-051](/kb/rules/e-assets-1/#e-assets-051))

### AST-R-022 Transfer into use
Effects: general ledger. When eligible and (composite, or linked purchase with a non-zero purchase amount) and the availability date is today or earlier, post on the availability date, on the asset cost center: ([E-ASSETS-050](/kb/rules/e-assets-1/#e-assets-050))

| Debit | Credit | Amount |
|---|---|---|
| Fixed asset account | Capital work in progress account | purchase amount (same in company and account currency) |

The amount excludes additional asset cost, and a missing availability date counts as today. Both lines are posted together and the asset is marked booked only when the batch is not empty. Reversal: asset cancellation reverses the voucher and clears the flag, except for composite components. ([E-ASSETS-050](/kb/rules/e-assets-1/#e-assets-050), [E-ASSETS-037](/kb/rules/e-assets-1/#e-assets-037))

### AST-R-023 Delayed posting job
Daily, for every category with work in progress on, the system must post each submitted, unbooked asset whose availability date is today or earlier (including missed days) and that passes the posting eligibility test. Each asset runs in its own savepoint: a failure rolls back only that asset, is logged, and the run continues. ([E-ASSETS-055](/kb/rules/e-assets-1/#e-assets-055), [E-ASSETS-056](/kb/rules/e-assets-1/#e-assets-056))

### AST-R-024 Cancel an asset
Only Submitted, Partially Depreciated and Fully Depreciated assets can be cancelled. In Maintenance and Out of Order get a distinct refusal (complete the outstanding work); other states are refused by name. ([E-ASSETS-038](/kb/rules/e-assets-1/#e-assets-038)) Cancel then: cancels movements; cancels depreciation journals and active schedules; sets status; cancels capitalisations targeting the asset (other than one that started this cancellation); reverses the asset's own ledger voucher and clears the booked flag (neither for composite components); logs. ([E-ASSETS-037](/kb/rules/e-assets-1/#e-assets-037))

- Every submitted movement containing the asset is cancelled as a whole; permissions are bypassed only for a receipt movement that contains just this asset. ([E-ASSETS-039](/kb/rules/e-assets-1/#e-assets-039))
- With calculation on, every journal linked from each active book schedule is cancelled. Otherwise all manual depreciation vouchers are cancelled and the carrying value becomes net − opening depreciation (without additional cost). ([E-ASSETS-040](/kb/rules/e-assets-1/#e-assets-040))

### AST-R-025 Delete a draft
Deleting a draft asset must delete its draft schedules and then its activity records. Creation is logged. ([E-ASSETS-041](/kb/rules/e-assets-1/#e-assets-041))

- Deletion also runs the shared transaction clean-up: a cancelled asset is refused under the immutable ledger; otherwise its reposting and unreconciliation references and its unsubmitted serial and batch bundles are removed, and, when linked-ledger deletion is switched on, its exchange gain or loss journal and its payment, general and stock ledger rows are deleted. ([E-ASSETS-041](/kb/rules/e-assets-1/#e-assets-041), [E-ASSETS-410](/kb/rules/e-assets-4/#e-assets-410))

### AST-R-026 Status derivation
The base status must be: Draft composite is Work In Progress, other drafts Draft; Cancelled; submitted is Submitted, then Scrapped if a scrap journal exists, then Sold if a disposal date exists and at least one submitted non-return sales invoice includes the asset. ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) Otherwise the carrying value and residual are those of the default or first book when calculation is on, else the header carrying value and zero: at or below residual is Fully Depreciated, else below net amount is Partially Depreciated, else the manual fully-depreciated flag gives Fully Depreciated, else Submitted. ([E-ASSETS-044](/kb/rules/e-assets-1/#e-assets-044))

Overlay for submitted, undisposed assets: a Pending repair (not cancelled) gives Out of Order, even over Fully Depreciated; else an asset requiring maintenance with a draft Planned or Overdue log due today or earlier is In Maintenance unless fully depreciated. An explicitly supplied status is stored unchanged. ([E-ASSETS-042](/kb/rules/e-assets-1/#e-assets-042)) A daily job recomputes status for submitted, undisposed assets that require maintenance. ([E-ASSETS-054](/kb/rules/e-assets-1/#e-assets-054))

- The derivation has no Capitalized state, so a recomputation without an explicit status does not restore it. ([E-ASSETS-042](/kb/rules/e-assets-1/#e-assets-042))
- The daily job has no per-asset error handling: one failure stops the rest of the run. ([E-ASSETS-054](/kb/rules/e-assets-1/#e-assets-054))

### AST-R-027 Carrying value lookups
A requested book value is the header value without calculation, the first book's value when no book is named, else the first matching book (or nothing), rounded at net precision. ([E-ASSETS-045](/kb/rules/e-assets-1/#e-assets-045)) The header carrying value of a calculating asset is kept equal to the default book's (else first book's); a missing default book is filled from the company default. ([E-ASSETS-046](/kb/rules/e-assets-1/#e-assets-046)) Public lookup needs write on at least one of value adjustment, capitalisation or repair, plus select or read on the asset; the internal lookup returns the header value unrounded when calculation is off. ([E-ASSETS-069](/kb/rules/e-assets-1/#e-assets-069)) Whether a submitted capitalisation targets an asset is disclosed only with permission on the asset. ([E-ASSETS-070](/kb/rules/e-assets-1/#e-assets-070)) The manual depreciation history of an asset is the non-cancelled ledger rows against it on the depreciation expense account with a non-zero debit, oldest first, any voucher type. ([E-ASSETS-047](/kb/rules/e-assets-1/#e-assets-047))

- Reading the manual depreciation history first resolves the category accounts and is refused as a whole when the fixed asset account is missing, or, for a depreciable category, when category and company together lack either depreciation account. This also applies while cancelling an asset that does not calculate depreciation. ([E-ASSETS-411](/kb/rules/e-assets-4/#e-assets-411))

### AST-R-028 Activity log and permissions
Each significant event must add an activity record with user and time (inserted by the system) ([E-ASSETS-109](/kb/rules/e-assets-1/#e-assets-109)). Activity access follows asset visibility: the list is filtered to visible assets for users with asset select (Administrator and users without asset select get no list filter), and a single record is denied without asset select or visibility. ([E-ASSETS-110](/kb/rules/e-assets-1/#e-assets-110), [E-ASSETS-111](/kb/rules/e-assets-1/#e-assets-111))

### AST-R-029 Drafts created from an asset
Actions on an asset create unsaved drafts only: maintenance plan ([E-ASSETS-059](/kb/rules/e-assets-1/#e-assets-059)), repair ([E-ASSETS-060](/kb/rules/e-assets-1/#e-assets-060)), capitalisation targeting it ([E-ASSETS-061](/kb/rules/e-assets-1/#e-assets-061)), value adjustment ([E-ASSETS-062](/kb/rules/e-assets-1/#e-assets-062)), sales invoice for a given quantity with disposal income account, depreciation cost center and the asset's dimensions ([E-ASSETS-058](/kb/rules/e-assets-1/#e-assets-058)), and a manual depreciation journal (expense line with cost center, then accumulated depreciation, no amounts; asset read required) ([E-ASSETS-067](/kb/rules/e-assets-1/#e-assets-067)). A batch movement draft takes a list of assets (each needs select permission; the list must not be empty) with current location and custodian; the last asset supplies the company. ([E-ASSETS-068](/kb/rules/e-assets-1/#e-assets-068)) An immediate transfer creates and submits a movement in one request; with serial data the quantity is the number of serials. ([E-ASSETS-063](/kb/rules/e-assets-1/#e-assets-063)) Numbering series options are read from the asset definition. ([E-ASSETS-057](/kb/rules/e-assets-1/#e-assets-057))

- The sales invoice draft is refused when the company has no disposal account or no depreciation cost center. It makes no permission check, does not compare the asset's company or item with the values passed, and does not limit the quantity. ([E-ASSETS-412](/kb/rules/e-assets-4/#e-assets-412))
- Selling asks for a whole quantity above zero and at most the asset quantity; selling part of it first asks for confirmation that the rest is split into a new asset and that this cannot be undone. ([E-ASSETS-375](/kb/rules/e-assets-4/#e-assets-375))
- The manual depreciation journal draft does not check the asset's status, submission state or whether it calculates depreciation; it is refused only without read access or when the depreciation accounts cannot be resolved, and it always puts the expense account on the first line whatever its root type. ([E-ASSETS-416](/kb/rules/e-assets-4/#e-assets-416))

### AST-R-158 Actions offered on a submitted asset
The system must offer actions on a submitted asset according to its status.

| Status | Actions |
|---|---|
| Submitted, Partially Depreciated | value adjustment, repair |
| Submitted, Partially Depreciated, Fully Depreciated | split, transfer, scrap, sell; maintenance plan when the asset requires maintenance; manual depreciation entry only when depreciation is not calculated |
| Fully Depreciated | additionally repair |
| Scrapped | restore (none of split, transfer, scrap, sell) |

([E-ASSETS-363](/kb/rules/e-assets-4/#e-assets-363), [E-ASSETS-364](/kb/rules/e-assets-4/#e-assets-364))

### AST-R-159 Asset value chart
The asset must show its value over time, starting at the purchase date with the net purchase amount, rounded at its precision. ([E-ASSETS-374](/kb/rules/e-assets-4/#e-assets-374))

- With calculation on: an opening balance adds a point one depreciation period before the first start date (net amount less opening balance); each schedule row then shows net amount less its accumulated amount, left blank for unbooked rows of a Scrapped or Sold asset.
- Without calculation: the opening point is dated at record creation and each manual depreciation entry subtracts its amount from the previous point.
- A Scrapped or Sold asset ends at zero on the disposal date. ([E-ASSETS-374](/kb/rules/e-assets-4/#e-assets-374))
