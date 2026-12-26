# Accounts, periods, cost centres, dimensions, closing and reposting

## Purpose and scope

This chapter describes ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, as examined on 26 December 2026. It covers the chart, analytic classifications, date restrictions, closing snapshots, monitoring and repair of accounting records. References such as E-ACC-STRUCT-004 identify individual specifications in the companion rules file. The entity table gives the range containing each document's field contract and exact role grants.

Three dates answer different questions. A fiscal year defines the reporting interval. An Accounting Period can stop specific document types from being saved for particular dates. A submitted Period Closing Voucher sets a company-wide accounting cutoff and initiates ledger posting and snapshot creation. A separate company freeze date may also block work. Test all applicable checks independently, especially when processing a reversal. See E-ACC-STRUCT-112 through E-ACC-STRUCT-119, E-ACC-STRUCT-155, E-ACC-STRUCT-181 and E-ACC-STRUCT-406.

## Entities

The last column includes metadata rules. A child is stored in a parent table. A singleton stores site-wide configuration or tool state. A submission lifecycle permits draft, submitted and cancelled document states. Processing status is a separate field.

| Entity | What it represents | Key data | Relations | Lifecycle flags and rule IDs |
|---|---|---|---|---|
| Account | Chart node or posting ledger | Title, number, account and root types, report, currency, freeze and balance side | Company, parent Account and category | Tree with disabled flag and fixed company · E-ACC-STRUCT-267 to E-ACC-STRUCT-273 |
| Account Category | Financial template classification | Unique category title, description, optional root | Account and financial report formulas | Rename enabled · E-ACC-STRUCT-274 to E-ACC-STRUCT-276 |
| Account Closing Balance | Cumulative closing snapshot | Date, account, gross sides in three currencies, closing marker | Closing voucher, company, centre, book, project and dimension values | Read grants and programmatic submitted rows · E-ACC-STRUCT-277 to E-ACC-STRUCT-282 |
| Accounting Dimension | Custom analysis axis | Reference type, unique label, field name | Company defaults and target forms | Tracked and disableable · E-ACC-STRUCT-283 to E-ACC-STRUCT-286 |
| Accounting Dimension Detail | Company policy for an axis | Default value, two mandatory flags, balancing flag | Company, dynamic reference and offset account | Tracked child · E-ACC-STRUCT-287 to E-ACC-STRUCT-290 |
| Accounting Dimension Filter | Account-level dimension policy | Mode, dimension, restriction flag, disabled state | Company, applicable accounts and values | Tracked with dimension-based series · E-ACC-STRUCT-291 to E-ACC-STRUCT-295 |
| Accounting Period | Document date restriction | Unique period name, inclusive bounds and exception role | Company and closed types | Tracked and disableable · E-ACC-STRUCT-296 to E-ACC-STRUCT-299 |
| Accounts Settings | Accounting policy | Posting, tax, billing, report, queue and visibility preferences | Roles and repost type rows | Tracked singleton · E-ACC-STRUCT-300 to E-ACC-STRUCT-318 |
| Allowed Dimension | One allowed or excluded value | Reference type and dynamic value | Dimension filter | Tracked child · E-ACC-STRUCT-319 to E-ACC-STRUCT-321 |
| Chart of Accounts Importer | Chart replacement tool | Upload, preview and template controls | Company and attached file | Read-only singleton with actions · E-ACC-STRUCT-322 to E-ACC-STRUCT-324 |
| Closed Document | One type within a period | Type and closed flag | Accounting period and document definition | Tracked child · E-ACC-STRUCT-325 to E-ACC-STRUCT-327 |
| Cost Center | Organizational cost node | Title, number, group flag and tree bounds | Company and parent centre | Tree with disabled flag · E-ACC-STRUCT-328 to E-ACC-STRUCT-332 |
| Cost Center Allocation | Effective distribution | Start date and main centre | Company, percentage rows and amendment source | Submittable and renameable · E-ACC-STRUCT-333 to E-ACC-STRUCT-336 |
| Cost Center Allocation Percentage | One destination share | Recipient and percentage | Allocation and Cost Center | Renameable child · E-ACC-STRUCT-337 to E-ACC-STRUCT-339 |
| Finance Book | Alternative book identifier | Unique book name | Journal, company and asset references | Tracked master · E-ACC-STRUCT-340 to E-ACC-STRUCT-342 |
| Fiscal Year | Reporting interval | Unique year, fixed dates and short-year flag | Optional scope rows | Disabled and automatic creation flags · E-ACC-STRUCT-343 to E-ACC-STRUCT-346 |
| Fiscal Year Company | Fiscal scope membership | Required company | Fiscal Year and Company | Tracked child · E-ACC-STRUCT-347 to E-ACC-STRUCT-349 |
| Ledger Health | A reported discrepancy | Voucher pair, check flags and check timestamp | Monitored vouchers | Read-only with incrementing key · E-ACC-STRUCT-350 to E-ACC-STRUCT-353 |
| Ledger Health Monitor | Scan policy | Enable flag, two tests and lookback days | Monitored company rows | Tracked singleton · E-ACC-STRUCT-354 to E-ACC-STRUCT-357 |
| Ledger Health Monitor Company | One monitored company | Company link | Ledger Health Monitor | Renameable child · E-ACC-STRUCT-358 to E-ACC-STRUCT-360 |
| Ledger Merge | Batch of account mergers | Company, destination, root and outcome | Account and source rows | Tracked with independent progress · E-ACC-STRUCT-361 to E-ACC-STRUCT-365 |
| Ledger Merge Accounts | One source for a merger | Account, display name and merged flag | Ledger Merge and Account | Renameable child · E-ACC-STRUCT-366 to E-ACC-STRUCT-368 |
| Period Closing Voucher | Company book close | Interval, destination, remarks, accepted stock variance and processing result | Company, fiscal year and account | Submittable and amendable · E-ACC-STRUCT-369 to E-ACC-STRUCT-373 |
| Process Period Closing Voucher | Parallel closing coordinator | Status, ordinary and opening tables, summary maps | Parent closing and date rows | Submittable with cancellation · E-ACC-STRUCT-374 to E-ACC-STRUCT-377 |
| Process Period Closing Voucher Detail | Unit of closing work | Date, report type, status and result JSON | Either processing table | Queued child by default · E-ACC-STRUCT-378 to E-ACC-STRUCT-380 |
| Repost Accounting Ledger | General accounting repair | Company, purge choice, job reference, outcome and log | Voucher rows and amendment source | Submittable and tracked · E-ACC-STRUCT-381 to E-ACC-STRUCT-384 |
| Repost Accounting Ledger Items | One accounting repair target | Type, dynamic key, result and traceback | Accounting repost request | Pending child by default · E-ACC-STRUCT-385 to E-ACC-STRUCT-387 |
| Repost Allowed Types | Configured repair type | Document type | Accounts Settings | Renameable child · E-ACC-STRUCT-388 to E-ACC-STRUCT-390 |
| Repost Payment Ledger | Payment-only repair | Company, date, optional type, manual choice, status and log | Voucher rows and amendment source | Submittable and tracked · E-ACC-STRUCT-391 to E-ACC-STRUCT-394 |
| Repost Payment Ledger Items | One payment repair target | Type and dynamic key | Payment repost request | Child without a result field · E-ACC-STRUCT-395 to E-ACC-STRUCT-397 |

## Lifecycle and states

The document framework distinguishes draft (0), submitted (1) and cancelled (2). A document with an active processing job can already be submitted. Conversely cancellation of a closing can be pending in the ledger. Read both dimensions of state before offering a retry.

| Record | Transitions and invariants | Rule IDs |
|---|---|---|
| Account and Cost Center | Create a group or leaf. Later conversion goes through save validation. Neither disabling nor renaming rewrites a posting amount. Account roots cannot be edited through ordinary validation, although a childless, unused root account can still be deleted (E-ACC-STRUCT-026). The tree rules also refuse a parent inside the node's own subtree, and merges between a group and a leaf or into a descendant (E-ACC-STRUCT-435, E-ACC-STRUCT-436, E-ACC-STRUCT-446). | E-ACC-STRUCT-012, E-ACC-STRUCT-018 to E-ACC-STRUCT-026, E-ACC-STRUCT-132 to E-ACC-STRUCT-138 |
| Cost Center Allocation | Only submitted rows participate in allocation selection. A cancelled row drops from consideration. Effective dates select the winner independently of the time of submission. | E-ACC-STRUCT-144 to E-ACC-STRUCT-152 |
| Ledger Merge | Pending work starts in a worker. Each attempt can set Success, Partial Success or Error. The indicator shown during work comes from live progress. A retry counts only its own successes against the entire list. | E-ACC-STRUCT-165 to E-ACC-STRUCT-169 |
| Period Closing Voucher | Submit and cancel each set In Progress. Successful posting or reversal sets Completed. The legacy background wrapper records Failed on exceptions. Inline exceptions propagate. | E-ACC-STRUCT-188 to E-ACC-STRUCT-192, E-ACC-STRUCT-200 to E-ACC-STRUCT-202 |
| Process Period Closing Voucher | Validation resets Queued. Start accepts Queued or Running. Pause requires Running. Resume accepts Paused or Running. Completion follows successful summary. Discard marks Cancelled. Cancellation changes unfinished detail rows as well. A control on a submitted request whose status is accepted raises the parent refusal once the parent has posted or been cancelled (E-ACC-STRUCT-208). A job that dies records no failed status (E-ACC-STRUCT-451). | E-ACC-STRUCT-206 to E-ACC-STRUCT-220, E-ACC-STRUCT-228 |
| Repost Accounting Ledger | Submission queues a job. A worker locks outstanding vouchers before In Progress. Reposted and Skipped both count as handled. All handled means Completed, some means Partially Reposted and none means Failed. Cancel and discard write Cancelled. | E-ACC-STRUCT-239 to E-ACC-STRUCT-246 |
| Repost Payment Ledger | Draft validation sets Queued. A submitted Queued or Failed request may run. A successful loop sets Completed and a rolled-back loop sets Failed. No separate running state appears. Cancelling the request undoes nothing (E-ACC-STRUCT-458). | E-ACC-STRUCT-253 to E-ACC-STRUCT-261 |

For an amendment, consult the type-specific naming action then the site default. Under ordinary amendment suffixing the first amendment appends a hyphen and one. Later amendments increment the last segment. Default Naming resumes the regular naming rules. Metadata marks fields omitted on copying, including prior processing results on accounting repost rows. An amendment link alone grants no amend permission. Fields declared set-once, such as the account company and the fiscal year dates, refuse any later change on save, with no import exemption (E-ACC-STRUCT-410). See E-ACC-STRUCT-408 to E-ACC-STRUCT-410 and the role rules in the entity ranges.

## Main flows

### Build and maintain a company chart

1. Resolve an existing company with permission or choose a template. The country lookup offers both standard choices except when a single local choice suffices. The complete standard hierarchies, including translated titles, categories, explicit groups and optional numbers, are in E-ACC-STRUCT-058 to E-ACC-STRUCT-067. The numbered chart adds a TDS Payable leaf. E-ACC-STRUCT-048 to E-ACC-STRUCT-057 describe template lookup and insertion.
2. For an upload, parse the eight columns twice. The named view validates roots and required account types. The positional view identifies parents by number and title and makes blank-parent rows self-linked roots. Resolve chains upward, reject cycles, then insert parents before children. This accepts children that precede their parents in the file. See E-ACC-STRUCT-068 to E-ACC-STRUCT-080.
3. Check Accounts Manager authority, company write permission, child-company policy, absence of any general ledger history and access to every existing account before replacement. Clear linked defaults and tax templates, remove company-specific mapping rows and delete accounts from descendants upward. Recreate the chart, save initial company defaults and invoke company default, payment, regional and tax setup. The eligibility check runs when the company is chosen and again inside the import, after the file is validated and before anything is removed (E-ACC-STRUCT-442, E-ACC-STRUCT-443). See E-ACC-STRUCT-070 to E-ACC-STRUCT-071 and E-ACC-STRUCT-081 to E-ACC-STRUCT-085.
4. On ordinary saves validate the proposed parent, inherit classification and propagate changed classifications to descendants. Test changes of report against the **old** subtree. A matching snapshot blocks even without a separate amount test. An incomplete close can block without a snapshot. See E-ACC-STRUCT-004 to E-ACC-STRUCT-011.
5. In a company hierarchy match parent title and, when present, number. No matching counterpart parents means no downward copy. A partially matched set requires a parent for every descendant. New copies inherit an explicit currency, otherwise they take the child company's currency. Later synchronization only refreshes type, freezing and required balance side. Synchronization runs on every save of the parent account. The descendant company lists are permission filtered, so companies the user cannot see receive neither new accounts nor renames (E-ACC-STRUCT-014, E-ACC-STRUCT-033). See E-ACC-STRUCT-013 to E-ACC-STRUCT-017.
6. For a controlled rename, require an idle ledger, normalize name and number, check number reuse and write the parent change before renaming descendants. To merge, check both records, compatibility and the destination balance. Lift a surviving descendant to the old parent before collapsing an ancestor into it. Batch merges retain successful work across individual failures. Category renames separately rewrite eligible formula operands, and report template synchronisation can bulk-insert missing categories (E-ACC-STRUCT-046, E-ACC-STRUCT-047). The nested tree hooks refuse a merge into a descendant or across group and ledger, then rebuild the whole tree (E-ACC-STRUCT-436). See E-ACC-STRUCT-029 to E-ACC-STRUCT-038, E-ACC-STRUCT-046, E-ACC-STRUCT-165 to E-ACC-STRUCT-169 and E-ACC-STRUCT-405.

### Classify and distribute a transaction

1. Choose a posting centre in the company tree. A centre named for the company represents its root. Define distributions using positive shares totaling exactly 100 percent. Check existing postings, submitted schedules and both directions of the prohibition on chained distributions. See E-ACC-STRUCT-132 to E-ACC-STRUCT-151.
2. Add an eligible standalone reference as a dimension. Set its label, field key and one default policy per company. After committing, create missing links on the hooked target types. Budget uses its own selector. Disable toggles editability, while deletion removes field metadata, dependent filters and the budget choice. See E-ACC-STRUCT-086 to E-ACC-STRUCT-103.
3. During ledger creation evaluate automatic dimension offsets, period restrictions and disabled ledgers. For ordinary vouchers, allocate by centre before merging and moving negative sides. Apply account-specific filters even for a rule with no value rows. An empty Restrict list excludes nothing and can still require a value. An empty Allow list excludes every supplied value. Dimension subtree selections expand to all nodes inside the tree boundaries (E-ACC-STRUCT-099). See E-ACC-STRUCT-104 to E-ACC-STRUCT-111, E-ACC-STRUCT-118, E-ACC-STRUCT-152, E-ACC-STRUCT-403 and E-ACC-STRUCT-431 to E-ACC-STRUCT-432.
4. Keep finance book, project, centre and enabled dimension values through closing. A finance book on a journal reaches its ledger rows. Book inclusion in reports depends separately on the selected and default book settings. See E-ACC-STRUCT-197, E-ACC-STRUCT-221, E-ACC-STRUCT-266 and E-ACC-STRUCT-413.

### Close and reopen books

1. Select the fiscal year and company. Propose the next unclosed date in that year through fiscal end. Verify the previous closing is complete, check any gap for real activity and reject a later close. Validate the closing ledger and freeze date. See E-ACC-STRUCT-174 to E-ACC-STRUCT-181 and E-ACC-STRUCT-203.
2. With perpetual inventory and qualifying stock history, compare stock and general totals. A nonzero variance needs explicit signed acceptance within tolerance and a complete, fresh, company-wide stock close is also required. See E-ACC-STRUCT-182 to E-ACC-STRUCT-187, E-ACC-STRUCT-205 and E-ACC-STRUCT-407.
3. Under the legacy controller stream period rows and add all opening Balance Sheet rows only to the first closing. Under the parallel controller create two work rows per ordinary day and, only on first close, one opening Balance Sheet row per day across the global ledger date span. Normal rows exclude openings. Each worker reads exactly one date. See E-ACC-STRUCT-196 and E-ACC-STRUCT-210 to E-ACC-STRUCT-222.
4. Reverse selected income and expense balances and transfer the tuple result. The legacy selection admits a foreign-only residual. The parallel selection requires a company-currency residual for each reversal and can generate a zero destination row. Preserve that difference. A lone zero destination row makes the parallel summary fail (E-ACC-STRUCT-450). Posting rounds the batch and can add a round-off row (E-ACC-STRUCT-448). See E-ACC-STRUCT-193 to E-ACC-STRUCT-195 and E-ACC-STRUCT-223 to E-ACC-STRUCT-225.
5. Store the reversals and opposite ordinary rows separately. Add ordinary balance sheet totals and closing destination rows, carry forward the preceding snapshot by dimension key, translate at the new closing rate and bulk insert. Mark completion only after storage. Snapshot rows carry the rounding applied in place by posting but not the added offset or round-off rows (E-ACC-STRUCT-449). See E-ACC-STRUCT-170 to E-ACC-STRUCT-173, E-ACC-STRUCT-198 to E-ACC-STRUCT-199 and E-ACC-STRUCT-226 to E-ACC-STRUCT-228.
6. Cancel from the latest period backward. Check freezing, cancel linked submitted process documents when the nonlegacy controller is selected, reverse ledger rows at period end and remove that voucher's snapshots. Deletion separately removes linked submitted and cancelled processing documents, and a cancelled voucher cannot be deleted while the immutable ledger is enabled (E-ACC-STRUCT-190). See E-ACC-STRUCT-189 to E-ACC-STRUCT-190 and E-ACC-STRUCT-200 to E-ACC-STRUCT-202.

### Diagnose and repair

1. Run each enabled monitor report for the configured companies and date window. Preserve one row per reported voucher pair per check. Only drop extras and resolved findings within the effective rescan. See E-ACC-STRUCT-162 to E-ACC-STRUCT-164.
2. For an accounting repair, validate the voucher selection and preview old rows followed by freshly built maps. Submit, or restart a nonterminal request with no active job. Recheck closing and deferral before locking outstanding vouchers. See E-ACC-STRUCT-230 to E-ACC-STRUCT-242.
3. For each pending voucher open a savepoint. Skip cancelled originals. Purge all three ledger families when requested, otherwise reverse through the source controller. Rebuild with the appropriate voucher method. Roll back one failure without undoing committed successes. Retry only failed or otherwise unhandled rows. Payment and journal reversals are built from the current document, not from the posted rows (E-ACC-STRUCT-452). Current controls such as budget, period and disabled account apply again (E-ACC-STRUCT-453). A receipt that meets no posting condition, or a type with no rebuild method, ends as Reposted with nothing posted (E-ACC-STRUCT-248, E-ACC-STRUCT-250). See E-ACC-STRUCT-243 to E-ACC-STRUCT-252.
4. For payment-only repair choose manual rows or rebuild the selection using the inclusive lower posting date. A truthy ledger map replaces payment and advance rows together. A single exception rolls back this whole run. New payment rows are checked against current account master data and dimension rules (E-ACC-STRUCT-456). Invoices that the deleted rows were matched against, but no new row refers to, keep their old outstanding amount (E-ACC-STRUCT-257). See E-ACC-STRUCT-253 to E-ACC-STRUCT-261.

## Calculations

**Balance side.** For account restrictions, sum individually rounded debits and subtract individually rounded credits (E-ACC-STRUCT-398). Positive means debit. A zero result satisfies either side. The check runs on every save of an existing account with a required side, not only when the side changes (E-ACC-STRUCT-020). For a merge of overlapping subtrees use the enclosing balance once. Sum disjoint balances. The tree display has its own permission-filtered aggregation and rolls only company currency into parents. See E-ACC-STRUCT-020, E-ACC-STRUCT-036, E-ACC-STRUCT-398 and E-ACC-STRUCT-399.

**Distribution.** Let A be an original side amount and C the running percentage in child row order. Compute the rounded cumulative target as A times C divided by 100. Subtract the previous rounded target, initially zero, and round that difference again. Do this separately for all six debit and credit fields. Company and account amounts use supplied precision or company debit precision. Transaction amounts use the transaction currency field precision when currency is present. For example, the transaction currency test allocates a 1.001 amount with three places at 60 percent and 40 percent into 0.601 and 0.400. The same test covers credit notes and a zero-place currency. The company rounding account goes entirely to the first recipient. The rounding method is the explicit one, else the system setting, else legacy banker's rounding (E-ACC-STRUCT-154). See E-ACC-STRUCT-152 to E-ACC-STRUCT-154.

**Stock control.** At ledger debit precision, round both the stock account net and the sum of stock value changes through period end. Round the first less the second again. A nonzero result must equal the rounded acceptance and have absolute magnitude no larger than one percent of the absolute rounded stock value. Equality at the threshold passes. A zero stock value allows only zero discrepancy. See E-ACC-STRUCT-183 to E-ACC-STRUCT-185.

**Posting tolerance.** A closing batch whose rounded debit and credit differ by more than 0.5 is refused. A difference of at least one unit of ledger precision and at most 0.5 is booked as a round-off row (E-ACC-STRUCT-448).

**Closing.** For each cost centre, book, project and custom dimension tuple, accumulate debit and credit separately per account. Use the signed company net over that tuple for the destination. A closing snapshot key also includes account, currency and the closing marker. Company is carried as a value. Keep gross debit and credit rather than a single net. Apply the reporting rate to each combined company side, including prior balances. See E-ACC-STRUCT-170 to E-ACC-STRUCT-173 and E-ACC-STRUCT-193 to E-ACC-STRUCT-199.

**Worked closing.** In the example exercised by `TestPeriodClosingVoucher.test_closing_entry`, Sales has a credit of 400 and Cost of Goods Sold has a debit of 600. The closing debits Sales by 400 and credits Cost of Goods Sold by 600. The destination absorbs the 200 loss as a debit. Both posting sides now total 600. A separate foreign-currency test starts with a zero company net and a credit of 20 in the account currency. Legacy closing clears the latter and cancellation restores it. See E-ACC-STRUCT-193 to E-ACC-STRUCT-195 and E-ACC-STRUCT-201.

**Payment amounts.** For receivables take debit less credit and for payables take credit less debit, once in company currency and again in account currency. An advance uses the signed account amount. Employee advances can also carry base amount and transaction rate. See E-ACC-STRUCT-258 to E-ACC-STRUCT-259.

## Ledger postings

| Event | Debit | Credit | Amount, currency and cancellation | Rule IDs |
|---|---|---|---|---|
| Automatic dimension balancing | Offset account for a credit | Offset account for a debit | Divide each original opposite side equally across qualifying dimensions. Repeat company amounts in account currency and divide transaction amounts separately. Cancellation follows reversal. | E-ACC-STRUCT-104 |
| Centre distribution | Original debit ledger | Original credit ledger | Distribute each side independently by cumulative percentage. Preserve the original account. The distribution step has no independent reversal. | E-ACC-STRUCT-152 to E-ACC-STRUCT-154 |
| Income and expense close | Original ledger with negative net | Original ledger with positive net | Negate each currency net independently at period end. Reverse both sides on cancellation. | E-ACC-STRUCT-194, E-ACC-STRUCT-224 |
| Result transfer | Closing ledger for loss | Closing ledger for profit | Use absolute company net in both currencies. The closing account must use company currency. | E-ACC-STRUCT-180, E-ACC-STRUCT-195, E-ACC-STRUCT-225 |
| Snapshot | Accumulated debit | Accumulated credit | These balances support reporting. They do not create additional GL postings. Delete the voucher's snapshots when reversing. | E-ACC-STRUCT-171 to E-ACC-STRUCT-173, E-ACC-STRUCT-201 |
| Closing cancellation | Former credit | Former debit | Swap all three currency pairs. Immutable mode leaves originals and reversals active. Mutable mode marks both cancelled. The supplied period end takes precedence for this reversal. | E-ACC-STRUCT-201 |
| Closing round-off | Company round-off account when credits exceed debits | The same account when debits exceed credits | Difference left after rounding the batch. Falls back to the default expense account and needs the round-off cost centre. Not part of the snapshot. | E-ACC-STRUCT-448, E-ACC-STRUCT-449 |
| General repost | Debits from source controller | Credits from source controller | Replace deleted entries or cancel then rebuild. The repair adds no independent balancing account. Cancelling the repair request does not undo processed vouchers. | E-ACC-STRUCT-239, E-ACC-STRUCT-244, E-ACC-STRUCT-247 to E-ACC-STRUCT-250 |
| Payment repost | Receivable increase or payable reduction | Receivable reduction or payable increase | Delete and regenerate payment records by voucher pair with signed company and account amounts. Retain GL rows. Skip empty maps. | E-ACC-STRUCT-257 to E-ACC-STRUCT-260 |

## Validations by document

| Document | What to check | Rule IDs |
|---|---|---|
| Account | Unless the unverified chart bypass applies, require a real same-company group parent distinct from the node, eligible classifications, a unique company number and both root and report. Protect old roots, defaults, transaction history, balance side, currency, frozen status and stock mappings. Changing a used party type produces a warning. | E-ACC-STRUCT-002 to E-ACC-STRUCT-026, E-ACC-STRUCT-402 to E-ACC-STRUCT-403, E-ACC-STRUCT-410 |
| Chart of Accounts Importer | Authorize replacement, enforce eight columns, required classifications and types and resolve missing or cyclic parents before destructive work. | E-ACC-STRUCT-068 to E-ACC-STRUCT-081 |
| Accounting Dimension and Accounting Dimension Filter | Reject reserved or reused references, changed reference type, invalid column characters, duplicate company defaults and accounts already filtered for that reference. Existing columns warn. At posting check required presence before membership. | E-ACC-STRUCT-087 to E-ACC-STRUCT-089, E-ACC-STRUCT-098, E-ACC-STRUCT-107 to E-ACC-STRUCT-110 |
| Accounting Period | Start must not follow end. End cannot be future. Enabled same-company periods may not even share endpoints. The transaction hook uses completion for repairs, availability for new assets, period end for closings and posting date otherwise. It skips Bank Clearance and Existing Asset. The first matching exemption role controls access. | E-ACC-STRUCT-112 to E-ACC-STRUCT-119 |
| Accounts Settings | Tax sources exclude one another. When stale rates are disallowed, days must be positive. Changed job intervals must be 1–59 minutes and changed queue sizes 5–100. | E-ACC-STRUCT-120 to E-ACC-STRUCT-129 |
| Cost Center and allocation | Protect company, parent, prior transactions and both roles in submitted allocations. Reject nonpositive, incomplete or excessive distributions, unusable centres, duplicate effective dates, dates on or before active history, self-use and chains. A later allocation produces a warning. Renames keep the abbreviation and number in the name and refresh the title. The tree rules block own-subtree parents, non-group parents and deletion with children. | E-ACC-STRUCT-133 to E-ACC-STRUCT-149, E-ACC-STRUCT-446 |
| Fiscal Year | Validate ordered dates. A regular end is start plus one calendar year less a day. Short-year mode skips the duration test. Intersecting dates conflict when both scopes are empty or share a company. Disabled years still participate. Dates and the short-year flag cannot be changed after insert. | E-ACC-STRUCT-155 to E-ACC-STRUCT-156, E-ACC-STRUCT-410 |
| Ledger Merge | Check scheduler and write access. Each source must satisfy the same compatibility, idle ledger and destination sign checks as a direct merge. | E-ACC-STRUCT-034 to E-ACC-STRUCT-038, E-ACC-STRUCT-165 to E-ACC-STRUCT-168 |
| Period Closing Voucher | Require continuity where transactions exist, a completed predecessor, no later closing, and an enabled company Liability or Equity ledger in company currency. Test account and date freezes independently. Check stock value, whole-company scope, completion and freshness. | E-ACC-STRUCT-174 to E-ACC-STRUCT-187 |
| Process Period Closing Voucher | Lock against duplicates. Require the submitted parent to lack completed status, active postings and snapshots. Processing also requires a submitted request and the action's permitted state. Access follows the linked company including stored links on writes. | E-ACC-STRUCT-207 to E-ACC-STRUCT-209, E-ACC-STRUCT-212 to E-ACC-STRUCT-218, E-ACC-STRUCT-265 |
| Repost Accounting Ledger | Require 1–50 distinct configured submitted pairs and check dates and deferral again in the worker. The cutoff check uses the latest selected date **per type**. Mixed batches can pass that check despite older rows. The UI supplies company filtering. | E-ACC-STRUCT-230 to E-ACC-STRUCT-236, E-ACC-STRUCT-240 to E-ACC-STRUCT-243, E-ACC-STRUCT-252 |
| Repost Payment Ledger | Require submit rights at dispatch and execution. Automatic selection uses submitted company vouchers. The worker checks request state but has no additional source-state test for manual rows. Each new row must pass the current account, frozen, balance-side and dimension checks. | E-ACC-STRUCT-253 to E-ACC-STRUCT-257, E-ACC-STRUCT-261, E-ACC-STRUCT-456, E-ACC-STRUCT-457 |

## Configuration switches

The table separates controller behavior from declared preferences used by other transaction controllers. E-ACC-STRUCT-300 to E-ACC-STRUCT-318 give all Accounts Settings field defaults, options, display conditions and permissions. A stored preference alone does not establish that every consuming transaction uses it.

| Setting | Effect | Rule IDs |
|---|---|---|
| Company `allow_account_creation_against_child_company` | Permits independent child accounts, direct rename and child import. The primary account tree button still checks the root. | E-ACC-STRUCT-013, E-ACC-STRUCT-031, E-ACC-STRUCT-042, E-ACC-STRUCT-070 |
| Company `role_allowed_for_frozen_entries`, `accounts_frozen_till_date` | Control changes to account freezing, access to frozen ledgers and the inclusive posting cutoff. The date exception specifically excludes Administrator. | E-ACC-STRUCT-002, E-ACC-STRUCT-179 to E-ACC-STRUCT-181 |
| Company `default_currency`, `reporting_currency`, `default_finance_book` | Supply account defaults, determine reporting conversion and control optional book inclusion. | E-ACC-STRUCT-021, E-ACC-STRUCT-173, E-ACC-STRUCT-399, E-ACC-STRUCT-413 |
| Company `default_inventory_account`, `enable_perpetual_inventory` | Supply warehouse fallback and determine whether to check inventory before closing. | E-ACC-STRUCT-402, E-ACC-STRUCT-407 |
| Accounting Period `exempted_role` and Closed Document `closed` | Enable exceptions to date restrictions and specify the affected types. | E-ACC-STRUCT-115 to E-ACC-STRUCT-118 |
| Dimension `disabled`, detail `mandatory_for_pl`, `mandatory_for_bs`, `automatically_post_balancing_accounting_entry` | Govern active dimensions, report-specific requirements and offset generation. | E-ACC-STRUCT-096 to E-ACC-STRUCT-104 |
| Filter `apply_restriction_on_values`, `allow_or_restrict` | Choose membership rules or clear restrictions while retaining mandatory checks. | E-ACC-STRUCT-107 to E-ACC-STRUCT-111 |
| Company `round_off_account` and System Settings `rounding_method` | Control the undivided rounding row and the rounding algorithm. | E-ACC-STRUCT-152 to E-ACC-STRUCT-154 |
| Repost Accounting Ledger `delete_cancelled_entries` | Delete all matching GL, payment and advance records before rebuilding. | E-ACC-STRUCT-243 to E-ACC-STRUCT-250 |
| Repost Payment Ledger `add_manually` | Preserve selected rows instead of querying by date and type. | E-ACC-STRUCT-253, E-ACC-STRUCT-261 |
| Ledger Health Monitor `enable_health_monitor`, `monitor_for_last_x_days`, `companies`, `debit_credit_mismatch`, `general_and_payment_ledger_mismatch` | Choose the period, company set and checks. Default lookback is 60 days. | E-ACC-STRUCT-162 to E-ACC-STRUCT-164, E-ACC-STRUCT-354 to E-ACC-STRUCT-357 |
| Accounts Settings `use_legacy_budget_controller` | Unless on, budget validation runs for every rebuilt repost batch. | E-ACC-STRUCT-453 |
| Accounts Settings `enable_immutable_ledger` | Keeps originals and reversals active, changes payment and journal repost results and blocks deleting cancelled closings. | E-ACC-STRUCT-190, E-ACC-STRUCT-201, E-ACC-STRUCT-406, E-ACC-STRUCT-452 |
| Accounts Settings `merge_similar_account_heads` | Controls row merging when a Payment Entry is reposted. | E-ACC-STRUCT-249 |
| Accounts Settings `delete_linked_ledger_entries` | Deleting a closing voucher also deletes its ledger entries. | E-ACC-STRUCT-190 |
| Accounts Settings `confirm_before_resetting_posting_date` | The browser asks before moving an unlocked posting date to today. | E-ACC-STRUCT-129, E-ACC-STRUCT-440 |
| Accounts Settings `allow_stale`, `stale_days` and Company `reporting_currency` | Choose the rate used to translate closing snapshots. A missing rate refuses the close. | E-ACC-STRUCT-173 |
| Company `round_off_account`, `round_off_cost_center`, `default_expense_account` | Destination of the closing round-off row. | E-ACC-STRUCT-448 |

### Accounts Settings by field

| Setting | Declared default | Effect or field purpose | Rule IDs |
|---|---|---|---|
| `determine_address_tax_category_from` | Billing Address | Select the address used for determining tax category. | E-ACC-STRUCT-301 |
| `credit_controller` | Unspecified | Designate the credit-limit exception role. | E-ACC-STRUCT-301 |
| `check_supplier_invoice_uniqueness` | 0 | Check supplier invoice numbers within a fiscal year. | E-ACC-STRUCT-301, E-ACC-STRUCT-414 |
| `make_payment_via_journal_entry` | 0 | Store the hidden journal payment preference. | E-ACC-STRUCT-301 |
| `unlink_payment_on_cancellation_of_invoice` | 1 | Unlink a payment when its invoice is cancelled. | E-ACC-STRUCT-302 |
| `unlink_advance_payment_on_cancelation_of_order` | 1 | Unlink advances when an order is cancelled. | E-ACC-STRUCT-302 |
| `book_asset_depreciation_entry_automatically` | 1 | Request automatic depreciation booking. | E-ACC-STRUCT-302 |
| `add_taxes_from_item_tax_template` | 1 | Populate item-template taxes and exclude the competing source. | E-ACC-STRUCT-302, E-ACC-STRUCT-120, E-ACC-STRUCT-130 |
| `show_inclusive_tax_in_print` | 0 | Include inclusive tax information on printed output. | E-ACC-STRUCT-303 |
| `show_payment_schedule_in_print` | 0 | Show the payment schedule and hide the due date when enabled. | E-ACC-STRUCT-303, E-ACC-STRUCT-122 |
| `allow_stale` | 1 | Allow the latest historical rate regardless of age. | E-ACC-STRUCT-303, E-ACC-STRUCT-121, E-ACC-STRUCT-415 |
| `stale_days` | 1 | Limit exchange rate age when stale rates are off. | E-ACC-STRUCT-303, E-ACC-STRUCT-121, E-ACC-STRUCT-415 |
| `automatically_fetch_payment_terms` | 0 | Carry payment terms forward into invoices. | E-ACC-STRUCT-304, E-ACC-STRUCT-416 |
| `over_billing_allowance` | Unspecified | Specify the nonnegative excess billing percentage. | E-ACC-STRUCT-304, E-ACC-STRUCT-417 |
| `automatically_process_deferred_accounting_entry` | 1 | Enable automatic processing of deferred accounting. | E-ACC-STRUCT-304 |
| `book_deferred_entries_via_journal_entry` | 0 | Use journals for deferrals instead of direct ledger posting. | E-ACC-STRUCT-304, E-ACC-STRUCT-418 |
| `submit_journal_entries` | 0 | Submit deferred journals automatically when enabled. | E-ACC-STRUCT-305, E-ACC-STRUCT-418 |
| `book_deferred_entries_based_on` | Days | Select daily or monthly deferral allocation. | E-ACC-STRUCT-305, E-ACC-STRUCT-418 |
| `delete_linked_ledger_entries` | 0 | Request removal of linked stock and accounting ledgers on transaction deletion. | E-ACC-STRUCT-305 |
| `role_allowed_to_over_bill` | Unspecified | Designate a role allowed above the overbilling allowance. | E-ACC-STRUCT-305, E-ACC-STRUCT-417 |
| `enable_overdue_billing_threshold` | 0 | Prevent invoicing above a customer's overdue threshold. | E-ACC-STRUCT-306, E-ACC-STRUCT-123, E-ACC-STRUCT-419 |
| `role_allowed_to_bypass_overdue_billing` | Unspecified | Designate an exception role for the overdue limit. | E-ACC-STRUCT-306, E-ACC-STRUCT-419 |
| `enable_common_party_accounting` | 0 | Synchronize common-party accounting with the shared default. | E-ACC-STRUCT-306, E-ACC-STRUCT-120 |
| `allow_multi_currency_invoices_against_single_party_account` | 0 | Permit multiple invoice currencies for one company-currency party account. | E-ACC-STRUCT-306, E-ACC-STRUCT-420 |
| `show_balance_in_coa` | 1 | Fetch chart balances for readers of ledger entries. | E-ACC-STRUCT-307, E-ACC-STRUCT-043 |
| `book_tax_discount_loss` | 0 | Split early discount losses between tax and income. | E-ACC-STRUCT-307, E-ACC-STRUCT-421 |
| `merge_similar_account_heads` | 0 | Consolidate matching journal and payment heads. | E-ACC-STRUCT-307, E-ACC-STRUCT-421 |
| `auto_reconcile_payments` | 0 | Create or repair the queued reconciliation schedule on save. | E-ACC-STRUCT-307, E-ACC-STRUCT-126 |
| `show_taxes_as_table_in_print` | 0 | Use tabular tax presentation in print. | E-ACC-STRUCT-308 |
| `enable_party_matching` | 0 | Match parties on bank transactions. | E-ACC-STRUCT-308, E-ACC-STRUCT-422 |
| `enable_fuzzy_matching` | 0 | Permit approximate party matching when matching is on. | E-ACC-STRUCT-308, E-ACC-STRUCT-422 |
| `ignore_account_closing_balance` | 0 | Bypass prior closing snapshots for financial reports. | E-ACC-STRUCT-308, E-ACC-STRUCT-412 |
| `round_row_wise_tax` | 0 | Round tax separately per item. | E-ACC-STRUCT-309, E-ACC-STRUCT-423 |
| `general_ledger_remarks_length` | 0 | Set a character limit for general ledger remarks. | E-ACC-STRUCT-309, E-ACC-STRUCT-423 |
| `receivable_payable_remarks_length` | 0 | Set a character limit for party report remarks. | E-ACC-STRUCT-309, E-ACC-STRUCT-423 |
| `enable_immutable_ledger` | 0 | Use active reversal rows and confirm the change in the browser. | E-ACC-STRUCT-309, E-ACC-STRUCT-130, E-ACC-STRUCT-201 |
| `calculate_depr_using_total_days` | 0 | Count the full depreciation period including leap days. | E-ACC-STRUCT-310, E-ACC-STRUCT-424 |
| `create_pr_in_draft_status` | 1 | Create invoice payment requests in draft. | E-ACC-STRUCT-310, E-ACC-STRUCT-425 |
| `auto_reconciliation_job_trigger` | 15 | Set the reconciliation interval in minutes. | E-ACC-STRUCT-310, E-ACC-STRUCT-125, E-ACC-STRUCT-126 |
| `reconciliation_queue_size` | 5 | Set the number of documents per reconciliation trigger. | E-ACC-STRUCT-310, E-ACC-STRUCT-127 |
| `ignore_is_opening_check_for_reporting` | 0 | Suppress opening-marker exclusion in the report scan. | E-ACC-STRUCT-311, E-ACC-STRUCT-412 |
| `exchange_gain_loss_posting_date` | Payment | Choose the normal payment exchange difference date basis. | E-ACC-STRUCT-311, E-ACC-STRUCT-426 |
| `receivable_payable_fetch_method` | Buffered Cursor | Choose buffered or unbuffered party report retrieval. | E-ACC-STRUCT-311 |
| `maintain_same_internal_transaction_rate` | 0 | Require consistent internal transaction rates. | E-ACC-STRUCT-311 |
| `maintain_same_rate_action` | Stop | Choose Stop or Warn when rate consistency is required. | E-ACC-STRUCT-312 |
| `role_to_override_stop_action` | Unspecified | Select the exception role when rate enforcement uses Stop. | E-ACC-STRUCT-312 |
| `confirm_before_resetting_posting_date` | 1 | Return the live posting date confirmation choice. | E-ACC-STRUCT-312, E-ACC-STRUCT-129 |
| `allow_pegged_currencies_exchange_rates` | 0 | Use an intermediate pegged currency for conversion. | E-ACC-STRUCT-312, E-ACC-STRUCT-427 |
| `add_taxes_from_taxes_and_charges_template` | 0 | Supply missing taxes from the chosen charges template. | E-ACC-STRUCT-313, E-ACC-STRUCT-120, E-ACC-STRUCT-428 |
| `fetch_valuation_rate_for_internal_transaction` | 0 | Request valuation rates for internal transactions. | E-ACC-STRUCT-313 |
| `use_legacy_budget_controller` | 0 | Select the older budget validation path. | E-ACC-STRUCT-313 |
| `use_legacy_controller_for_pcv` | 1 | Choose direct closing over the daily coordinator. | E-ACC-STRUCT-313, E-ACC-STRUCT-188, E-ACC-STRUCT-189 |
| `pcv_job_timeout` | 3600 | Set the daily controller job timeout in seconds. | E-ACC-STRUCT-314, E-ACC-STRUCT-213, E-ACC-STRUCT-217, E-ACC-STRUCT-218 |
| `role_to_notify_on_depreciation_failure` | Unspecified | Choose the role for depreciation failure notices. | E-ACC-STRUCT-314, E-ACC-STRUCT-424 |
| `default_ageing_range` | 30, 60, 90, 120 | Supply ageing interval boundaries. | E-ACC-STRUCT-314 |
| `enable_discounts_and_margin` | 0 | Toggle discount and margin sections. | E-ACC-STRUCT-314, E-ACC-STRUCT-124 |
| `enable_loyalty_point_program` | 0 | Toggle redemption controls on selling documents. | E-ACC-STRUCT-315, E-ACC-STRUCT-124 |
| `enable_accounting_dimensions` | 0 | Control the accounting dimension sections on hooked documents. | E-ACC-STRUCT-315, E-ACC-STRUCT-123 |
| `enable_subscription` | 1 | Toggle subscription sections on hooked documents. | E-ACC-STRUCT-315, E-ACC-STRUCT-123 |
| `fetch_payment_schedule_in_payment_request` | 1 | Carry payment schedules into payment requests. | E-ACC-STRUCT-315 |
| `transfer_match_days` | 3 | Specify the nonnegative transfer matching window in days. | E-ACC-STRUCT-316, E-ACC-STRUCT-429 |
| `automatically_run_rules_on_unreconciled_transactions` | 1 | Request hourly matching on unreconciled transactions. | E-ACC-STRUCT-316, E-ACC-STRUCT-429 |
| `repost_allowed_types` | Unspecified | Select repostable types and allow dimension updates after submission. | E-ACC-STRUCT-316, E-ACC-STRUCT-128, E-ACC-STRUCT-230, E-ACC-STRUCT-232 |
| `book_stock_expense_gl_entries` | 0 | Request paired stock expense postings and require account defaults. | E-ACC-STRUCT-317, E-ACC-STRUCT-430 |
| `disable_include_dimensions` | 0 | Disable the report choice for including dimensions. | E-ACC-STRUCT-317 |

## Scheduled and background work

* **Daily maintenance** runs fiscal successor creation and, through the accounting utility, ledger health monitoring. The fiscal scan includes all regular years ending by three days from today. It can backfill missing successors even for disabled years and isolates naming errors using a savepoint. Each run adds at most one year to a chain, and a refused successor is skipped silently (E-ACC-STRUCT-158, E-ACC-STRUCT-159). The monitor applies a separate enabled flag per check and one timestamp per run. See E-ACC-STRUCT-158 to E-ACC-STRUCT-164.
* **Reconciliation** registers a minute-step cron job on enabled settings saves. The job record can be repaired even without an interval change. A lock on the scheduler event document type protects registration. See E-ACC-STRUCT-125 to E-ACC-STRUCT-127.
* **Dimension maintenance** uses long jobs after commit for creation and deletion. Disabling uses a separate queued edit. Tests run those handlers directly. See E-ACC-STRUCT-090 to E-ACC-STRUCT-096.
* **Ledger Merge** uses the default queue, a document-specific key and a 6,000-second timeout. It rejects an inactive scheduler outside tests. Developer mode and tests request immediate execution. See E-ACC-STRUCT-165 to E-ACC-STRUCT-167.
* **Legacy closing** queues above an estimated 100,000 general ledger rows globally with a 1,800-second timeout. Cancellation queues after commit on the long queue above 5,000 active rows for the voucher. Both thresholds are strict. Only the queued paths record Failed and an error message on the voucher (E-ACC-STRUCT-202). See E-ACC-STRUCT-191 and E-ACC-STRUCT-200 to E-ACC-STRUCT-202.
* **Parallel closing** initially claims up to four details. Order by parent field, row index and date. Skip locked rows, chain one replacement claim after each completion and dispatch a named summary only when every detail has completed. A disabled scheduler can leave the process Running with queued dates. Pause and resume provide recovery, and are also the only route after a date job dies (E-ACC-STRUCT-451). A pause or cancellation made while a job is summing is overwritten with Completed for that row (E-ACC-STRUCT-220). See E-ACC-STRUCT-213 to E-ACC-STRUCT-220.
* **Accounting repost** uses a deduplicated long job after commit with a 1,500-second timeout. An inactive scheduler warns. Tests run in the caller's transaction. Payment repost dispatches a named asynchronous job without the accounting worker's explicit deduplication. The payment worker is also directly callable and then runs inside the request, where a GET call is rolled back at the end (E-ACC-STRUCT-457). See E-ACC-STRUCT-240 to E-ACC-STRUCT-245 and E-ACC-STRUCT-255 to E-ACC-STRUCT-260.

## Callable methods

The table lists the exposed functions and document methods. The rule trigger gives the full dotted name. POST indicates an explicit method restriction. Document actions also depend on framework permissions. The remote override of `get_dimensions` uses the company-filtered implementation below. Direct internal calls retain the unrestricted defaults lookup in E-ACC-STRUCT-100.

| Method | Purpose | Rule IDs |
|---|---|---|
| `Account.convert_group_to_ledger` | Convert a group to a ledger. | E-ACC-STRUCT-023 |
| `Account.convert_ledger_to_group` | Convert a ledger to a group. | E-ACC-STRUCT-024 |
| `get_parent_account` | Search parent groups. | E-ACC-STRUCT-027 |
| `update_account_number` (POST) | Coordinate a controlled rename. | E-ACC-STRUCT-030 |
| `merge_account` (POST) | Merge into the surviving account. | E-ACC-STRUCT-034 |
| `get_root_company` | Find the root company. It ignores company permissions. | E-ACC-STRUCT-037, E-ACC-STRUCT-438 |
| `get_chart` | Resolve chart source. | E-ACC-STRUCT-052 |
| `get_charts_for_country` | List country templates. | E-ACC-STRUCT-053 |
| `validate_bank_account` | Look up a bank title. | E-ACC-STRUCT-055 |
| `build_tree_from_json` | Flatten a chart for the tree. | E-ACC-STRUCT-056 |
| `get_coa` | Preview or validate a file. | E-ACC-STRUCT-068, E-ACC-STRUCT-445 |
| `validate_company` | Authorize chart replacement. | E-ACC-STRUCT-070, E-ACC-STRUCT-442 |
| `import_coa` | Replace a company's chart. | E-ACC-STRUCT-071 |
| `download_template` | Download the chart template. | E-ACC-STRUCT-075 |
| `disable_dimension` (POST) | Toggle dimension editability. | E-ACC-STRUCT-096 |
| `get_dimensions_for_user` | Limit client defaults. | E-ACC-STRUCT-101, E-ACC-STRUCT-441 |
| `AccountingPeriod.get_doctypes_for_closing` | Initialize closed types. | E-ACC-STRUCT-115 |
| `get_posting_date_confirmation` (POST) | Read current date confirmation. | E-ACC-STRUCT-129 |
| `CostCenter.convert_group_to_ledger` | Make a posting cost centre. | E-ACC-STRUCT-135 |
| `CostCenter.convert_ledger_to_group` | Make a cost centre group. | E-ACC-STRUCT-136 |
| `form_start_merge` (POST) | Launch a merge once. | E-ACC-STRUCT-165 |
| `PeriodClosingVoucher.get_stock_value_difference` | Expose a stock check for confirmation. It works on the unsaved form and needs read permission. | E-ACC-STRUCT-185, E-ACC-STRUCT-447 |
| `get_period_start_end_date` | Propose permitted closing dates. | E-ACC-STRUCT-203 |
| `start_pcv_processing` (POST) | Start a closing process. | E-ACC-STRUCT-212 |
| `pause_pcv_processing` (POST) | Pause active work. | E-ACC-STRUCT-214 |
| `cancel_pcv_processing` (POST) | Cancel unfinished work. | E-ACC-STRUCT-215 |
| `resume_pcv_processing` (POST) | Resume or unstick processing. | E-ACC-STRUCT-216 |
| `schedule_next_date` (POST) | Claim a follow-on date. | E-ACC-STRUCT-217 |
| `RepostAccountingLedger.generate_preview` | Render a repost preview. | E-ACC-STRUCT-238 |
| `RepostAccountingLedger.start_repost` (POST) | Authorize submission and retries. | E-ACC-STRUCT-240 |
| `get_repost_allowed_types` | Search authorized repost types, passing caller filters into the query. | E-ACC-STRUCT-251, E-ACC-STRUCT-455 |
| `execute_repost_payment_ledger` (POST) | Dispatch payment rebuilding. | E-ACC-STRUCT-255 |
| `start_payment_ledger_repost` | Run eligible payment requests. | E-ACC-STRUCT-256 |

## India-specific behaviour

No Python branch in this package tests for India. India Compliance can append its own document types to the dimension hook (E-ACC-STRUCT-091). The standard numbered chart contains TDS Payable under duties and taxes for every user of that chart (E-ACC-STRUCT-066). Currency examples in tests do not limit their behavior to a jurisdiction. E-ACC-STRUCT-057 describes country file expansion and E-ACC-STRUCT-131 covers the United States label changes. Country fixture installation is delegated during chart replacement (E-ACC-STRUCT-082).

## Reports

The package defines tree displays, a preview and monitor inputs. The two monitor reports reside outside the package. Their queries determine which voucher pairs the monitor records.

### Voucher-wise Balance

Find vouchers where company-currency debits and credits differ, with no tolerance. Require a company and company selection access. An optional voucher type and inclusive start and end dates narrow uncancelled rows. A reversed range is invalid. Group by voucher type and number and show those two columns plus summed debit and summed credit only when the totals differ exactly. See E-ACC-STRUCT-262.

### General and Payment Ledger Comparison

Find missing or unequal party movements. The filters are company, account selection, voucher number, inclusive start and end dates, party type and party. A reversed interval fails. Company receivable and payable accounts are the default. A selected account list replaces both lists and any selected nonreceivable is classified as payable.

The first eight columns identify company, account, voucher type and number, party type and party, and against type and number. The remaining four are general and payment ledger balances in company currency and the same two balances in account currency. Compute the general totals on uncancelled rows using receivable debit less credit or payable credit less debit. Sum linked payment amounts in each currency. Empty general against references fall back independently to the voucher's own fields. When reconciliation has reassigned a payment to a key absent from general entries, use its self-reference if that exists in the general set. Round successive additions during that fold to nine places. Compare full tuples and show differences only for permitted parties. Missing general balances become zero and missing payment balances can be unset. A difference with a blank party type, or a party type the user cannot read, is dropped. The report makes no company permission check of its own. See E-ACC-STRUCT-263 to E-ACC-STRUCT-264.

### Chart, preview and financial statement inputs

* **Account tree.** The selected company establishes roots. Children match parent links. Hide disabled records by default. The label, number, foreign currency and frozen markers identify the node. For eligible ledger readers display the absolute balance and side, using a truthy account balance before company balance for the sign. The company balance rolls up. The account balance stays local. See E-ACC-STRUCT-039 to E-ACC-STRUCT-045 and E-ACC-STRUCT-399 to E-ACC-STRUCT-401, E-ACC-STRUCT-411.
* **Repost preview.** In requested order show existing uncancelled rows before the proposed posting map. Use the company's General Ledger column supplier with dimensions enabled and the entry identifier mapped to the row name. These are paired source rows, with no computed difference column. Old rows are styled differently from proposed ones. Proposed rows skip general ledger processing, so merging, distribution, offsetting and rounding are not shown. See E-ACC-STRUCT-237 to E-ACC-STRUCT-238 and E-ACC-STRUCT-454.
* **Financial statement input.** With no lower bound, an eligible prior snapshot can replace scanning older activity. Continue from the next day and suppress openings unless configured otherwise. Apply account subtree, root, book, project, cost centre, custom dimension and permission filters. Grouped amounts sum each side per account. See E-ACC-STRUCT-412 to E-ACC-STRUCT-413.

Cost centre navigation also links to Budget Variance Report and General Ledger, while fiscal navigation uses the starting year on budgets. E-ACC-STRUCT-433 and E-ACC-STRUCT-434 describe those links.

## Porting notes

* **Match order and status domains.** Keep processing state, submission state and the ledger cancellation flag separate. The snapshot writer explicitly supplies submitted status and invokes validation and naming before bulk insertion even though Account Closing Balance lacks a submission flag. It uses one timestamp and exchange lookup for the entire batch and inserts up to 10,000 rows per chunk (E-ACC-STRUCT-172).
* **Keep tree operations transactional.** Nested boundaries support inclusive balance queries and strict descendant updates. Chart creation suppresses per-insert maintenance and rebuilds once. Classification cascades bypass descendant save events. A nonwaiting GL lock and five-minute quiet window protect controlled rename and merge, including every source of a batch merge. The lookup's ordering depends on database defaults (E-ACC-STRUCT-008, E-ACC-STRUCT-038 and E-ACC-STRUCT-048).
* **Preserve cache boundaries.** The dimension policy join requires the same cached object under both parent and detail. Return copies. Fiscal changes evict year and boot caches both immediately and after commit. Account currencies and effective allocations use request caches (E-ACC-STRUCT-028, E-ACC-STRUCT-097 to E-ACC-STRUCT-098, E-ACC-STRUCT-152 and E-ACC-STRUCT-157).
* **Lock before creating work.** The parallel coordinator locks duplicate checks, claims with skip-locked reads and serializes summary posting. A pause can race a daily worker that already passed its guard. Follow-on claims can commit Running before the job is registered. A failed daily task has no explicit Failed state. An accounting repost locks files for all unfinished vouchers, so separate hosts need shared site storage for equivalent exclusion (E-ACC-STRUCT-207 to E-ACC-STRUCT-220, E-ACC-STRUCT-228 and E-ACC-STRUCT-242).
* **Preserve distinct transaction boundaries.** Ledger Merge commits successful rows. Accounting repost rolls one voucher back to a savepoint and can continue. Payment repost rolls back the entire attempt. A payment worker can store a contextual traceback. Protect error fields and logs accordingly (E-ACC-STRUCT-166, E-ACC-STRUCT-243 to E-ACC-STRUCT-245 and E-ACC-STRUCT-260).
* **Plan for scale and ambiguity.** Date work can span the entire database history on the first close. Daily aggregation selects account currency without grouping by it. JSON summary keys join tuple parts with commas and can collide. Snapshot aggregation includes the closing marker to keep both sides of the closing distinguishable. Processing dates alone cannot identify a task because report and parent field also matter (E-ACC-STRUCT-171, E-ACC-STRUCT-210 to E-ACC-STRUCT-222).
* **Keep extension points visible.** Reposting calls the original invoice, receipt, payment or journal posting controller. Those controllers own source-specific tax, stock and exchange amounts. Hook extensions can supply their own posting method. The deprecated descendant argument to the rename API does not grant access. See E-ACC-STRUCT-030 and E-ACC-STRUCT-247 to E-ACC-STRUCT-250.

## Open questions

1. Parallel closing and legacy closing treat account-currency-only residuals differently. The foreign-currency test covers only the legacy path. Should a port keep the difference? See E-ACC-STRUCT-193 and E-ACC-STRUCT-223.
2. What should recover a worker killed after a date row is committed Running but before its job is registered? Pause and resume work by hand; no automatic policy was found (E-ACC-STRUCT-217).
3. The lone zero destination row failure (E-ACC-STRUCT-450) and the effect of reposting an edited payment or journal (E-ACC-STRUCT-452) are read from the code. No test exercising either was found.
4. The statement that the framework routine with an import exemption for set-once fields is never called (E-ACC-STRUCT-410) rests on a search of the framework and application sources at the pinned commit.
5. No server-side evaluation of the conditional-mandatory field expressions was found in the framework sources, so treat rules such as E-ACC-STRUCT-289 and E-ACC-STRUCT-292 as declared form requirements until confirmed.
6. The Accounts Settings field rules that describe what a preference does in other transaction code (E-ACC-STRUCT-414 to E-ACC-STRUCT-430) state the declared setting; enforcement was not traced into the consuming code.
7. No caller was found for the report type helper, the fiscal year date helper, the bank title lookup or the parent account search (E-ACC-STRUCT-080, E-ACC-STRUCT-160, E-ACC-STRUCT-055, E-ACC-STRUCT-437).
8. The server default for an empty Accounting Period table is read as failing with a runtime error (E-ACC-STRUCT-115). This was judged from the code and not executed; the browser normally fills the table first (E-ACC-STRUCT-119).
