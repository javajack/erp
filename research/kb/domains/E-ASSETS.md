# E-ASSETS: Fixed assets

## Purpose and scope

This package covers the life of a fixed asset from acquisition to disposal: registering and capitalizing it, depreciating it through schedules, moving it between places and custodians, maintaining and repairing it, revaluing it, selling, scrapping or splitting it, and reporting it. Rule ids below refer to `research/kb/rules/E-ASSETS.jsonl`, which holds the exact conditions and formulas. This chapter is the map.

Two conventions apply everywhere. "Carrying value" means the value left after depreciation (`value_after_depreciation`), held on the asset header and, for depreciating assets, on each finance book row. Numeric conversion on the server turns missing or unreadable values into zero (E-ASSETS-001).

Fixed values of each record (fields, defaults, mandatory and display conditions, role permissions, naming) are collected under "Records, fields and naming" and "Permissions". Browser-only behaviour is collected under "Form and list behaviour".

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle |
|---|---|---|---|---|
| Asset | One fixed asset, or a quantity of identical ones | net purchase amount, additional cost, quantity, category, location, custodian, availability date, type (normal, existing, composite, composite component), status | Item, Asset Category, purchase receipt or invoice, finance books | Submittable; status engine (E-ASSETS-042 to E-ASSETS-044) |
| Asset Category | Accounting and depreciation defaults for a class of assets | work in progress switch, nondepreciable flag, book terms, accounts per company | Asset, Item | Master (E-ASSETS-148 to E-ASSETS-154) |
| Asset Category Account | Account row of a category for one company | fixed asset, accumulated depreciation, depreciation expense, work in progress accounts | child of Asset Category | (E-ASSETS-105, E-ASSETS-151, E-ASSETS-154) |
| Asset Finance Book | Depreciation terms of an asset or category for one book | method, count, frequency, start date, salvage value and percentage, rate, carrying value, booked count, daily and shift flags | child of Asset and Asset Category | (E-ASSETS-019 to E-ASSETS-032, E-ASSETS-065, E-ASSETS-149) |
| Asset Depreciation Schedule | The plan of charges for one asset and one book | method, rate, totals, opening figures, status | Asset; rows | Submittable: Draft, Active, Cancelled (E-ASSETS-155 to E-ASSETS-164) |
| Depreciation Schedule | One dated charge | date, amount, accumulated amount, journal link, shift | child of Asset Depreciation Schedule and of Asset Shift Allocation | Booked once it carries a journal link (E-ASSETS-086, E-ASSETS-089) |
| Asset Activity | Audit line on an asset | asset, subject, user, time | Asset | Inserted by the system, deleted with the asset (E-ASSETS-109 to E-ASSETS-111, E-ASSETS-041) |
| Asset Movement | A receipt, issue or transfer | purpose, date and time, company, reference | Asset, Location, Employee | Submittable (E-ASSETS-211 to E-ASSETS-216) |
| Asset Movement Item | One asset in a movement | source and target location, sender and recipient | child of Asset Movement | |
| Location | Tree of physical places with map shapes | parent, group flag, map data, area | movements, assets | Master, nested tree (E-ASSETS-257 to E-ASSETS-264) |
| Linked Location | A reference to a location | location | child table | No business rule reads it (E-ASSETS-346, E-ASSETS-347) |
| Asset Capitalization | Consumes stock, assets and services into a composite asset | target asset, three item tables, totals | Asset, stock ledger, general ledger | Submittable (E-ASSETS-112 to E-ASSETS-147) |
| Asset Capitalization Stock Item | Stock consumed | item, warehouse, quantity, valuation rate, tracking | child of Asset Capitalization | (E-ASSETS-116 to E-ASSETS-120, E-ASSETS-127, E-ASSETS-130) |
| Asset Capitalization Asset Item | Existing asset consumed | asset, book, current value, disposal date value | child of Asset Capitalization | (E-ASSETS-121 to E-ASSETS-122, E-ASSETS-131, E-ASSETS-136 to E-ASSETS-137) |
| Asset Capitalization Service Item | Service or expense capitalized | item, quantity, rate, expense account | child of Asset Capitalization | (E-ASSETS-123, E-ASSETS-132) |
| Asset Repair | A repair, optionally capitalized | failure and completion times, status, parts, invoices, life increase | Asset, Stock Entry, Purchase Invoice | Submittable; Pending, Completed, Cancelled (E-ASSETS-217 to E-ASSETS-237) |
| Asset Repair Consumed Item | Spare part used | item, warehouse, quantity, rate, bundle | child of Asset Repair | (E-ASSETS-227 to E-ASSETS-229) |
| Asset Repair Purchase Invoice | Share of a service invoice assigned to a repair | invoice, expense account, repair cost | child of Asset Repair | (E-ASSETS-220 to E-ASSETS-221, E-ASSETS-236 to E-ASSETS-237) |
| Asset Maintenance | Maintenance plan of an asset | team, tasks | Asset, Asset Maintenance Team | Plan with assignments (E-ASSETS-195 to E-ASSETS-203) |
| Asset Maintenance Task | One periodic task of a plan | start, frequency, end, assignee, status, due date | child of Asset Maintenance | Planned, Overdue, Cancelled (E-ASSETS-195 to E-ASSETS-196, E-ASSETS-200) |
| Asset Maintenance Log | One occurrence of a task | due date, completion date, status | plan and task | Submittable (E-ASSETS-201, E-ASSETS-204 to E-ASSETS-208) |
| Asset Maintenance Team | People who maintain assets | manager, members | plans | (E-ASSETS-209 to E-ASSETS-210) |
| Maintenance Team Member | One member of a team | user, name, role | child of Asset Maintenance Team | (E-ASSETS-202, E-ASSETS-209 to E-ASSETS-210) |
| Asset Shift Allocation | Re-planning of shift-based charges | asset, book, dated rows with shifts | Asset Depreciation Schedule | Submittable (E-ASSETS-238 to E-ASSETS-244) |
| Asset Shift Factor | Weight of a named shift | name, factor, default flag | schedules | Master (E-ASSETS-245, E-ASSETS-166) |
| Asset Value Adjustment | Revaluation up or down | date, new value, difference, book, journal | Asset, Journal Entry | Submittable (E-ASSETS-246 to E-ASSETS-256) |

## Records, fields and naming

| Document | Naming and lifecycle | Fields | Role table |
|---|---|---|---|
| Asset | E-ASSETS-277 | E-ASSETS-278 to E-ASSETS-282, E-ASSETS-354 | E-ASSETS-283 |
| Asset Activity | E-ASSETS-284 | E-ASSETS-285 | E-ASSETS-286 |
| Asset Capitalization | E-ASSETS-287 | E-ASSETS-288, E-ASSETS-289, E-ASSETS-355 | E-ASSETS-290 |
| Asset Capitalization Asset Item | E-ASSETS-291 | E-ASSETS-292 | child of parent |
| Asset Capitalization Service Item | E-ASSETS-293 | E-ASSETS-294 | child of parent |
| Asset Capitalization Stock Item | E-ASSETS-295 | E-ASSETS-296, E-ASSETS-297, E-ASSETS-356 | child of parent |
| Asset Category | E-ASSETS-298 | E-ASSETS-299 | E-ASSETS-300 |
| Asset Category Account | E-ASSETS-301 | E-ASSETS-302 | child of parent |
| Asset Depreciation Schedule | E-ASSETS-303 | E-ASSETS-304, E-ASSETS-305 | E-ASSETS-306 |
| Asset Finance Book | E-ASSETS-307 | E-ASSETS-308, E-ASSETS-309 | child of parent |
| Asset Maintenance | E-ASSETS-310 | E-ASSETS-311 | E-ASSETS-312 |
| Asset Maintenance Log | E-ASSETS-313 | E-ASSETS-314, E-ASSETS-315 | E-ASSETS-316 |
| Asset Maintenance Task | E-ASSETS-317 | E-ASSETS-318 | child of parent |
| Asset Maintenance Team | E-ASSETS-319 | E-ASSETS-320 | E-ASSETS-321 |
| Asset Movement | E-ASSETS-322 | E-ASSETS-323 | E-ASSETS-324 |
| Asset Movement Item | E-ASSETS-325 | E-ASSETS-326 | child of parent |
| Asset Repair | E-ASSETS-327 | E-ASSETS-328, E-ASSETS-329, E-ASSETS-357 | E-ASSETS-330 |
| Asset Repair Consumed Item | E-ASSETS-331 | E-ASSETS-332 | child of parent |
| Asset Repair Purchase Invoice | E-ASSETS-333 | E-ASSETS-334 | child of parent |
| Asset Shift Allocation | E-ASSETS-335 | E-ASSETS-336, E-ASSETS-358 | E-ASSETS-337 |
| Asset Shift Factor | E-ASSETS-338 | E-ASSETS-339 | E-ASSETS-340 |
| Asset Value Adjustment | E-ASSETS-341 | E-ASSETS-342 | E-ASSETS-343 |
| Depreciation Schedule | E-ASSETS-344 | E-ASSETS-345 | child of parent |
| Linked Location | E-ASSETS-346 | E-ASSETS-347 | child of parent |
| Location | E-ASSETS-348 | E-ASSETS-349, E-ASSETS-350 | E-ASSETS-351 |
| Maintenance Team Member | E-ASSETS-352 | E-ASSETS-353 | child of parent |

The Item form reads the asset naming series options through a helper (E-ASSETS-057).

## Lifecycle and states

### Asset status

| Status | When it applies |
|---|---|
| Draft, Work In Progress | Unsubmitted asset; Work In Progress for a draft composite (E-ASSETS-043) |
| Submitted | Submitted, nothing below applies (E-ASSETS-043) |
| Partially Depreciated, Fully Depreciated | Carrying value of the default (or first) book is below net amount, or at or below salvage. Without calculation the asset-level carrying value is compared with zero and then with the net amount, and the manual fully depreciated flag applies only when neither comparison matches (E-ASSETS-044) |
| Sold, Scrapped | A scrap journal gives Scrapped; a disposal date plus a submitted non-return sales invoice gives Sold (E-ASSETS-043) |
| Capitalized | Forced when a capitalization consumes the asset (E-ASSETS-136) |
| Out of Order, In Maintenance | Maintenance overlay: a pending repair wins even over full depreciation; due maintenance logs give In Maintenance unless fully depreciated (E-ASSETS-042) |
| Cancelled | Cancelled document (E-ASSETS-043) |

An explicitly supplied status is stored as is (E-ASSETS-042). Saving derives the base status without the maintenance overlay (E-ASSETS-003).

### Other lifecycles

- **Depreciation schedule:** Draft, then Active when the asset is submitted (E-ASSETS-158, E-ASSETS-162); Cancelled when replaced or when the asset is cancelled (E-ASSETS-159, E-ASSETS-163). A schedule is never edited after submission; it is copied, rebuilt and swapped.
- **Schedule row:** unbooked until a depreciation journal links to it (E-ASSETS-089); unlinked again if that journal is cancelled (E-ASSETS-090).
- **Maintenance task and log:** Planned and Overdue swap with the due date; Completed or Cancelled closes an occurrence (E-ASSETS-196, E-ASSETS-204 to E-ASSETS-207).
- **Repair:** must be Completed to submit (E-ASSETS-218).

## Main flows

### A. Register and submit an asset

1. A new asset draft may be validated in this order: category, precision, linked purchases and row, values, opening balance, references, item, cost center, defaults, amounts, books (E-ASSETS-002, E-ASSETS-004 to E-ASSETS-018).
2. The purchase amount and source row are taken from the receipt, or else the invoice, and remaining quantity is respected (E-ASSETS-006 to E-ASSETS-008, E-ASSETS-071 to E-ASSETS-072).
3. Category book terms are copied when the asset has none (E-ASSETS-016, E-ASSETS-065); rates, salvage and start dates are normalised (E-ASSETS-019, E-ASSETS-023 to E-ASSETS-031, E-ASSETS-052 to E-ASSETS-053).
4. Saving computes total cost (E-ASSETS-003); updating creates or refreshes one draft schedule per book and keeps manual edits where nothing material changed (E-ASSETS-020 to E-ASSETS-022, E-ASSETS-032).
5. Submission requires an availability date and, for composites, a capitalization (E-ASSETS-033, E-ASSETS-035). It creates a Receipt movement, posts to the ledger if eligible, activates schedules and logs activity (E-ASSETS-034, E-ASSETS-036, E-ASSETS-048 to E-ASSETS-051).
6. An asset whose availability date is in the future is posted later by the daily job (E-ASSETS-050, E-ASSETS-055 to E-ASSETS-056).

### B. Cancel an asset

Only Submitted, Partially Depreciated and Fully Depreciated assets can be cancelled; assets in maintenance or repair are refused (E-ASSETS-038). Movements, depreciation journals, schedules and targeting capitalizations are cancelled and the asset voucher is reversed (E-ASSETS-037, E-ASSETS-039 to E-ASSETS-040). Draft schedules and activity records are removed on delete (E-ASSETS-041); deletion also clears repost and unreconciliation references and, by setting, the ledger rows (E-ASSETS-410).

### C. Book depreciation

1. The daily job runs only when automatic booking is enabled (E-ASSETS-079).
2. It selects unbooked due rows of active schedules of submitted assets, skipping frozen periods unless the user is exempt (E-ASSETS-081 to E-ASSETS-082).
3. Each schedule range is processed and committed separately; failures are rolled back, marked and e-mailed (E-ASSETS-080, E-ASSETS-091).
4. Each due row becomes one Depreciation Entry journal, submitted unless a workflow applies (E-ASSETS-083, E-ASSETS-085 to E-ASSETS-088).
5. The journal links the row, lowers the carrying value and refreshes status; cancelling it undoes this (E-ASSETS-089 to E-ASSETS-090).
6. Users can also book a schedule manually or draft a journal without amounts (E-ASSETS-047, E-ASSETS-067, E-ASSETS-084).

### D. Build or rebuild a schedule

1. Copy asset and book figures (E-ASSETS-160); keep the already booked leading rows (E-ASSETS-169, E-ASSETS-172).
2. Work out the number of rows, including a partial first period (E-ASSETS-173 to E-ASSETS-174, E-ASSETS-176 to E-ASSETS-177).
3. Generate each charge by method, reusing booked dates, with disposal, first-row and last-row adjustments (E-ASSETS-170, E-ASSETS-180 to E-ASSETS-182).
4. Correct the final charge to land on salvage (E-ASSETS-171); assign shifts and accumulated amounts (E-ASSETS-183 to E-ASSETS-184).
5. Replacing a live schedule cancels the old one without touching its journals and submits the new one (E-ASSETS-163 to E-ASSETS-165).

### E. Sell or scrap, and restore

1. Sale starts as a sales invoice draft with a fixed asset line (E-ASSETS-058, E-ASSETS-412); selling part of the quantity splits the asset after confirmation (E-ASSETS-375). The invoice itself belongs to another package.
2. Scrap records the disposal date, books depreciation up to it, and makes an Asset Disposal journal (E-ASSETS-092 to E-ASSETS-095, E-ASSETS-097).
3. Restore reverses depreciation booked for the disposal, rebuilds schedules, clears the date and cancels the scrap journal (E-ASSETS-096, E-ASSETS-099 to E-ASSETS-101).
4. India only: the disposal step (depreciating up to the disposal date, E-ASSETS-097) also cancels the depreciation of income tax books for the disposal year (E-ASSETS-098).

### F. Split an asset

A submitted, not disposed asset is split into a new one with a smaller quantity. All amounts are scaled by the quantity share, schedules are copied and scaled, and existing depreciation journal lines are divided between the two assets (E-ASSETS-073 to E-ASSETS-078).

### G. Capitalize into a composite asset

1. Draft a composite asset and a capitalization that names it (E-ASSETS-061, E-ASSETS-119, E-ASSETS-140, E-ASSETS-413); the asset form blocks submission until a capitalization exists (E-ASSETS-361), and the server checks it again (E-ASSETS-033, E-ASSETS-070).
2. Add stock, assets and services; defaults, values and grouped stock rates are filled in and recomputed on every validation (E-ASSETS-115 to E-ASSETS-117, E-ASSETS-124 to E-ASSETS-126, E-ASSETS-139 to E-ASSETS-147, E-ASSETS-419, E-ASSETS-420). A draft may have no source rows; at least one is required at submission (E-ASSETS-113).
3. On submit, stock is issued, consumed assets are depreciated to the date and marked Capitalized, ledgers are posted, reposts are queued, and the target's cost rises (E-ASSETS-113, E-ASSETS-127 to E-ASSETS-134, E-ASSETS-136).
4. A later stock revaluation changes the rate and totals (E-ASSETS-135).
5. Cancel reverses these and restores consumed assets (E-ASSETS-114, E-ASSETS-137).

### H. Move an asset

Choose purpose and rows, validate, submit. Location and custodian are recomputed from the latest submitted movement, both on submit and on cancel (E-ASSETS-211 to E-ASSETS-216). Drafts can be made for several assets or submitted immediately (E-ASSETS-063, E-ASSETS-068, E-ASSETS-414).

### I. Repair

1. Record the failure; set parts and service invoice shares (E-ASSETS-060, E-ASSETS-217 to E-ASSETS-221, E-ASSETS-223, E-ASSETS-233 to E-ASSETS-237).
2. While status changes, the asset status is refreshed in the background (E-ASSETS-222).
3. Submit: parts are issued, actual cost is read back, and if capitalizing the value, life and schedules are updated and ledger entries posted (E-ASSETS-224, E-ASSETS-227 to E-ASSETS-232, E-ASSETS-428). Activity records are written along the way (E-ASSETS-222, E-ASSETS-430).
4. Cancel reverses each step (E-ASSETS-225 to E-ASSETS-226); the ledger reversal is rebuilt from current data rather than from the stored rows (E-ASSETS-429).

### J. Maintenance

A plan holds periodic tasks and assigns users (E-ASSETS-195 to E-ASSETS-197). Saving keeps one open log per task and cancels orphaned logs (E-ASSETS-199, E-ASSETS-201). Submitting a Completed log moves the task to its next date (E-ASSETS-200, E-ASSETS-205); cancelling the latest completion moves it back (E-ASSETS-206). Deleting a plan removes its draft logs (E-ASSETS-198).

### K. Revalue

Validate dates and due depreciation, submit, post the revaluation journal, update carrying values and rebuild schedules. Cancel does the reverse, unless the asset was split after the adjustment was last modified (E-ASSETS-246 to E-ASSETS-255).

### L. Change shift allocation

The allocation copies the schedule rows, lets the user change shifts, rebalances the weighted total, and on submit replaces the active schedule; cancel restores the predecessor (E-ASSETS-238 to E-ASSETS-244).

### M. Maintain the location tree

Saving a Location checks coordinates and computes its area; its map features are then rolled up into every ancestor and removed from ancestors it has left, and deletion takes them out again (E-ASSETS-257 to E-ASSETS-261, E-ASSETS-264). Tree nodes are listed and added through two methods (E-ASSETS-262, E-ASSETS-263, E-ASSETS-435).

## Calculations

| Subject | Summary | Rules |
|---|---|---|
| Total cost and carrying value | Total is net plus additional cost; initial carrying value is net minus opening depreciation plus additional cost | (E-ASSETS-003, E-ASSETS-022) |
| Salvage | Value and percentage are kept consistent; which one was edited decides | (E-ASSETS-019, E-ASSETS-065) |
| Declining rate | Double declining rate is 200 divided by life in years; written down value rate comes from the residual ratio; a rate typed by the user is preserved | (E-ASSETS-023 to E-ASSETS-024, E-ASSETS-052 to E-ASSETS-053, E-ASSETS-164) |
| Schedule length | Total less opening count, plus one for a partial first period, extended for added life | (E-ASSETS-173) |
| Partial periods | Inclusive day ratios for first, last and disposal rows | (E-ASSETS-174 to E-ASSETS-175, E-ASSETS-180 to E-ASSETS-182) |
| Straight line and manual | Remaining depreciable value over remaining periods, or daily, or weighted by shift factors | (E-ASSETS-188 to E-ASSETS-190) |
| Declining methods | Charge recalculated once per fiscal year and repeated; daily variant spreads the annual amount over fiscal days | (E-ASSETS-191 to E-ASSETS-192) |
| Calendar helpers | Life in months, booked coverage, fiscal years, period day counts | (E-ASSETS-176 to E-ASSETS-179, E-ASSETS-185 to E-ASSETS-187) |
| Accumulated amount | Running sum from the opening balance, rounded only when stored | (E-ASSETS-184) |
| Residual correction | Last or overshooting charge is corrected to reach salvage | (E-ASSETS-171) |
| Carrying value of one book | Header value without calculation, else the requested or first book row | (E-ASSETS-045) |
| Month opening test | Whether a date is the first day of its month | (E-ASSETS-168) |
| Shift rebalancing | Surplus factor removes or lowers later shifts; deficit appends rows | (E-ASSETS-240 to E-ASSETS-242) |
| Split | Every amount times new quantity over old quantity, rounded twice per schedule row | (E-ASSETS-075, E-ASSETS-077) |
| Capitalization total | Rounded row amounts summed by category | (E-ASSETS-126, E-ASSETS-116) |
| Repair | Parts rate times quantity plus invoice shares; downtime in hours, stored as text | (E-ASSETS-219, E-ASSETS-223, E-ASSETS-228, E-ASSETS-433) |
| Available invoice expense | Net ledger expense minus other submitted allocations | (E-ASSETS-236 to E-ASSETS-237) |
| Revaluation | Current value less unbooked due charges; difference; salvage moves proportionally | (E-ASSETS-250 to E-ASSETS-251, E-ASSETS-255) |
| Disposal | Gross, accumulated, gain or loss; preview at a date | (E-ASSETS-102 to E-ASSETS-108) |
| Next maintenance date | Calendar step by periodicity, bounded by end date | (E-ASSETS-200) |
| Location area | Spherical approximation of polygons and circles | (E-ASSETS-260 to E-ASSETS-261) |
| Generation order and row correction | Order in which generation inputs are derived, and how the salvage correction interacts with other row rules | (E-ASSETS-422, E-ASSETS-423) |
| Browser-side figures | Salvage value and percentage, rate requests, capitalization totals, repair rates, value chart, manual accumulated amounts | (E-ASSETS-370, E-ASSETS-371, E-ASSETS-374, E-ASSETS-384, E-ASSETS-388, E-ASSETS-400) |

## Ledger postings

| Event | Debit | Credit | Amount and notes | Rules |
|---|---|---|---|---|
| Asset enters use | Fixed asset | Capital work in progress | Purchase amount; only when eligible and dated today or earlier; reversed on asset cancel | (E-ASSETS-037, E-ASSETS-048 to E-ASSETS-051) |
| Depreciation | Depreciation expense | Accumulated depreciation | Row amount; reversed if the expense account root is Income | (E-ASSETS-086 to E-ASSETS-088) |
| Sale or scrap | Accumulated depreciation, loss | Fixed asset (gross), gain | Difference of carrying value and proceeds goes to the disposal account | (E-ASSETS-095, E-ASSETS-103 to E-ASSETS-104) |
| Regain (return or reversal of sale) | Fixed asset, loss | Accumulated depreciation, gain | Mirror of disposal | (E-ASSETS-102) |
| Restore reversal | swapped lines of the depreciation journal | | Dated today | (E-ASSETS-100) |
| Capitalization | Target work in progress or fixed account | Stock or expense accounts, consumed asset accounts | Consumed value; one balancing debit; cancel reverses the voucher | (E-ASSETS-128 to E-ASSETS-133) |
| Repair, service cost | Fixed asset | Invoice expense accounts | Only when capitalizing and the total repair cost is above zero; rows are merged and dated on the completion date | (E-ASSETS-230, E-ASSETS-428) |
| Repair, parts | Fixed asset | Stock entry expense account | Only when stock was consumed | (E-ASSETS-231) |
| Revaluation up | Fixed asset | Difference account | Difference | (E-ASSETS-253) |
| Revaluation down | Difference account | Fixed asset | Difference | (E-ASSETS-253) |
| Repair cancellation | Sides swapped | | Rows are rebuilt from current data, not copied from the stored entries | (E-ASSETS-429) |
| Split | Copied journal lines for the new asset, original lines reduced | | Ledger reposted | (E-ASSETS-078) |

Stock ledger effects: capitalization consumes stock rows (E-ASSETS-127) and repairs issue parts through a Material Issue stock entry (E-ASSETS-227, E-ASSETS-225).

## Validations by document

| Document | Checks | Rules |
|---|---|---|
| Asset | Category, purchase link, quantity ceiling, purchase basis, depreciation prerequisites, company, item, cost center, amounts, books | (E-ASSETS-004 to E-ASSETS-018) |
| Asset (form only) | Composite submission notice, purchase reference fields, sale quantity, depreciation start date | (E-ASSETS-361, E-ASSETS-366, E-ASSETS-372, E-ASSETS-375) |
| Related record drafts and sale draft | What is and is not verified when a draft is built from an asset | (E-ASSETS-412 to E-ASSETS-414, E-ASSETS-416) |
| Manual depreciation history | Account prerequisites | (E-ASSETS-411) |
| Asset books | Salvage floor, first period length, written down inputs, opening limits, positive periods, start date | (E-ASSETS-025 to E-ASSETS-032) |
| Asset submit, cancel, split | Capitalization present, availability date, cancellable status, split quantity | (E-ASSETS-033, E-ASSETS-035, E-ASSETS-038, E-ASSETS-073) |
| Asset scrap and preview | Date bounds | (E-ASSETS-092 to E-ASSETS-093, E-ASSETS-107) |
| Asset Category | Nondepreciable switch, book bounds, account currency and type, work in progress coverage, account change protection | (E-ASSETS-148 to E-ASSETS-153) |
| Asset Depreciation Schedule | One schedule per book, manual rows and total, cancel only when the asset allows | (E-ASSETS-155 to E-ASSETS-157, E-ASSETS-159) |
| Asset Capitalization | Target, stock, asset, service rows, duplicates, dates, item lifetime | (E-ASSETS-112, E-ASSETS-113, E-ASSETS-118 to E-ASSETS-123) |
| Asset Maintenance and log | Dates, assignees, completion date | (E-ASSETS-195 to E-ASSETS-196, E-ASSETS-204) |
| Asset Maintenance Team | Duplicates, manager membership, removal with open tasks | (E-ASSETS-209 to E-ASSETS-210) |
| Asset Movement | Duplicates, status, company, location, custodian, chronology | (E-ASSETS-211 to E-ASSETS-214) |
| Asset Repair | Completion, invoices, expense ceiling, tracking | (E-ASSETS-217 to E-ASSETS-218, E-ASSETS-220 to E-ASSETS-221, E-ASSETS-229) |
| Asset Shift Allocation and Factor | Booked rows, reducible shifts, unchanged schedule on cancel, positive unique default factor | (E-ASSETS-239, E-ASSETS-241, E-ASSETS-244 to E-ASSETS-245) |
| Asset Value Adjustment | Status, dates, due depreciation, book, nonzero difference, split barrier; company consistency is not checked | (E-ASSETS-246 to E-ASSETS-249, E-ASSETS-432) |
| Location | Coordinates | (E-ASSETS-257) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Accounts Settings `book_asset_depreciation_entry_automatically` | Enables the daily booking job; when off, revaluation requires due depreciation to be posted first | (E-ASSETS-079, E-ASSETS-248) |
| Accounts Settings `role_to_notify_on_depreciation_failure` | First recipient group for failure mail | (E-ASSETS-091) |
| Accounts Settings `calculate_depr_using_total_days` | Divisor for daily calculation (off by default) | (E-ASSETS-178, E-ASSETS-189) |
| Company `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Frozen period for automatic booking and who is exempt | (E-ASSETS-082) |
| Company `default_finance_book` | Book used when none is chosen | (E-ASSETS-046, E-ASSETS-268) |
| Company `depreciation_cost_center` | Allows assets without cost center; used on journals | (E-ASSETS-015, E-ASSETS-083) |
| Company disposal account, depreciation accounts and series | Fallbacks for postings | (E-ASSETS-066, E-ASSETS-083, E-ASSETS-105 to E-ASSETS-106) |
| Asset Category `enable_cwip_accounting` | Work in progress checks, target account, daily posting | (E-ASSETS-010, E-ASSETS-055, E-ASSETS-129, E-ASSETS-152) |
| Asset Category nondepreciable flag | Depreciation accounts not filled; cannot be set while assets depreciate | (E-ASSETS-105, E-ASSETS-148) |
| Finance Book `for_income_tax` | India tax treatment | (E-ASSETS-098, E-ASSETS-193 to E-ASSETS-194) |
| System Settings `float_precision`, `rounding_method` | Rounding | (E-ASSETS-001, E-ASSETS-052 to E-ASSETS-053) |

| Accounts Settings `delete_linked_ledger_entries` | Deleting a voucher also removes its ledger rows | (E-ASSETS-410) |
| Immutable ledger switch | A cancelled asset cannot be deleted; repair reversal is dated on the cancellation day | (E-ASSETS-410, E-ASSETS-429) |
| Company perpetual inventory and `default_expense_account` | Expense account for spare parts and capitalization stock rows when perpetual inventory is off | (E-ASSETS-130, E-ASSETS-231) |
| Report option `include_default_book_assets` (on by default) | Default book assets appear in the register | (E-ASSETS-268, E-ASSETS-276) |

## Scheduled and background work

| Job | When | What it does | Rules |
|---|---|---|---|
| Asset maintenance status | daily maintenance queue | Recomputes status of assets needing maintenance and not disposed | (E-ASSETS-054) |
| Delayed capitalization posting | daily maintenance queue | Posts assets of work in progress categories that became available, one savepoint per asset | (E-ASSETS-055 to E-ASSETS-056) |
| Maintenance overdue sweep | daily maintenance queue | Marks planned logs and tasks past due as Overdue | (E-ASSETS-207) |
| Depreciation booking | daily maintenance queue | Books due rows, commits per schedule, notifies failures | (E-ASSETS-079 to E-ASSETS-082, E-ASSETS-091) |
| Repair status refresh | enqueued after commit | Locks the asset and recomputes status | (E-ASSETS-222) |
| Ledger and stock reposts | requested by capitalization | Handled by the shared repost engine | (E-ASSETS-113 to E-ASSETS-114) |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `asset.asset.Asset.get_manual_depreciation_entries` | Manual debit history | E-ASSETS-047 |
| `asset.asset.Asset.get_depreciation_rate` | Declining balance rate | E-ASSETS-052, E-ASSETS-053 |
| `asset.asset.make_sales_invoice` | Sale draft | E-ASSETS-058 |
| `asset.asset.create_asset_maintenance` | Maintenance draft | E-ASSETS-059 |
| `asset.asset.create_asset_repair` | Repair draft | E-ASSETS-060 |
| `asset.asset.create_asset_capitalization` | Capitalization draft | E-ASSETS-061 |
| `asset.asset.create_asset_value_adjustment` | Adjustment draft | E-ASSETS-062 |
| `asset.asset.transfer_asset` | Immediate movement | E-ASSETS-063 |
| `asset.asset.get_item_details` | Category visibility | E-ASSETS-064 |
| `asset.asset.make_journal_entry` | Manual depreciation draft | E-ASSETS-067 |
| `asset.asset.make_asset_movement` | Batch movement draft | E-ASSETS-068 |
| `asset.asset.get_asset_value_after_depreciation` | Carrying value access | E-ASSETS-069 |
| `asset.asset.has_active_capitalization` | Capitalization presence | E-ASSETS-070 |
| `asset.asset.get_values_from_purchase_doc` | Purchase lookup boundary | E-ASSETS-071, E-ASSETS-072 |
| `asset.asset.split_asset` | Split gate | E-ASSETS-073, E-ASSETS-074 |
| `asset.depreciation.make_depreciation_entry` | Manual booking access | E-ASSETS-084 |
| `asset.depreciation.scrap_asset` | Scrap sequence | E-ASSETS-092 |
| `asset.depreciation.restore_asset` | Restore sequence | E-ASSETS-096 |
| `asset.depreciation.get_disposal_account_and_cost_center` | Disposal defaults | E-ASSETS-106 |
| `asset.depreciation.get_value_after_depreciation_on_disposal_date` | Disposal preview bounds | E-ASSETS-107 |
| `asset_capitalization.asset_capitalization.AssetCapitalization.set_warehouse_details` | Warehouse refresh | E-ASSETS-124 |
| `asset_capitalization.asset_capitalization.AssetCapitalization.set_asset_values` | Refresh sources | E-ASSETS-125 |
| `asset_capitalization.asset_capitalization.get_target_item_details` | Target item and center | E-ASSETS-139 |
| `asset_capitalization.asset_capitalization.get_target_asset_details` | Target projection | E-ASSETS-140 |
| `asset_capitalization.asset_capitalization.get_consumed_stock_item_details` | Stock lookup | E-ASSETS-141 |
| `asset_capitalization.asset_capitalization.get_warehouse_details` | Stock balance | E-ASSETS-143 |
| `asset_capitalization.asset_capitalization.get_consumed_asset_details` | Asset lookup | E-ASSETS-144 |
| `asset_capitalization.asset_capitalization.get_service_item_details` | Service defaults | E-ASSETS-145 |
| `asset_capitalization.asset_capitalization.get_items_tagged_to_wip_composite_asset` | Tagged receipt items | E-ASSETS-146 |
| `asset_depreciation_schedule.asset_depreciation_schedule.get_asset_depreciation_schedule` | Schedule retrieval | E-ASSETS-167 |
| `asset_maintenance.asset_maintenance.calculate_next_due_date` | Next occurrence | E-ASSETS-200 |
| `asset_maintenance.asset_maintenance.get_team_members` | Team member search | E-ASSETS-202 |
| `asset_maintenance.asset_maintenance.get_maintenance_log` | Maintenance counts | E-ASSETS-203 |
| `asset_maintenance_log.asset_maintenance_log.get_maintenance_tasks` | Task search | E-ASSETS-208 |
| `asset_repair.asset_repair.get_downtime` | Downtime | E-ASSETS-219 |
| `asset_repair.asset_repair.get_purchase_invoice` | Invoice search | E-ASSETS-234 |
| `asset_repair.asset_repair.get_expense_accounts` | Expense search | E-ASSETS-235 |
| `asset_repair.asset_repair.get_unallocated_repair_cost` | Available repair amount | E-ASSETS-236 |
| `asset_value_adjustment.asset_value_adjustment.AssetValueAdjustment.set_current_asset_value` | Effective carrying amount | E-ASSETS-250 |
| `asset_value_adjustment.asset_value_adjustment.get_value_of_accounting_dimensions` | Dimension projection | E-ASSETS-256, E-ASSETS-434 |
| `location.location.get_children` | Location children | E-ASSETS-262 |
| `location.location.add_node` | Add location | E-ASSETS-263 |

Method names are shown without the `erpnext.assets.doctype.` prefix. Other rules describe internal behaviour behind the same screens, for example form draft builders (E-ASSETS-059 to E-ASSETS-062).

## Form and list behaviour

These exist only in the browser unless a server rule is named.

| Screen | Behaviour | Rules |
|---|---|---|
| Asset | Pickers, field visibility and locking, defaults from purchase documents and category, rate and salvage recalculation | (E-ASSETS-354, E-ASSETS-359, E-ASSETS-360, E-ASSETS-362, E-ASSETS-366 to E-ASSETS-372) |
| Asset | Actions offered by status, split, transfer, scrap, sell, restore, movement drafts | (E-ASSETS-363, E-ASSETS-364, E-ASSETS-375 to E-ASSETS-377) |
| Asset | Ledger view, failure headline, schedule table, value chart, list colours | (E-ASSETS-365, E-ASSETS-373, E-ASSETS-374, E-ASSETS-378) |
| Asset Capitalization | Pickers, loading tagged receipt rows, row repricing, company change, totals, ledger views | (E-ASSETS-379 to E-ASSETS-385) |
| Asset Category, Depreciation Schedule | Account pickers; editable schedule columns and manual totals | (E-ASSETS-386 to E-ASSETS-388) |
| Maintenance plan and log | Pickers, log dashboard, calendar, live next due date | (E-ASSETS-389, E-ASSETS-390, E-ASSETS-392, E-ASSETS-393, E-ASSETS-424) |
| Asset Repair | Pickers, ledger view, downtime, consumed rates, serial selection, invoice rows, list colours | (E-ASSETS-397 to E-ASSETS-402, E-ASSETS-404, E-ASSETS-427) |
| Shift Allocation, Value Adjustment | Editable shift column; value refresh and dimension lookup | (E-ASSETS-405 to E-ASSETS-407, E-ASSETS-434) |
| Asset Movement | Pickers, prefill and required columns by purpose | (E-ASSETS-426) |
| Location | Map centring and tree view | (E-ASSETS-408, E-ASSETS-435) |

## Permissions

- Role tables per document are listed under "Records, fields and naming".
- Manual depreciation booking needs write on the schedule and on the asset and submit on Journal Entry (E-ASSETS-417).
- The presence check for a capitalization needs read access to the asset, also when the server calls it (E-ASSETS-070).
- The record draft builders and the sale draft make no permission check of their own (E-ASSETS-058, E-ASSETS-413), and the next due date calculation is open to any client (E-ASSETS-424).

- Asset Activity visibility follows the user's visibility of the asset (E-ASSETS-110 to E-ASSETS-111).
- Public helpers check document permissions before reading; internal callers skip these wrappers (E-ASSETS-064, E-ASSETS-069 to E-ASSETS-072, E-ASSETS-106 to E-ASSETS-107, E-ASSETS-138, E-ASSETS-141, E-ASSETS-143 to E-ASSETS-144, E-ASSETS-167, E-ASSETS-233, E-ASSETS-262).
- Asset Maintenance Log and Asset Shift Allocation are restricted by the company of the record they link to, through the application's event wiring; the log's behaviour is E-ASSETS-425.

## India-specific behaviour

All of it applies through regional overrides for companies in India when the India Compliance application is installed.

- Books flagged for income tax use an annual or monthly written down value calculation with a half rate when the asset is used for at most 180 days in its first fiscal year (E-ASSETS-193 to E-ASSETS-194).
- When an asset is depreciated up to a disposal date (scrap, sale or capitalization), depreciation of those books from the start of the disposal fiscal year is cancelled (E-ASSETS-097, E-ASSETS-098).
- A first period with no opening depreciation is not prorated once the schedule is flagged as using the tax calculation (E-ASSETS-181).

## Reports

### Fixed Asset Register

- **Question answered:** which assets exist, what they cost, how much has been depreciated, and what they are worth.
- **Filters:** company; date mode (none, date range, fiscal year) on purchase or availability date; status (in location or disposed); category; cost center; existing assets only; finance book and inclusion of default book assets; grouping by category or location (E-ASSETS-266 to E-ASSETS-269, E-ASSETS-276).
- **Columns:** identifier, name, category, status, purchase and availability dates, net cost, value, opening depreciation, period depreciation, cost center, department, vendor, location, company (E-ASSETS-274). Grouped output keeps only the amounts (E-ASSETS-273).
- **Figures:** value is net purchase minus opening depreciation minus period depreciation plus period revaluation, with disposed assets shown as zero unless disposed after the period (E-ASSETS-272). Depreciation and revaluation come from ledger rows (E-ASSETS-270 to E-ASSETS-271). Vendor comes from the purchase documents (E-ASSETS-265).
- **Chart:** monthly stacked bars of value and depreciation by asset date (E-ASSETS-275).

- **Access and dashboard:** Accounts User and Quality Manager; a total row is added (E-ASSETS-409, E-ASSETS-437). The category-wise and location-wise charts run it grouped, and their asset type filter has no effect (E-ASSETS-437).
- **First-book assets:** with no effective book, assets whose first row names a book are valued on that book (E-ASSETS-269).
- **Caveats:** in grouped output the hidden revaluation amount is not a group total (E-ASSETS-436); capitalized spare parts of a repair are not counted in the value (E-ASSETS-431).

The maintenance log count method also serves a dashboard view (E-ASSETS-203).

## Porting notes

- **Document lifecycle.** The logic assumes draft, submitted and cancelled states, hooks in a fixed order, and many direct column writes that skip validation (E-ASSETS-034, E-ASSETS-037, E-ASSETS-046, E-ASSETS-078, E-ASSETS-134, E-ASSETS-226).
- **Transactions.** The depreciation batch commits per schedule and the posting job uses savepoints; an immediate transfer also commits explicitly (E-ASSETS-056, E-ASSETS-063, E-ASSETS-080).
- **Concurrency.** No lock protects the purchase quantity ceiling (E-ASSETS-006) or concurrent invoice cost allocation (E-ASSETS-236 to E-ASSETS-237). Only the repair status job locks the asset (E-ASSETS-222).
- **Ordering.** Several results depend on unsorted or first-row choices: default or first book, last row on unmatched shift book, first matching stock row (E-ASSETS-044, E-ASSETS-135, E-ASSETS-239).
- **Rounding.** Precision differs between header, row and total; keep the rounding sequence exactly (E-ASSETS-077, E-ASSETS-126, E-ASSETS-171, E-ASSETS-184).
- **Fragile areas.** The draft schedule helper passes arguments in an order its controller does not expect (E-ASSETS-161). The capitalization inventory dimension check misses the stock rows (E-ASSETS-112). Scrap passes a date where a sale amount is expected, which converts to zero (E-ASSETS-103). Rate and straight line formulas have no guard against zero denominators (E-ASSETS-053, E-ASSETS-188). The disposal preview has no empty-list guard (E-ASSETS-108).
- **Client-only checks.** Several rules above exist only in the browser and need a decision on whether the new system enforces them (E-ASSETS-361, E-ASSETS-372, E-ASSETS-375).
- **Unverified inputs.** Draft builders and some endpoints copy caller values without checking them (E-ASSETS-412 to E-ASSETS-414).
- **Repair reversal** rebuilds ledger rows instead of reversing the stored ones (E-ASSETS-429).
- **Schedules are immutable once active.** Any change is a new schedule replacing the old one (E-ASSETS-163, E-ASSETS-243 to E-ASSETS-244).

## Open questions

- Which further defaults the invoice controller adds to a sale draft (E-ASSETS-058).
- What further restrictions the inherited time and bundle handling impose on capitalization (E-ASSETS-112).
- How stock valuation modes and equal timestamps decide the previous balance and incoming rate (E-ASSETS-143).
- The mismatched draft schedule helper has no caller in a text search of the application (E-ASSETS-161).
- Whether any external client still calls the immediate movement endpoint (E-ASSETS-414).
- Whether the category fetch that the depreciation check relies on behaves as described, and how child rows are written (E-ASSETS-004, E-ASSETS-016).
- Whether the written down value rate is meant to deduct opening periods twice (E-ASSETS-053).
- How disposal booking loads a schedule from a list of names (E-ASSETS-097).
- Whether the remembered fiscal year can suppress a recalculation on a second generation (E-ASSETS-191).
- Behaviour of the log cancellation filter with an empty task list (E-ASSETS-199) and of the uncast date comparison (E-ASSETS-205).
- The repair form and definition refer to a `stock_consumption` field that does not exist (E-ASSETS-402).
- Whether omitting spare parts from the register, and the ineffective dashboard filter, are intended (E-ASSETS-431, E-ASSETS-437).
- Whether the form applies the looked-up dimensions of a value adjustment by itself (E-ASSETS-434).
- The asset form tests a `maintenance_schedule` value that the asset definition does not declare (E-ASSETS-364), and the net purchase amount currency option names an undeclared field (E-ASSETS-280).
- Which extra fields are dropped when a location is added from the tree (E-ASSETS-263).
