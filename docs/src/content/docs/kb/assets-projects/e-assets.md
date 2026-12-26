---
title: "Fixed assets"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,737 lines of logic in 63 files). **276 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **not planned**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package covers the life of a fixed asset from acquisition to disposal: registering and capitalizing it, depreciating it through schedules, moving it between places and custodians, maintaining and repairing it, revaluing it, selling, scrapping or splitting it, and reporting it. Rule ids below refer to `research/kb/rules/E-ASSETS.jsonl`, which holds the exact conditions and formulas. This chapter is the map.

Two conventions apply everywhere. "Carrying value" means the value left after depreciation (`value_after_depreciation`), held on the asset header and, for depreciating assets, on each finance book row. Numeric conversion on the server turns missing or unreadable values into zero ([E-ASSETS-001](/kb/rules/e-assets-1/#e-assets-001)).

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle |
|---|---|---|---|---|
| Asset | One fixed asset, or a quantity of identical ones | net purchase amount, additional cost, quantity, category, location, custodian, availability date, type (normal, existing, composite, composite component), status | Item, Asset Category, purchase receipt or invoice, finance books | Submittable; status engine ([E-ASSETS-042](/kb/rules/e-assets-1/#e-assets-042) to [E-ASSETS-044](/kb/rules/e-assets-1/#e-assets-044)) |
| Asset Category | Accounting and depreciation defaults for a class of assets | work in progress switch, nondepreciable flag, book terms, accounts per company | Asset, Item | Master ([E-ASSETS-148](/kb/rules/e-assets-2/#e-assets-148) to [E-ASSETS-154](/kb/rules/e-assets-2/#e-assets-154)) |
| Asset Category Account | Account row of a category for one company | fixed asset, accumulated depreciation, depreciation expense, work in progress accounts | child of Asset Category | ([E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105), [E-ASSETS-151](/kb/rules/e-assets-2/#e-assets-151), [E-ASSETS-154](/kb/rules/e-assets-2/#e-assets-154)) |
| Asset Finance Book | Depreciation terms of an asset or category for one book | method, count, frequency, start date, salvage value and percentage, rate, carrying value, booked count, daily and shift flags | child of Asset and Asset Category | ([E-ASSETS-019](/kb/rules/e-assets-1/#e-assets-019) to [E-ASSETS-032](/kb/rules/e-assets-1/#e-assets-032), [E-ASSETS-065](/kb/rules/e-assets-1/#e-assets-065), [E-ASSETS-149](/kb/rules/e-assets-2/#e-assets-149)) |
| Asset Depreciation Schedule | The plan of charges for one asset and one book | method, rate, totals, opening figures, status | Asset; rows | Submittable: Draft, Active, Cancelled ([E-ASSETS-155](/kb/rules/e-assets-2/#e-assets-155) to [E-ASSETS-164](/kb/rules/e-assets-2/#e-assets-164)) |
| Depreciation Schedule | One dated charge | date, amount, accumulated amount, journal link, shift | child of Asset Depreciation Schedule and of Asset Shift Allocation | Booked once it carries a journal link ([E-ASSETS-086](/kb/rules/e-assets-1/#e-assets-086), [E-ASSETS-089](/kb/rules/e-assets-1/#e-assets-089)) |
| Asset Activity | Audit line on an asset | asset, subject, user, time | Asset | Inserted by the system, deleted with the asset ([E-ASSETS-109](/kb/rules/e-assets-1/#e-assets-109) to [E-ASSETS-111](/kb/rules/e-assets-1/#e-assets-111), [E-ASSETS-041](/kb/rules/e-assets-1/#e-assets-041)) |
| Asset Movement | A receipt, issue or transfer | purpose, date and time, company, reference | Asset, Location, Employee | Submittable ([E-ASSETS-211](/kb/rules/e-assets-2/#e-assets-211) to [E-ASSETS-216](/kb/rules/e-assets-2/#e-assets-216)) |
| Asset Movement Item | One asset in a movement | source and target location, sender and recipient | child of Asset Movement | |
| Location | Tree of physical places with map shapes | parent, group flag, map data, area | movements, assets | Master, nested tree ([E-ASSETS-257](/kb/rules/e-assets-3/#e-assets-257) to [E-ASSETS-264](/kb/rules/e-assets-3/#e-assets-264)) |
| Linked Location | A reference to a location | location | child table (defined with the package; no rule reads it) | |
| Asset Capitalization | Consumes stock, assets and services into a composite asset | target asset, three item tables, totals | Asset, stock ledger, general ledger | Submittable ([E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112) to [E-ASSETS-147](/kb/rules/e-assets-2/#e-assets-147)) |
| Asset Capitalization Stock Item | Stock consumed | item, warehouse, quantity, valuation rate, tracking | child of Asset Capitalization | ([E-ASSETS-116](/kb/rules/e-assets-1/#e-assets-116) to [E-ASSETS-120](/kb/rules/e-assets-1/#e-assets-120), [E-ASSETS-127](/kb/rules/e-assets-2/#e-assets-127), [E-ASSETS-130](/kb/rules/e-assets-2/#e-assets-130)) |
| Asset Capitalization Asset Item | Existing asset consumed | asset, book, current value, disposal date value | child of Asset Capitalization | ([E-ASSETS-121](/kb/rules/e-assets-2/#e-assets-121) to [E-ASSETS-122](/kb/rules/e-assets-2/#e-assets-122), [E-ASSETS-131](/kb/rules/e-assets-2/#e-assets-131), [E-ASSETS-136](/kb/rules/e-assets-2/#e-assets-136) to [E-ASSETS-137](/kb/rules/e-assets-2/#e-assets-137)) |
| Asset Capitalization Service Item | Service or expense capitalized | item, quantity, rate, expense account | child of Asset Capitalization | ([E-ASSETS-123](/kb/rules/e-assets-2/#e-assets-123), [E-ASSETS-132](/kb/rules/e-assets-2/#e-assets-132)) |
| Asset Repair | A repair, optionally capitalized | failure and completion times, status, parts, invoices, life increase | Asset, Stock Entry, Purchase Invoice | Submittable; Pending, Completed, Cancelled ([E-ASSETS-217](/kb/rules/e-assets-2/#e-assets-217) to [E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237)) |
| Asset Repair Consumed Item | Spare part used | item, warehouse, quantity, rate, bundle | child of Asset Repair | ([E-ASSETS-227](/kb/rules/e-assets-2/#e-assets-227) to [E-ASSETS-229](/kb/rules/e-assets-2/#e-assets-229)) |
| Asset Repair Purchase Invoice | Share of a service invoice assigned to a repair | invoice, expense account, repair cost | child of Asset Repair | ([E-ASSETS-220](/kb/rules/e-assets-2/#e-assets-220) to [E-ASSETS-221](/kb/rules/e-assets-2/#e-assets-221), [E-ASSETS-236](/kb/rules/e-assets-2/#e-assets-236) to [E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237)) |
| Asset Maintenance | Maintenance plan of an asset | team, tasks | Asset, Asset Maintenance Team | Plan with assignments ([E-ASSETS-195](/kb/rules/e-assets-2/#e-assets-195) to [E-ASSETS-203](/kb/rules/e-assets-2/#e-assets-203)) |
| Asset Maintenance Task | One periodic task of a plan | start, frequency, end, assignee, status, due date | child of Asset Maintenance | Planned, Overdue, Cancelled ([E-ASSETS-195](/kb/rules/e-assets-2/#e-assets-195) to [E-ASSETS-196](/kb/rules/e-assets-2/#e-assets-196), [E-ASSETS-200](/kb/rules/e-assets-2/#e-assets-200)) |
| Asset Maintenance Log | One occurrence of a task | due date, completion date, status | plan and task | Submittable ([E-ASSETS-201](/kb/rules/e-assets-2/#e-assets-201), [E-ASSETS-204](/kb/rules/e-assets-2/#e-assets-204) to [E-ASSETS-208](/kb/rules/e-assets-2/#e-assets-208)) |
| Asset Maintenance Team | People who maintain assets | manager, members | plans | ([E-ASSETS-209](/kb/rules/e-assets-2/#e-assets-209) to [E-ASSETS-210](/kb/rules/e-assets-2/#e-assets-210)) |
| Maintenance Team Member | One member of a team | user, name, role | child of Asset Maintenance Team | ([E-ASSETS-202](/kb/rules/e-assets-2/#e-assets-202), [E-ASSETS-209](/kb/rules/e-assets-2/#e-assets-209) to [E-ASSETS-210](/kb/rules/e-assets-2/#e-assets-210)) |
| Asset Shift Allocation | Re-planning of shift-based charges | asset, book, dated rows with shifts | Asset Depreciation Schedule | Submittable ([E-ASSETS-238](/kb/rules/e-assets-2/#e-assets-238) to [E-ASSETS-244](/kb/rules/e-assets-3/#e-assets-244)) |
| Asset Shift Factor | Weight of a named shift | name, factor, default flag | schedules | Master ([E-ASSETS-245](/kb/rules/e-assets-3/#e-assets-245), [E-ASSETS-166](/kb/rules/e-assets-2/#e-assets-166)) |
| Asset Value Adjustment | Revaluation up or down | date, new value, difference, book, journal | Asset, Journal Entry | Submittable ([E-ASSETS-246](/kb/rules/e-assets-3/#e-assets-246) to [E-ASSETS-256](/kb/rules/e-assets-3/#e-assets-256)) |

## Lifecycle and states

### Asset status

| Status | When it applies |
|---|---|
| Draft, Work In Progress | Unsubmitted asset; Work In Progress for a draft composite ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |
| Submitted | Submitted, nothing below applies ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |
| Partially Depreciated, Fully Depreciated | Carrying value of the default (or first) book is below net amount, or at or below salvage. Without calculation only the manual fully depreciated flag counts ([E-ASSETS-044](/kb/rules/e-assets-1/#e-assets-044)) |
| Sold, Scrapped | A scrap journal gives Scrapped; a disposal date plus a submitted non-return sales invoice gives Sold ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |
| Capitalized | Forced when a capitalization consumes the asset ([E-ASSETS-136](/kb/rules/e-assets-2/#e-assets-136)) |
| Out of Order, In Maintenance | Maintenance overlay: a pending repair wins even over full depreciation; due maintenance logs give In Maintenance unless fully depreciated ([E-ASSETS-042](/kb/rules/e-assets-1/#e-assets-042)) |
| Cancelled | Cancelled document ([E-ASSETS-043](/kb/rules/e-assets-1/#e-assets-043)) |

An explicitly supplied status is stored as is ([E-ASSETS-042](/kb/rules/e-assets-1/#e-assets-042)). Saving derives the base status without the maintenance overlay ([E-ASSETS-003](/kb/rules/e-assets-1/#e-assets-003)).

### Other lifecycles

- **Depreciation schedule:** Draft, then Active when the asset is submitted ([E-ASSETS-158](/kb/rules/e-assets-2/#e-assets-158), [E-ASSETS-162](/kb/rules/e-assets-2/#e-assets-162)); Cancelled when replaced or when the asset is cancelled ([E-ASSETS-159](/kb/rules/e-assets-2/#e-assets-159), [E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163)). A schedule is never edited after submission; it is copied, rebuilt and swapped.
- **Schedule row:** unbooked until a depreciation journal links to it ([E-ASSETS-089](/kb/rules/e-assets-1/#e-assets-089)); unlinked again if that journal is cancelled ([E-ASSETS-090](/kb/rules/e-assets-1/#e-assets-090)).
- **Maintenance task and log:** Planned and Overdue swap with the due date; Completed or Cancelled closes an occurrence ([E-ASSETS-196](/kb/rules/e-assets-2/#e-assets-196), [E-ASSETS-204](/kb/rules/e-assets-2/#e-assets-204) to [E-ASSETS-207](/kb/rules/e-assets-2/#e-assets-207)).
- **Repair:** must be Completed to submit ([E-ASSETS-218](/kb/rules/e-assets-2/#e-assets-218)).

## Main flows

### A. Register and submit an asset

1. A new asset draft may be validated in this order: category, precision, linked purchases and row, values, opening balance, references, item, cost center, defaults, amounts, books ([E-ASSETS-002](/kb/rules/e-assets-1/#e-assets-002), [E-ASSETS-004](/kb/rules/e-assets-1/#e-assets-004) to [E-ASSETS-018](/kb/rules/e-assets-1/#e-assets-018)).
2. The purchase amount and source row are taken from the receipt, or else the invoice, and remaining quantity is respected ([E-ASSETS-006](/kb/rules/e-assets-1/#e-assets-006) to [E-ASSETS-008](/kb/rules/e-assets-1/#e-assets-008), [E-ASSETS-071](/kb/rules/e-assets-1/#e-assets-071) to [E-ASSETS-072](/kb/rules/e-assets-1/#e-assets-072)).
3. Category book terms are copied when the asset has none ([E-ASSETS-016](/kb/rules/e-assets-1/#e-assets-016), [E-ASSETS-065](/kb/rules/e-assets-1/#e-assets-065)); rates, salvage and start dates are normalised ([E-ASSETS-019](/kb/rules/e-assets-1/#e-assets-019), [E-ASSETS-023](/kb/rules/e-assets-1/#e-assets-023) to [E-ASSETS-031](/kb/rules/e-assets-1/#e-assets-031), [E-ASSETS-052](/kb/rules/e-assets-1/#e-assets-052) to [E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053)).
4. Saving computes total cost ([E-ASSETS-003](/kb/rules/e-assets-1/#e-assets-003)); updating creates or refreshes one draft schedule per book and keeps manual edits where nothing material changed ([E-ASSETS-020](/kb/rules/e-assets-1/#e-assets-020) to [E-ASSETS-022](/kb/rules/e-assets-1/#e-assets-022), [E-ASSETS-032](/kb/rules/e-assets-1/#e-assets-032)).
5. Submission requires an availability date and, for composites, a capitalization ([E-ASSETS-033](/kb/rules/e-assets-1/#e-assets-033), [E-ASSETS-035](/kb/rules/e-assets-1/#e-assets-035)). It creates a Receipt movement, posts to the ledger if eligible, activates schedules and logs activity ([E-ASSETS-034](/kb/rules/e-assets-1/#e-assets-034), [E-ASSETS-036](/kb/rules/e-assets-1/#e-assets-036), [E-ASSETS-048](/kb/rules/e-assets-1/#e-assets-048) to [E-ASSETS-051](/kb/rules/e-assets-1/#e-assets-051)).
6. An asset whose availability date is in the future is posted later by the daily job ([E-ASSETS-050](/kb/rules/e-assets-1/#e-assets-050), [E-ASSETS-055](/kb/rules/e-assets-1/#e-assets-055) to [E-ASSETS-056](/kb/rules/e-assets-1/#e-assets-056)).

### B. Cancel an asset

Only Submitted, Partially Depreciated and Fully Depreciated assets can be cancelled; assets in maintenance or repair are refused ([E-ASSETS-038](/kb/rules/e-assets-1/#e-assets-038)). Movements, depreciation journals, schedules and targeting capitalizations are cancelled and the asset voucher is reversed ([E-ASSETS-037](/kb/rules/e-assets-1/#e-assets-037), [E-ASSETS-039](/kb/rules/e-assets-1/#e-assets-039) to [E-ASSETS-040](/kb/rules/e-assets-1/#e-assets-040)). Draft schedules are removed on delete ([E-ASSETS-041](/kb/rules/e-assets-1/#e-assets-041)).

### C. Book depreciation

1. The daily job runs only when automatic booking is enabled ([E-ASSETS-079](/kb/rules/e-assets-1/#e-assets-079)).
2. It selects unbooked due rows of active schedules of submitted assets, skipping frozen periods unless the user is exempt ([E-ASSETS-081](/kb/rules/e-assets-1/#e-assets-081) to [E-ASSETS-082](/kb/rules/e-assets-1/#e-assets-082)).
3. Each schedule range is processed and committed separately; failures are rolled back, marked and e-mailed ([E-ASSETS-080](/kb/rules/e-assets-1/#e-assets-080), [E-ASSETS-091](/kb/rules/e-assets-1/#e-assets-091)).
4. Each due row becomes one Depreciation Entry journal, submitted unless a workflow applies ([E-ASSETS-083](/kb/rules/e-assets-1/#e-assets-083), [E-ASSETS-085](/kb/rules/e-assets-1/#e-assets-085) to [E-ASSETS-088](/kb/rules/e-assets-1/#e-assets-088)).
5. The journal links the row, lowers the carrying value and refreshes status; cancelling it undoes this ([E-ASSETS-089](/kb/rules/e-assets-1/#e-assets-089) to [E-ASSETS-090](/kb/rules/e-assets-1/#e-assets-090)).
6. Users can also book a schedule manually or draft a journal without amounts ([E-ASSETS-047](/kb/rules/e-assets-1/#e-assets-047), [E-ASSETS-067](/kb/rules/e-assets-1/#e-assets-067), [E-ASSETS-084](/kb/rules/e-assets-1/#e-assets-084)).

### D. Build or rebuild a schedule

1. Copy asset and book figures ([E-ASSETS-160](/kb/rules/e-assets-2/#e-assets-160)); keep the already booked leading rows ([E-ASSETS-169](/kb/rules/e-assets-2/#e-assets-169), [E-ASSETS-172](/kb/rules/e-assets-2/#e-assets-172)).
2. Work out the number of rows, including a partial first period ([E-ASSETS-173](/kb/rules/e-assets-2/#e-assets-173) to [E-ASSETS-174](/kb/rules/e-assets-2/#e-assets-174), [E-ASSETS-176](/kb/rules/e-assets-2/#e-assets-176) to [E-ASSETS-177](/kb/rules/e-assets-2/#e-assets-177)).
3. Generate each charge by method, reusing booked dates, with disposal, first-row and last-row adjustments ([E-ASSETS-170](/kb/rules/e-assets-2/#e-assets-170), [E-ASSETS-180](/kb/rules/e-assets-2/#e-assets-180) to [E-ASSETS-182](/kb/rules/e-assets-2/#e-assets-182)).
4. Correct the final charge to land on salvage ([E-ASSETS-171](/kb/rules/e-assets-2/#e-assets-171)); assign shifts and accumulated amounts ([E-ASSETS-183](/kb/rules/e-assets-2/#e-assets-183) to [E-ASSETS-184](/kb/rules/e-assets-2/#e-assets-184)).
5. Replacing a live schedule cancels the old one without touching its journals and submits the new one ([E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163) to [E-ASSETS-165](/kb/rules/e-assets-2/#e-assets-165)).

### E. Sell or scrap, and restore

1. Sale starts as a sales invoice draft with a fixed asset line ([E-ASSETS-058](/kb/rules/e-assets-1/#e-assets-058)); the invoice itself belongs to another package.
2. Scrap records the disposal date, books depreciation up to it, and makes an Asset Disposal journal ([E-ASSETS-092](/kb/rules/e-assets-1/#e-assets-092) to [E-ASSETS-095](/kb/rules/e-assets-1/#e-assets-095), [E-ASSETS-097](/kb/rules/e-assets-1/#e-assets-097)).
3. Restore reverses depreciation booked for the disposal, rebuilds schedules, clears the date and cancels the scrap journal ([E-ASSETS-096](/kb/rules/e-assets-1/#e-assets-096), [E-ASSETS-099](/kb/rules/e-assets-1/#e-assets-099) to [E-ASSETS-101](/kb/rules/e-assets-1/#e-assets-101)).
4. India only: restore also cancels depreciation of income tax books for the disposal year ([E-ASSETS-098](/kb/rules/e-assets-1/#e-assets-098)).

### F. Split an asset

A submitted, not disposed asset is split into a new one with a smaller quantity. All amounts are scaled by the quantity share, schedules are copied and scaled, and existing depreciation journal lines are divided between the two assets ([E-ASSETS-073](/kb/rules/e-assets-1/#e-assets-073) to [E-ASSETS-078](/kb/rules/e-assets-1/#e-assets-078)).

### G. Capitalize into a composite asset

1. Draft a composite asset and a capitalization that names it ([E-ASSETS-061](/kb/rules/e-assets-1/#e-assets-061), [E-ASSETS-119](/kb/rules/e-assets-1/#e-assets-119), [E-ASSETS-140](/kb/rules/e-assets-2/#e-assets-140)).
2. Add stock, assets and services; defaults, values and grouped stock rates are filled in ([E-ASSETS-115](/kb/rules/e-assets-1/#e-assets-115) to [E-ASSETS-117](/kb/rules/e-assets-1/#e-assets-117), [E-ASSETS-124](/kb/rules/e-assets-2/#e-assets-124) to [E-ASSETS-126](/kb/rules/e-assets-2/#e-assets-126), [E-ASSETS-139](/kb/rules/e-assets-2/#e-assets-139) to [E-ASSETS-147](/kb/rules/e-assets-2/#e-assets-147)).
3. On submit, stock is issued, consumed assets are depreciated to the date and marked Capitalized, ledgers are posted, reposts are queued, and the target's cost rises ([E-ASSETS-113](/kb/rules/e-assets-1/#e-assets-113), [E-ASSETS-127](/kb/rules/e-assets-2/#e-assets-127) to [E-ASSETS-134](/kb/rules/e-assets-2/#e-assets-134), [E-ASSETS-136](/kb/rules/e-assets-2/#e-assets-136)).
4. A later stock revaluation changes the rate and totals ([E-ASSETS-135](/kb/rules/e-assets-2/#e-assets-135)).
5. Cancel reverses these and restores consumed assets ([E-ASSETS-114](/kb/rules/e-assets-1/#e-assets-114), [E-ASSETS-137](/kb/rules/e-assets-2/#e-assets-137)).

### H. Move an asset

Choose purpose and rows, validate, submit. Location and custodian are recomputed from the latest submitted movement, both on submit and on cancel ([E-ASSETS-211](/kb/rules/e-assets-2/#e-assets-211) to [E-ASSETS-216](/kb/rules/e-assets-2/#e-assets-216)). Drafts can be made for several assets or submitted immediately ([E-ASSETS-063](/kb/rules/e-assets-1/#e-assets-063), [E-ASSETS-068](/kb/rules/e-assets-1/#e-assets-068)).

### I. Repair

1. Record the failure; set parts and service invoice shares ([E-ASSETS-060](/kb/rules/e-assets-1/#e-assets-060), [E-ASSETS-217](/kb/rules/e-assets-2/#e-assets-217) to [E-ASSETS-221](/kb/rules/e-assets-2/#e-assets-221), [E-ASSETS-223](/kb/rules/e-assets-2/#e-assets-223), [E-ASSETS-233](/kb/rules/e-assets-2/#e-assets-233) to [E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237)).
2. While status changes, the asset status is refreshed in the background ([E-ASSETS-222](/kb/rules/e-assets-2/#e-assets-222)).
3. Submit: parts are issued, actual cost is read back, and if capitalizing the value, life and schedules are updated and ledger entries posted ([E-ASSETS-224](/kb/rules/e-assets-2/#e-assets-224), [E-ASSETS-227](/kb/rules/e-assets-2/#e-assets-227) to [E-ASSETS-232](/kb/rules/e-assets-2/#e-assets-232)).
4. Cancel reverses each step ([E-ASSETS-225](/kb/rules/e-assets-2/#e-assets-225) to [E-ASSETS-226](/kb/rules/e-assets-2/#e-assets-226)).

### J. Maintenance

A plan holds periodic tasks and assigns users ([E-ASSETS-195](/kb/rules/e-assets-2/#e-assets-195) to [E-ASSETS-197](/kb/rules/e-assets-2/#e-assets-197)). Saving keeps one open log per task and cancels orphaned logs ([E-ASSETS-199](/kb/rules/e-assets-2/#e-assets-199), [E-ASSETS-201](/kb/rules/e-assets-2/#e-assets-201)). Submitting a Completed log moves the task to its next date ([E-ASSETS-200](/kb/rules/e-assets-2/#e-assets-200), [E-ASSETS-205](/kb/rules/e-assets-2/#e-assets-205)); cancelling the latest completion moves it back ([E-ASSETS-206](/kb/rules/e-assets-2/#e-assets-206)). Deleting a plan removes its draft logs ([E-ASSETS-198](/kb/rules/e-assets-2/#e-assets-198)).

### K. Revalue

Validate dates and due depreciation, submit, post the revaluation journal, update carrying values and rebuild schedules. Cancel does the reverse, unless the asset was split after the adjustment was last modified ([E-ASSETS-246](/kb/rules/e-assets-3/#e-assets-246) to [E-ASSETS-255](/kb/rules/e-assets-3/#e-assets-255)).

### L. Change shift allocation

The allocation copies the schedule rows, lets the user change shifts, rebalances the weighted total, and on submit replaces the active schedule; cancel restores the predecessor ([E-ASSETS-238](/kb/rules/e-assets-2/#e-assets-238) to [E-ASSETS-244](/kb/rules/e-assets-3/#e-assets-244)).

## Calculations

| Subject | Summary | Rules |
|---|---|---|
| Total cost and carrying value | Total is net plus additional cost; initial carrying value is net minus opening depreciation plus additional cost | ([E-ASSETS-003](/kb/rules/e-assets-1/#e-assets-003), [E-ASSETS-022](/kb/rules/e-assets-1/#e-assets-022)) |
| Salvage | Value and percentage are kept consistent; which one was edited decides | ([E-ASSETS-019](/kb/rules/e-assets-1/#e-assets-019), [E-ASSETS-065](/kb/rules/e-assets-1/#e-assets-065)) |
| Declining rate | Double declining rate is 200 divided by life in years; written down value rate comes from the residual ratio; a rate typed by the user is preserved | ([E-ASSETS-023](/kb/rules/e-assets-1/#e-assets-023) to [E-ASSETS-024](/kb/rules/e-assets-1/#e-assets-024), [E-ASSETS-052](/kb/rules/e-assets-1/#e-assets-052) to [E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053), [E-ASSETS-164](/kb/rules/e-assets-2/#e-assets-164)) |
| Schedule length | Total less opening count, plus one for a partial first period, extended for added life | ([E-ASSETS-173](/kb/rules/e-assets-2/#e-assets-173)) |
| Partial periods | Inclusive day ratios for first, last and disposal rows | ([E-ASSETS-174](/kb/rules/e-assets-2/#e-assets-174) to [E-ASSETS-175](/kb/rules/e-assets-2/#e-assets-175), [E-ASSETS-180](/kb/rules/e-assets-2/#e-assets-180) to [E-ASSETS-182](/kb/rules/e-assets-2/#e-assets-182)) |
| Straight line and manual | Remaining depreciable value over remaining periods, or daily, or weighted by shift factors | ([E-ASSETS-188](/kb/rules/e-assets-2/#e-assets-188) to [E-ASSETS-190](/kb/rules/e-assets-2/#e-assets-190)) |
| Declining methods | Charge recalculated once per fiscal year and repeated; daily variant spreads the annual amount over fiscal days | ([E-ASSETS-191](/kb/rules/e-assets-2/#e-assets-191) to [E-ASSETS-192](/kb/rules/e-assets-2/#e-assets-192)) |
| Calendar helpers | Life in months, booked coverage, fiscal years, period day counts | ([E-ASSETS-176](/kb/rules/e-assets-2/#e-assets-176) to [E-ASSETS-179](/kb/rules/e-assets-2/#e-assets-179), [E-ASSETS-185](/kb/rules/e-assets-2/#e-assets-185) to [E-ASSETS-187](/kb/rules/e-assets-2/#e-assets-187)) |
| Accumulated amount | Running sum from the opening balance, rounded only when stored | ([E-ASSETS-184](/kb/rules/e-assets-2/#e-assets-184)) |
| Residual correction | Last or overshooting charge is corrected to reach salvage | ([E-ASSETS-171](/kb/rules/e-assets-2/#e-assets-171)) |
| Shift rebalancing | Surplus factor removes or lowers later shifts; deficit appends rows | ([E-ASSETS-240](/kb/rules/e-assets-2/#e-assets-240) to [E-ASSETS-242](/kb/rules/e-assets-3/#e-assets-242)) |
| Split | Every amount times new quantity over old quantity, rounded twice per schedule row | ([E-ASSETS-075](/kb/rules/e-assets-1/#e-assets-075), [E-ASSETS-077](/kb/rules/e-assets-1/#e-assets-077)) |
| Capitalization total | Rounded row amounts summed by category | ([E-ASSETS-126](/kb/rules/e-assets-2/#e-assets-126), [E-ASSETS-116](/kb/rules/e-assets-1/#e-assets-116)) |
| Repair | Parts rate times quantity plus invoice shares; downtime in hours | ([E-ASSETS-219](/kb/rules/e-assets-2/#e-assets-219), [E-ASSETS-223](/kb/rules/e-assets-2/#e-assets-223), [E-ASSETS-228](/kb/rules/e-assets-2/#e-assets-228)) |
| Available invoice expense | Net ledger expense minus other submitted allocations | ([E-ASSETS-236](/kb/rules/e-assets-2/#e-assets-236) to [E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237)) |
| Revaluation | Current value less unbooked due charges; difference; salvage moves proportionally | ([E-ASSETS-250](/kb/rules/e-assets-3/#e-assets-250) to [E-ASSETS-251](/kb/rules/e-assets-3/#e-assets-251), [E-ASSETS-255](/kb/rules/e-assets-3/#e-assets-255)) |
| Disposal | Gross, accumulated, gain or loss; preview at a date | ([E-ASSETS-102](/kb/rules/e-assets-1/#e-assets-102) to [E-ASSETS-108](/kb/rules/e-assets-1/#e-assets-108)) |
| Next maintenance date | Calendar step by periodicity, bounded by end date | ([E-ASSETS-200](/kb/rules/e-assets-2/#e-assets-200)) |
| Location area | Spherical approximation of polygons and circles | ([E-ASSETS-260](/kb/rules/e-assets-3/#e-assets-260) to [E-ASSETS-261](/kb/rules/e-assets-3/#e-assets-261)) |

## Ledger postings

| Event | Debit | Credit | Amount and notes | Rules |
|---|---|---|---|---|
| Asset enters use | Fixed asset | Capital work in progress | Purchase amount; only when eligible and dated today or earlier; reversed on asset cancel | ([E-ASSETS-037](/kb/rules/e-assets-1/#e-assets-037), [E-ASSETS-048](/kb/rules/e-assets-1/#e-assets-048) to [E-ASSETS-051](/kb/rules/e-assets-1/#e-assets-051)) |
| Depreciation | Depreciation expense | Accumulated depreciation | Row amount; reversed if the expense account root is Income | ([E-ASSETS-086](/kb/rules/e-assets-1/#e-assets-086) to [E-ASSETS-088](/kb/rules/e-assets-1/#e-assets-088)) |
| Sale or scrap | Accumulated depreciation, loss | Fixed asset (gross), gain | Difference of carrying value and proceeds goes to the disposal account | ([E-ASSETS-095](/kb/rules/e-assets-1/#e-assets-095), [E-ASSETS-103](/kb/rules/e-assets-1/#e-assets-103) to [E-ASSETS-104](/kb/rules/e-assets-1/#e-assets-104)) |
| Regain (return or reversal of sale) | Fixed asset, loss | Accumulated depreciation, gain | Mirror of disposal | ([E-ASSETS-102](/kb/rules/e-assets-1/#e-assets-102)) |
| Restore reversal | swapped lines of the depreciation journal | | Dated today | ([E-ASSETS-100](/kb/rules/e-assets-1/#e-assets-100)) |
| Capitalization | Target work in progress or fixed account | Stock or expense accounts, consumed asset accounts | Consumed value; one balancing debit; cancel reverses the voucher | ([E-ASSETS-128](/kb/rules/e-assets-2/#e-assets-128) to [E-ASSETS-133](/kb/rules/e-assets-2/#e-assets-133)) |
| Repair, service cost | Fixed asset | Invoice expense accounts | Only when capitalizing | ([E-ASSETS-230](/kb/rules/e-assets-2/#e-assets-230)) |
| Repair, parts | Fixed asset | Stock entry expense account | Only when stock was consumed | ([E-ASSETS-231](/kb/rules/e-assets-2/#e-assets-231)) |
| Revaluation up | Fixed asset | Difference account | Difference | ([E-ASSETS-253](/kb/rules/e-assets-3/#e-assets-253)) |
| Revaluation down | Difference account | Fixed asset | Difference | ([E-ASSETS-253](/kb/rules/e-assets-3/#e-assets-253)) |
| Split | Copied journal lines for the new asset, original lines reduced | | Ledger reposted | ([E-ASSETS-078](/kb/rules/e-assets-1/#e-assets-078)) |

Stock ledger effects: capitalization consumes stock rows ([E-ASSETS-127](/kb/rules/e-assets-2/#e-assets-127)) and repairs issue parts through a Material Issue stock entry ([E-ASSETS-227](/kb/rules/e-assets-2/#e-assets-227), [E-ASSETS-225](/kb/rules/e-assets-2/#e-assets-225)).

## Validations by document

| Document | Checks | Rules |
|---|---|---|
| Asset | Category, purchase link, quantity ceiling, purchase basis, depreciation prerequisites, company, item, cost center, amounts, books | ([E-ASSETS-004](/kb/rules/e-assets-1/#e-assets-004) to [E-ASSETS-018](/kb/rules/e-assets-1/#e-assets-018)) |
| Asset books | Salvage floor, first period length, written down inputs, opening limits, positive periods, start date | ([E-ASSETS-025](/kb/rules/e-assets-1/#e-assets-025) to [E-ASSETS-032](/kb/rules/e-assets-1/#e-assets-032)) |
| Asset submit, cancel, split | Capitalization present, availability date, cancellable status, split quantity | ([E-ASSETS-033](/kb/rules/e-assets-1/#e-assets-033), [E-ASSETS-035](/kb/rules/e-assets-1/#e-assets-035), [E-ASSETS-038](/kb/rules/e-assets-1/#e-assets-038), [E-ASSETS-073](/kb/rules/e-assets-1/#e-assets-073)) |
| Asset scrap and preview | Date bounds | ([E-ASSETS-092](/kb/rules/e-assets-1/#e-assets-092) to [E-ASSETS-093](/kb/rules/e-assets-1/#e-assets-093), [E-ASSETS-107](/kb/rules/e-assets-1/#e-assets-107)) |
| Asset Category | Nondepreciable switch, book bounds, account currency and type, work in progress coverage, account change protection | ([E-ASSETS-148](/kb/rules/e-assets-2/#e-assets-148) to [E-ASSETS-153](/kb/rules/e-assets-2/#e-assets-153)) |
| Asset Depreciation Schedule | One schedule per book, manual rows and total, cancel only when the asset allows | ([E-ASSETS-155](/kb/rules/e-assets-2/#e-assets-155) to [E-ASSETS-157](/kb/rules/e-assets-2/#e-assets-157), [E-ASSETS-159](/kb/rules/e-assets-2/#e-assets-159)) |
| Asset Capitalization | Target, stock, asset, service rows, duplicates, dates, item lifetime | ([E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112), [E-ASSETS-113](/kb/rules/e-assets-1/#e-assets-113), [E-ASSETS-118](/kb/rules/e-assets-1/#e-assets-118) to [E-ASSETS-123](/kb/rules/e-assets-2/#e-assets-123)) |
| Asset Maintenance and log | Dates, assignees, completion date | ([E-ASSETS-195](/kb/rules/e-assets-2/#e-assets-195) to [E-ASSETS-196](/kb/rules/e-assets-2/#e-assets-196), [E-ASSETS-204](/kb/rules/e-assets-2/#e-assets-204)) |
| Asset Maintenance Team | Duplicates, manager membership, removal with open tasks | ([E-ASSETS-209](/kb/rules/e-assets-2/#e-assets-209) to [E-ASSETS-210](/kb/rules/e-assets-2/#e-assets-210)) |
| Asset Movement | Duplicates, status, company, location, custodian, chronology | ([E-ASSETS-211](/kb/rules/e-assets-2/#e-assets-211) to [E-ASSETS-214](/kb/rules/e-assets-2/#e-assets-214)) |
| Asset Repair | Completion, invoices, expense ceiling, tracking | ([E-ASSETS-217](/kb/rules/e-assets-2/#e-assets-217) to [E-ASSETS-218](/kb/rules/e-assets-2/#e-assets-218), [E-ASSETS-220](/kb/rules/e-assets-2/#e-assets-220) to [E-ASSETS-221](/kb/rules/e-assets-2/#e-assets-221), [E-ASSETS-229](/kb/rules/e-assets-2/#e-assets-229)) |
| Asset Shift Allocation and Factor | Booked rows, reducible shifts, unchanged schedule on cancel, positive unique default factor | ([E-ASSETS-239](/kb/rules/e-assets-2/#e-assets-239), [E-ASSETS-241](/kb/rules/e-assets-3/#e-assets-241), [E-ASSETS-244](/kb/rules/e-assets-3/#e-assets-244) to [E-ASSETS-245](/kb/rules/e-assets-3/#e-assets-245)) |
| Asset Value Adjustment | Status, dates, due depreciation, book, nonzero difference, split barrier | ([E-ASSETS-246](/kb/rules/e-assets-3/#e-assets-246) to [E-ASSETS-249](/kb/rules/e-assets-3/#e-assets-249)) |
| Location | Coordinates | ([E-ASSETS-257](/kb/rules/e-assets-3/#e-assets-257)) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Accounts Settings `book_asset_depreciation_entry_automatically` | Enables the daily booking job; when off, revaluation requires due depreciation to be posted first | ([E-ASSETS-079](/kb/rules/e-assets-1/#e-assets-079), [E-ASSETS-248](/kb/rules/e-assets-3/#e-assets-248)) |
| Accounts Settings `role_to_notify_on_depreciation_failure` | First recipient group for failure mail | ([E-ASSETS-091](/kb/rules/e-assets-1/#e-assets-091)) |
| Accounts Settings `calculate_depr_using_total_days` | Divisor for daily calculation (off by default) | ([E-ASSETS-178](/kb/rules/e-assets-2/#e-assets-178), [E-ASSETS-189](/kb/rules/e-assets-2/#e-assets-189)) |
| Company `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Frozen period for automatic booking and who is exempt | ([E-ASSETS-082](/kb/rules/e-assets-1/#e-assets-082)) |
| Company `default_finance_book` | Book used when none is chosen | ([E-ASSETS-046](/kb/rules/e-assets-1/#e-assets-046), [E-ASSETS-268](/kb/rules/e-assets-3/#e-assets-268)) |
| Company `depreciation_cost_center` | Allows assets without cost center; used on journals | ([E-ASSETS-015](/kb/rules/e-assets-1/#e-assets-015), [E-ASSETS-083](/kb/rules/e-assets-1/#e-assets-083)) |
| Company disposal account, depreciation accounts and series | Fallbacks for postings | ([E-ASSETS-066](/kb/rules/e-assets-1/#e-assets-066), [E-ASSETS-083](/kb/rules/e-assets-1/#e-assets-083), [E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105) to [E-ASSETS-106](/kb/rules/e-assets-1/#e-assets-106)) |
| Asset Category `enable_cwip_accounting` | Work in progress checks, target account, daily posting | ([E-ASSETS-010](/kb/rules/e-assets-1/#e-assets-010), [E-ASSETS-055](/kb/rules/e-assets-1/#e-assets-055), [E-ASSETS-129](/kb/rules/e-assets-2/#e-assets-129), [E-ASSETS-152](/kb/rules/e-assets-2/#e-assets-152)) |
| Asset Category nondepreciable flag | Depreciation accounts not filled; cannot be set while assets depreciate | ([E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105), [E-ASSETS-148](/kb/rules/e-assets-2/#e-assets-148)) |
| Finance Book `for_income_tax` | India tax treatment | ([E-ASSETS-098](/kb/rules/e-assets-1/#e-assets-098), [E-ASSETS-193](/kb/rules/e-assets-2/#e-assets-193) to [E-ASSETS-194](/kb/rules/e-assets-2/#e-assets-194)) |
| System Settings `float_precision`, `rounding_method` | Rounding | ([E-ASSETS-001](/kb/rules/e-assets-1/#e-assets-001), [E-ASSETS-052](/kb/rules/e-assets-1/#e-assets-052) to [E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053)) |

## Scheduled and background work

| Job | When | What it does | Rules |
|---|---|---|---|
| Asset maintenance status | daily maintenance queue | Recomputes status of assets needing maintenance and not disposed | ([E-ASSETS-054](/kb/rules/e-assets-1/#e-assets-054)) |
| Delayed capitalization posting | daily maintenance queue | Posts assets of work in progress categories that became available, one savepoint per asset | ([E-ASSETS-055](/kb/rules/e-assets-1/#e-assets-055) to [E-ASSETS-056](/kb/rules/e-assets-1/#e-assets-056)) |
| Maintenance overdue sweep | daily maintenance queue | Marks planned logs and tasks past due as Overdue | ([E-ASSETS-207](/kb/rules/e-assets-2/#e-assets-207)) |
| Depreciation booking | daily maintenance queue | Books due rows, commits per schedule, notifies failures | ([E-ASSETS-079](/kb/rules/e-assets-1/#e-assets-079) to [E-ASSETS-082](/kb/rules/e-assets-1/#e-assets-082), [E-ASSETS-091](/kb/rules/e-assets-1/#e-assets-091)) |
| Repair status refresh | enqueued after commit | Locks the asset and recomputes status | ([E-ASSETS-222](/kb/rules/e-assets-2/#e-assets-222)) |
| Ledger and stock reposts | requested by capitalization | Handled by the shared repost engine | ([E-ASSETS-113](/kb/rules/e-assets-1/#e-assets-113) to [E-ASSETS-114](/kb/rules/e-assets-1/#e-assets-114)) |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `asset.asset.Asset.get_manual_depreciation_entries` | Manual debit history | [E-ASSETS-047](/kb/rules/e-assets-1/#e-assets-047) |
| `asset.asset.Asset.get_depreciation_rate` | Declining balance rate | [E-ASSETS-052](/kb/rules/e-assets-1/#e-assets-052), [E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053) |
| `asset.asset.make_sales_invoice` | Sale draft | [E-ASSETS-058](/kb/rules/e-assets-1/#e-assets-058) |
| `asset.asset.create_asset_maintenance` | Maintenance draft | [E-ASSETS-059](/kb/rules/e-assets-1/#e-assets-059) |
| `asset.asset.create_asset_repair` | Repair draft | [E-ASSETS-060](/kb/rules/e-assets-1/#e-assets-060) |
| `asset.asset.create_asset_capitalization` | Capitalization draft | [E-ASSETS-061](/kb/rules/e-assets-1/#e-assets-061) |
| `asset.asset.create_asset_value_adjustment` | Adjustment draft | [E-ASSETS-062](/kb/rules/e-assets-1/#e-assets-062) |
| `asset.asset.transfer_asset` | Immediate movement | [E-ASSETS-063](/kb/rules/e-assets-1/#e-assets-063) |
| `asset.asset.get_item_details` | Category visibility | [E-ASSETS-064](/kb/rules/e-assets-1/#e-assets-064) |
| `asset.asset.make_journal_entry` | Manual depreciation draft | [E-ASSETS-067](/kb/rules/e-assets-1/#e-assets-067) |
| `asset.asset.make_asset_movement` | Batch movement draft | [E-ASSETS-068](/kb/rules/e-assets-1/#e-assets-068) |
| `asset.asset.get_asset_value_after_depreciation` | Carrying value access | [E-ASSETS-069](/kb/rules/e-assets-1/#e-assets-069) |
| `asset.asset.has_active_capitalization` | Capitalization presence | [E-ASSETS-070](/kb/rules/e-assets-1/#e-assets-070) |
| `asset.asset.get_values_from_purchase_doc` | Purchase lookup boundary | [E-ASSETS-071](/kb/rules/e-assets-1/#e-assets-071), [E-ASSETS-072](/kb/rules/e-assets-1/#e-assets-072) |
| `asset.asset.split_asset` | Split gate | [E-ASSETS-073](/kb/rules/e-assets-1/#e-assets-073), [E-ASSETS-074](/kb/rules/e-assets-1/#e-assets-074) |
| `asset.depreciation.make_depreciation_entry` | Manual booking access | [E-ASSETS-084](/kb/rules/e-assets-1/#e-assets-084) |
| `asset.depreciation.scrap_asset` | Scrap sequence | [E-ASSETS-092](/kb/rules/e-assets-1/#e-assets-092) |
| `asset.depreciation.restore_asset` | Restore sequence | [E-ASSETS-096](/kb/rules/e-assets-1/#e-assets-096) |
| `asset.depreciation.get_disposal_account_and_cost_center` | Disposal defaults | [E-ASSETS-106](/kb/rules/e-assets-1/#e-assets-106) |
| `asset.depreciation.get_value_after_depreciation_on_disposal_date` | Disposal preview bounds | [E-ASSETS-107](/kb/rules/e-assets-1/#e-assets-107) |
| `asset_capitalization.asset_capitalization.AssetCapitalization.set_warehouse_details` | Warehouse refresh | [E-ASSETS-124](/kb/rules/e-assets-2/#e-assets-124) |
| `asset_capitalization.asset_capitalization.AssetCapitalization.set_asset_values` | Refresh sources | [E-ASSETS-125](/kb/rules/e-assets-2/#e-assets-125) |
| `asset_capitalization.asset_capitalization.get_target_item_details` | Target item and center | [E-ASSETS-139](/kb/rules/e-assets-2/#e-assets-139) |
| `asset_capitalization.asset_capitalization.get_target_asset_details` | Target projection | [E-ASSETS-140](/kb/rules/e-assets-2/#e-assets-140) |
| `asset_capitalization.asset_capitalization.get_consumed_stock_item_details` | Stock lookup | [E-ASSETS-141](/kb/rules/e-assets-2/#e-assets-141) |
| `asset_capitalization.asset_capitalization.get_warehouse_details` | Stock balance | [E-ASSETS-143](/kb/rules/e-assets-2/#e-assets-143) |
| `asset_capitalization.asset_capitalization.get_consumed_asset_details` | Asset lookup | [E-ASSETS-144](/kb/rules/e-assets-2/#e-assets-144) |
| `asset_capitalization.asset_capitalization.get_service_item_details` | Service defaults | [E-ASSETS-145](/kb/rules/e-assets-2/#e-assets-145) |
| `asset_capitalization.asset_capitalization.get_items_tagged_to_wip_composite_asset` | Tagged receipt items | [E-ASSETS-146](/kb/rules/e-assets-2/#e-assets-146) |
| `asset_depreciation_schedule.asset_depreciation_schedule.get_asset_depreciation_schedule` | Schedule retrieval | [E-ASSETS-167](/kb/rules/e-assets-2/#e-assets-167) |
| `asset_maintenance.asset_maintenance.calculate_next_due_date` | Next occurrence | [E-ASSETS-200](/kb/rules/e-assets-2/#e-assets-200) |
| `asset_maintenance.asset_maintenance.get_team_members` | Team member search | [E-ASSETS-202](/kb/rules/e-assets-2/#e-assets-202) |
| `asset_maintenance.asset_maintenance.get_maintenance_log` | Maintenance counts | [E-ASSETS-203](/kb/rules/e-assets-2/#e-assets-203) |
| `asset_maintenance_log.asset_maintenance_log.get_maintenance_tasks` | Task search | [E-ASSETS-208](/kb/rules/e-assets-2/#e-assets-208) |
| `asset_repair.asset_repair.get_downtime` | Downtime | [E-ASSETS-219](/kb/rules/e-assets-2/#e-assets-219) |
| `asset_repair.asset_repair.get_purchase_invoice` | Invoice search | [E-ASSETS-234](/kb/rules/e-assets-2/#e-assets-234) |
| `asset_repair.asset_repair.get_expense_accounts` | Expense search | [E-ASSETS-235](/kb/rules/e-assets-2/#e-assets-235) |
| `asset_repair.asset_repair.get_unallocated_repair_cost` | Available repair amount | [E-ASSETS-236](/kb/rules/e-assets-2/#e-assets-236) |
| `asset_value_adjustment.asset_value_adjustment.AssetValueAdjustment.set_current_asset_value` | Effective carrying amount | [E-ASSETS-250](/kb/rules/e-assets-3/#e-assets-250) |
| `asset_value_adjustment.asset_value_adjustment.get_value_of_accounting_dimensions` | Dimension projection | [E-ASSETS-256](/kb/rules/e-assets-3/#e-assets-256) |
| `location.location.get_children` | Location children | [E-ASSETS-262](/kb/rules/e-assets-3/#e-assets-262) |
| `location.location.add_node` | Add location | [E-ASSETS-263](/kb/rules/e-assets-3/#e-assets-263) |

Method names are shown without the `erpnext.assets.doctype.` prefix. Other rules describe internal behaviour behind the same screens, for example form draft builders ([E-ASSETS-059](/kb/rules/e-assets-1/#e-assets-059) to [E-ASSETS-062](/kb/rules/e-assets-1/#e-assets-062)).

## Permissions

- Asset Activity visibility follows the user's visibility of the asset ([E-ASSETS-110](/kb/rules/e-assets-1/#e-assets-110) to [E-ASSETS-111](/kb/rules/e-assets-1/#e-assets-111)).
- Public helpers check document permissions before reading; internal callers skip these wrappers ([E-ASSETS-064](/kb/rules/e-assets-1/#e-assets-064), [E-ASSETS-069](/kb/rules/e-assets-1/#e-assets-069) to [E-ASSETS-072](/kb/rules/e-assets-1/#e-assets-072), [E-ASSETS-106](/kb/rules/e-assets-1/#e-assets-106) to [E-ASSETS-107](/kb/rules/e-assets-1/#e-assets-107), [E-ASSETS-138](/kb/rules/e-assets-2/#e-assets-138), [E-ASSETS-141](/kb/rules/e-assets-2/#e-assets-141), [E-ASSETS-143](/kb/rules/e-assets-2/#e-assets-143) to [E-ASSETS-144](/kb/rules/e-assets-2/#e-assets-144), [E-ASSETS-167](/kb/rules/e-assets-2/#e-assets-167), [E-ASSETS-233](/kb/rules/e-assets-2/#e-assets-233), [E-ASSETS-262](/kb/rules/e-assets-3/#e-assets-262)).
- The application's event wiring also applies a company-based permission check, defined outside this package, to Asset Maintenance Log and Asset Shift Allocation.

## India-specific behaviour

All of it applies through regional overrides for companies in India when the India Compliance application is installed.

- Books flagged for income tax use an annual or monthly written down value calculation with a half rate when the asset is used for at most 180 days in its first fiscal year ([E-ASSETS-193](/kb/rules/e-assets-2/#e-assets-193) to [E-ASSETS-194](/kb/rules/e-assets-2/#e-assets-194)).
- When a disposal is reversed, depreciation of those books from the start of the disposal fiscal year is cancelled ([E-ASSETS-098](/kb/rules/e-assets-1/#e-assets-098)).

## Reports

### Fixed Asset Register

- **Question answered:** which assets exist, what they cost, how much has been depreciated, and what they are worth.
- **Filters:** company; date mode (none, date range, fiscal year) on purchase or availability date; status (in location or disposed); category; cost center; existing assets only; finance book and inclusion of default book assets; grouping by category or location ([E-ASSETS-266](/kb/rules/e-assets-3/#e-assets-266) to [E-ASSETS-269](/kb/rules/e-assets-3/#e-assets-269), [E-ASSETS-276](/kb/rules/e-assets-3/#e-assets-276)).
- **Columns:** identifier, name, category, status, purchase and availability dates, net cost, value, opening depreciation, period depreciation, cost center, department, vendor, location, company ([E-ASSETS-274](/kb/rules/e-assets-3/#e-assets-274)). Grouped output keeps only the amounts ([E-ASSETS-273](/kb/rules/e-assets-3/#e-assets-273)).
- **Figures:** value is net purchase minus opening depreciation minus period depreciation plus period revaluation, with disposed assets shown as zero unless disposed after the period ([E-ASSETS-272](/kb/rules/e-assets-3/#e-assets-272)). Depreciation and revaluation come from ledger rows ([E-ASSETS-270](/kb/rules/e-assets-3/#e-assets-270) to [E-ASSETS-271](/kb/rules/e-assets-3/#e-assets-271)). Vendor comes from the purchase documents ([E-ASSETS-265](/kb/rules/e-assets-3/#e-assets-265)).
- **Chart:** monthly stacked bars of value and depreciation by asset date ([E-ASSETS-275](/kb/rules/e-assets-3/#e-assets-275)).

The maintenance log count method also serves a dashboard view ([E-ASSETS-203](/kb/rules/e-assets-2/#e-assets-203)).

## Porting notes

- **Document lifecycle.** The logic assumes draft, submitted and cancelled states, hooks in a fixed order, and many direct column writes that skip validation ([E-ASSETS-034](/kb/rules/e-assets-1/#e-assets-034), [E-ASSETS-037](/kb/rules/e-assets-1/#e-assets-037), [E-ASSETS-046](/kb/rules/e-assets-1/#e-assets-046), [E-ASSETS-078](/kb/rules/e-assets-1/#e-assets-078), [E-ASSETS-134](/kb/rules/e-assets-2/#e-assets-134), [E-ASSETS-226](/kb/rules/e-assets-2/#e-assets-226)).
- **Transactions.** The depreciation batch commits per schedule and the posting job uses savepoints; an immediate transfer also commits explicitly ([E-ASSETS-056](/kb/rules/e-assets-1/#e-assets-056), [E-ASSETS-063](/kb/rules/e-assets-1/#e-assets-063), [E-ASSETS-080](/kb/rules/e-assets-1/#e-assets-080)).
- **Concurrency.** No lock protects the purchase quantity ceiling ([E-ASSETS-006](/kb/rules/e-assets-1/#e-assets-006)) or concurrent invoice cost allocation ([E-ASSETS-236](/kb/rules/e-assets-2/#e-assets-236) to [E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237)). Only the repair status job locks the asset ([E-ASSETS-222](/kb/rules/e-assets-2/#e-assets-222)).
- **Ordering.** Several results depend on unsorted or first-row choices: default or first book, last row on unmatched shift book, first matching stock row ([E-ASSETS-044](/kb/rules/e-assets-1/#e-assets-044), [E-ASSETS-135](/kb/rules/e-assets-2/#e-assets-135), [E-ASSETS-239](/kb/rules/e-assets-2/#e-assets-239)).
- **Rounding.** Precision differs between header, row and total; keep the rounding sequence exactly ([E-ASSETS-077](/kb/rules/e-assets-1/#e-assets-077), [E-ASSETS-126](/kb/rules/e-assets-2/#e-assets-126), [E-ASSETS-171](/kb/rules/e-assets-2/#e-assets-171), [E-ASSETS-184](/kb/rules/e-assets-2/#e-assets-184)).
- **Fragile areas.** The draft schedule helper passes arguments in an order its controller does not expect ([E-ASSETS-161](/kb/rules/e-assets-2/#e-assets-161)). The capitalization inventory dimension check misses the stock rows ([E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112)). Scrap passes a date where a sale amount is expected, which converts to zero ([E-ASSETS-103](/kb/rules/e-assets-1/#e-assets-103)). Rate and straight line formulas have no guard against zero denominators ([E-ASSETS-053](/kb/rules/e-assets-1/#e-assets-053), [E-ASSETS-188](/kb/rules/e-assets-2/#e-assets-188)). The disposal preview has no empty-list guard ([E-ASSETS-108](/kb/rules/e-assets-1/#e-assets-108)).
- **Schedules are immutable once active.** Any change is a new schedule replacing the old one ([E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163), [E-ASSETS-243](/kb/rules/e-assets-3/#e-assets-243) to [E-ASSETS-244](/kb/rules/e-assets-3/#e-assets-244)).

## Open questions

- Which further defaults the invoice controller adds to a sale draft ([E-ASSETS-058](/kb/rules/e-assets-1/#e-assets-058)).
- What further restrictions the inherited time and bundle handling impose on capitalization ([E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112)).
- How stock valuation modes and equal timestamps decide the previous balance and incoming rate ([E-ASSETS-143](/kb/rules/e-assets-2/#e-assets-143)).
- Whether the mismatched draft schedule helper is called anywhere ([E-ASSETS-161](/kb/rules/e-assets-2/#e-assets-161)).
- Which extra fields are dropped when a location is added from the tree ([E-ASSETS-263](/kb/rules/e-assets-3/#e-assets-263)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-assets-1/) | E-ASSETS-001 to E-ASSETS-120 |
| [Part 2](/kb/rules/e-assets-2/) | E-ASSETS-121 to E-ASSETS-240 |
| [Part 3](/kb/rules/e-assets-3/) | E-ASSETS-241 to E-ASSETS-276 |
