# Payments, reconciliation, payment requests and terms

## Purpose and scope

This chapter describes ERPNext version 16 at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. Use the rule identifiers to find the exact source ranges, exceptions and supporting tests. Rules E-ACC-PAY-001 through E-ACC-PAY-025 include the field specifications and role grants. Payment Entry and Payment Request are the two exceptions to that pattern. Their own schema rules (E-ACC-PAY-005, E-ACC-PAY-016) give only the document-level facts, and their field declarations are in E-ACC-PAY-540 through E-ACC-PAY-546 and E-ACC-PAY-547 through E-ACC-PAY-550. These schema rules apply independently of validation. A field marked optional there can still be required by a controller or a form condition. For example, Payment Gateway Account remembers the company but hides it in print. Payment Schedule supports quick entry, fills an empty description from the term and hides the term and invoice portion in print (E-ACC-PAY-008, E-ACC-PAY-017).

A payment moves money between accounts. An allocation says which obligation that money satisfies. A request tracks an amount someone has asked to collect or send. An order reserves existing requests or entries for processing. Reconciliation can change which invoices an existing payment satisfies without moving money through the bank again. Keep these identities separate even when their amounts agree.

The source account is credited and the destination is debited in an ordinary positive payment. For **Receive** the party is on the source side. For **Pay** the party is on the destination side. For **Internal Transfer** there is no party allocation. The party side determines which currency pays down an obligation. See E-ACC-PAY-233, E-ACC-PAY-263 and E-ACC-PAY-322.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags and schema rule |
|---|---|---|---|---|
| Advance Payment Ledger Entry | Signed advance history | Amount, currency, event | Source and advance target | Delinkable, E-ACC-PAY-001 |
| Mode of Payment | Named payment method | Type, enabled | Company defaults | Renameable, E-ACC-PAY-002 |
| Mode of Payment Account | One default ledger | Company, account | Method child | E-ACC-PAY-003 |
| Overdue Payment | A dunning installment | Due date, level, interest and balances | Sales invoice and schedule | Child, E-ACC-PAY-004 |
| Payment Entry | Money movement | Direction, date, two ledgers, currencies, rates | Party, order, allocations, taxes and deductions | Submit, cancel, amend, repeat, E-ACC-PAY-005, E-ACC-PAY-540 through E-ACC-PAY-546 |
| Payment Entry Deduction | Company-currency adjustment | Signed amount, exchange flag | Ledger, cost center, dunning | Child, E-ACC-PAY-006 |
| Payment Entry Reference | Applied funds | Amount, term, rate, difference, effect date | Voucher, request and originating advance | Child, E-ACC-PAY-007 |
| Payment Gateway Account | Gateway configuration | Company, channel, currency, default | Gateway and payment ledger | Named on creation, E-ACC-PAY-008 |
| Payment Order | Batch reservation | Type, date, company bank | Requests or payments | Submit, cancel and amend, E-ACC-PAY-009 |
| Payment Order Reference | One payment instruction | Supplier, amount, mode and bank | Underlying voucher, request, journal claim | Child, E-ACC-PAY-010 |
| Payment Reconciliation | Interactive matching session | Party, accounts, dates and filters | Three transient grids | Virtual singleton, E-ACC-PAY-011 |
| Payment Reconciliation Allocation | Proposed pairing | Allocation, prior balance, difference account and dates | Source row and target | Virtual child, E-ACC-PAY-012 |
| Payment Reconciliation Invoice | Candidate obligation | Date, amount, outstanding, rate | Invoice or journal identity | Virtual child, E-ACC-PAY-013 |
| Payment Reconciliation Payment | Available funding | Amount, currency, rate, advance marker | Source voucher and row | Virtual child, E-ACC-PAY-014 |
| Payment Reference | Requested schedule slice | Term, amount, due date and currency | Request to schedule | Child, schedule editable on submission, E-ACC-PAY-015 |
| Payment Request | Collection or disbursement instruction | Direction, channel, transaction total, party balance | Reference, gateway and schedules | Submittable; cancel and amend are for Accounts Manager, E-ACC-PAY-016, E-ACC-PAY-547 through E-ACC-PAY-550 |
| Payment Schedule | Installment balances | Transaction and base amounts, discount and deadline | Parent obligation, term | Child, E-ACC-PAY-017 |
| Payment Term | Reusable timing and discount | Invoice portion, dates, mode | Template details and schedules | Named master, E-ACC-PAY-018 |
| Payment Terms Template | Set of installments | Name and allocation switch | Terms | Named master, E-ACC-PAY-019 |
| Payment Terms Template Detail | Definition of one installment | Portion, timing and eligibility | Template and optional term | Child, E-ACC-PAY-020 |
| Process Payment Reconciliation | Durable job request | Party, accounts, windows and status | Log | Submittable and pausable, E-ACC-PAY-021 |
| Process Payment Reconciliation Log | Work checkpoint | Allocation and reconciliation flags, counts and traceback | Process | Separate read and cleanup permissions, E-ACC-PAY-022 |
| Process Payment Reconciliation Log Allocations | Persisted work unit | Amounts, rate, difference and completion flag | Log, source and invoice | Child, E-ACC-PAY-023 |
| Unreconcile Payment | Selective unlink operation | Company, source type and number | Payment or journal | Submittable without schema cancel grant, E-ACC-PAY-024 |
| Unreconcile Payment Entries | One target to detach | Party, ledger, amount and currency | Unlink parent and reference | Child with unlinked flag, E-ACC-PAY-025 |

## Lifecycle and states

**Payment Entry.** Draft validation performs a complete recalculation. Submission requires a zero difference and runs withholding, request updates, schedule changes, postings, reference refresh, dunning, status and subscriptions in sequence. Cancellation runs inherited cleanup, reverses the financial steps and additionally disconnects advances and resynchronizes invoice schedules. Document status determines Draft, Submitted or Cancelled. The order marker is separate. Existing entries write status immediately. Validation computes the header amounts before it recalculates the tax rows, so the included-tax figure used in the unallocated and difference amounts is the one already on the rows (E-ACC-PAY-551). See E-ACC-PAY-234, E-ACC-PAY-243, E-ACC-PAY-248 and E-ACC-PAY-292.

After submission, changes to accounting dimensions, project or cost center can create a repost unless reconciliation owns the repost. Cancellation and deletion have different consequences. Immutable books prevent deleting cancelled transactions. Nepal blocks deleting nondrafts. Repetition takes the source name and today as evidence. For amendments preserve the schema’s amendment link and respect fields excluded from copying. No separate amendment algorithm appears in these controllers. See E-ACC-PAY-401, E-ACC-PAY-327 and E-ACC-PAY-401 through E-ACC-PAY-403.

**Payment Request.** A local request starts Draft. Submission establishes the party balance and changes Inward to Requested or Outward to Initiated. An order can set Payment Ordered. Applied funds produce Partially Paid or Paid, and reversal can restore the original direction-dependent status. Discard and allowed cancellation set Cancelled. Failed is a displayable state but the failure callback is empty. The phone settlement path marks Paid and zeroes outstanding directly. Cancellation is blocked only for a Paid request that still has a draft or submitted payment reference (E-ACC-PAY-178). Cancelling a request order recomputes each request status from its unchanged outstanding amount (E-ACC-PAY-558). See E-ACC-PAY-156, E-ACC-PAY-173 through E-ACC-PAY-182, E-ACC-PAY-190 and E-ACC-PAY-219.

**Payment Order.** Submission reserves source records. Cancellation resets entry markers to Initiated and derives request statuses from balances. Saving a supplier journal claims rows even before journal submission. Journal submission applies actual debits, cancellation restores request reservations and frees the claim, and deletion clears it. See E-ACC-PAY-054 through E-ACC-PAY-064 and E-ACC-PAY-452.

**Reconciliation.** Manual grids are transient. Construction initializes the filters and enabled dimensions, including cost center and project. Loading resets the working fields and sets each limit to 50. Zero removes the limit. The Company selector ignores user permissions, but selected ledger dimensions remain subject to the access checks in E-ACC-PAY-011, E-ACC-PAY-116, E-ACC-PAY-119 and E-ACC-PAY-143. On the process form, changing party clears both accounts. A one-element account response leaves the advance account unset (E-ACC-PAY-096). A process instead moves from an empty draft status to Queued, Running, optionally Paused and then Completed, Partially Reconciled or Failed. Discard and cancellation mark Cancelled. The log uses Reconciled for successful completion. Unreconciliation submits a new operation and records the targets it released. See E-ACC-PAY-068 through E-ACC-PAY-099, E-ACC-PAY-104 and E-ACC-PAY-116.

## Main flows

### Collect or pay against a document

1. Check source permissions, hold dates, prior dunning settlement and order billing limits. Determine party, ledger, direction and currencies. For a negative sales invoice default to Pay. A negative purchase invoice defaults to Receive. See E-ACC-PAY-371 through E-ACC-PAY-387 and E-ACC-PAY-400.
2. For matching account currencies use absolute outstanding on both sides. Otherwise use a truthy bank override or look up today’s rate. A foreign bank conversion divides by the bank-to-party rate without a zero guard (E-ACC-PAY-387, E-ACC-PAY-522 and E-ACC-PAY-523). Check read access before copying company bank details, and fill only a missing bank ledger (E-ACC-PAY-250). Apply eligible discounts and populate references from the schedule, unpaid dunning rows or one ordinary balance. Recheck unpaid installments, collections and successor notices when determining dunning relief (E-ACC-PAY-516 through E-ACC-PAY-519). Without any bank or cash account the draft is still built with that side blank (E-ACC-PAY-557). A supplier on payment hold blocks generation and validation, also for receipts from that supplier (E-ACC-PAY-400). A held purchase invoice warns during generation and is excluded from automatic references. Validation of an allocated blocked invoice refuses it. See E-ACC-PAY-279 and E-ACC-PAY-376 through E-ACC-PAY-394.
3. For open requests, allocate in transaction-date order using creation as fallback. Split references as each request is exhausted. A payment generated from a request links its rows to that request only, splitting a row when it exceeds the request balance, and does not search for other open requests (E-ACC-PAY-184, E-ACC-PAY-192). Initial allocation uses the reference balances. When the amount changes and allocation is enabled, linked rows take priority. Negative linked allocations reduce the request balance and pool at paid precision but increase the term remainder without rounding. Later unlinked rows consume the pools without updating that term remainder. See E-ACC-PAY-192, E-ACC-PAY-338 through E-ACC-PAY-346 and E-ACC-PAY-379 through E-ACC-PAY-381.
4. Outside internal transfers, first check each linked allocation against the available request balance. For customers and suppliers recheck live invoice and term limits. Resolve residual differences and copy enabled dimensions. Add a discount residual only when it remains nonzero at source grand total precision (E-ACC-PAY-378). Submit and refresh each affected balance. Keep base, account and transaction amounts distinct. See E-ACC-PAY-255 through E-ACC-PAY-260 and E-ACC-PAY-297 through E-ACC-PAY-325.

### Request payment

1. For a Shopping Cart customer without request creation rights, rebuild the arguments from a named, submitted, website-readable Sales Order or Sales Invoice. Retain the submission choice and discard extra options. Other callers need creation and source read access. An absent gateway account key selects the company default. A failed lookup still allows construction with empty gateway details (E-ACC-PAY-193, E-ACC-PAY-203 and E-ACC-PAY-213).
2. Reject selected schedules if a draft or submitted payment already references the source name. A second check can change the initial amount to source availability without discarding those selections. Prior schedule claims also match by name alone. They count only below cancelled document status in Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid (E-ACC-PAY-194 through E-ACC-PAY-196 and E-ACC-PAY-227). The requested amount is later capped by what is still payable, except for cart orders, after a small schedule rounding excess has been trimmed from the last row (E-ACC-PAY-169, E-ACC-PAY-170, E-ACC-PAY-208).
3. Value any points with the loyalty program and validate them against the writable cart order, program and other reservations (E-ACC-PAY-505, E-ACC-PAY-204, E-ACC-PAY-205). Write the order before subtracting the redemption. Convert outstanding on submitted requests for the exact source pair back to transaction currency where necessary. For a cart with outstanding, subtract the full balance if the advanced status subset also has a balance. Otherwise cancel eligible early requests and their queued integrations unless an authorized or completed integration blocks replacement. Outside carts, subtract only without selections (E-ACC-PAY-197, E-ACC-PAY-204 through E-ACC-PAY-211).
4. Only nonportal calls can reuse a draft. For a new request derive direction from the input type and party from the loaded source unless supplied. Use the argument name in the subject and set the computed total. In either branch, applying schedules replaces that total with the sum of retained and added rows, even after earlier deductions. A reused draft saves the merge immediately. A new request follows draft and submission settings. A cart commits before redirect outside tests (E-ACC-PAY-198 through E-ACC-PAY-202 and E-ACC-PAY-206). The button on a source form first offers the unclaimed schedules in a dialog when the setting asks for it (E-ACC-PAY-562).
5. For an inward request, start phone settlement or prepare the URL. A payment link is set before submission only when both the payment ledger and gateway are filled and the gateway controller approves (E-ACC-PAY-180, E-ACC-PAY-181). Unless muted, the nonphone path calls the mail routine at once, which creates queued e-mail records, and then records a sent Communication (E-ACC-PAY-188, E-ACC-PAY-189). The settlement callback restores the previous user and request data even after an error (E-ACC-PAY-182). A nonphone success callback can create a payment with temporary Administrator authority and optionally issue an invoice. Integration Request validation blocks repeat collection of a paid request (E-ACC-PAY-174, E-ACC-PAY-182, E-ACC-PAY-188 and E-ACC-PAY-223).

### Process a supplier batch

1. Import initiated requests or payment entries. Validate the company bank and lock submitted source identities when submitting the order. Search for conflicting submitted orders of the same source type. See E-ACC-PAY-046 through E-ACC-PAY-053 and E-ACC-PAY-066.
2. For a request order choose supplier and optional mode. Lock matching children and discard any already claimed since loading. Resolve the supplier ledger once for the order company and check account access. Mark every debit with party type Supplier and the selected supplier. Save the draft cash or bank journal and stamp selected rows (E-ACC-PAY-059 through E-ACC-PAY-062 and E-ACC-PAY-494 through E-ACC-PAY-495).
3. On journal submission consume account-currency debits per underlying voucher in order-row sequence. Partial payment can leave a request open. See E-ACC-PAY-063 and E-ACC-PAY-064.

### Match and unmatch

1. Load advances, unallocated payments, journal rows and eligible returns. Apply the combined payment limit before chronological sorting. The same limit can therefore produce a different set from a global earliest-first search. See E-ACC-PAY-118 through E-ACC-PAY-126, E-ACC-PAY-453 through E-ACC-PAY-454 and E-ACC-PAY-497 through E-ACC-PAY-499.
2. Choose rows on either side or use all rows on that side. Consume payments against invoices in supplied order and calculate exchange differences. Confirm the posting date and account for nonzero differences. See E-ACC-PAY-127 through E-ACC-PAY-132 and E-ACC-PAY-153 through E-ACC-PAY-155.
3. Revalidate remaining balances. For payments with a selected child, verify the original allocation on that child. Only the no-child path compares rounded header balances. Reject raw negative allocations and rounded allocations above the rounded unadjusted amount. Split payment or journal references, then rebuild payment ledgers or post separate advance transfers. Apply returns with a new two-sided journal. Refresh outstanding and synchronize terms. For India a regional hook rewrites allocation rows of GST-bearing payments before this step (E-ACC-PAY-561). See E-ACC-PAY-133 through E-ACC-PAY-147 and E-ACC-PAY-455 through E-ACC-PAY-460.
4. To undo a match, convert each selected voucher number to text in place before access checks and document creation (E-ACC-PAY-113). Authorize the payment and targets and replace submitted allocation data from live links. Check for ambiguous legacy exchange journals before unlinking. Restore request-backed order advances to the original order, reverse other request allocations, remove payment and journal links, update ledgers and advances, cancel matching exchange journals, refresh outstanding and schedules and mark the selection unlinked. Payment Entry cancellation separately synchronizes each distinct sales or purchase invoice once after advance delinking. The UnReconcile button on submitted invoices, payments and journals builds the selection (E-ACC-PAY-563). See E-ACC-PAY-100 through E-ACC-PAY-115 and E-ACC-PAY-461 through E-ACC-PAY-466.

## Calculations

**Precision.** Preserve the point of rounding. A sum of individually rounded conversions can differ from a converted sum. Resolve field and currency precision and server rounding mode using E-ACC-PAY-476 through E-ACC-PAY-478. Use E-ACC-PAY-533 and E-ACC-PAY-534 for browser precision and tie handling. When calculating an exchange deduction the form treats either missing base amount as zero and rounds their difference at deduction precision. A zero result removes the first flagged row if present (E-ACC-PAY-430).

**Terms.** The template requires a two-place total of 100 percent. Each portion multiplies the document and base totals independently. Bill date takes priority over posting date for date or month-end offsets. A due date earlier than the start is clamped to the start. An unknown basis leaves the date empty unless the start is in the future, because comparison substitutes today. A zero discount suppresses the deadline. Discount dates have no such clamp. Draft generation caps each converted allocation against the amount remaining. Outstanding search independently excludes term balances at or below 0.1. See E-ACC-PAY-037, E-ACC-PAY-358, E-ACC-PAY-394 and E-ACC-PAY-446 through E-ACC-PAY-448.

**Discounts.** A percentage applies to the full applicable grand total. A qualifying discount reduces both payment sides in their respective currencies. When splitting loss, group taxes by ledger before rounding. A total of 236 with a ten percent discount can yield 212.40 paid, a 20 income adjustment and a 3.60 tax adjustment. Before capping a term benefit, divide a different-currency allocation by the reference rate and round at total allocation precision. Draw only on nonnegative deduction budgets after reversing Pay signs and excluding exchange and dunning rows. Round the combined benefit at term discount precision before reducing the shared balance. See E-ACC-PAY-289, E-ACC-PAY-290 and E-ACC-PAY-388 through E-ACC-PAY-393.

**Request balances.** For eligible company-currency party accounts, prorate the request by the source’s base-to-transaction total ratio. Apply each linked row with allocation precision, subtracting on payment and adding on cancellation. Check a fully restored rounded principal before testing raw zero. The order status uses the greater of advance paid and net paid requests. See E-ACC-PAY-216 through E-ACC-PAY-219 and E-ACC-PAY-450 through E-ACC-PAY-451.

**Residuals.** On Receive start with base paid plus nonexchange deductions. On Pay start with base received less those deductions. Subtract base allocated and signed included taxes, floor at zero and divide by party rate. Account for conversion of the rounded remainder back into base. The exchange difference itself is base paid less base received at deduction precision, for every payment type (E-ACC-PAY-303). Because amounts are computed before taxes, a changed inclusive tax is not reflected in these figures within the same validation (E-ACC-PAY-551). An excess allocation beyond the rounded available payment must survive the difference check. See E-ACC-PAY-301 through E-ACC-PAY-306.

**Tax.** Starting from base paid, remove inclusive fractions before applying charges. A prior-amount charge uses a row amount while a prior-total charge uses its running balance. Deduct reverses direction. Only excluded taxes increase or decrease the bank-side amount after tax. The browser copies the rounded signed running total into each row’s base total. Its base tax sum uses values before deduction signs, while Pay and Receive accumulate signed party amounts. A previous-amount charge can therefore read a cleared amount even when a base charge was calculated. The form also builds a tax grid with its own account pickers, row checks and defaults (E-ACC-PAY-538, E-ACC-PAY-539). See E-ACC-PAY-297, E-ACC-PAY-331 through E-ACC-PAY-336, E-ACC-PAY-428 and E-ACC-PAY-439.

**Withholding.** Clear old withholding taxes first. Disabled withholding, opening entries and a missing category each suppress calculation and clear the rows. Otherwise convert unallocated funds and advance allocations at the party rate or one. Overrides skip automatic row generation, but still update taxes and undergo validation. A zero basis produces no automatic rows. Supplier certificates can split the basis across two rates. When withholding applies, re-applying taxes afterwards refreshes only `paid_amount_after_tax`; the other three after-tax totals keep their earlier values (E-ACC-PAY-553). Submission can split earlier rows. Cancellation can reopen their links (E-ACC-PAY-404 through E-ACC-PAY-406, E-ACC-PAY-528 through E-ACC-PAY-532 and E-ACC-PAY-535 through E-ACC-PAY-537).

**Reconciliation.** For an allocation edit refresh the first target rate and refresh the first payment rate only for sales or purchase invoices. A domestic account, missing or zero target rate or equal rates gives zero difference. Round the allocation first, round each converted value at difference precision, then subtract target from payment. Reverse the sign for payable accounts targeting a payment or journal. A manual invoice allocation can exceed remaining outstanding by at most 0.009 in that check, while payment-side checks have their own limits. For schedule synchronization compare the sum of term balances to the converted document balance. Clear earliest terms first and restore latest terms first, reversing paid before discounted amounts. See E-ACC-PAY-127, E-ACC-PAY-129, E-ACC-PAY-140, E-ACC-PAY-141 and E-ACC-PAY-466.

## Ledger postings

| Event | Debit | Credit | Basis and reversal | Rules |
|---|---|---|---|---|
| Receive | Destination bank or cash | Party | Received versus allocated and residual amounts. A negative sales or purchase invoice allocation for Payable Receive starts on the opposite party side before normalization. | E-ACC-PAY-316 through E-ACC-PAY-317, E-ACC-PAY-322 |
| Pay | Party | Source bank or cash | Party values versus paid. A negative sales or purchase invoice allocation for Receivable Pay starts on the opposite party side before normalization. | E-ACC-PAY-316, E-ACC-PAY-316, E-ACC-PAY-322 |
| Internal Transfer | Destination | Source | Received and paid independently converted | E-ACC-PAY-298, E-ACC-PAY-322 |
| Deductions | Positive adjustment | Negative adjustment | Signed company amount with separate transaction equivalent | E-ACC-PAY-325 |
| Added taxes | Outgoing tax head or receipt bank | Receipt tax head or outgoing bank | Reverse for deduction. Only excluded tax creates a bank offset. | E-ACC-PAY-323, E-ACC-PAY-324 |
| Separate advance application | Advance or target ledger | Opposite ledger | Two entries on the effective date. Partial reversal identifies the reference row. | E-ACC-PAY-318 through E-ACC-PAY-321 |
| Exchange journal | Party for positive ordinary difference | Difference account | For ordinary payments reverse for negative or applicable payable exception. For returns debit the party on a positive customer difference or negative noncustomer difference. Copied dimensions can erase a default center. | E-ACC-PAY-147, E-ACC-PAY-399, E-ACC-PAY-460 |
| Supplier journal | Supplier by source | Order ledger once | Account currency amounts. Each debit identifies the supplier. Draft creation reserves rows. | E-ACC-PAY-062, E-ACC-PAY-494, E-ACC-PAY-495 |
| Return allocation | Return for receivable | Invoice for receivable | Opposite for payable. Cap return side at unused magnitude. | E-ACC-PAY-146 |
| Rounding | Negative residual | Positive residual | Net existing round-off first | E-ACC-PAY-314 |
| Payment ledger | Receivable increases | Payable increases | Directional net in base and account currencies. Advance event distinguishes Submit from Adjustment. | E-ACC-PAY-471, E-ACC-PAY-472 |
| India: GST on advance | Each GST account, against the payment | Party, against the sales invoice or journal reference | GST apportioned by reference base amount over base paid less included tax; on cancellation the already posted rows are left out of the rebuilt map, so no reversing entry is written: they are only flagged cancelled when the immutable ledger is off and stay unreversed when it is on | E-ACC-PAY-397, E-ACC-PAY-555 |
| Cancel | Original credits | Original debits | Negate payment nets and swap all general ledger pairs on rows with base or account activity. Immutable offsets remain linked and active on the supplied date or today. Mutable books delink payment rows, change matched advance events to Cancel and mark general entries cancelled. | E-ACC-PAY-471 through E-ACC-PAY-475 |

Cancelling a payment reverses the map rebuilt from the current document, not the stored general entries (E-ACC-PAY-474). Rows a regional override leaves out of that map, such as already posted advance GST reversal rows, get no reversing entry (E-ACC-PAY-555).

### From payment rows to posted amounts

1. The payment prepares the ordinary map before sending it to the shared posting routine. That routine processes a nonempty map again outside cancellation. Preserve both calls and the merge flag. Separate advances have their own dispatch path (E-ACC-PAY-313, E-ACC-PAY-318, E-ACC-PAY-470).
2. Within each processing pass, distribute cost centers before merging. For each row, take the latest submitted allocation effective on the first row’s date. Split amounts by the change in rounded cumulative shares, so the rounding residual follows child order. A false precision, including zero, selects company debit precision. Keep rows without a center allocation unchanged. Check main center expense from separately rounded sides unless reposting. The company round-off account goes entirely to the first child (E-ACC-PAY-490, E-ACC-PAY-491).
3. When merging is enabled, combine rows on the full identity including dimensions, voucher details and advance links. Drop payment rows whose base debit and credit both round to zero. With or without merging, shift negative amounts to the opposite side and apply net posting independently in each currency pair (E-ACC-PAY-492, E-ACC-PAY-493).
4. Before the shared posting pass, automatic balancing can add offsets. Each qualifying dimension receives an equal share of the opposite amount for each row. Period validation follows the first input row even during reversal. New postings also check disabled leaf accounts. More than one surviving row causes payment ledger creation before general ledger saving. A single surviving row is an error (E-ACC-PAY-487 through E-ACC-PAY-489, E-ACC-PAY-470).
5. Round base and transaction sides separately. A payment imbalance from one through five smallest base units invokes rounding adjustment. A larger imbalance before or after adjustment blocks posting. Check frozen dates and closed books, then account dimension restrictions before each forward row submission (E-ACC-PAY-314 and E-ACC-PAY-524 through E-ACC-PAY-527).

## Validations by document

- **Mode of Payment** checks ledger ownership, class, enabled status, company uniqueness and POS use. **Payment Gateway Account** derives currency from its ledger and maintains a company default. See E-ACC-PAY-028 through E-ACC-PAY-036.
- **Payment Terms Template** checks cumulative portion, required links and duplicate timing tuples. See E-ACC-PAY-037 through E-ACC-PAY-039.
- **Payment Entry** checks direction, transfer identity, party registration, ledger class, positive amounts and rates, invoice ownership and holds, journal eligibility and bank evidence. Dunning deductions require a submitted charge, correct customer, company and income ledger and negative amount. Recheck signed cumulative allocations by voucher and term; other party types are compared only with the outstanding stored on each row (E-ACC-PAY-251, E-ACC-PAY-252). Allowed reference types depend on the party type (E-ACC-PAY-276, widened for employees by HRMS, E-ACC-PAY-554). Payment Entry appears as an allowed reference type, but such a reference is refused for lack of a party field (E-ACC-PAY-552). Inclusive tax rows and row references have their own checks (E-ACC-PAY-347 through E-ACC-PAY-349, E-ACC-PAY-467). A supplier on payment hold blocks the whole payment (E-ACC-PAY-400). See E-ACC-PAY-235 through E-ACC-PAY-241, E-ACC-PAY-249 through E-ACC-PAY-260, E-ACC-PAY-268 through E-ACC-PAY-283 and E-ACC-PAY-309.
- **Payment Request** requires a supported source, matching company, consistent party and bank, compatible print format, unique schedules, agreement of totals and available capacity. A subscription requires the gateway account and plans on the form. A successful lookup replaces the plan rows. A gateway mismatch identifies the child row. The validator adds one calculated rate per plan and warns if the sum differs from the total (E-ACC-PAY-172, E-ACC-PAY-230 and E-ACC-PAY-513). The independent currency validator is inactive in normal validation. A zero total is refused, and except for cart orders the amount may not exceed what is still payable after other submitted requests (E-ACC-PAY-168, E-ACC-PAY-169). See E-ACC-PAY-157 through E-ACC-PAY-172.
- **Payment Order** checks submitted status, company when set, paid state and competing reservations. Child searches authorize the parent first. See E-ACC-PAY-046 through E-ACC-PAY-058.
- **Payment Reconciliation** requires party context, valid limits and both input tables to allocate. Empty or excessive allocations, stale sources and conflicting jobs can stop processing. See E-ACC-PAY-117, E-ACC-PAY-135 through E-ACC-PAY-145 and E-ACC-PAY-455.
- **Process Payment Reconciliation** validates ownership of main and liquidity ledgers. Log access follows the process company. **Unreconcile Payment** accepts payments and journals only and requires live target matches. See E-ACC-PAY-069, E-ACC-PAY-070, E-ACC-PAY-093 and E-ACC-PAY-100 through E-ACC-PAY-108.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Mode of Payment `enabled` | Gates use and POS compatibility | E-ACC-PAY-032, E-ACC-PAY-033 |
| Payment Terms Template `allocate_payment_based_on_payment_terms` | Requires named terms, splits results and constrains allocations | E-ACC-PAY-038, E-ACC-PAY-254, E-ACC-PAY-358 |
| Payment Gateway Account `is_default`, `payment_channel` | Company choice and initial delivery | E-ACC-PAY-036, E-ACC-PAY-201, E-ACC-PAY-213 |
| Accounts Settings `create_pr_in_draft_status` | Defaults on and inserts even without submission | E-ACC-PAY-202 |
| Accounts Settings `auto_reconcile_payments`, `auto_reconciliation_job_trigger`, `reconciliation_queue_size` | Defaults to off, a 15-minute interval and five distinct dispatches | E-ACC-PAY-078 through E-ACC-PAY-081, E-ACC-PAY-479 |
| Accounts Settings `exchange_gain_loss_posting_date` | Defaults to the payment date for nonadvances | E-ACC-PAY-131 |
| Accounts Settings `over_billing_allowance` | Increases order generation cutoff and the Sales Order request button condition | E-ACC-PAY-372, E-ACC-PAY-562 |
| Accounts Settings `fetch_payment_schedule_in_payment_request` | Defaults on. The request button offers a schedule selection dialog | E-ACC-PAY-562 |
| Accounts Settings `allow_pegged_currencies_exchange_rates` | Defaults off. Derive rates of pegged currencies before asking the provider | E-ACC-PAY-523 |
| Order or Global Defaults `disable_rounded_total` | Chooses which order total caps the loyalty redemption value | E-ACC-PAY-505 |
| Subscription Settings proration | Defaults on. Prorates the plan cost that a subscription request is compared with | E-ACC-PAY-172 |
| Accounts Settings `book_tax_discount_loss` | Defaults off. Split income and tax and route nonzero rounded residual to rounding | E-ACC-PAY-390 through E-ACC-PAY-392 |
| Accounts Settings `merge_similar_account_heads`, `use_legacy_budget_controller` | Both default off. Ordinary payments use the merge switch. The legacy option bypasses the initial forward budget check | E-ACC-PAY-313, E-ACC-PAY-470, E-ACC-PAY-492 |
| Accounting Dimension Detail `automatically_post_balancing_accounting_entry` | Add balancing rows if a dimension varies within the map | E-ACC-PAY-487 |
| Accounting Period `exempted_role` | Let holders pass the closed-period check for the first matching period | E-ACC-PAY-488 |
| Cost Center Allocation `valid_from` and child percentages | Select the effective distribution and divide amounts between centers | E-ACC-PAY-490, E-ACC-PAY-491 |
| Accounts Settings `enable_immutable_ledger`, `delete_linked_ledger_entries` | Both default off. They control reversal dates and flags, deletion and ledger cleanup | E-ACC-PAY-402, E-ACC-PAY-471, E-ACC-PAY-474 |
| Accounts Settings allowed repost types and boot `allow_stale` | Repost eligibility and browser rate editing. Stale rates default on with a one-day age window when disabled | E-ACC-PAY-468, E-ACC-PAY-420, E-ACC-PAY-522 |
| Accounts Settings `unlink_payment_on_cancellation_of_invoice` | Defaults on and also affects cancellation of a Payment Entry | E-ACC-PAY-520 |
| Company `book_advance_payments_in_separate_party_account`, `default_advance_received_account`, `default_advance_paid_account` | Separate advance routing defaults off. Enabling it requires the applicable ledger | E-ACC-PAY-245 through E-ACC-PAY-247 |
| Company `reconciliation_takes_effect_on` | Defaults to Oldest Of Invoice Or Advance, which uses the later date | E-ACC-PAY-320 |
| Company `exchange_gain_loss_account`, `default_discount_account`, `round_off_account`, `write_off_account`, `cost_center` | Defaults for adjustments and journals | E-ACC-PAY-304, E-ACC-PAY-390, E-ACC-PAY-399, E-ACC-PAY-431 |
| Company `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Inclusive freeze cutoff and exception | E-ACC-PAY-475 |
| System Settings `apply_strict_user_permissions` | Defaults off. Enabling excludes blank dimensions when restricted | E-ACC-PAY-120, E-ACC-PAY-143, E-ACC-PAY-454 |
| System defaults `currency_precision`, `float_precision`, `number_format`, `use_number_format_from_currency`, `rounding_method` | Currency formatting defaults to the system format. Legacy banker rounding treats negative half steps differently in the browser and server at positive precision | E-ACC-PAY-476 through E-ACC-PAY-478, E-ACC-PAY-533, E-ACC-PAY-534 |
| Tax Withholding Category `round_off_tax_amount` | Defaults off. Select whole-unit withholding in the browser and on automatic server rows | E-ACC-PAY-444, E-ACC-PAY-530 |

## Scheduled and background work

Accounts Settings validation synchronizes the cron job when automation is enabled. The interval is checked on change from 1 through 59 minutes. The queue size is checked on change from 5 through 100. The dispatcher takes newest submitted queued work first and deduplicates by company, party type, party, primary account and advance account. Date filters do not distinguish groups. See E-ACC-PAY-080, E-ACC-PAY-081 and E-ACC-PAY-479.

A fresh start queues after commit. Resume can enqueue immediately. The worker uses limits of 1000 per side, persists the plan and processes all unreconciled rows for one source at a time. Explicit invoice identities bypass the selection limit when rechecking a batch. The next invocation observes the new count and can complete even an empty plan. Failure rolls back the batch and records context. Pausing controls continuation, without interrupting work already in progress. See E-ACC-PAY-075 through E-ACC-PAY-091.

Request email is passed to the background job helper with queue `short`, timeout 300, deduplication and after-commit options, but the `now` option makes the mail routine run immediately inside the current transaction; it creates e-mail queue records that are delivered later. Initial delivery then records a Communication. Resend reloads saved data, checks email and source read rights and requires a submitted inward nonphone request outside Initiated and Paid. It bypasses mute flags without regenerating the URL or recording another Communication. See E-ACC-PAY-188 and E-ACC-PAY-189.

A failed batch leaves the process Partially Reconciled or Failed. The next job name then equals the running one, so nothing further is queued until someone resumes (E-ACC-PAY-089, E-ACC-PAY-090).

## Callable methods

The table groups methods by module under `erpnext.accounts.doctype`. Each package module repeats its folder name as the module filename. Class-qualified names are document methods. The individual API rules give the full dotted targets.

| Module and method | Purpose | Rules |
|---|---|---|
| `payment_entry.PaymentEntry.allocate_amount_to_references` | Distribute available funds, respect linked request balances and recalculate leftovers. | E-ACC-PAY-338 through E-ACC-PAY-343, E-ACC-PAY-345 through E-ACC-PAY-346 |
| `payment_entry.PaymentEntry.set_matched_payment_requests` | Apply suggestions once per voucher and amount combination. | E-ACC-PAY-344 |
| `payment_entry.get_outstanding_reference_documents` | Find eligible obligations, optionally expanding installments, orders and negative balances. With India Compliance installed, purchase invoices also carry their reconciliation status. | E-ACC-PAY-350 through E-ACC-PAY-361, E-ACC-PAY-556 |
| `payment_entry.get_party_details` | Check access and company, then return the ledger, currency, title and bank defaults. | E-ACC-PAY-362, E-ACC-PAY-469 |
| `payment_entry.get_account_details` | Resolve a visible account to type and currency. | E-ACC-PAY-363 |
| `payment_entry.get_company_defaults` | Return write-off, exchange and cost center defaults. | E-ACC-PAY-364 |
| `payment_entry.get_reference_details` | Resolve voucher-specific rates, totals, account and outstanding. | E-ACC-PAY-365 through E-ACC-PAY-370 |
| `payment_entry.get_payment_entry` | Build the payment draft, including discounts, installments and request assignments. | E-ACC-PAY-371 through E-ACC-PAY-394 |
| `payment_entry.make_payment_order` | Append a payment instruction to an order. | E-ACC-PAY-396 |
| `payment_entry.get_linked_bank_transactions` | List bank transaction identifiers linked to the payment. | E-ACC-PAY-398 |
| `payment_order.get_mop_query` | Search modes in an accessible order. | E-ACC-PAY-056 through E-ACC-PAY-057 |
| `payment_order.get_supplier_query` | Search unclaimed supplier rows in an accessible order. | E-ACC-PAY-056, E-ACC-PAY-058 |
| `payment_order.make_payment_records` | Start the supplier journal and reserve the selected rows. | E-ACC-PAY-059 through E-ACC-PAY-062, E-ACC-PAY-494, E-ACC-PAY-495 |
| `payment_reconciliation.PaymentReconciliation.get_unreconciled_entries` | Refresh open payments and invoice candidates using the current filters. | E-ACC-PAY-117 through E-ACC-PAY-126, E-ACC-PAY-137, E-ACC-PAY-143 through E-ACC-PAY-144 |
| `payment_reconciliation.PaymentReconciliation.is_auto_process_enabled` | Read the automatic reconciliation switch. | E-ACC-PAY-128 |
| `payment_reconciliation.PaymentReconciliation.calculate_difference_on_allocation_change` | Recompute the exchange difference for an edited allocation. | E-ACC-PAY-127, E-ACC-PAY-129 |
| `payment_reconciliation.PaymentReconciliation.allocate_entries` | Propose ordered payment and invoice pairs with exchange data. | E-ACC-PAY-130 through E-ACC-PAY-132, E-ACC-PAY-138 through E-ACC-PAY-139 |
| `payment_reconciliation.PaymentReconciliation.reconcile` | Check for active jobs and apply the validated proposals. | E-ACC-PAY-133 through E-ACC-PAY-136, E-ACC-PAY-140 through E-ACC-PAY-142, E-ACC-PAY-145 through E-ACC-PAY-147 |
| `payment_reconciliation.get_queries_for_dimension_filters` | Build company and leaf filters for dimension selectors. | E-ACC-PAY-148 |
| `payment_request.PaymentRequest.resend_payment_email` | Authorize another payment invitation. | E-ACC-PAY-187 through E-ACC-PAY-189 |
| `payment_request.make_payment_request` | Create or reuse a request with portal, schedule and loyalty handling. | E-ACC-PAY-193 through E-ACC-PAY-213, E-ACC-PAY-220, E-ACC-PAY-227, E-ACC-PAY-203 through E-ACC-PAY-200, E-ACC-PAY-206 |
| `payment_request.get_print_format_list` | List the standard and visible print options. | E-ACC-PAY-214 |
| `payment_request.make_payment_entry` | Generate an unsubmitted payment from the named request. | E-ACC-PAY-215, E-ACC-PAY-183 through E-ACC-PAY-186 |
| `payment_request.get_subscription_details` | Get plan identities and quantities from the linked subscription. | E-ACC-PAY-221 |
| `payment_request.make_payment_order` | Append an instruction for the outstanding request. | E-ACC-PAY-222 |
| `payment_request.get_bank_account_query` | Page visible enabled accounts by name. A party-only search retains the empty-name alternative. Search wildcards remain active. | E-ACC-PAY-224, E-ACC-PAY-224, E-ACC-PAY-224 |
| `payment_request.get_open_payment_requests_query` | Search by source and caller filters. Callers must supply any status restriction. | E-ACC-PAY-225 |
| `payment_request.get_available_payment_schedules` | Remove previously requested installments and suppress paid sources. | E-ACC-PAY-226 through E-ACC-PAY-227 |
| `process_payment_reconciliation.get_reconciled_count` | Read the processed and total counts for the process. | E-ACC-PAY-074 |
| `process_payment_reconciliation.pause_job_for_doc` | Pause subsequent work on a process. | E-ACC-PAY-077 |
| `process_payment_reconciliation.trigger_job_for_doc` | Authorize and start or resume the process. | E-ACC-PAY-076, E-ACC-PAY-078 through E-ACC-PAY-079 |
| `process_payment_reconciliation.is_any_doc_running` | Look for conflicting active work. | E-ACC-PAY-092 |
| `unreconcile_payment.UnreconcilePayment.get_allocations_from_payment` | Fetch the voucher’s linked payments for selection. | E-ACC-PAY-103 |
| `unreconcile_payment.doc_has_references` | Count payment ledger and eligible advance links. | E-ACC-PAY-109 |
| `unreconcile_payment.get_linked_payments_for_doc` | Group payment links by source and target and return amounts and parties. | E-ACC-PAY-110 through E-ACC-PAY-112 |
| `unreconcile_payment.create_unreconcile_doc_for_selection` | Preflight the selection and submit unlink documents. | E-ACC-PAY-113 through E-ACC-PAY-114, E-ACC-PAY-113 |
| `erpnext.controllers.accounts_controller.get_payment_terms` | Expand a readable template in row order. | E-ACC-PAY-446 |
| `erpnext.controllers.accounts_controller.get_payment_term_details` | Calculate one installment, its due date and any discount deadline. | E-ACC-PAY-447 through E-ACC-PAY-448 |

## India-specific behaviour

Four behaviours in this package are specific to India. All come from the separate India Compliance application replacing or extending a core hook.

| Behaviour | Effect | Rules |
|---|---|---|
| GST reversal on advances | For an Indian company, the payment ledger map also reverses GST paid on the advance for each sales invoice or journal reference | E-ACC-PAY-555, E-ACC-PAY-397 |
| Reconciliation candidates | Adds the GST still pending on each taxed payment to the advance candidates, spread over its rows in proportion | E-ACC-PAY-560, E-ACC-PAY-121 |
| Applying allocations | Rewrites rows of GST-bearing payments: the two amount fields take the header unallocated amount and the allocation is scaled to its taxable share. The existing difference amount is not recomputed | E-ACC-PAY-561, E-ACC-PAY-133 |
| Outstanding documents | Attaches each purchase invoice reconciliation status | E-ACC-PAY-556 |

Payment withholding and the browser tax calculation are driven by settings and party data; their rules are not marked as India-specific. The deletion restriction in E-ACC-PAY-403 concerns Nepal.

## Reports

There is no standalone report definition in this package. The payment form opens General Ledger for a nondraft voucher, using the voucher and company, the posting date through the modification date, and cancellation visibility derived from payment status. A nonzero reference exchange difference enables navigation to related exchange journals. The target reports own their columns and calculations (E-ACC-PAY-411).

The process and log views answer how much of a saved plan has been reconciled. The process lookup takes a process name and returns the reconciled row count and total allocations from a linked log. The log view uses the stored counts. The percentage is the processed count divided by the total times 100 for positive totals. An empty completed plan shows 100 percent and other empty plans show zero. Display depends on process status (E-ACC-PAY-074, E-ACC-PAY-095, E-ACC-PAY-098). Dashboard links for payments, gateways, orders, requests, terms, templates and processes use the relationships in E-ACC-PAY-480 through E-ACC-PAY-486.

## Porting notes

- Preserve document hooks, permission-aware lists, cached field lookups and direct database updates as distinct operations. A permitted search can expose fewer accounts than an internal ledger lookup. Check access again at the operation boundary (E-ACC-PAY-056, E-ACC-PAY-093, E-ACC-PAY-193, E-ACC-PAY-362 through E-ACC-PAY-364).
- The interactive reconciliation grids are temporary. Persist a worker's plan and its source-row identities separately. A stale plan can fail even after a successful preview. Recheck current amounts when committing, preserve batch rollback and schedule continuations at the specified transaction boundaries. A saved job count can lag the rows just updated (E-ACC-PAY-082 through E-ACC-PAY-090, E-ACC-PAY-455 through E-ACC-PAY-460).
- Keep the rounding point for each row, subtotal and comparison. Retain the distinction between an absent term and an empty term, and between a zero balance and an absent lookup result. Keying only by invoice loses separate terms and payment request links (E-ACC-PAY-255 through E-ACC-PAY-260, E-ACC-PAY-380, E-ACC-PAY-381, E-ACC-PAY-476 through E-ACC-PAY-478).
- Preserve counterintuitive branches in compatibility tests. The advance date option referring to the oldest date actually chooses the later date. The dependent inclusive tax check has an unusual truth test. Historical return exchange journals require uniqueness and amount checks before cancellation (E-ACC-PAY-320, E-ACC-PAY-348, E-ACC-PAY-105 through E-ACC-PAY-108).
- Cost grows with the number of references, terms and linked requests. Bulk lookups by voucher and cached currency data reduce repeated work. Keep order stable for allocation, request splitting and residual assignment. Browser suggestions can be missing on direct API calls (E-ACC-PAY-255, E-ACC-PAY-337, E-ACC-PAY-344, E-ACC-PAY-357, E-ACC-PAY-379 through E-ACC-PAY-381).
- Preserve reconciliation flags that suppress normal submitted-edit handling. Reposting a payment while rebuilding its links risks repeating ledger work. Treat payment links, advances and general entries as related changes and preserve each cancellation path (E-ACC-PAY-087, E-ACC-PAY-313, E-ACC-PAY-468 through E-ACC-PAY-475).
- Installed applications can change the class itself. HRMS replaces Payment Entry, widening employee reference types and changing how references are refreshed (E-ACC-PAY-554).
- Decide deliberately whether to reproduce these order effects: header amounts are computed before taxes (E-ACC-PAY-551), withholding refreshes only one after-tax total (E-ACC-PAY-553), and request mail runs inside the transaction despite the job options (E-ACC-PAY-188).
- Fragile or inactive areas: a Payment Entry reference to another payment fails validation (E-ACC-PAY-552); the payment currency conversion override is never reached by ordinary posting (E-ACC-PAY-326); the recurrence hook skips the shared handling (E-ACC-PAY-327); one form filter targets a field that does not exist (E-ACC-PAY-409).

## Open questions

1. Which additional advance voucher types, candidate filters and regional ledger rows will installed extensions provide? The core hooks establish interfaces and defaults (E-ACC-PAY-026, E-ACC-PAY-121, E-ACC-PAY-397).
2. Which catalog pricing adjustments will apply to price-list plans (E-ACC-PAY-513)? Which currencies, missing payer data and subscription quantities will the deployed payment provider accept, and how will it report failure? The request code specifies its arguments and callback handling (E-ACC-PAY-172, E-ACC-PAY-176, E-ACC-PAY-181, E-ACC-PAY-182, E-ACC-PAY-190, E-ACC-PAY-191).
3. Which additional budget policies and site-specific validations apply to a generated ledger map? The shared posting call and the checks for closed periods and disabled accounts are covered in E-ACC-PAY-470, E-ACC-PAY-488 and E-ACC-PAY-489.
4. Does immutable cancellation leave the automatic dimension offset entries unreversed? This needs a runtime check (E-ACC-PAY-487).
5. Is payment schedule outstanding always held in invoice currency when reallocation reads it without conversion (E-ACC-PAY-345)?
6. Does the case-insensitive match used to find already booked exchange journals hold on every supported database (E-ACC-PAY-399)?
7. How does the framework resolve the India override company lookup over a list of party ledgers (E-ACC-PAY-560), and do order-linked payments with a rewritten unreconciled amount then fail the concurrency check (E-ACC-PAY-561, E-ACC-PAY-455)?
8. Can a draft generated without a bank or cash account be saved (E-ACC-PAY-557)? Could a custom party field let a Payment Entry reference pass (E-ACC-PAY-552)?
9. Unexercised or unreachable in the installed applications: no test covers after-tax totals with withholding (E-ACC-PAY-553); nothing fires the selected-rows total handler (E-ACC-PAY-231); the request dashboard counts may never appear (E-ACC-PAY-483); no caller was found for the two deduction helpers (E-ACC-PAY-328, E-ACC-PAY-329).
10. Does any installed application post payment ledger rows under a Dunning name (E-ACC-PAY-257)?

