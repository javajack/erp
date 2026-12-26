# General ledger, payment ledger, parties and deferred accounting

## Purpose and scope

This chapter describes ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. The numbered rules are the implementation reference. They distinguish the voucher that originated a posting from the voucher it settles. This distinction drives cancellation, reconciliation and the interpretation of almost every balance here.

Start with a sale for 100 and a receipt for 50. The receivable debit becomes a positive payment row for 100 against the sale itself. The receipt credits that account and contributes −50 against the sale. The invoice's payment-ledger balance is 50. A credit note can instead have its own negative self-reference. A journal can apply that credit to an invoice with opposite adjustments against the two documents. Follow the actual opposing fields before assuming a return reduces the original invoice. See E-ACC-GL-260 through E-ACC-GL-264 and E-ACC-GL-278 through E-ACC-GL-281.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| GL Entry | One account side of a voucher | Company, posting, transaction and due dates, fiscal year, debit and credit pairs in company, account, transaction and reporting currencies, rates, remarks | Account, typed party, source voucher and detail, opposing voucher, project, cost center, finance book and dimensions | `is_opening`, `is_advance`, `is_cancelled`. Hash name. E-ACC-GL-001 through E-ACC-GL-006, E-ACC-GL-382 through E-ACC-GL-386 |
| Payment Ledger Entry | Signed movement in a receivable or payable | Company and account amounts, currency, dates, classification, remarks | Source and opposing voucher pairs, detail, party, center, project, finance book and dimensions | `delinked` controls inclusion. Renameable. E-ACC-GL-007 through E-ACC-GL-010, E-ACC-GL-387 through E-ACC-GL-390 |
| Advance Payment Ledger Entry | Separate advance relationship generated alongside a payment row | Account amount, currency, optional employee base and rate | Source detail and original advance voucher | Submit, Adjustment or Cancel event and delinking. E-ACC-GL-263 through E-ACC-GL-268 |
| Party Account | Company-specific settlement preferences | Ordinary and advance accounts | Party or group and company | One mapping per company. E-ACC-GL-139 through E-ACC-GL-155 |
| Process Deferred Accounting | A recognition run | Company, type, optional account, posting date and service selection window | Invoice items and recognition GL rows or journals | Insertion and submission initiate work. Cancellation can reverse linked GL rows. E-ACC-GL-091 through E-ACC-GL-114 |
| Payment Schedule | Terms against an invoice | Due date, index, outstanding, paid and discounted amounts and base counterparts | Submitted invoice | Reconciliation can redistribute balances while retaining the term dates. E-ACC-GL-271 through E-ACC-GL-273 |

Both main ledger records are independent documents. Neither schema exposes normal submission or declares mandatory fields. Posting code invokes submission internally and the controllers enforce the business requirements. A GL detail identifier is read-only and remarks do not copy. Payment records include a project field outside the declared display order. Both sort newest creations first. Only the GL form hides a secondary action. The payment form has no active browser handler. Neither form implements a financial calculation.

Field-level facts a new schema should keep:

- GL Entry dates are posting, transaction and due date. It links account, party type and party, source and opposing voucher (both dynamic links), fiscal year, company, finance book, cost center and project. `is_opening` and `is_advance` default to No through the first-option rule, and `is_cancelled` defaults to unchecked (E-ACC-GL-382 through E-ACC-GL-385). The form groups these in sections (E-ACC-GL-386).
- Payment Ledger Entry carries a company amount and an account-currency amount, a `delinked` flag, and an account type that defaults to Receivable when nothing sets it (E-ACC-GL-388 through E-ACC-GL-390).
- Hash names combine a request marker, a time part and random text, cut to ten characters (E-ACC-GL-004, E-ACC-GL-392). GL Entry is hidden from linked-document discovery (E-ACC-GL-393). Each accounting dimension adds a custom link field to both ledgers (E-ACC-GL-394).
- Party defaulting and intercompany mapping treat documents as two families, sales and purchase (E-ACC-GL-391).

## Lifecycle and states

- **Creation.** A nonempty batch represents one voucher. Company, primary posting date and voucher type come from the first row in several checks. The posting service creates payment rows before saving GL rows. This order means a later GL rejection must unwind earlier writes in the same transaction. See E-ACC-GL-050 through E-ACC-GL-052 and E-ACC-GL-067 through E-ACC-GL-069.
- **Validation and update.** GL validation resolves a missing fiscal year, requires a center where appropriate and finally computes reporting amounts. The profit and loss cost center check still runs on reposts, though not on period closing vouchers. Ordinary vouchers then run the mandatory, center, opening, party and currency checks, which reposts and closing vouchers skip. On update they skip the account, dimension, balance, freeze and reference refresh sequence. Payment rows always check account company and classification. Repost skips their update checks, while delinking alone preserves the frozen-account check. Outstanding refresh is outside that guard. See E-ACC-GL-011 through E-ACC-GL-027.
- **Mutable cancellation.** Mark original GL rows cancelled and submit cancelled mirrors. Delink matching payment rows and submit excluded reversing rows. Full cancellation can target names or the whole source voucher. Partial cancellation also uses detail identity. Advance events have their own broader matching criteria. A single GL Entry can never be cancelled by itself, in either ledger mode (E-ACC-GL-022). Callers select originals by voucher type and name, and some lending and closing callers also pass an explicit date (E-ACC-GL-415 through E-ACC-GL-417). See E-ACC-GL-080 through E-ACC-GL-084 and E-ACC-GL-264 through E-ACC-GL-266.
- **Immutable cancellation.** Keep both original and mirror active. Reversal defaults to today, ignoring an unrelated request date. An explicit date passed to the reversal routine takes precedence. Immutable mode also blocks deletion of cancelled transactions. See E-ACC-GL-022, E-ACC-GL-080, E-ACC-GL-084, E-ACC-GL-264 and E-ACC-GL-313.
- **Amendment and deletion.** A new amended sales or purchase invoice starts in Draft. The closing and freeze gates apply to new postings. On trash, optional linked cleanup deletes generated exchange journals, payment, GL, stock and advance records under the separate predicates in E-ACC-GL-207 and E-ACC-GL-314. Reposting has a separate physical replacement path in E-ACC-GL-251.
- **Settlement state.** Refresh the target balance before status. Submitted invoices evaluate internal transfer, overdue, partly paid, unpaid, linked note, return, paid and submitted in order. On a discounted sale, a submitted Disbursed discounting adds “and Discounted” only to Unpaid, Partly Paid or Overdue. Settled alone does not qualify. On cancellation the status routines set a local variable, so an update writes the existing status attribute. Dunning review runs only for changed nonreturn sales balances. Linked payment changes can also refresh subscriptions. See E-ACC-GL-268 through E-ACC-GL-273, E-ACC-GL-297, E-ACC-GL-315 and E-ACC-GL-321 through E-ACC-GL-326.

## Main flows

### Build a transaction from a party

1. Resolve the invoice account and due date. Enforce party access and any company restriction. The public method forces access checks. Account selection normally tries party, group and company, then uses posting history to resolve currency conflicts, and the replacement account is looked up independently of the posting that supplied the currency (E-ACC-GL-142). Historical lookups use one live submitted row without a chronological sort. See E-ACC-GL-115 through E-ACC-GL-121 and E-ACC-GL-139 through E-ACC-GL-149.
2. Select billing, dispatch or shipping and company addresses. Fetch linked metadata and render with permission checks. For a named address check access unless bypassed, including the narrow exemption for company billing. A mapping needs no document access check and an empty input yields no display. Complete the chosen primary or billing contact, clearing stale fields if none qualifies. An Employee identified in the result supplies contact data instead. Resolve category, run regional enrichment and complete contact and master defaults. See E-ACC-GL-122 through E-ACC-GL-132, E-ACC-GL-317, E-ACC-GL-448 and E-ACC-GL-450.
3. Apply list permissions relevant to this transaction. A sole permitted list must be enabled and usable on the transaction side. Otherwise customer POS selection follows its own precedence. The ordinary path replaces a disallowed choice only when an applicable permission set and candidate both exist. See E-ACC-GL-133 through E-ACC-GL-138.
4. Select taxes and terms. The address source can override the party category. Use both supplied address slots as given if either is populated. Otherwise find linked defaults. Merge available geography before ranking tax rules by specificity and priority. A match can replace earlier template values. Explicit fallback only fills an absent template key. Cross-party mapping withholds selected party-derived fields. See E-ACC-GL-116, E-ACC-GL-119, E-ACC-GL-156 through E-ACC-GL-165 and E-ACC-GL-303.

The same resolution is entered from several places.

- Server document preparation fills only empty fields and then refreshes contact details (E-ACC-GL-424). Dunning, quotation mapping and a price report call it internally with narrower inputs (E-ACC-GL-425).
- The browser builds the request from the form, clears an invalid party when the date or company is missing, and resets the price list only when the party actually changes (E-ACC-GL-419 through E-ACC-GL-423).
- A changed address recalculates the tax category and then the template (E-ACC-GL-443, E-ACC-GL-445). Choosing a company default template also loads its rows (E-ACC-GL-423).
- Due dates are filled by server defaults and refreshed in the browser on a posting date change or delivery mapping (E-ACC-GL-441, E-ACC-GL-442). Choosing a customer on a Sales Invoice can also enrol it in a loyalty program (E-ACC-GL-421).
- Invoices, order mapping, journals, bank flows, payments, reconciliation forms, registers, linked parties, portal payments and ISD each choose between the ordinary and advance account in their own way (E-ACC-GL-427 through E-ACC-GL-436). Payment party lookup checks party access and company restriction first (E-ACC-GL-426). Currency checks then compare against the resolved account (E-ACC-GL-437).
- Shipment address lookup needs access to the named reference and gives nothing when several unflagged candidates exist (E-ACC-GL-446). The party overview returns nothing without the required roles and can fall back for the advance figure (E-ACC-GL-447).

### Post a voucher

1. Route cancellation to reversal immediately. Otherwise evaluate batch budget eligibility, append offsets for enabled dimensions whose values vary, check the accounting period and reject disabled leaf accounts. Which dimensions get offsets is decided before any offset row is created (E-ACC-GL-053). Legacy mode and closing vouchers skip the initial budget check. Reposting alone does not. The controller matches positive rounded increases against submitted budgets, locks qualifying Stop budgets and checks commitments and actual spending. The main-center and post-submission checks have separate gates. See E-ACC-GL-050 through E-ACC-GL-056 and E-ACC-GL-341 through E-ACC-GL-346.
2. Allocate centers except for closing vouchers. If merging is enabled, group on the complete identity in E-ACC-GL-062, combine all three monetary pairs and prune monetary zeros with the exchange journal exception. Normalize negative sides independently. Net positive sides only on request. Write both sides of all three pairs back even when no sign changes, filling missing amounts with zero. See E-ACC-GL-057 through E-ACC-GL-066 and E-ACC-GL-340.
3. Stop if empty and refuse a singleton. For a nonclosing batch project receivables and payables, inserting each advance record before its ordinary row. Payment creation precedes the final GL rounding correction. See E-ACC-GL-052 and E-ACC-GL-260 through E-ACC-GL-264.
4. Check work in progress for nonreposts. Measure the imbalance, apply any rounding adjustment and measure again. Check company freeze and closing boundaries. Check account dimension filters before creating each GL Entry, then submit it and run the applicable expense check. See E-ACC-GL-067 through E-ACC-GL-079 and E-ACC-GL-085 through E-ACC-GL-087.

Which batches arrive, and with which options, depends on the caller.

| Caller | Options | Rules |
|---|---|---|
| Sales and purchase invoices, discounting | Merging disabled. Outstanding update deferred for POS, write-off, loyalty or paid cases, then refreshed directly | E-ACC-GL-400, E-ACC-GL-482 |
| Journal and payment | Payments normalize once before the shared routine. Deferred journals skip outstanding updates. Payment advances form a separate map | E-ACC-GL-401 |
| Stock, capitalization, asset booking, repair | Repost flag only when submitted. Capitalization does not merge | E-ACC-GL-402 |
| Period closing | No merging and no payment rows. Large ledgers are queued | E-ACC-GL-403, E-ACC-GL-438 |
| Employee claims, gratuity, leave encashment | Default merging and outstanding updates | E-ACC-GL-404 |
| Loans and loan partner shares | Gated by the company loan accounting switch | E-ACC-GL-405, E-ACC-GL-406 |
| Indian tax documents | Distribution invoices do not merge. Advance GST reversals can recreate a missing payment row | E-ACC-GL-407, E-ACC-GL-481 |

Payment GL construction corrects a conversion rounding remainder directly, without the usual imbalance threshold, and then fills missing transaction currency and rate (E-ACC-GL-414).

Reversal callers differ too. Period closing reverses at the period end, synchronously or after commit for more than 5,000 rows (E-ACC-GL-439). Regional documents reverse by voucher or by payment reference detail (E-ACC-GL-416). Lending callers may forward the advance flag or pass today (E-ACC-GL-417).

### Reconcile and unlink

1. Group by payment or journal identity. Verify the submitted source and allocation limits, and collect populated active dimensions. A journal freshness query checks the selected row's identity and reference eligibility without comparing the selected amount. Payment checks distinguish exact child allocations from rounded unallocated parent amounts. See E-ACC-GL-191 through E-ACC-GL-197.
2. Split the journal line or append a submitted payment reference. Carry forward recognized advance references. For a partial journal allocation the remaining line absorbs company rounding. Refresh only matching allocated references when enabled. Existing exchange differences protect nondraft rows outside submission, even from a supplied journal rate. Recompute allocation, unallocated balance, deductions and difference. Payments and journals use different duplicate checks before generating exchange journals (E-ACC-GL-357, E-ACC-GL-372). With HRMS, reference refresh and employee document amounts follow their own rules (E-ACC-GL-455, E-ACC-GL-456). A reconciled sales or purchase return gets a separate exchange journal when the difference is nonzero (E-ACC-GL-485). See E-ACC-GL-198 through E-ACC-GL-204, E-ACC-GL-282 through E-ACC-GL-284, E-ACC-GL-350 through E-ACC-GL-357 and E-ACC-GL-371 through E-ACC-GL-372.
3. Save the group. For separate advance accounting post each eligible transfer. Persist a missing effective date on the reference, including during reversal. Round the payment-rate and reference-rate conversions separately at base paid precision before subtracting. Only nonadvance targets get this exchange difference. Otherwise replace ordinary and advance payment rows from the rebuilt GL map, suppressing immediate outstanding updates. Recompute only newly linked targets, including schedules. See E-ACC-GL-193, E-ACC-GL-268 through E-ACC-GL-273 and E-ACC-GL-318 through E-ACC-GL-320.
4. Cancelling a transaction first removes bank transaction links. Invoices also cancel their system-generated credit or debit note journals, and then, with the invoice unlink switch on, payment references are removed (E-ACC-GL-311). Unreconcile Payment first checks access and restores the current allocation details (E-ACC-GL-457), then handles exchange journals made for older returns, which it cancels only when the match is unambiguous (E-ACC-GL-458, E-ACC-GL-459). Cancel only matching system-generated Exchange Gain Or Loss journals with a submitted parent and matching submitted account row. Transaction cancellation does this before optional unlinking. Unreconcile Payment supplies a second reference after unlinking and restricts cancellation to two matching reference rows. Trash cleanup requires both statuses cancelled and linked deletion enabled. Order cancellation has a separate switch. Unlink journal children, then payment references. Restore a transferred request allocation to the original order before releasing the invoice allocation. Restore each removed allocation just for its reversal, then zero it. Only separate advances to sales or purchase invoices, journals or payments generate reversal rows. Delete stored zero allocations on existing payments. A negative sum of remaining allocations fails the direction check only for a Customer receipt. Only nontransferred rows restore Payment Request balances and statuses under E-ACC-GL-358. After a successful cleanup, a retained payment has its advance ledger rows physically replaced (E-ACC-GL-461). Cancelling an employee advance unlinks it only if the HR setting allows (E-ACC-GL-460). See E-ACC-GL-205 through E-ACC-GL-217, E-ACC-GL-311 through E-ACC-GL-312, E-ACC-GL-478 and E-ACC-GL-483.
5. Clear GL opposing references, point linked payment records back to themselves and delink matching advances. Finally delete matching invoice advance children. An omitted payment name broadens ledger selection but compares against null in the advance-child cleanup. See E-ACC-GL-218 through E-ACC-GL-221.

### Offer invoices and returns for reconciliation

1. The request checks its limits, fetches payments including qualifying returns, then queries invoices on the chosen account and any default advance account (E-ACC-GL-490, E-ACC-GL-464).
2. An explicit voucher list removes the invoice limit. Customer and supplier return numbers are dropped from positive results before the remaining limit applies (E-ACC-GL-464).
3. Returns with a negative balance are offered as payments (E-ACC-GL-484).
4. Payment Entry has its own lookup. It skips Member parties, returns nothing for a held supplier, and filters by vouchers the user can read (E-ACC-GL-463, E-ACC-GL-491).

### Refresh the settlement target

1. Require both target identifiers. Registered advances return immediately after recomputation. Orders take the absolute linked advance sum and compare it with submitted request payments, using the larger amount after any required conversion. HRMS registers separate handlers for Leave Encashment, Gratuity and Employee Advance. See E-ACC-GL-267, E-ACC-GL-268, E-ACC-GL-369, E-ACC-GL-370 and E-ACC-GL-378 through E-ACC-GL-381.
2. For Sales Invoice, Purchase Invoice or Fees require both party fields and restrict by account when supplied. No rows means no update. Save the prior balance, then write the first rounded account-currency residual in memory and storage even when unchanged. Synchronize schedules only on request, then review dunnings, update status and notify. See E-ACC-GL-269 through E-ACC-GL-273. Reconciliation refreshes every opposing voucher and asks for schedule synchronization (E-ACC-GL-483). Invoices that deferred their balance update refresh directly after posting (E-ACC-GL-482).
3. For a changed nonreturn sale, expand through submitted Overdue Payment rows sharing schedule identifiers. A decrease selects submitted Unresolved notices and an increase selects submitted Resolved ones. Recalculate unpaid installments, preserve manual waivers without successors when nothing is overdue and check uncovered charges against settled successors. Write changed status and successor together and notify. See E-ACC-GL-324, E-ACC-GL-325 and E-ACC-GL-375 through E-ACC-GL-377.
4. The GL update takes a separate path for nonreceivable and nonpayable accounts outside reposts, period closing and exchange journals. It needs an eligible numbered reference, outstanding updates enabled and no depreciation reversal. Aggregate account-currency movements including cancelled rows, omitting Invoice Discounting. A journal adds its own unreferenced balance and normalizes the sign. Only invoice and Fees targets receive balance and status writes here. See E-ACC-GL-046 through E-ACC-GL-048.

### Recognize deferred amounts

1. The process first checks date order, fiscal year coverage and the account company (E-ACC-GL-395). Income selects sales and other process types select purchases. Choose distinct parents through positive submitted deferred items overlapping the window. An optional company restricts the parent. An optional account restricts the item’s deferred revenue or expense account. Once selected, the invoice loop examines all enabled items. The lower selection date does not truncate catch-up periods. See E-ACC-GL-091 through E-ACC-GL-093 and E-ACC-GL-103.
2. Lock the original sale before recognizing retained value. Deduct only submitted returns with evidence of a live deferred posting on the corresponding return detail. Floor each remaining net at zero on a copy. A credit note cannot be cancelled while affected original items have nonzero recognized or reserved amounts. See E-ACC-GL-099 through E-ACC-GL-103.
3. Start one day after the last eligible GL or journal posting, or at service start. A cursor overrides history. Use month end, checking service end before service stop, then cap at the run cutoff. The final flag is computed before capping. Draft journals count in dates and reservations. Unmatched items start at zero in both currencies. Missing boundaries end that item before currency lookup. An omitted cutoff defaults to yesterday for selection but today for deciding whether to repeat. See E-ACC-GL-097 through E-ACC-GL-100.
4. Use the item expense account before income to resolve a single currency, even on sales. Compute the share. Skip zero account amounts or amounts rounding to zero in company precision. Shift frozen periods to the month end containing the first unfrozen day. For skipped or shifted periods advance the cursor by the original period end. A normal posting uses stored history on the next iteration. See E-ACC-GL-104 through E-ACC-GL-110.
5. Post directly or save a deferred journal, submitting it only under the applicable flag. Both routes carry the invoice item and process. Direct rows also use the customer or supplier as opposing text. Sales use the invoice project and purchases the item project. A failed callback rolls back to its savepoint, restores messages and saving state, discards new commit work and pending notifications, and executes newly registered rollback callbacks in order. Stop that item's loop, log the invoice and continue other items. Successful postings commit outside tests. See E-ACC-GL-111 through E-ACC-GL-114 and E-ACC-GL-309 through E-ACC-GL-310. The per-item branches are detailed in E-ACC-GL-327 through E-ACC-GL-339.
6. A credit note on a deferred sale chooses deferred revenue or income line by line from what was already booked (E-ACC-GL-396).
7. Deferred journal drafts derive opposing text from the invoice party, and every save recalculates both amount sides from the account currency and row rate, so foreign accounts need the multi-currency switch (E-ACC-GL-408, E-ACC-GL-409).
8. Cancelling a process reverses direct entries only. The framework then checks document links, ignoring GL Entry alone, and deferred journals keep a link back to the process (E-ACC-GL-399).

In the browser, the stop date is cleared when outside the service interval (E-ACC-GL-410). The manual process form presets a one-month window and filters accounts (E-ACC-GL-411), and refuses a manual run while automation is on (E-ACC-GL-412).

## Calculations

| Quantity | Implementation | Rules |
|---|---|---|
| Field precision | A truthy field override wins. Currency precision includes an explicit zero. Otherwise resolve format decimals. Null returns zero before method validation. Numeric conversion strips commas and rounds only with a supplied precision, coerced to an integer with zero fallback. An unknown rounding method raises an error. Legacy half ties at nonzero precision go toward positive infinity. | E-ACC-GL-224, E-ACC-GL-298 through E-ACC-GL-302 |
| Center share | For each monetary field multiply the original by cumulative percent divided by 100, round and subtract the previous rounded cumulative target. Round the increment again. Use company precision also for account amounts and transaction precision for the transaction pair. | E-ACC-GL-058 through E-ACC-GL-061 |
| Imbalance | Overwrite company sides at company precision and transaction sides at each row’s transaction precision with company fallback. Round the two net sums at company and maximum transaction precision respectively. Leave account amounts unchanged. At precision p use a unit of 10 to the power −p. Journal and payment allowance is five units, other vouchers allow 0.5 company units. Correct from one unit through the allowance, inclusive. A transaction-only discrepancy does not trigger correction. | E-ACC-GL-071 through E-ACC-GL-078 |
| Reporting amounts | Multiply each company side by the rate for transaction date or posting date. Prefer direct then inverse stored rates. Enabled exchange settings allow pegging and provider fallback. A falsy rate blocks posting. Store the rate and multiply without explicit amount rounding. Without reporting currency leave the row alone. | E-ACC-GL-021, E-ACC-GL-305 through E-ACC-GL-308 |
| Due date | Start at bill date or posting date. Each term transforms the current date and retains the later of that result and the previous running date. Multiple terms can compound. | E-ACC-GL-156 through E-ACC-GL-160 |
| Daily recognition | Multiply each net amount by inclusive booking days divided by inclusive service days. Round at the corresponding net precision. | E-ACC-GL-105 |
| Monthly recognition | Multiply months touched by elapsed service days divided by elapsed whole-month boundary days. Round to one decimal. Divide net by that count, round and cap at unbooked net. For partial months multiply by the elapsed boundary fraction rounded to one decimal. Elapsed differences exclude the additional day used in daily booking. | E-ACC-GL-106, E-ACC-GL-337 |
| Final recognition | Round retained net less recognized and reserved amounts in each currency. When account and company currencies agree use base for both. | E-ACC-GL-099 through E-ACC-GL-100, E-ACC-GL-108 |
| Payment schedule | For submitted nonreturns with terms, divide outstanding by the numeric rate or one when currencies differ. Round the sum of term balances less target at invoice outstanding precision. Apply earliest due date then lowest index first. Reverse both keys to restore paid amounts before discounts. Round each converted change at term base outstanding precision. Only paid movements alter base paid. Write without modifying the timestamp and round the remaining difference again. | E-ACC-GL-271 through E-ACC-GL-273 |
| Open balance | Sum signed settlement movements by opposing voucher and party. Paid equals originating amount less opposing balance. Round the first result at the target outstanding field precision before persistence. Nonsettlement GL references use a different aggregation. | E-ACC-GL-046 through E-ACC-GL-048, E-ACC-GL-269, E-ACC-GL-278 through E-ACC-GL-280 |
| Payment allocation totals | Equal account currencies set received equal to paid. Sum allocations and their bases, take absolute values and round each. Ordinary rows compute exchange difference as the payment-rate product less the reference-rate product. | E-ACC-GL-353, E-ACC-GL-319 |
| Unallocated amount and difference | Available base is paid or received plus or minus nonexchange deductions, less allocations and included taxes, floored at zero and converted. The difference subtracts deductions, adds the rounding adjustment and rounds. One exchange deduction row is rebuilt. | E-ACC-GL-354 through E-ACC-GL-356 |
| Reference amounts | Totals, outstanding and rate come from the target type. Journals use payment ledger sums. Employee documents have their own formulas. | E-ACC-GL-351, E-ACC-GL-352, E-ACC-GL-456 |
| Separate advance conversion | Allocation times the payment rate, rounded at base paid precision, with transaction amount derived from the transaction rate when currencies differ. | E-ACC-GL-319, E-ACC-GL-320 |
| Invoice status threshold | Overdue needs a positive rounded outstanding and a passed due date or past-due terms exceeding what has been paid. | E-ACC-GL-321, E-ACC-GL-322 |
| Order advances | Absolute advance ledger sum, compared with submitted payment requests. Status compares against the rounded or grand total. | E-ACC-GL-369, E-ACC-GL-370 |
| Employee settlements | Leave encashment, gratuity and employee advance paid, returned and pending amounts, each with limit checks. | E-ACC-GL-378 through E-ACC-GL-381 |
| Budget check | Proposed debit less credit plus actual, ordered and requested amounts against annual and accumulated monthly limits. Excess is rounded at budget precision. | E-ACC-GL-341 through E-ACC-GL-346, E-ACC-GL-418 |
| Exchange rate | Stored direct then reciprocal rate within the allowed age, then pegged rates, then an external provider cached for six hours. | E-ACC-GL-305 through E-ACC-GL-308 |
| Revaluation | Old base divided by foreign balance gives the current rate. Gain is new base less old base. Zero-balance accounts are handled separately. | E-ACC-GL-363 through E-ACC-GL-368 |
| Dunning resolution | Current unpaid overdue amounts and uncovered charges decide resolved or unresolved, with a later dunning able to settle an earlier one. | E-ACC-GL-375 through E-ACC-GL-377 |

## Ledger postings

| Event | Debit or positive contribution | Credit or negative contribution | Basis and cancellation | Rules |
|---|---|---|---|---|
| Voucher | Supplied debit accounts | Supplied credit accounts | Preserve independent company, account and transaction amounts. Reverse by exchanging each pair. | E-ACC-GL-068, E-ACC-GL-084 |
| Dimension offset | Offset account for original credit | Offset account for original debit | Equal opposite share per qualifying dimension. Account amounts use company shares. Reverse with voucher. | E-ACC-GL-054 |
| Rounding | Selected account for excess credit | Selected account for excess debit | Company and account sides share magnitude. Transaction difference has its own sign. Require the ordinary account or expense fallback and the resolved center before switching to the opening account. A populated voucher center overrides the company rounding center unless company defaults are forced. | E-ACC-GL-074 through E-ACC-GL-079 |
| Payment movement | Receivable debit or payable credit | Receivable credit or payable debit | Both currency nets change sign on cancellation. Mutable records are excluded, immutable records offset. | E-ACC-GL-261 through E-ACC-GL-266 |
| Separate advance | Party account on sales, reference account on purchases | Reference account on sales, party account on purchases | Payment and journal targets have their own direction tests. Apply the payment rate, preserving the reference amount. Partial reversal selects the detail. | E-ACC-GL-318 through E-ACC-GL-320 |
| Sales recognition | Deferred revenue | Income | Base and account share. Direct rows reference the process, journal lines reference the invoice item. | E-ACC-GL-104, E-ACC-GL-111 through E-ACC-GL-113 |
| Purchase recognition | Expense | Deferred expense | Same recognition basis. Direct process cancellation reverses linked rows. | E-ACC-GL-104, E-ACC-GL-111 through E-ACC-GL-113 |
| Exchange difference | Caller-selected party or exchange account | Other account | Equal absolute company amounts. Account sides start at zero. Generated journals can be cancelled then deleted. | E-ACC-GL-205 through E-ACC-GL-207, E-ACC-GL-282 through E-ACC-GL-284 |
| Revaluation | Positive foreign balance at new rate and negative at current rate | Negative foreign balance at new rate and positive at current rate | Offset the recalculated company difference against unrealized gain or loss. A separate zero-balance journal reverses the remaining currency side. Only submitted journals post. | E-ACC-GL-363 through E-ACC-GL-368 |
| Stock adjustment proposal | Warehouse for nonnegative, adjustment for negative | Adjustment for nonnegative, warehouse for negative | Absolute account amount. The helper returns an unsaved proposal. | E-ACC-GL-254 |
| Payment rounding correction | Rounding account for excess credit | Rounding account for excess debit | Applied directly to payment rows. A negative remainder is suppressed when allocation exceeds the balance. | E-ACC-GL-414 |
| Invoice recognition return lines | Deferred revenue for lines already recognized or never booked on the same account | Original return credit side | Other return lines use income. | E-ACC-GL-396 |
| Loan partner share | Income or the tax head | Partner payable | Item code percentage of item and linked tax amounts. | E-ACC-GL-406 |
| Asset booking | Fixed asset | Capital work in progress | Purchase amount dated when available for use. Only for an asset that passes the booking eligibility check (not already booked, purchase and work-in-progress postings allow it). | E-ACC-GL-402 |
| Return exchange difference | Customer for a positive difference, offset for negative | Offset for a positive difference, customer for negative | For other parties the party side is reversed. | E-ACC-GL-485 |
| Expense claim advance difference | Offset for a positive total, employee payable for negative | Employee payable for a positive total, offset for negative | Accumulated running difference across advances. | E-ACC-GL-486 |
| Periodic stock journal | Stock for a positive difference, difference account for negative | The other side | Absolute account-currency amounts per stock account. | E-ACC-GL-476 |
| Stock valuation repost | Regenerated voucher lines | Regenerated voucher lines | GL and payment rows are deleted and rebuilt only when the comparison differs. | E-ACC-GL-251, E-ACC-GL-473, E-ACC-GL-480 |

Which ledger tables a repost or reconciliation clears differs by source (E-ACC-GL-474).

## Validations by document

- **GL Entry.** Require account, voucher type and number, company, any required party pair, and a nonzero rounded side except on exchange journals. Reject opening profit or loss, wrong-company centers, center groups, and incompatible currencies. Require a reporting rate if configured. Check account ownership, group and inactive status, applicable mandatory dimensions and allowed values. Enforce the required running sign across live rows and the frozen account role, except during advance adjustments. See E-ACC-GL-012 through E-ACC-GL-022, E-ACC-GL-028 through E-ACC-GL-035 and E-ACC-GL-044 through E-ACC-GL-045.
- **Payment Ledger Entry.** Check account company and type even on repost. For ordinary linked updates enforce account, report-type dimension, filter membership and balance constraints. For both ledgers group enabled filters by dimension and account. Keep the first mode and mandatory flag and collect populated values. Missing mandatory values fail first. Empty optional fields bypass membership, but an empty Allow list rejects every populated value. See E-ACC-GL-024 through E-ACC-GL-027 and E-ACC-GL-036 through E-ACC-GL-045.
- **Posting batch.** The first matching closed period controls the role exception. The company freeze date is inclusive and bars Administrator even with the role. Advance adjustment bypasses that freeze. Any submitted closing voucher blocks opening. Existing closing periods block posting through their latest end date. Reversal checks the original accounting period separately from the reversal date. See E-ACC-GL-055 through E-ACC-GL-056 and E-ACC-GL-080 through E-ACC-GL-087.
- **Journal Entry and Payment Entry.** A global work-in-progress restriction can block journal accounts. Check freshness, negative allocations, rounded ceilings and rounded reference remainders before changing references. Refuse a foreign exchange offset in the wrong currency. See E-ACC-GL-070, E-ACC-GL-194 through E-ACC-GL-202 and E-ACC-GL-282 through E-ACC-GL-283. A manual journal on a stock account is refused when the account balance already equals the stock value under perpetual inventory, except for reverse depreciation and periodic accounting entries (E-ACC-GL-475). The periodic stock helper needs a difference account and, unless all accounts are requested, one stock account (E-ACC-GL-476).
- **Party masters.** Enforce unique companies, active leaf accounts, matching company and classification, billing currency and consistent prior GL currency. A merge checks both parties company by company. For postings, disabled customers and suppliers block use, frozen parties need the configured role and inactive employees generate an alert. Reposts and closing vouchers skip party validation. Cancelled rows skip registry and classification checks. A live reversal skips registry validation but a complete party pair still requires an unclassified, Receivable, Payable or Equity account. See E-ACC-GL-148 through E-ACC-GL-155 and E-ACC-GL-166 through E-ACC-GL-170.
- **Invoices.** Enforce the date lower bound and template ceiling. A credit controller gets a warning for excess days. Deferred stop dates must be within the service interval. Replacing an existing date is forbidden, while clearing it passes this particular test. See E-ACC-GL-088 through E-ACC-GL-090, E-ACC-GL-101 and E-ACC-GL-159 through E-ACC-GL-160.
- **Process Deferred Accounting.** Refuse reversed dates, dates outside any fiscal year and an account of another company (E-ACC-GL-395). The browser also refuses a manual run while automation is enabled (E-ACC-GL-412).
- **Revaluation and Subscription.** The rounding allowance must be at least zero and below one, and rows with no gain are removed before submission (E-ACC-GL-365). Saving a subscription after a payment refresh still enforces one billing interval, date conditions and currency agreement (E-ACC-GL-488).
- **Company-level lookups.** Reading a company default needs company access, and the stock adjustment account lookup has its own checks (E-ACC-GL-222, E-ACC-GL-462). Unreconciliation needs write access to the source (E-ACC-GL-457).
- **Account and Cost Center.** Account creation explicitly checks create access and discards a permission bypass. Tree callers force their respective types before deriving parent fields and require the root key. A Cost Center parent equal to the company receives its abbreviation suffix. Cost center renaming requires write access and a unique supplied number in scope. Trim title and number and suffix the company abbreviation. See E-ACC-GL-189 through E-ACC-GL-190, E-ACC-GL-238 through E-ACC-GL-240 and E-ACC-GL-316.

## Configuration switches

| Setting | Effect | Rule IDs |
|---|---|---|
| Accounts Settings `enable_immutable_ledger` | Retain live reversals, bypass GL link validation and protect cancelled transactions from deletion. | E-ACC-GL-068, E-ACC-GL-080 through E-ACC-GL-084, E-ACC-GL-264, E-ACC-GL-313 |
| Accounts Settings `use_legacy_budget_controller` | Off by default. Skip the initial batch controller when enabled. Other calls still occur at their respective points. | E-ACC-GL-051, E-ACC-GL-059, E-ACC-GL-069 |
| Company `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Set date cutoff and role for frozen dates, accounts and parties. Deferred bookings shift beyond the cutoff. | E-ACC-GL-045, E-ACC-GL-085, E-ACC-GL-109, E-ACC-GL-167 |
| Account `freeze_account`, `balance_must_be` | Restrict updates or require a debit or credit sign. | E-ACC-GL-044, E-ACC-GL-045 |
| Accounting Period `exempted_role` and closed document rows | Control period and voucher-specific blocking. | E-ACC-GL-056 |
| Accounting Dimension Detail `mandatory_for_pl`, `mandatory_for_bs`, `default_dimension`, `automatically_post_balancing_accounting_entry`, `offsetting_account` | Require values, provide rounding defaults or create offsets. | E-ACC-GL-031, E-ACC-GL-032, E-ACC-GL-039, E-ACC-GL-040, E-ACC-GL-053, E-ACC-GL-079 |
| Accounting Dimension Filter `allow_or_restrict` and applicable account `is_mandatory` | Set value membership policy independently of presence. | E-ACC-GL-033 through E-ACC-GL-035, E-ACC-GL-041 through E-ACC-GL-043 |
| Asset Category `enable_cwip_accounting` | Any enabled category triggers the journal restriction. | E-ACC-GL-070 |
| Company `round_off_account`, `default_expense_account`, `round_off_cost_center`, `round_off_for_opening` | Choose the ordinary and opening accounts and fallback center. | E-ACC-GL-074 through E-ACC-GL-076 |
| Company `default_currency`, `reporting_currency`, `default_finance_book` | Establish base currency, optional reporting conversion and optional book inclusion. | E-ACC-GL-020, E-ACC-GL-021, E-ACC-GL-185, E-ACC-GL-234 |
| Accounts Settings `allow_stale`, `stale_days`, `allow_pegged_currencies_exchange_rates` and Currency Exchange Settings `disabled` | Control stored-rate age and whether peg and provider fallbacks run. | E-ACC-GL-305 through E-ACC-GL-308 |
| Currency `fraction_units`, system `currency_precision`, `number_format`, `float_precision`, `rounding_method`, `use_number_format_from_currency` | Select zero thresholds, decimal precision and rounding semantics. | E-ACC-GL-224, E-ACC-GL-225, E-ACC-GL-298 through E-ACC-GL-302 |
| Accounts Settings `automatically_process_deferred_accounting_entry`, `book_deferred_entries_based_on`, `book_deferred_entries_via_journal_entry`, `submit_journal_entries` | Monthly processing defaults on, recognition defaults to Days and both journal switches default off. | E-ACC-GL-094, E-ACC-GL-105 through E-ACC-GL-113 |
| Company `default_receivable_account`, `default_payable_account`, `default_advance_received_account`, `default_advance_paid_account` | Supply settlement and advance accounts after more specific settings. | E-ACC-GL-141 through E-ACC-GL-144 |
| Party, group and Company `payment_terms`, Accounts Settings `credit_controller` | Determine maturity and who may exceed it. | E-ACC-GL-156 through E-ACC-GL-160 |
| Accounts Settings `determine_address_tax_category_from`, POS Profile `tax_category`, `taxes_and_charges`, `selling_price_list`, `currency` | Control address precedence and transaction defaults. | E-ACC-GL-116 through E-ACC-GL-119, E-ACC-GL-136, E-ACC-GL-161 through E-ACC-GL-162 |
| Company `reconciliation_takes_effect_on`, Payment Entry `book_advance_payments_in_separate_party_account` | Select effective date and whether to post a transfer for each reference. The default Oldest Of Invoice Or Advance option keeps the later date. | E-ACC-GL-193, E-ACC-GL-204, E-ACC-GL-318 through E-ACC-GL-320 |
| Accounts Settings `enable_common_party_accounting`, `unlink_payment_on_cancellation_of_invoice`, `unlink_advance_payment_on_cancelation_of_order`, `delete_linked_ledger_entries` | The two unlink switches default on. Common-party accounting and deletion of linked ledgers default off. | E-ACC-GL-208, E-ACC-GL-311 through E-ACC-GL-314 |
| Company `auto_exchange_rate_revaluation`, `auto_err_frequency`, `submit_err_jv` | Select frequency and journal submission. Both automatic revaluation and automatic journal submission default off. | E-ACC-GL-256 through E-ACC-GL-259 |
| Ledger Health Monitor `enable_health_monitor`, `monitor_for_last_x_days`, `companies`, `debit_credit_mismatch`, `general_and_payment_ledger_mismatch` | Monitoring and both checks default off. The default lookback is 60 days. | E-ACC-GL-286 through E-ACC-GL-289 |
| Accounts Settings `auto_reconcile_payments`, `auto_reconciliation_job_trigger`, `reconciliation_queue_size` | Automation defaults off. The job defaults to every 15 minutes with five distinct filter combinations per run. | E-ACC-GL-293, E-ACC-GL-294, E-ACC-GL-373, E-ACC-GL-374 |
| System Settings `apply_strict_user_permissions` | Off by default. When enabled, disallow the empty-link alternative inside generated permission predicates. | E-ACC-GL-295, E-ACC-GL-296 |
| Global Defaults `default_company`, `use_posting_datetime_for_naming_documents` | Supply gateway company and enable document dates for calendar series. | E-ACC-GL-236, E-ACC-GL-243 |
| Subscription Settings `grace_period`, `cancel_after_grace` | Determine when grace ends and whether unresolved expiry cancels the subscription. | E-ACC-GL-326 |
| Accounts Settings `merge_similar_account_heads` | Off by default. Controls merging in journal and payment posting. | E-ACC-GL-057, E-ACC-GL-112, E-ACC-GL-401 |
| Accounts Settings `use_legacy_controller_for_pcv` | On by default. Chooses direct closing posting and reversal over process documents. | E-ACC-GL-403, E-ACC-GL-438, E-ACC-GL-439 |
| Accounts Settings `show_balance_in_coa` | On by default. Shows balances in the Account tree. | E-ACC-GL-467 |
| Accounts Settings `automatically_fetch_payment_terms`, `over_billing_allowance`, `allow_multi_currency_invoices_against_single_party_account` | Affect invoice terms, order cutoffs and party currency checks. | E-ACC-GL-442, E-ACC-GL-430, E-ACC-GL-437 |
| Company `book_advance_payments_in_separate_party_account` | Select the advance account automatically on eligible payments. | E-ACC-GL-431 |
| Company `unrealized_exchange_gain_loss_account`, `exchange_gain_loss_account`, `exception_budget_approver_role` | Supply revaluation and exchange offsets and the budget override role. | E-ACC-GL-366, E-ACC-GL-367, E-ACC-GL-486, E-ACC-GL-344 |
| Company `enable_perpetual_inventory`, `enable_item_wise_inventory_account`, `enable_provisional_accounting_for_non_stock_items`, `default_inventory_account` | Gate stock reposting and choose inventory accounts. | E-ACC-GL-471 through E-ACC-GL-473, E-ACC-GL-362 |
| Company `enable_loan_accounting`, `loan_gl_consolidation`, Loan Partner `enable_partner_accounting` | Gate loan and partner postings. | E-ACC-GL-405, E-ACC-GL-406 |
| Stock Reposting Settings `enable_separate_reposting_for_gl`, `notify_reposting_error_to_role` | Split accounting reposts into separate documents and choose error recipients. | E-ACC-GL-471, E-ACC-GL-479 |
| HR Settings `unlink_payment_on_cancellation_of_employee_advance` | Off by default. Unlinks payments from a cancelled employee advance. | E-ACC-GL-460 |
| GST Settings `gst_accounts` | Entries on these accounts require a company GSTIN in India. | E-ACC-GL-398 |
| Repost Accounting Ledger `delete_cancelled_entries` | Delete all rows of an eligible voucher when reposting. | E-ACC-GL-474 |

## Scheduled and background work

| Trigger | Action | Rule IDs |
|---|---|---|
| `daily_maintenance` | `auto_create_exchange_rate_revaluation_daily` enqueues each eligible Daily company on the long queue. `run_ledger_health_checks` runs the enabled reports over the configured interval. | E-ACC-GL-256, E-ACC-GL-286 through E-ACC-GL-292 |
| `weekly` | `auto_create_exchange_rate_revaluation_weekly` queues Weekly companies. | E-ACC-GL-257 |
| `monthly_long` | `process_deferred_accounting` attempts income then expense per company. Each attempt has a savepoint. Failures roll back to it in tests or roll back the current transaction otherwise. Log and continue, committing after each attempt outside tests. `auto_create_exchange_rate_revaluation_monthly` queues Monthly companies. | E-ACC-GL-094 through E-ACC-GL-096, E-ACC-GL-258 |
| Long queue | `create_err_and_its_journals` creates today's revaluation with zero loss allowance. No accounts means no save. Submit populated revaluations. Save the zero-balance journal before the ordinary journal when each qualifies. Optional submission takes the ordinary journal first. | E-ACC-GL-259, E-ACC-GL-363 through E-ACC-GL-368 |
| Settings-driven cron | `sync_auto_reconcile_config` locks scheduler registration, reuses or creates the event and upserts a running, logged job. A changed interval must be 1–59 minutes. Passing a falsy argument reads settings before the 15-minute fallback. Omitting the argument selects 15 directly. The worker rechecks enablement, selects the newest submitted queued document per filter combination and marks each selected document Running before checking for an active job. | E-ACC-GL-293, E-ACC-GL-294 |
| Stock valuation repost | Resume a saved ordering and index where available. Missing or corrupt referenced checkpoints require restart. Process chunks of 100. Commit progress outside tests. Stock processing invokes this directly. | E-ACC-GL-245 through E-ACC-GL-251, E-ACC-GL-359 through E-ACC-GL-362, E-ACC-GL-470 through E-ACC-GL-474, E-ACC-GL-479, E-ACC-GL-480 |
| Reconciliation job start | Requires write access, automation on and an active scheduler. Queued or paused documents become Running and work is queued unless a matching job exists. Selection keeps the newest document per filter combination up to the queue size. | E-ACC-GL-373, E-ACC-GL-374 |
| Repost Payment Ledger submission or retry | Queues a job that rebuilds both payment ledgers for each listed voucher and marks the request Completed. | E-ACC-GL-489 |
| Period closing posting and reversal | Posting queues above 100,000 estimated rows with an 1,800 second timeout. Reversal queues above 5,000 rows on the long queue. | E-ACC-GL-403, E-ACC-GL-438, E-ACC-GL-439 |

Two other ERPNext hook registrations point into this package. `payment_gateway_enabled` invokes `create_payment_gateway_account`. It looks for translated then original account names, attempts bank setup, and deduplicates the default gateway mapping by gateway and currency. See E-ACC-GL-236 and E-ACC-GL-237.

The naming series hook maps `FY`, `TFY`, `ABBR`, `MM`, `DD`, `YY`, `YYYY`, `JJJ` and `WW` to `parse_naming_series_variable`. Fiscal variables use posting date then transaction date then today. Calendar variables can follow Batch or Serial No references. January and December have year-boundary week corrections. See E-ACC-GL-241 through E-ACC-GL-243. The ERPNext hook inventory contains no direct document-event registration for the subscription helper. The payment controller invokes invoice refresh separately under E-ACC-GL-315.

## Callable methods

The public methods below use module names relative to `erpnext.accounts`. A public method's own authorization checks still apply. Internal posting and query services are described in the flows and reports.

| Method | Purpose | Rule IDs |
|---|---|---|
| `party.get_party_details` | Build account, date, party, address, contact, tax, price, currency, team and term defaults. | E-ACC-GL-115 through E-ACC-GL-138 |
| `party.get_party_account` | Return a permitted account or optionally a list including an advance account. | E-ACC-GL-139 through E-ACC-GL-147 |
| `party.get_due_date` | Compute maturity from bill or posting date and supplied or default terms. | E-ACC-GL-156 through E-ACC-GL-158 |
| `party.get_payment_terms_template` | Resolve master, group and company terms. | E-ACC-GL-157 |
| `party.get_address_tax_category` | Apply the chosen address category and party or profile fallback. | E-ACC-GL-161, E-ACC-GL-162 |
| `party.set_taxes` | Build party, geography, category and side arguments and select a tax template. | E-ACC-GL-163 through E-ACC-GL-165 |
| `utils.get_fiscal_year` | Resolve the first company-specific or unrestricted match, optionally truncating year tokens. | E-ACC-GL-176 through E-ACC-GL-181 |
| `utils.get_fiscal_year_filter_field` | Build year options carrying both date boundaries. | E-ACC-GL-177 |
| `utils.add_ac` | Force Account as the type and insert a normalized tree node. | E-ACC-GL-189, E-ACC-GL-316, E-ACC-GL-189 |
| `utils.add_cc` | Insert a cost center node, resolving the company parent. | E-ACC-GL-190, E-ACC-GL-316 |
| `utils.get_company_default` | Read an authorized company field and optionally allow empty values. | E-ACC-GL-222 |
| `utils.get_companies` | List visible companies by name. | E-ACC-GL-230 |
| `utils.get_children` | Get authorized tree roots or children with classification and optional disabled indicators. | E-ACC-GL-231, E-ACC-GL-232 |
| `utils.get_account_balances` | Enrich a supplied list with individual ledger balances in relevant currencies. | E-ACC-GL-233 |
| `utils.get_account_balances_coa` | Aggregate permitted ledger amounts across the company chart. | E-ACC-GL-234, E-ACC-GL-235 |
| `utils.update_cost_center` | Check write access, change number and title, and rename or merge. | E-ACC-GL-238 through E-ACC-GL-240 |
| `utils.get_coa` | Preview chart definition children under the selected parent. The setup wizard filters by display value. | E-ACC-GL-244, E-ACC-GL-469 |

Public methods outside those modules that reach this package:

| Method | Purpose | Rule IDs |
|---|---|---|
| `controllers.accounts_controller.get_default_taxes_and_charges` | Load the company default tax template and rows. | E-ACC-GL-423 |
| `payment_entry.get_party_details` | Check party access and return the payment account. | E-ACC-GL-426 |
| `payment_entry.get_outstanding_reference_documents` | List invoices and orders a payment can settle. | E-ACC-GL-463, E-ACC-GL-491 |
| `PaymentReconciliation.get_unreconciled_entries` | Fill the reconciliation tables. | E-ACC-GL-464, E-ACC-GL-490 |
| `payment_request.make_payment_request` | Choose the party account and currency for a request. | E-ACC-GL-435 |
| `process_payment_reconciliation.trigger_job_for_doc` | Start or resume queued reconciliation. | E-ACC-GL-374 |
| `repost_payment_ledger.execute_repost_payment_ledger`, `start_payment_ledger_repost` | Queue or retry a payment ledger rebuild. | E-ACC-GL-489 |
| `shipment.get_address_name` | Pick a shipping address for a shipment. | E-ACC-GL-446 |
| India Compliance `get_party_contact_details` | Return a supplier contact for purchase reconciliation email. | E-ACC-GL-449 |

The fiscal year lookup is also used widely across the application, including sign-in startup, the desk helper, date filters and email digests (E-ACC-GL-451, E-ACC-GL-452, E-ACC-GL-454). The company and tree endpoints return unpaged lists (E-ACC-GL-465), and the two balance endpoints treat caller rows and dates differently (E-ACC-GL-233, E-ACC-GL-234). Forms submit cost center renames through a dialog (E-ACC-GL-468).

## India-specific behaviour

The core address callback supplies no regional values. The company determines the country and the last installed override wins. India Compliance handles Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. The company needs a GSTIN or Indian registration. When a party address is absent, available party GST data can still change the response. Recalculate place of supply and default supplier reverse charge only on purchases lacking that key. See E-ACC-GL-126, E-ACC-GL-127, E-ACC-GL-347 and E-ACC-GL-348.

A manual out-of-scope reason other than Opening Entry or Same GSTIN clears the tax template and rows and resets defined reverse-charge and export-payment flags. Equal GSTINs, qualifying SEZ or overseas sales without GST payment, composition purchases and purchases lacking both reverse charge and supplier GSTIN clear the template and rows without that flag reset. Try a company category template without a disabled filter before enabled India defaults matching interstate supply and reverse charge. Check select access before copying tax rows. A miss retains prepared GST details. Later core tax rules may override the result, while a blank existing key prevents optional fallback. See E-ACC-GL-116, E-ACC-GL-119, E-ACC-GL-128 and E-ACC-GL-129.

Further Indian behaviour:

- The source state for default tax selection is the company GSTIN prefix on sales. On purchases it depends on the supplier category, and SEZ is always interstate (E-ACC-GL-348).
- Deferred recognition copies the company GSTIN onto direct rows (E-ACC-GL-397).
- A GL Entry on a configured GST account is refused without a company GSTIN, unless the company is Unregistered or the row is cancelled. Reposts and closing vouchers are not exempt (E-ACC-GL-398).
- Indian tax documents have their own posting and reversal options (E-ACC-GL-407, E-ACC-GL-416), and a missing payment row for an advance GST reversal can be recreated (E-ACC-GL-481).
- Subcontracting purchase mapping clears tax template and rows and looks up item taxes by supplier category (E-ACC-GL-444).
- Purchase reconciliation email uses the supplier contact (E-ACC-GL-449).

## Reports

The package supplies balance queries and dashboard data and invokes two external script reports for monitoring.

### Party dashboard and advances

Require general read access to the invoice type, ignoring shares. Display each accessible company with a submitted invoice for the party. Annual billing sums submitted invoices in today's fiscal year, using base totals when party account currency equals company currency. Total unpaid is the all-date live GL account-currency debit less credit, reversed for suppliers. Negative values display as advances with absolute magnitude. Customer loyalty sums unexpired points by company. See E-ACC-GL-171 through E-ACC-GL-173.

The advance query returns amounts by party. Filter linked settlements by party type, matching account classification and optional company, party and date. Future-payment mode also accepts creation by cutoff. Exclude invoice types from hooks. Add the magnitude of negative self-referenced ordinary entries to magnitudes of negative separate-account group totals. See E-ACC-GL-174 and E-ACC-GL-175.

The overview needs party read access, any company allowlist and report permission. Its advance figure can come from the receivable summary or a payment ledger calculation (E-ACC-GL-447). The receivable and payable reports load party types by account classification (E-ACC-GL-285). Digest income and balances follow the same fiscal boundaries, returning zero before the first fiscal year (E-ACC-GL-454).

### Account balances and counts

The single-account query accepts party, company, account type, center, book and date restrictions. Blank books remain eligible. Fill missing filters from request data. An omitted end date permits future entries. A fiscal miss through today returns zero before the selector check. A future miss retries today without a company. After fiscal validation an absent selector gives no value. Group accounts use inclusive nested-set boundaries. Company-currency group accounts force company amounts. Return rounded-side debit sum less rounded-side credit sum. The chart endpoint separately rolls company amounts up the visible tree and leaves account currency totals direct. Columns are account identity, company currency, balance, account currency and its balance. See E-ACC-GL-182 through E-ACC-GL-186 and E-ACC-GL-233 through E-ACC-GL-235. GL visibility rules are rewritten for aliased report queries, and shared documents remain visible (E-ACC-GL-453). The Account tree shows these balances only with GL Entry read access and caches them (E-ACC-GL-467).

Counts restrict profit and loss accounts to the fiscal year and omit closing vouchers. Special invoiced and payable counts subtract opposite-side payments and test the absolute residual against one tenth of a precision unit. Ordinary counts include every selected row. See E-ACC-GL-187 and E-ACC-GL-188.

### Open invoices and payments

The settlement query independently filters source and target numbers and types. It groups source totals and opposing balances by voucher and party, then joins also on account. Only the source aggregate applies dimension and voucher posting criteria. The limited invoice shortlist also uses them and ignores delinked rows. Output includes source identity, party, account, dates, center, currency, remarks and both currencies' invoice, paid and outstanding figures. Invoice mode keeps positives, payment mode negatives. Negative search bounds reverse comparison direction. After query limits the wrapper keeps account-currency residuals strictly above half a unit at invoice outstanding precision, default two places. Both truthy bounds are inclusive. For suppliers a hold excludes purchases only until the release date, or indefinitely when release is absent. Sort by due date using today for missing dates. See E-ACC-GL-226 through E-ACC-GL-228 and E-ACC-GL-274 through E-ACC-GL-281.

### Stock and accounting comparison

The comparison defaults to today. The company-side GL lookup bypasses account read checks and receives no company argument. Only a company with multiple Stock leaves selects matching nongroup warehouses. Sum live stock value changes through the date, using zero for no rows. An empty warehouse list removes that restriction. Without a company either, the sum can span companies. Round both results at Journal Entry Account debit-in-account-currency precision and return the warehouse list. Stock account selection and repost baseline lookups bypass list permissions. See E-ACC-GL-252 through E-ACC-GL-254, E-ACC-GL-359, E-ACC-GL-360 and E-ACC-GL-362.

### Incorrect Stock Value Report

It answers from which day a stock account stopped matching stock value. Filters are company, account and an optional start date. Without a start date it scans daily from the first stock posting and begins at the first difference above 0.1, returning nothing when none exists (E-ACC-GL-477).

Cleanup patches also remove desktop icons pointing to deleted reports (E-ACC-GL-255).

### Voucher-wise Balance

Both health reports reject reversed date ranges and permit equal endpoints. Voucher-wise Balance requires Company select access and respects user permissions on Company. Filter by company, optional voucher type and inclusive dates, then group live GL rows by voucher type and number. Return those two columns and company debit and credit totals only when unequal. The monitor uses the identities, without applying a tolerance. See E-ACC-GL-286, E-ACC-GL-288 and E-ACC-GL-290.

### General and Payment Ledger Comparison

Use company, account selection, voucher number, dates and optional party filters. Show company, account, source pair, party pair, opposing pair and both ledgers' balances in company and account currencies. Sum GL debits less credits for receivables and the inverse for payables. Compare those to signed payment sums. If a payment allocation has no matching GL identity but its unallocated self-reference exists, fold it there, rounding subsequent additions to nine places. Exact tuples disappear. Remove parties the reader cannot access. Health maintenance retains one finding per rechecked voucher and check, drops stale findings inside the scan and preserves records outside it. See E-ACC-GL-287 through E-ACC-GL-292.

## Porting notes

- **Preserve order and locks.** Reversal by voucher locks originals. Supplying rows bypasses this lookup lock. Deferred sales and credit-note cancellation lock the original sale. Scheduler registration serializes on the event type. The account sign aggregate has no equivalent explicit lock. See E-ACC-GL-044, E-ACC-GL-080, E-ACC-GL-101, E-ACC-GL-103 and E-ACC-GL-293.
- **Model request state.** Party mappings depend on cache identity in both parent and child caches. Missing historical currency and account values are retried. Distinguish request caches from site-wide fiscal year and currency data. The reconciliation party bypass lacks a protected reset on failure. See E-ACC-GL-145 through E-ACC-GL-147, E-ACC-GL-178, E-ACC-GL-191 and E-ACC-GL-225.
- **Keep transaction boundaries visible.** Deferred work can commit individual successes. Chunked stock repost commits and advances its index outside tests. Reposting deletes GL and ordinary payment rows, whereas reconciliation replaces payment and advance rows. See E-ACC-GL-094, E-ACC-GL-114, E-ACC-GL-193 and E-ACC-GL-245 through E-ACC-GL-251.
- **Check database assumptions.** Outstanding aggregates select account, dates and other ungrouped columns. With multiple accounts, the selected account can affect the join. Multi-voucher filtering accepts a cross-product of types and numbers. Resetting a reused query can clear a caller's lists. Permission generation retains only the last link for an option. See E-ACC-GL-274 through E-ACC-GL-280 and E-ACC-GL-295 through E-ACC-GL-296.
- **Watch expensive loops.** Merge matching scans accumulated rows. Open-item counts run payment queries per candidate. Dimensional settlement projection reads dimension metadata per row. Balance enrichment can call twice per account. Reposting compares every expected row against existing rows, with different populated centers bypassing amount comparison. See E-ACC-GL-062, E-ACC-GL-188, E-ACC-GL-233, E-ACC-GL-250 and E-ACC-GL-262.
- **Retain unusual branches explicitly.** An opposing-description rebuild can reuse a prior value when both rounded sides vanish. Multiple matching rounding rows contribute to the adjustment but only the last is replaced. The legacy imbalance repair adds the signed difference to debit for nonsales vouchers and can increase the imbalance. The separate advance transfer reuses transaction-side arguments. See E-ACC-GL-049, E-ACC-GL-077, E-ACC-GL-223 and E-ACC-GL-320.
- **Preserve lookup and access behavior.** Hash identifiers avoid shared naming counters. Composite indexes support voucher, party and posting lookups. Account creation, company reads and tree retrieval use different access paths from internal permission-bypassing submissions. See E-ACC-GL-003 through E-ACC-GL-010, E-ACC-GL-068, E-ACC-GL-189 and E-ACC-GL-222 through E-ACC-GL-235.
- **Queue and framework behaviour matters.** Reconciliation, ledger repost, closing and stock repost all rely on background jobs, commits and status fields that must survive failure. Stock repost keeps its last committed progress and separates retryable timeouts from failures (E-ACC-GL-374, E-ACC-GL-439, E-ACC-GL-479, E-ACC-GL-489).
- **Link checking and permissions are part of the behaviour.** Process cancellation depends on framework link checks, and user permissions are resolved into generated query conditions (E-ACC-GL-399, E-ACC-GL-453, E-ACC-GL-487).
- **Regenerated postings can differ from the originals.** Stock repost compares a fully regenerated voucher, including noninventory lines, and may apply side effects on invoices (E-ACC-GL-473, E-ACC-GL-480).

## Open questions

1. What happens to submitted or draft deferred journals when their process is cancelled? The controller reverses direct entries only, and the journals keep a link that the framework checks (E-ACC-GL-399, E-ACC-GL-111, E-ACC-GL-112).
2. Which representative account and dates should a replacement database use when a voucher-party aggregate spans several account rows? Neither a deterministic representative nor a final order is specified. See E-ACC-GL-269 and E-ACC-GL-278 through E-ACC-GL-281.
3. How does the target query builder group the combined delinked-payment deletion predicate? Verify the effective selection before reproducing destructive cleanup. See E-ACC-GL-314.
4. No Fees controller exists in the pinned sources, so its status and schedule behaviour is unknown (E-ACC-GL-270).
5. Which regional or installed extensions change regenerated posting amounts at a given site (E-ACC-GL-251)?
6. How does the query engine read a single-name list used as a Party Type filter (E-ACC-GL-274)?
7. Do surviving report icons actually get removed when the delete call receives a mapping instead of a name (E-ACC-GL-255)?
8. The exchange provider response and its precision are external inputs (E-ACC-GL-308).
