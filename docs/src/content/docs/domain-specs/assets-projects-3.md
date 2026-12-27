---
title: "Fixed assets and projects (part 3)"
description: "Disposal, splitting, capitalisation, repair, movement, maintenance, revaluation and the asset register."
sidebar:
  order: 112
---

Part 3 covers everything that happens to an asset after it is in use, and the asset register report.

## Requirements: scrap, sale and restore

### AST-R-058 Scrap
Scrapping needs asset write and journal submit. The disposal date (input or today) is recorded, state is checked (asset submitted; not Cancelled, Sold, Scrapped or Capitalized) and the date, depreciation is booked up to it, and a disposal journal is made. ([E-ASSETS-092](/kb/rules/e-assets-1/#e-assets-092)) The date must be between purchase date and today inclusive; with calculated depreciation it must not be earlier than the latest booked depreciation date of any book (the purchase day is exempt). ([E-ASSETS-093](/kb/rules/e-assets-1/#e-assets-093)) The latest booked date is the newest row date with a journal on submitted schedules of the asset, optionally for one book. ([E-ASSETS-094](/kb/rules/e-assets-1/#e-assets-094)) 

Design decision: the whole action must be atomic, because a disposal date without a journal would leave the asset half disposed.

### AST-R-059 Disposal journal
Create a journal of type Asset Disposal dated on the scrap date with the company depreciation series and an asset remark, every line referencing the asset; submit unless a workflow applies; on its processing store posting date and journal link and recompute status once per asset. ([E-ASSETS-095](/kb/rules/e-assets-1/#e-assets-095)) Sale proceeds for a scrap are zero (the source gets this by accident, see part 5). ([E-ASSETS-103](/kb/rules/e-assets-1/#e-assets-103), [E-ASSETS-095](/kb/rules/e-assets-1/#e-assets-095))

### AST-R-060 Disposal lines
Gross = round(net + additional cost + cumulative value adjustment) and accumulated = round(gross − carrying value), at net precision; the adjustment comes from the header without calculation, else from the requested or first book (0 if missing). Accounts come from the category, the disposal account and depreciation cost center from the company, with the asset cost center preferred. ([E-ASSETS-104](/kb/rules/e-assets-1/#e-assets-104)) Lines: ([E-ASSETS-103](/kb/rules/e-assets-1/#e-assets-103))

| Line | Debit | Credit |
|---|---|---|
| Fixed asset account | | gross |
| Accumulated depreciation | accumulated, only if non-zero | |
| Disposal account, difference = proceeds − carrying value | if negative (loss) | if positive (gain) |

Zero difference gives no line. Design decision: post the same amount as account-currency and company-currency value. A capitalisation or sale may supply its own voucher identity (both type and number). The company disposal account and depreciation cost center are both mandatory. ([E-ASSETS-106](/kb/rules/e-assets-1/#e-assets-106)) Public lookup of them needs company read. ([E-ASSETS-106](/kb/rules/e-assets-1/#e-assets-106))

### AST-R-061 Reversing a sale (return or cancellation)
Post the mirror lines: debit fixed asset gross, credit accumulated depreciation (even when zero), difference = |carrying| − |proceeds|, debit the disposal account when negative, credit it when positive. ([E-ASSETS-102](/kb/rules/e-assets-1/#e-assets-102))

### AST-R-062 Disposal preview
The preview needs asset read. A composite component returns its header carrying value after checking the date is not before purchase. Others refuse a date before availability, return net − opening depreciation on the availability date itself, and the header value later when not calculating. ([E-ASSETS-107](/kb/rules/e-assets-1/#e-assets-107)) When calculating, build a temporary schedule to the date for the chosen (or first) book and return round(net − last accumulated amount); additional cost and value adjustments are not included. ([E-ASSETS-108](/kb/rules/e-assets-1/#e-assets-108))

### AST-R-063 Depreciating up to disposal and resetting
On disposal a calculating asset is rescheduled to the disposal date and booked through it for every active book, then the regional hook runs (nothing by default). A reset reschedules without a disposal date and updates booked counts. ([E-ASSETS-097](/kb/rules/e-assets-1/#e-assets-097))

### AST-R-064 Restore a scrapped asset
Needs asset write and an existing scrap journal. Reverse the disposal depreciation, reset schedules with a note, clear disposal date and journal link, then cancel the journal, refresh status and log. ([E-ASSETS-096](/kb/rules/e-assets-1/#e-assets-096)) For each active schedule, a booked row dated exactly on the disposal date is reversed only when the date is in the future or off cycle (cycle date = start + index × frequency months, month end kept). ([E-ASSETS-099](/kb/rules/e-assets-1/#e-assets-099)) The reversal journal copies the original with debit and credit swapped (both currencies), same series, currency and rate, linked, dated today, referencing the asset; refused for a journal that is itself a reversal, when a submitted reversal exists, or while a workflow is active. ([E-ASSETS-100](/kb/rules/e-assets-1/#e-assets-100)) The row's journal link is cleared and the book value is increased by the debit (else credit) of the reversal journal's first line, rounded. ([E-ASSETS-101](/kb/rules/e-assets-1/#e-assets-101))

~~~mermaid
sequenceDiagram
  participant U as User
  participant S as System
  U->>S: restore
  S->>S: reverse disposal depreciation
  S->>S: rebuild schedules
  S->>S: clear disposal date, cancel disposal journal
~~~

### AST-R-065 Disposal cancels tax-book depreciation of the disposal year [India]
When an asset is depreciated up to its disposal date ([E-ASSETS-097](/kb/rules/e-assets-1/#e-assets-097)), not when it is restored, under the India override, for the active schedule of each named tax-flagged book, cancel every journal linked from a schedule row dated on or after the start of the disposal fiscal year (no upper bound). The region is that of the flagged company country, else system country. ([E-ASSETS-098](/kb/rules/e-assets-1/#e-assets-098))

## Requirements: splitting an asset

### AST-R-066 Split gate
The quantity to split is read as an integer. The asset must be submitted and not Sold, Scrapped or Capitalized, and 0 &lt; split quantity &lt; asset quantity. Other statuses, In Maintenance and Out of Order included, are accepted, and the split makes no permission check beyond those of the saves it performs. ([E-ASSETS-073](/kb/rules/e-assets-1/#e-assets-073))

### AST-R-067 Split order and scaling
Design decision: the split is atomic. Compute the remainder, process the new asset (requested units) then the original: set the split flag, scale values, save (new one inserted, submitted, statused; original saved bypassing post-submit checks), log, update books. Returns the new asset. ([E-ASSETS-074](/kb/rules/e-assets-1/#e-assets-074)) Factor = allocated quantity / original quantity. Scale net, additional cost, opening depreciation, carrying value, value adjustment, and per book carrying value, residual and adjustment; purchase amount mirrors net; total = net + additional; only the new asset links its source. ([E-ASSETS-075](/kb/rules/e-assets-1/#e-assets-075))

- Scaled amounts are not rounded and the opening booked count is not scaled; an original that was itself split loses its source link. ([E-ASSETS-075](/kb/rules/e-assets-1/#e-assets-075))
- The new asset keeps the purchase links and booked flag of the original and gets its own receipt movement on submission. ([E-ASSETS-074](/kb/rules/e-assets-1/#e-assets-074))

### AST-R-068 Split schedules and journals
For every book with an active schedule copy it for each side, scale the terms, mark as rescheduled; cancel the old schedule of the original keeping journals. ([E-ASSETS-076](/kb/rules/e-assets-1/#e-assets-076)) Each row: term = round(old term × factor) at row precision; accumulated = round(previous + term), starting from the copied opening. ([E-ASSETS-077](/kb/rules/e-assets-1/#e-assets-077)) For booked rows, each original journal line naming the asset is reduced by the split term on its credit (else debit) side and a copy naming the new asset is appended for the split amount (account currency by exchange rate × term); the journal is then saved and its ledger reposted. ([E-ASSETS-078](/kb/rules/e-assets-1/#e-assets-078))

Design decision: rewriting a posted journal conflicts with an immutable ledger; the new system should post a transfer journal between the two assets instead, keeping the same balances per asset. ([E-ASSETS-078](/kb/rules/e-assets-1/#e-assets-078))

## Requirements: capitalisation into a composite asset

### AST-R-069 Capitalisation target
The target must be named, be a composite, match the item and company, be a draft and not Scrapped, Sold or Capitalized. ([E-ASSETS-119](/kb/rules/e-assets-1/#e-assets-119)) The target item must be a fixed-asset item; an item whose end of life is today or earlier or that is disabled is refused (blank or zero end date ignored). ([E-ASSETS-118](/kb/rules/e-assets-1/#e-assets-118))

### AST-R-070 Consumption rows
At least one of stock, asset or service rows is required to submit; a draft may be saved without any. ([E-ASSETS-113](/kb/rules/e-assets-1/#e-assets-113))

| Row | Checks | Rules |
|---|---|---|
| Stock | stock item; quantity positive; item lifetime | ([E-ASSETS-120](/kb/rules/e-assets-1/#e-assets-120)) |
| Asset | not the target; not Draft, Scrapped, Sold or Capitalized; submitted; same company | ([E-ASSETS-121](/kb/rules/e-assets-2/#e-assets-121)) |
| Asset | no asset repeated (blank identifiers too); posting not earlier than its latest booked depreciation | ([E-ASSETS-122](/kb/rules/e-assets-2/#e-assets-122)) |
| Service | non-stock, non-fixed item; quantity and rate positive; item lifetime; blank cost center takes the company's | ([E-ASSETS-123](/kb/rules/e-assets-2/#e-assets-123)) |

Overall order: posting time and defaults, then target, stock, asset, duplicate, disposal and service checks, refresh, totals, title. Serial and batch bundles of stock rows are set up on each save. The source's inventory dimension check skips the stock rows. ([E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112))

### AST-R-071 Defaults and source values
Missing fields are filled from the target item and asset, stock rows (then grouped valuation), asset rows and service rows; only blank fields are written except names, stock unit, fixed account and valuation rate, which are always replaced. ([E-ASSETS-115](/kb/rules/e-assets-1/#e-assets-115)) Defaults per row type: target name and cost center (from the item, item group and brand defaults: the buying one when all three hold defaults, otherwise the first selling or buying one found, selling preferred; else the company's; a cost center of another company yields none) ([E-ASSETS-139](/kb/rules/e-assets-2/#e-assets-139)); target code, name and fixed account ([E-ASSETS-140](/kb/rules/e-assets-2/#e-assets-140)); stock rows take quantity 1 when blank, warehouse from set warehouse, item, group, brand, context then company default, and rate and balance at posting time ([E-ASSETS-142](/kb/rules/e-assets-2/#e-assets-142)); asset rows take current value and value at the posting date ([E-ASSETS-144](/kb/rules/e-assets-2/#e-assets-144)); service rows take quantity 1, purchase or stock unit and an expense account from item, group, brand, context ([E-ASSETS-145](/kb/rules/e-assets-2/#e-assets-145)). Warehouse stock and rate are refreshed on every save, replacing typed rates, and on request with write permission ([E-ASSETS-124](/kb/rules/e-assets-2/#e-assets-124), [E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112)); consumed asset values likewise ([E-ASSETS-125](/kb/rules/e-assets-2/#e-assets-125), [E-ASSETS-112](/kb/rules/e-assets-1/#e-assets-112)). Stock balance is the previous stock ledger balance and incoming rate (missing-rate errors suppressed), with item, warehouse, ledger and company restrictions enforced ([E-ASSETS-143](/kb/rules/e-assets-2/#e-assets-143)). Lookups need the permissions of the data they disclose ([E-ASSETS-138](/kb/rules/e-assets-2/#e-assets-138), [E-ASSETS-141](/kb/rules/e-assets-2/#e-assets-141)).

- Consumed asset current value and value at the posting date are recalculated on every save and submission before totals, using the row's book else the header's, so typed values do not survive; write permission on the capitalisation is required. ([E-ASSETS-419](/kb/rules/e-assets-4/#e-assets-419))
- While editing, a stock item, warehouse, bundle, quantity, posting date or time change or a removed stock row reprices all stock rows; a consumed asset, book or posting date change refreshes asset values; a service item fetches its defaults. ([E-ASSETS-382](/kb/rules/e-assets-4/#e-assets-382))

### AST-R-072 Shared stock valuation across rows
Rows without serial, batch or bundle take part, and serialised rows only when the item has neither batch tracking nor serial-specific valuation. ([E-ASSETS-117](/kb/rules/e-assets-1/#e-assets-117)) Rows with the same item and warehouse (groups of two or more) are priced cumulatively in row order: rate = (cumulative quantity × rate for that cumulative quantity − value already assigned) / row quantity (0 for zero quantity), amount rounded at row precision. ([E-ASSETS-116](/kb/rules/e-assets-1/#e-assets-116))

### AST-R-073 Totals
Round stock quantity × rate and service quantity × rate to their amount precision and consumed asset value to its precision; sum each category and round; total = round(stock + asset + service); the target's incoming rate is the total. ([E-ASSETS-126](/kb/rules/e-assets-2/#e-assets-126))

- The same totals, including the target incoming rate, are shown while editing and recalculate when rows or their quantity or rate change. ([E-ASSETS-384](/kb/rules/e-assets-4/#e-assets-384))

### AST-R-074 Submit a capitalisation
Design decision: submission is atomic. In this order: bundles, stock ledger, consumed asset disposal, general ledger, queued stock and accounting repost, target update. ([E-ASSETS-113](/kb/rules/e-assets-1/#e-assets-113))

- Stock ledger: one outgoing movement per stock row (negative quantity); cancellation reverses in reverse order. ([E-ASSETS-127](/kb/rules/e-assets-2/#e-assets-127))
- Consumed assets (not composite components) are depreciated to the posting date; every consumed asset (components too) gets the disposal date, status Capitalized and an activity record. ([E-ASSETS-136](/kb/rules/e-assets-2/#e-assets-136))
- Target: net purchase, purchase amount and total cost each increase by the total (the carrying value is not written here); the user is reminded to set depreciation and submit. ([E-ASSETS-134](/kb/rules/e-assets-2/#e-assets-134))

### AST-R-075 Capitalisation postings
Target account = category work-in-progress account for the company when work in progress is enabled and set, else the fixed asset account. ([E-ASSETS-129](/kb/rules/e-assets-2/#e-assets-129)) Lines are built stock, asset, service, then target, posted unmerged; cancellation reverses the voucher. ([E-ASSETS-128](/kb/rules/e-assets-2/#e-assets-128))

| Source | Credit | Amount | Rules |
|---|---|---|---|
| Stock | inventory account (perpetual) or company default expense | −stock value difference of the ledger rows, rounded at debit precision; rows without ledger detail skipped | ([E-ASSETS-130](/kb/rules/e-assets-2/#e-assets-130)) |
| Consumed asset (not component) | disposal lines of part 3 with the row value as proceeds | gross, accumulated, difference | ([E-ASSETS-131](/kb/rules/e-assets-2/#e-assets-131)) |
| Service | the row's expense account | row amount | ([E-ASSETS-132](/kb/rules/e-assets-2/#e-assets-132)) |
| Balance | debit the target account | round(credits − debits), only if non-zero | ([E-ASSETS-133](/kb/rules/e-assets-2/#e-assets-133)) |

### AST-R-076 Cancel a capitalisation
First cancel the target if it is submitted; then reverse stock, reverse the ledger, queue reposts, restore consumed assets and reduce the target cost. ([E-ASSETS-114](/kb/rules/e-assets-1/#e-assets-114), [E-ASSETS-134](/kb/rules/e-assets-2/#e-assets-134)) Restore: recompute status, log, reverse disposal depreciation and reset schedules (only when depreciation is calculated), clear the disposal date last. ([E-ASSETS-137](/kb/rules/e-assets-2/#e-assets-137)) The status is therefore computed from the value before restoration, without repair or maintenance overlay, and is not recomputed afterwards. ([E-ASSETS-137](/kb/rules/e-assets-2/#e-assets-137))

### AST-R-077 Backdated revaluation of consumed stock
A repost that changes a stock row's rate replaces the rate and recomputes totals; only when the total difference (rounded) is non-zero are they saved and the draft target updated by the difference; a submitted target is refused: cancel target and capitalisation first. ([E-ASSETS-135](/kb/rules/e-assets-2/#e-assets-135))

### AST-R-078 Receipt rows tagged to a composite
Items on submitted receipts tagged to the target can be imported as stock rows and asset rows; the user needs target select, capitalisation permission and access to every receipt. ([E-ASSETS-146](/kb/rules/e-assets-2/#e-assets-146)) A non-fixed row already used in a submitted capitalisation is excluded; fixed rows are matched to one asset by item and receipt that is not Draft, Scrapped, Sold or Capitalized. ([E-ASSETS-147](/kb/rules/e-assets-2/#e-assets-147))

## Requirements: repair

### AST-R-079 Repair eligibility and completion
The asset must be submitted and not Sold, Scrapped or Capitalized. For a fully depreciated asset, capitalisation and life increase are cleared. ([E-ASSETS-217](/kb/rules/e-assets-2/#e-assets-217)) Status Completed needs a completion date not earlier than the failure date (calendar dates; this comparison applies whenever a completion date is entered); only Completed can be submitted. ([E-ASSETS-218](/kb/rules/e-assets-2/#e-assets-218)) Downtime = hours from failure to completion rounded to 2 decimals (ties to even), stored only when Completed with both timestamps; same-day negative values are not clamped. ([E-ASSETS-219](/kb/rules/e-assets-2/#e-assets-219), [E-ASSETS-218](/kb/rules/e-assets-2/#e-assets-218))

- Choosing Completed fills an empty completion date with the current date and time; a computed downtime of exactly zero does not update the stored downtime on entry. ([E-ASSETS-399](/kb/rules/e-assets-4/#e-assets-399))
- For a fully depreciated asset the capitalisation choice is read-only, and a submitted or cancelled repair offers the general ledger view of its voucher. ([E-ASSETS-398](/kb/rules/e-assets-4/#e-assets-398))

### AST-R-080 Invoice allocations
Invoice and expense account pairs must be unique; invoices must be submitted. ([E-ASSETS-220](/kb/rules/e-assets-2/#e-assets-220)) The account must be one of the expense accounts of the invoice's lines that are neither stock items nor fixed assets, and the amount must not exceed what is available (equal passes; no positive check); it is stored rounded. ([E-ASSETS-221](/kb/rules/e-assets-2/#e-assets-221)) Available = round(net expense on that invoice and account in the ledger (debits − credits, not cancelled) − amounts allocated by other submitted repairs), not clamped. ([E-ASSETS-236](/kb/rules/e-assets-2/#e-assets-236), [E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237)) Pickers offer submitted invoices of the company with non-fixed, non-stock expense rows ([E-ASSETS-234](/kb/rules/e-assets-2/#e-assets-234)) and their eligible expense accounts ([E-ASSETS-235](/kb/rules/e-assets-2/#e-assets-235)), subject to repair permission and company restriction ([E-ASSETS-233](/kb/rules/e-assets-2/#e-assets-233)).

Architecture-neutral requirement: two repairs must not allocate the same expense (the source takes no lock). ([E-ASSETS-237](/kb/rules/e-assets-2/#e-assets-237))

### AST-R-081 Repair cost
Estimate: parts value = rate × consumed quantity per row (not rounded), total = parts + invoice allocations. ([E-ASSETS-223](/kb/rules/e-assets-2/#e-assets-223)) After the stock issue, each part row takes the issue's valuation rate and amount (rows paired in order; unequal lengths fail); total = invoice cost + consumed value. ([E-ASSETS-228](/kb/rules/e-assets-2/#e-assets-228))

- While editing, a part's rate is the incoming rate for an issue of the consumed quantity at the completion date and time (now if empty) with its serials or bundle, and value = quantity × rate; a warehouse cannot be chosen before the item, changing item or warehouse clears bundle and serials, and a quantity change reprices only rows with a warehouse and no bundle. A completion date change also reprices. ([E-ASSETS-400](/kb/rules/e-assets-4/#e-assets-400), [E-ASSETS-399](/kb/rules/e-assets-4/#e-assets-399))

### AST-R-082 Parts issue
On submit, if parts are used, issue them by a material issue stock entry dated at completion, with warehouse, quantity, valuation rate, serial or batch bundle, cost center, project and dimensions. ([E-ASSETS-227](/kb/rules/e-assets-2/#e-assets-227)) A serialised part needs a bundle; bundles are marked outward. ([E-ASSETS-229](/kb/rules/e-assets-2/#e-assets-229))

- No rule is needed for clearing part rows: the source handler for this depends on a flag the repair does not have, so it never runs. ([E-ASSETS-402](/kb/rules/e-assets-4/#e-assets-402))

### AST-R-083 Submit a repair
Design decision: submission is atomic. Issue stock, refresh actual cost, and only when capitalising: raise value, extend life, reschedule and post ledger entries. Log and refresh status. ([E-ASSETS-224](/kb/rules/e-assets-2/#e-assets-224))

- Value: add the total to the asset's total cost and additional cost; add to every book's carrying value, or to the header when not calculating. ([E-ASSETS-226](/kb/rules/e-assets-2/#e-assets-226))
- Life: a positive increase (in months) is added to every book of a calculating asset. ([E-ASSETS-232](/kb/rules/e-assets-2/#e-assets-232))

| Posting (only when capitalising and total > 0) | Debit | Credit | Rules |
|---|---|---|---|
| Service cost (when positive) | asset fixed account, aggregate | each allocated expense account | ([E-ASSETS-230](/kb/rules/e-assets-2/#e-assets-230)) |
| Parts (each positive issue amount) | asset fixed account | the issue line's expense account, else, only without perpetual inventory, the company default expense account (then required) | ([E-ASSETS-231](/kb/rules/e-assets-2/#e-assets-231)) |

Entries are dated at completion with the repair's company and cost center. ([E-ASSETS-230](/kb/rules/e-assets-2/#e-assets-230), [E-ASSETS-231](/kb/rules/e-assets-2/#e-assets-231))

- Ledger rows carry the completion date and its fiscal year, the repair's project and dimensions, and accounts in company currency. Rows with the same account, cost center, party, against voucher, project and dimensions are merged (so invoice rows on one expense account give one credit), zero rows are dropped and negative amounts move to the other side. Posting is refused when the date falls in more than one fiscal year for the company or an account's currency is not allowed. ([E-ASSETS-428](/kb/rules/e-assets-4/#e-assets-428))
- The activity on the asset names the submission or cancellation and is written whether or not the repair is capitalised. ([E-ASSETS-430](/kb/rules/e-assets-4/#e-assets-430))

### AST-R-084 Cancel a repair
Cancel the linked stock entry, and only when capitalising reverse value, ledger and life and reschedule; log, then unlink and cancel bundles. ([E-ASSETS-225](/kb/rules/e-assets-2/#e-assets-225)) The value reversal subtracts the total; for an asset without depreciation, the header carrying value is reduced only if this repair had raised it. ([E-ASSETS-226](/kb/rules/e-assets-2/#e-assets-226)) Cancellation itself queues no asset status refresh. ([E-ASSETS-225](/kb/rules/e-assets-2/#e-assets-225))

- The source does not reverse the stored ledger rows: it rebuilds them from the repair, its stock entry and current account settings, marks the voucher's rows cancelled and writes the rebuilt rows with debit and credit swapped (with an immutable ledger the originals stay active and the reversal is dated on the cancellation day). Changed account settings therefore change the reversal. Design decision: reverse the stored entries. ([E-ASSETS-429](/kb/rules/e-assets-4/#e-assets-429))

### AST-R-085 Repair status on the asset
Saving a repair logs status changes (Pending, Completed, Cancelled) and queues an asset status recomputation after commit, which locks the asset; deleting or discarding a repair always queues the same recomputation, and logs closure only when the repair was Pending. ([E-ASSETS-222](/kb/rules/e-assets-2/#e-assets-222))

## Requirements: movement and location

### AST-R-086 Movement validation
Assets may appear once; each must be submitted, not Scrapped, Sold or Capitalized, and of the movement's company; then location and employee checks by purpose; then time. ([E-ASSETS-211](/kb/rules/e-assets-2/#e-assets-211))

| Purpose | Requirements | Rules |
|---|---|---|
| Receipt | destination location; employee optional; may equal current location | ([E-ASSETS-213](/kb/rules/e-assets-2/#e-assets-213)) |
| Transfer, Transfer and Issue | source defaults to current location and must match it; destination required and different | ([E-ASSETS-213](/kb/rules/e-assets-2/#e-assets-213)) |
| Issue | recipient required; a supplied sender must be the stored custodian | ([E-ASSETS-214](/kb/rules/e-assets-2/#e-assets-214)) |
| Transfer and Issue | sender and recipient required; a supplied sender must be the stored custodian | ([E-ASSETS-214](/kb/rules/e-assets-2/#e-assets-214)) |

Recipients must belong to the company. ([E-ASSETS-213](/kb/rules/e-assets-2/#e-assets-213), [E-ASSETS-214](/kb/rules/e-assets-2/#e-assets-214)) The timestamp must not precede the asset's latest submitted movement (ties and first movements pass; no company filter). ([E-ASSETS-212](/kb/rules/e-assets-2/#e-assets-212))

### AST-R-087 Location and custodian are derived
After submit and cancel alike, location and custodian must be recomputed per asset from the company's latest submitted movement (timestamp then identifier): location from Receipt, Transfer or combined; custodian from Issue, Receipt, combined or any movement with a recipient; empty when none. ([E-ASSETS-215](/kb/rules/e-assets-2/#e-assets-215)) An emptied location is not written back (an emptied custodian is). ([E-ASSETS-216](/kb/rules/e-assets-2/#e-assets-216)) Changes are written and logged (combined, location only, new custodian, or return); no change, no log. ([E-ASSETS-216](/kb/rules/e-assets-2/#e-assets-216))

### AST-R-088 Locations
Latitude must be within ±90 and longitude ±180. Area is recomputed from map features. ([E-ASSETS-257](/kb/rules/e-assets-3/#e-assets-257)) After every save (moves included), rename or delete, each ancestor's map and area must be updated from descendants: each node owns its own features; ancestors replace features attributed to subtree nodes. ([E-ASSETS-258](/kb/rules/e-assets-3/#e-assets-258), [E-ASSETS-259](/kb/rules/e-assets-3/#e-assets-259)) A location with child nodes cannot be deleted. ([E-ASSETS-258](/kb/rules/e-assets-3/#e-assets-258)) Area (square metres) sums polygons (outer ring minus holes, absolute values, result may be negative) and circles (pi × radius squared). ([E-ASSETS-260](/kb/rules/e-assets-3/#e-assets-260)) A ring of fewer than 3 points is 0; else sum over cyclic triples of (third longitude − first, radians) × sin(middle latitude), × 6378137² / 2. ([E-ASSETS-261](/kb/rules/e-assets-3/#e-assets-261)) Children listing needs location permission. ([E-ASSETS-262](/kb/rules/e-assets-3/#e-assets-262)) Node creation turns an All Locations parent into no parent. ([E-ASSETS-263](/kb/rules/e-assets-3/#e-assets-263)) A tree index supports these queries. ([E-ASSETS-264](/kb/rules/e-assets-3/#e-assets-264))

## Requirements: maintenance

### AST-R-089 Plan and task dates
The asset must be submitted. A periodic task's next due date is recalculated when missing, or unchanged while start, frequency, end or last completion changed. Start must be before end and due not before start. ([E-ASSETS-195](/kb/rules/e-assets-2/#e-assets-195)) A past due date sets Overdue, a non-past Overdue returns to Planned; an active task needs an assignee who is a team member. Cancelled tasks are left alone. ([E-ASSETS-196](/kb/rules/e-assets-2/#e-assets-196))

### AST-R-090 Next due date
Base = the later of start and last completion, else now. Add 1 day, 7 days, 1, 3 or 6 months, or 1, 2 or 3 years according to periodicity; unknown periodicity keeps the given date. With an end date, return empty if base or completion reaches it or the result exceeds it. ([E-ASSETS-200](/kb/rules/e-assets-2/#e-assets-200))

### AST-R-091 Assignments and logs
Each non-cancelled task gives its assignee a to-do (once) and open to-dos of removed users are closed. ([E-ASSETS-197](/kb/rules/e-assets-2/#e-assets-197)) One open (Planned or Overdue) log is kept per plan and task, created only with a next date and updated otherwise; an update does not change the log's assignee user. ([E-ASSETS-201](/kb/rules/e-assets-2/#e-assets-201)) Drafts of removed or cancelled tasks are set Cancelled; submitted history stays. ([E-ASSETS-199](/kb/rules/e-assets-2/#e-assets-199)) Deleting a plan deletes its draft logs and recomputes an In Maintenance asset. ([E-ASSETS-198](/kb/rules/e-assets-2/#e-assets-198))

### AST-R-092 Completing a log
The task must belong to the plan; Planned or Overdue is reclassified by due date (before today = Overdue); Completed needs a completion date not in the future, and no other status may have one. ([E-ASSETS-204](/kb/rules/e-assets-2/#e-assets-204)) Only Completed or Cancelled can be submitted. Completed moves the task's last completion and computes the next date, back to Planned (only when the stored last completion date differs from the log's); Cancelled cancels the task; the plan is saved and an In Maintenance asset with no due logs is recomputed. ([E-ASSETS-205](/kb/rules/e-assets-2/#e-assets-205)) Cancelling a completed log reverts only if it is still the task's latest completion: last date becomes the latest other completion, and next due date its original due date. ([E-ASSETS-206](/kb/rules/e-assets-2/#e-assets-206))

### AST-R-093 Overdue sweep and teams
Daily, Planned logs and tasks with a due date before today become Overdue. ([E-ASSETS-207](/kb/rules/e-assets-2/#e-assets-207)) A team cannot list a user twice; a newly chosen or removed manager must be a member (old outsiders pass). ([E-ASSETS-209](/kb/rules/e-assets-2/#e-assets-209)) A member assigned to a non-cancelled task of any plan of the team cannot be removed. ([E-ASSETS-210](/kb/rules/e-assets-2/#e-assets-210)) Member search ([E-ASSETS-202](/kb/rules/e-assets-2/#e-assets-202)), task search ([E-ASSETS-208](/kb/rules/e-assets-2/#e-assets-208)) and log counts by status ([E-ASSETS-203](/kb/rules/e-assets-2/#e-assets-203)) are permission filtered. ([E-ASSETS-202](/kb/rules/e-assets-2/#e-assets-202), [E-ASSETS-208](/kb/rules/e-assets-2/#e-assets-208), [E-ASSETS-203](/kb/rules/e-assets-2/#e-assets-203))

## Requirements: value adjustment

### AST-R-094 Adjustment checks
The asset must be submitted and not disposed (no disposal date; not Sold, Scrapped or Capitalized); the date not before purchase or the latest booked depreciation (of the chosen book); equality passes. ([E-ASSETS-246](/kb/rules/e-assets-3/#e-assets-246)) New value may be zero, not negative. A calculating asset needs the book selected when it has named books, and a selected book must belong to it. ([E-ASSETS-249](/kb/rules/e-assets-3/#e-assets-249)) When automatic booking is off, all rows due through the date must already be booked; on submission due rows are booked and then checked again in every case, so submission is refused if a booking fails or a journal workflow leaves the entries in draft. ([E-ASSETS-248](/kb/rules/e-assets-3/#e-assets-248))

### AST-R-095 Current value and difference
Current value = round(book carrying value − unbooked rows due through the adjustment date). ([E-ASSETS-250](/kb/rules/e-assets-3/#e-assets-250)) Difference = new − current; zero is refused. ([E-ASSETS-251](/kb/rules/e-assets-3/#e-assets-251))

- The current value is recalculated on every save, overriding any entry, and also when the asset, book or date is chosen or changed. ([E-ASSETS-407](/kb/rules/e-assets-4/#e-assets-407), [E-ASSETS-250](/kb/rules/e-assets-3/#e-assets-250))

### AST-R-096 Revaluation journal
Posted on the adjustment date with the company depreciation series, book, asset reference and adjustment or company cost center, credit line first, submitted as an ordinary journal. ([E-ASSETS-253](/kb/rules/e-assets-3/#e-assets-253))

| Direction | Debit | Credit |
|---|---|---|
| Increase | fixed asset | difference account |
| Decrease | difference account | fixed asset |

Dimensions: an explicit value goes on both lines, else company defaults where mandatory; only dimensions that have a per-company detail row are handled. ([E-ASSETS-254](/kb/rules/e-assets-3/#e-assets-254)) A form may copy the asset's dimensions and cost center. ([E-ASSETS-256](/kb/rules/e-assets-3/#e-assets-256))

### AST-R-097 Balances and schedules
Design decision: the adjustment is atomic. Book due depreciation, post the journal, then for every matching book add the difference to carrying value and cumulative adjustment, and difference × salvage percentage / 100 to the residual; without calculation adjust the header only; reschedule, set status, log. ([E-ASSETS-252](/kb/rules/e-assets-3/#e-assets-252), [E-ASSETS-255](/kb/rules/e-assets-3/#e-assets-255)) Cancel applies the negated difference and cancels the journal if submitted; the journal cannot be cancelled on its own while the adjustment is submitted. ([E-ASSETS-252](/kb/rules/e-assets-3/#e-assets-252)) Cancel is refused when the asset is disposed or was split after the adjustment was last changed. ([E-ASSETS-247](/kb/rules/e-assets-3/#e-assets-247))

## Reports: fixed asset register

### AST-R-098 Filters and population
Submitted assets filtered by company, category, cost center, existing only, status (In Location excludes Sold, Scrapped, Capitalized; Disposed shows only those). ([E-ASSETS-267](/kb/rules/e-assets-3/#e-assets-267)) Dates: none, date range (default last 12 months) or fiscal years (default current), on purchase (default) or availability date, inclusive; start after end and missing or inverted years are refused. ([E-ASSETS-266](/kb/rules/e-assets-3/#e-assets-266)) Controls default to In Location, default book inclusion on. ([E-ASSETS-276](/kb/rules/e-assets-3/#e-assets-276))

### AST-R-099 Books in the report
Include depreciating assets with the requested book, a blank book, or optionally the company default; an explicit book different from the default is refused when including defaults. ([E-ASSETS-268](/kb/rules/e-assets-3/#e-assets-268)) Without an effective book, an asset that has no blank-book row and whose first book row is named takes that book's amounts (zero if none) and is listed. ([E-ASSETS-269](/kb/rules/e-assets-3/#e-assets-269))

### AST-R-100 Figures and layout
Period depreciation = non-opening, non-cancelled ledger debit − credit on the depreciation expense account per asset, counting rows with no book or the effective book, posted within the report period when one applies. ([E-ASSETS-270](/kb/rules/e-assets-3/#e-assets-270)) Revaluation = non-opening, non-cancelled ledger debit − credit on the fixed asset account rows against the asset (no journal type filter; same book and period limits). ([E-ASSETS-271](/kb/rules/e-assets-3/#e-assets-271)) Value = net purchase − opening depreciation − period depreciation + period revaluation; disposed assets show 0 unless disposed after the period end. ([E-ASSETS-272](/kb/rules/e-assets-3/#e-assets-272)) Detail columns, vendor from the purchase documents, and company currency. ([E-ASSETS-265](/kb/rules/e-assets-3/#e-assets-265), [E-ASSETS-274](/kb/rules/e-assets-3/#e-assets-274)) Grouping by category or location sums net, opening, depreciation and value only, without chart. ([E-ASSETS-273](/kb/rules/e-assets-3/#e-assets-273)) The chart shows monthly stacked value and depreciation, rounded to 2. ([E-ASSETS-275](/kb/rules/e-assets-3/#e-assets-275))

- Group totals add only net amount, opening depreciation, period depreciation and value; revaluation is not totalled (the hidden figure keeps the first asset's and must not be read as a total). Groups appear in the order the assets are first returned. ([E-ASSETS-436](/kb/rules/e-assets-4/#e-assets-436))
